"""Footy store and account numbers for the dashboard, from APIs only (no browser, no PC).

Usage: python3 -I scripts/footy_stores.py <firebase-admin-key.json> [tigh/biz/footy.json] [asc.json]

Sources (each fails soft and keeps the last good value):
  - Firebase Auth user count (identitytoolkit, admin key)
  - Firebase Analytics first_open per platform (GA4 property, admin key is a Viewer)
  - App Store Connect Sales reports, when an ASC API key file is given:
      asc.json = {"key_id": "...", "issuer_id": "...", "vendor": "8xxxxxxx", "app_id": "...", "p8": "-----BEGIN PRIVATE KEY-----..."}
    Daily units are kept in footy.json under downloads.ios_days (aggregate counts only), so the
    all-time total keeps growing without re-downloading old days. The key file must never be committed.
  - Support inbox (Gmail API, read-only, via domain-wide delegation of the admin key to admin@joinfooty.com)
    and in-app reports (Firestore `reports` count). Counts only; no subjects or senders are written.
Writes the headline tiles "Accounts (Firebase)", "iOS downloads", "Support emails", the "App stores" section, and a
top-level "downloads" block that other dashboards can read. Needs: pip install google-auth requests pyjwt cryptography.
"""
import datetime as dt, gzip, json, os, sys, time

import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

PROJECT = "footy-9e9bf"
GA_PROPERTY = "565911449"
NOW = dt.datetime.now(dt.timezone.utc)
DAY = NOW.strftime("%b %-d")
# Product type identifiers (Apple): first-time downloads of a free iOS app, and redownloads.
FIRST = {"1", "1F", "1T", "F1"}
REDL = {"3", "3F", "3T", "F3"}


def gtoken(key, scope):
    c = service_account.Credentials.from_service_account_file(key, scopes=[scope])
    c.refresh(Request())
    return c.token


def auth_users(key):
    tok = gtoken(key, "https://www.googleapis.com/auth/identitytoolkit")
    r = requests.post(f"https://identitytoolkit.googleapis.com/v1/projects/{PROJECT}/accounts:query",
                      json={"returnUserInfo": False}, headers={"Authorization": "Bearer " + tok}, timeout=60)
    r.raise_for_status()
    return int(r.json()["recordsCount"])


def first_opens(key):
    """first_open events per platform per day since Analytics shipped (late Nov 2026)."""
    tok = gtoken(key, "https://www.googleapis.com/auth/analytics.readonly")
    body = {"dateRanges": [{"startDate": "2026-10-01", "endDate": "today"}],
            "dimensions": [{"name": "platform"}, {"name": "date"}], "metrics": [{"name": "eventCount"}],
            "dimensionFilter": {"filter": {"fieldName": "eventName", "stringFilter": {"value": "first_open"}}},
            "limit": 10000}
    r = requests.post(f"https://analyticsdata.googleapis.com/v1beta/properties/{GA_PROPERTY}:runReport",
                      json=body, headers={"Authorization": "Bearer " + tok}, timeout=60)
    r.raise_for_status()
    out = {}
    for row in r.json().get("rows", []):
        plat, d = (x["value"] for x in row["dimensionValues"])
        out.setdefault(plat, {})[f"{d[:4]}-{d[4:6]}-{d[6:]}"] = int(row["metricValues"][0]["value"])
    return out


def asc_token(cfg):
    import jwt
    now = int(time.time())
    return jwt.encode({"iss": cfg["issuer_id"], "iat": now, "exp": now + 1200, "aud": "appstoreconnect-v1"},
                      cfg["p8"], algorithm="ES256", headers={"kid": cfg["key_id"], "typ": "JWT"})


def asc_day(cfg, tok, day):
    """Units for one day from the DAILY SALES SUMMARY report. None = not published yet."""
    r = requests.get("https://api.appstoreconnect.apple.com/v1/salesReports", timeout=120,
                     headers={"Authorization": "Bearer " + tok, "Accept": "application/a-gzip"},
                     params={"filter[frequency]": "DAILY", "filter[reportType]": "SALES",
                             "filter[reportSubType]": "SUMMARY", "filter[vendorNumber]": cfg["vendor"],
                             "filter[reportDate]": day})
    if r.status_code == 404:  # Apple answers 404 for a day with no sales rows, and for days not out yet
        return None if day >= (NOW - dt.timedelta(days=2)).strftime("%Y-%m-%d") else {"first": 0, "re": 0, "updates": 0}
    r.raise_for_status()
    lines = gzip.decompress(r.content).decode().splitlines()
    head = lines[0].split("\t")
    i_type, i_units = head.index("Product Type Identifier"), head.index("Units")
    i_app = head.index("Apple Identifier")
    s = {"first": 0, "re": 0, "updates": 0}
    for ln in lines[1:]:
        c = ln.split("\t")
        if len(c) <= i_units:
            continue
        if cfg.get("app_id") and c[i_app].strip() != cfg["app_id"]:
            continue  # the developer account has several apps
        t, u = c[i_type].strip(), int(float(c[i_units] or 0))
        k = "first" if t in FIRST else "re" if t in REDL else "updates" if t.startswith("7") else "other"
        s[k] = s.get(k, 0) + u
    return s


def asc_sync(cfg, days, back=400):
    """Fills `days` (date -> units) in place; old days are kept, only missing and recent days are fetched."""
    tok = asc_token(cfg)
    start = dt.date(2026, 10, 24)  # App Store release day
    d = max(start, NOW.date() - dt.timedelta(days=back))
    while d <= NOW.date() - dt.timedelta(days=1):
        k = d.isoformat()
        if k not in days or d >= NOW.date() - dt.timedelta(days=4):  # Apple can restate the last few days
            v = asc_day(cfg, tok, k)
            if v is not None:
                days[k] = v
        d += dt.timedelta(days=1)
    return days


def asc_analytics(cfg):
    """Daily first-time downloads from Apple's Analytics Reports (App Downloads Standard). Needs an Admin key;
    the ONGOING and ONE_TIME_SNAPSHOT requests were created 2026-12-18. Returns {date: {"first": n, "re": n}}."""
    import csv, io
    h = {"Authorization": "Bearer " + asc_token(cfg)}
    api = "https://api.appstoreconnect.apple.com/v1"
    get = lambda url, **p: requests.get(url if url.startswith("http") else api + url, headers=h, params=p, timeout=120)
    days = {}
    reqs = get(f"/apps/{cfg['app_id']}/analyticsReportRequests").json().get("data", [])
    for rq in reqs:
        reps = get(f"/analyticsReportRequests/{rq['id']}/reports", **{"filter[name]": "App Downloads Standard"}).json().get("data", [])
        for rep in reps:
            for gran in ("DAILY",):
                inst = get(f"/analyticsReports/{rep['id']}/instances", **{"filter[granularity]": gran, "limit": 200}).json().get("data", [])
                for ins in inst:
                    for seg in get(f"/analyticsReportInstances/{ins['id']}/segments").json().get("data", []):
                        raw = requests.get(seg["attributes"]["url"], timeout=120).content
                        try:
                            raw = gzip.decompress(raw)
                        except OSError:
                            pass
                        for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter="\t"):
                            if str(row.get("App Apple Identifier", cfg["app_id"])) != cfg["app_id"]:
                                continue
                            d = row.get("Date")
                            kind = (row.get("Download Type") or "").lower()
                            n = int(float(row.get("Counts") or row.get("Count") or 0))
                            k = "first" if "first" in kind else "re" if "redownload" in kind else None
                            if d and k:
                                days.setdefault(d, {"first": 0, "re": 0})
                                days[d][k] += n
    return days


def play_installs(key, bucket="pubsite_prod_4752340127569759760", pkg="app.footy.android"):
    """Play Console installs overview CSVs (service account has read-only bulk reports access since 2026-12-18)."""
    import csv, io
    tok = gtoken(key, "https://www.googleapis.com/auth/devstorage.read_only")
    hd = {"Authorization": "Bearer " + tok}
    r = requests.get(f"https://storage.googleapis.com/storage/v1/b/{bucket}/o", headers=hd, timeout=60,
                     params={"prefix": f"stats/installs/installs_{pkg}_", "maxResults": 1000})
    r.raise_for_status()
    names = sorted(o["name"] for o in r.json().get("items", []) if o["name"].endswith("_overview.csv"))
    days = {}
    for n in names:  # all months: Play no longer fills "Total User Installs", so the total is summed
        raw = requests.get(f"https://storage.googleapis.com/storage/v1/b/{bucket}/o/{requests.utils.quote(n, safe='')}",
                           params={"alt": "media"}, headers=hd, timeout=60).content
        txt = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
        for row in csv.DictReader(io.StringIO(txt)):
            days[row["Date"]] = row
    if not days:
        return None
    last = max(days)
    num = lambda r, k: int(float(r.get(k) or 0))
    l30 = (dt.date.fromisoformat(last) - dt.timedelta(days=29)).isoformat()
    return {"through": last, "total_user_installs": sum(num(r, "Daily User Installs") for r in days.values()),
            "active_devices": num(days[last], "Active Device Installs"),
            "installs_30d": sum(num(r, "Daily User Installs") for d, r in days.items() if d >= l30),
            "daily": {d: num(r, "Daily User Installs") for d, r in sorted(days.items())}}


def tile(data, section, label):
    for s in data.get("sections", []):
        if s.get("title") == section:
            for t in s.get("tiles", []):
                if t.get("label") == label:
                    return t
    return None


SUPPORT_BOX = "admin@joinfooty.com"
# External mail only: skip Google/Apple/vendor robots so the count is real people writing in.
SUPPORT_Q = ("in:inbox -category:promotions -category:social -from:google.com -from:apple.com -from:cloudflare.com "
             "-from:noreply -from:no-reply -from:donotreply -from:mailer-daemon")


def support(key):
    """Support email counts from the joinfooty.com mailbox, plus in-app reports. Counts only."""
    out = {}
    try:
        c = service_account.Credentials.from_service_account_file(
            key, scopes=["https://www.googleapis.com/auth/gmail.readonly"], subject=SUPPORT_BOX)
        c.refresh(Request())
        hdr = {"Authorization": "Bearer " + c.token}

        def count(q):
            n, page = 0, None
            while True:
                r = requests.get("https://gmail.googleapis.com/gmail/v1/users/me/threads", headers=hdr, timeout=60,
                                 params={"q": q, "maxResults": 500, **({"pageToken": page} if page else {})})
                r.raise_for_status()
                j = r.json()
                n += len(j.get("threads", []))
                page = j.get("nextPageToken")
                if not page:
                    return n
        out["unread"] = count(SUPPORT_Q + " is:unread")
        out["30d"] = count(SUPPORT_Q + " newer_than:30d")
    except Exception as e:
        out["error"] = str(e)[:150]
    try:
        tok = gtoken(key, "https://www.googleapis.com/auth/datastore")
        r = requests.post(f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents:runAggregationQuery",
                          headers={"Authorization": "Bearer " + tok}, timeout=60,
                          json={"structuredAggregationQuery": {"structuredQuery": {"from": [{"collectionId": "reports"}]},
                                                               "aggregations": [{"alias": "n", "count": {}}]}})
        r.raise_for_status()
        out["reports"] = int(r.json()[0]["result"]["aggregateFields"]["n"]["integerValue"])
    except Exception as e:
        out["reports_error"] = str(e)[:150]
    return out


def head(data, label):
    return next((t for t in data.get("headline", []) if t.get("label") == label), None)


def update(path, users, fo, asc_days, asc_err, play=None, sup=None):
    data = json.load(open(path))
    notes = []
    if sup:
        h = head(data, "Support emails")
        if not h:
            h = {"label": "Support emails"}
            hl = data.setdefault("headline", [])
            hl.insert(len(hl) - 1 if hl and "visits" in hl[-1]["label"] else len(hl), h)
        rep = sup.get("reports")
        rep_txt = f"; {rep} in-app reports" if rep is not None else ""
        if "unread" in sup:
            h["value"] = sup["unread"]
            h["sub"] = f"unread emails from people in the joinfooty.com inbox; {sup['30d']} in 30 days{rep_txt} ({DAY})"
            h["as_of"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            h.setdefault("value", "n/a")
            h["sub"] = f"inbox not readable yet (Gmail API access pending){rep_txt}"
            notes.append("Support inbox: " + sup.get("error", "")[:120])
    if play:
        day = dt.date.fromisoformat(play["through"]).strftime("%b %-d")
        h = head(data, "Android installs")
        if h:
            h["value"] = play["total_user_installs"]
            h["sub"] = f"users who installed since launch, Play Console through {day}; {play['installs_30d']} in 30 days, {play['active_devices']} active devices"
            h["as_of"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
            h["trend"] = list(play["daily"].values())[-14:]
        t = tile(data, "App stores", "Android")
        if t:
            t["sub"] = f"{play['total_user_installs']} installs since launch, {play['installs_30d']} in 30 days, {play['active_devices']} active devices (Play reports, through {day})"
        data.setdefault("downloads", {})["android"] = {k: v for k, v in play.items() if k != "daily"}
    if users is not None:
        h = head(data, "Accounts (Firebase)")
        if h:
            h["value"], h["sub"] = users, f"total users incl. guest accounts, Firebase Auth API ({DAY})"
        t = tile(data, "Accounts", "Firebase users")
        if t:
            t["value"], t["sub"] = users, f"Firebase Auth incl. guest accounts, {DAY}"
    dl = data.setdefault("downloads", {})
    if fo:
        ios = fo.get("iOS", {})
        andr = fo.get("Android", {})
        last30 = (NOW.date() - dt.timedelta(days=29)).isoformat()
        dl["first_opens"] = {"ios_total": sum(ios.values()), "android_total": sum(andr.values()),
                             "ios_30d": sum(v for k, v in ios.items() if k >= last30),
                             "since": min(list(ios) + list(andr)) if (ios or andr) else None}
    if asc_days:
        last30 = (NOW.date() - dt.timedelta(days=30)).isoformat()
        tot = sum(v["first"] for v in asc_days.values())
        re = sum(v["re"] for v in asc_days.values())
        f30 = sum(v["first"] for k, v in asc_days.items() if k >= last30)
        last = max(asc_days)
        dl["ios_days"] = dict(sorted(asc_days.items()))
        dl["ios"] = {"first_time_all": tot, "redownloads_all": re, "first_time_30d": f30, "through": last}
        lastday = dt.date.fromisoformat(last).strftime("%b %-d")
        h = head(data, "iOS downloads")
        if h:
            h["value"] = tot
            h["sub"] = f"first-time downloads since launch through {lastday} (App Store Connect API; Apple drops very small segments, so slightly low); {f30} in 30 days, {re} redownloads"
            h["trend"] = [asc_days.get((NOW.date() - dt.timedelta(days=i)).isoformat(), {}).get("first", 0) for i in range(14, 0, -1)]
        t = tile(data, "App stores", "iOS")
        if t:
            t["sub"] = f"{tot} first-time downloads since launch, {f30} in last 30 days, {re} redownloads (App Store Connect API, through {lastday})"
        sec = next((s for s in data["sections"] if s.get("title") == "App stores"), None)
        if sec is not None:
            sec["series"] = [{"title": "iOS first-time downloads per day",
                              "data": {k: v["first"] for k, v in sorted(asc_days.items())}, "days": 30}]
    elif fo:
        n = dl["first_opens"]["ios_total"]
        h = head(data, "iOS downloads")
        if h and "App Store Connect API" not in h.get("sub", ""):
            notes.append(f"iOS downloads tile is from the last App Store Connect check; Analytics counts {n} iOS first opens since {dl['first_opens']['since']}")
    if asc_err:
        notes.append("App Store Connect API failed: " + asc_err)
    stamp = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
    if users is not None:
        head(data, "Accounts (Firebase)")["as_of"] = stamp
    if asc_days:
        head(data, "iOS downloads")["as_of"] = stamp
    # Extra headline rows for the desktop panel's Footy dropdown, copied from the auto-refreshed sections.
    extra = [("Players (Firestore)", "On the leaderboard", "On the leaderboard"),
             ("Players (Firestore)", "Streak 3+ days", "Streak 3+ days"),
             ("Teams", "Invites sent, 30 days", "Invites sent, 30 days")]
    hl = data.setdefault("headline", [])
    for sec, lab, out in extra:
        t = tile(data, sec, lab)
        if not t:
            continue
        h = head(data, out)
        if not h:
            h = {"label": out}
            hl.insert(len(hl) - 1 if hl and "visits" in hl[-1]["label"] else len(hl), h)
        h["value"], h["sub"], h["as_of"] = t["value"], t.get("sub", ""), stamp
    dl["updated"] = stamp
    data["updated"] = dl["updated"]
    base = [x for x in data.get("notes", "").split(" | ") if x and not x.startswith(("iOS downloads tile", "App Store Connect API", "Auto:"))]
    data["notes"] = " | ".join(["Auto: Firebase, Analytics" + (" and App Store Connect" if asc_days else "") + f" refreshed by API {DAY}"] + notes + base[:1])
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
    open(path, "a").write("\n")


if __name__ == "__main__":
    key = sys.argv[1]
    path = sys.argv[2] if len(sys.argv) > 2 else None
    out, users, fo, asc_days, asc_err = {}, None, None, None, None
    try:
        users = auth_users(key)
    except Exception as e:
        print("auth failed:", e, file=sys.stderr)
    try:
        fo = first_opens(key)
    except Exception as e:
        print("analytics failed:", e, file=sys.stderr)
    cfg = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and os.path.exists(sys.argv[3]) else {}
    if cfg.get("vendor"):  # Sales reports (fastest, needs the 8-digit vendor number)
        try:
            old = json.load(open(path)).get("downloads", {}).get("ios_days", {}) if path else {}
            asc_days = asc_sync(cfg, old)
        except Exception as e:
            asc_err = str(e)[:200]
            print("asc failed:", e, file=sys.stderr)
    if cfg and not asc_days:
        try:
            got = asc_analytics(cfg)
            if got:
                asc_days = dict(json.load(open(path)).get("downloads", {}).get("ios_days", {}) if path else {})
                asc_days.update(got)
                asc_err = None
        except Exception as e:
            asc_err = (asc_err or "") + " analytics: " + str(e)[:150]
            print("asc analytics failed:", e, file=sys.stderr)
    play = None
    try:
        play = play_installs(key)
    except Exception as e:
        print("play failed:", str(e)[:200], file=sys.stderr)
    sup = support(key)
    print(json.dumps({"support": sup}))
    print(json.dumps({"play": {k: v for k, v in (play or {}).items() if k != "daily"}}))
    print(json.dumps({"users": users, "first_opens": {k: sum(v.values()) for k, v in (fo or {}).items()},
                      "asc_days": len(asc_days or {}), "asc_first_total": sum(v["first"] for v in (asc_days or {}).values())}))
    if path:
        update(path, users, fo, asc_days, asc_err, play, sup)
