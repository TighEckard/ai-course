"""Footy team and player stats for the dashboard (read-only, aggregate numbers only).

Usage: python3 -I scripts/footy_teams.py <firebase-admin-key.json> [tigh/biz/footy.json]
Reads Firestore `teams` (footy-9e9bf) and prints JSON; with a footy.json path it also
replaces that file's "Teams" section. Needs: pip install google-auth requests.
Invite sends come from Firebase Analytics (button_tap share_team_invite), not Firestore.
"""
import collections, datetime as dt, json, sys

import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

PROJECT = "footy-9e9bf"


BASE = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"


GA_PROPERTY = "565911449"  # Firebase-linked GA4 property; the admin key's service account is a Viewer


def token(key, scope="https://www.googleapis.com/auth/datastore"):
    cred = service_account.Credentials.from_service_account_file(key, scopes=[scope])
    cred.refresh(Request())
    return cred.token


def listdocs(tok, coll, fields):
    url = f"{BASE}/{coll}"
    params = [("pageSize", 300)] + [("mask.fieldPaths", f) for f in fields]
    out, token = [], None
    while True:
        p = params + ([("pageToken", token)] if token else [])
        r = requests.get(url, params=p, headers={"Authorization": "Bearer " + tok}, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j.get("documents", [])
        token = j.get("nextPageToken")
        if not token:
            return out


def count_group(tok, coll):
    q = {"structuredAggregationQuery": {"structuredQuery": {"from": [{"collectionId": coll, "allDescendants": True}]},
                                        "aggregations": [{"alias": "n", "count": {}}]}}
    r = requests.post(f"{BASE}:runAggregationQuery", json=q, headers={"Authorization": "Bearer " + tok}, timeout=60)
    r.raise_for_status()
    return int(r.json()[0]["result"]["aggregateFields"]["n"]["integerValue"])


def players(tok):
    docs = listdocs(tok, "users", ("bestClassic", "bestRight", "bestLeft", "bestATW", "teamIDs", "name",
                                       "streak", "longestStreak"))
    s = dict(profiles=len(docs), with_score=0, named=0, on_team=0, best=0, best_atw=0,
             streak2=0, streak3=0, streak7=0, best_streak=0, ever3=0)
    for d in docs:
        f = d.get("fields", {})
        v = lambda k: int(f.get(k, {}).get("integerValue", 0))
        sc = max(v("bestClassic"), v("bestRight"), v("bestLeft"), v("bestATW"))
        s["with_score"] += sc > 0
        s["named"] += bool(f.get("name", {}).get("stringValue"))
        s["on_team"] += bool(f.get("teamIDs", {}).get("arrayValue", {}).get("values"))
        s["best"] = max(s["best"], v("bestClassic"))
        s["best_atw"] = max(s["best_atw"], v("bestATW"))
        st = v("streak")  # the app's saved day streak; it is only reset when the player next opens the app
        s["streak2"] += st >= 2
        s["streak3"] += st >= 3
        s["streak7"] += st >= 7
        s["best_streak"] = max(s["best_streak"], v("longestStreak"), st)
        s["ever3"] += max(v("longestStreak"), st) >= 3
    for c in ("clips", "assignments", "progress", "reports"):
        s[c] = count_group(tok, c)
    return s


def stats(docs):
    now = dt.datetime.now(dt.timezone.utc)
    size = collections.Counter()
    s = dict(teams=0, private=0, directory=0, members=0, coached=0, two_plus=0, three_plus=0, five_plus=0,
             new_7d=0, new_30d=0, empty=0)
    daily = collections.Counter()
    for d in docs:
        f = d.get("fields", {})
        n = len(f.get("memberIDs", {}).get("arrayValue", {}).get("values", []))
        if n == 0:
            s["empty"] += 1
            continue
        s["teams"] += 1
        s["directory" if "orgID" in f else "private"] += 1
        s["members"] += n
        s["coached"] += bool(f.get("coachIDs", {}).get("arrayValue", {}).get("values"))
        s["two_plus"] += n >= 2
        s["three_plus"] += n >= 3
        s["five_plus"] += n >= 5
        size["10+" if n >= 10 else str(n)] += 1
        c = dt.datetime.fromisoformat(d["createTime"].replace("Z", "+00:00"))
        s["new_7d"] += (now - c).days < 7
        s["new_30d"] += (now - c).days < 30
        daily[c.date().isoformat()] += 1
    order = [str(i) for i in range(1, 10)] + ["10+"]
    s["sizes"] = {k: size[k] for k in order if size[k]}
    s["daily"] = dict(sorted(daily.items()))
    return s


def players_section(p):
    day = dt.datetime.now(dt.timezone.utc).strftime("%b %-d")
    return {
        "title": "Players (Firestore)",
        "tiles": [
            {"label": "Player profiles", "value": p["profiles"], "sub": f"{p['named']} with a nickname ({day})"},
            {"label": "On the leaderboard", "value": p["with_score"], "sub": "profiles with a juggle score"},
            {"label": "Best juggles", "value": p["best"], "sub": f"top classic score; best Around the World {p['best_atw']}"},
            {"label": "Streak 3+ days", "value": p["streak3"],
             "sub": f"{p['streak2']} at 2+ days, {p['streak7']} at 7+; {p['ever3']} ever reached 3+; best {p['best_streak']} days"},
            {"label": "On a team", "value": p["on_team"], "sub": "players who joined or made a team"},
            {"label": "Team clips shared", "value": p["clips"], "sub": "all time"},
            {"label": "Coach assignments", "value": p["assignments"], "sub": f"{p['progress']} player progress records"},
            {"label": "Player reports", "value": p["reports"], "sub": "name reports for review"},
        ],
    }


def ga(tok, days, dims, metrics, flt=None):
    body = {"dateRanges": [{"startDate": f"{days}daysAgo", "endDate": "today"}],
            "dimensions": [{"name": d} for d in dims], "metrics": [{"name": m} for m in metrics], "limit": 1000}
    if flt:
        body["dimensionFilter"] = flt
    r = requests.post(f"https://analyticsdata.googleapis.com/v1beta/properties/{GA_PROPERTY}:runReport",
                      json=body, headers={"Authorization": "Bearer " + tok}, timeout=60)
    r.raise_for_status()
    return [([d["value"] for d in row.get("dimensionValues", [])], [float(m["value"]) for m in row["metricValues"]])
            for row in r.json().get("rows", [])]


def activity(key):
    tok = token(key, "https://www.googleapis.com/auth/analytics.readonly")
    a = {}
    for days in (1, 7, 30):
        rows = ga(tok, days, [], ["activeUsers", "sessions"])
        a[f"users_{days}d"], a[f"sessions_{days}d"] = (int(x) for x in rows[0][1]) if rows else (0, 0)
    for days in (7, 30):
        ev = {d[0]: int(m[0]) for d, m in ga(tok, days, ["eventName"], ["eventCount"])}
        a[f"events_{days}d"] = ev
    a["daily_users"] = {f"{d[0][:4]}-{d[0][4:6]}-{d[0][6:]}": int(m[0]) for d, m in ga(tok, 30, ["date"], ["activeUsers"])}
    a["platforms_30d"] = {d[0]: int(m[0]) for d, m in ga(tok, 30, ["platform"], ["activeUsers"])}
    tap = {"filter": {"fieldName": "eventName", "stringFilter": {"value": "button_tap"}}}
    try:  # needs the "Button" custom dimension (button_id), registered 2026-12-12; counts start then
        a["taps_30d"] = {d[0]: int(m[0]) for d, m in ga(tok, 30, ["customEvent:button_id"], ["eventCount"], tap)}
    except requests.HTTPError:
        a["taps_30d"] = {}
    return a


def activity_section(a):
    e7, e30, t = a["events_7d"], a["events_30d"], a["taps_30d"]
    plat = ", ".join(f"{v} {k}" for k, v in sorted(a["platforms_30d"].items(), key=lambda x: -x[1]))
    return {
        "title": "In-app activity (Analytics)",
        "tiles": [
            {"label": "Active users, 24h", "value": a["users_1d"], "sub": f"{a['sessions_1d']} sessions"},
            {"label": "Active users, 7 days", "value": a["users_7d"], "sub": f"{a['sessions_7d']} sessions"},
            {"label": "Active users, 30 days", "value": a["users_30d"], "sub": plat},
            {"label": "New installs opened, 30 days", "value": e30.get("first_open", 0), "sub": f"{e7.get('first_open', 0)} in the last 7 days"},
            {"label": "Juggle runs finished, 7 days", "value": e7.get("juggle_complete", 0), "sub": f"{e30.get('juggle_complete', 0)} in 30 days"},
            {"label": "Workouts finished, 7 days", "value": e7.get("workout_complete", 0), "sub": f"{e30.get('workout_complete', 0)} in 30 days"},
            {"label": "Sign-ins, 30 days", "value": e30.get("sign_in", 0), "sub": "Apple or Google accounts"},
            {"label": "Plus purchases, 30 days", "value": e30.get("app_store_subscription_convert", 0) + e30.get("in_app_purchase", 0),
             "sub": f"{t.get('plus_purchase', 0)} Subscribe taps, {t.get('get_unlimited_tries', 0) + t.get('settings_get_plus', 0) + t.get('plus_promo', 0)} paywall opens"},
            {"label": "Score and clip shares, 30 days", "value": t.get("share_score", 0) + t.get("share_clip", 0),
             "sub": f"{t.get('share_with_team', 0)} shared to a team"},
            {"label": "Rating prompts shown, 30 days", "value": e30.get("review_prompt_shown", 0), "sub": f"{t.get('rate_footy', 0)} Rate Footy taps"},
        ],
        "series": [{"title": "Active users per day", "data": dict(sorted(a["daily_users"].items())), "days": 30}],
    }


def invites(a):
    t, e = a["taps_30d"], a["events_30d"]
    return {"label": "Invites sent, 30 days", "value": t.get("share_team_invite", 0) + t.get("invite_friends", 0),
            "sub": f"{t.get('share_team_invite', 0)} team invites, {t.get('invite_friends', 0)} app invites; "
                   f"{e.get('team_join_invite', 0)} joined from a link, {e.get('team_join', 0)} by code (counted from Dec 12)"}


def section(s):
    day = dt.datetime.now(dt.timezone.utc).strftime("%b %-d")
    return {
        "title": "Teams",
        "tiles": [
            {"label": "Teams", "value": s["teams"],
             "sub": f"{s['private']} made by players, {s['directory']} joined from club search; {s['new_7d']} new this week (Firestore, {day})"},
            {"label": "Teams with 3+ players", "value": s["three_plus"],
             "sub": f"{s['two_plus']} with 2+, {s['five_plus']} with 5+ (coach homework starts at a handful of 3+)"},
            {"label": "Players on teams", "value": s["members"],
             "sub": f"memberships across all teams; {s['coached']} teams have a coach"},
            {"label": "Invites sent", "value": "n/a",
             "sub": "Invite Teammates taps, Firebase Analytics event share_team_invite (Android now, iOS next update)"},
        ],
        "series": [{"title": "Teams created per day", "data": s["daily"], "days": 30}],
        "tables": [{"title": "Team size (players)", "rows": [[k, v] for k, v in s["sizes"].items()]}],
    }


if __name__ == "__main__":
    tok = token(sys.argv[1])
    s = stats(listdocs(tok, "teams", ("memberIDs", "coachIDs", "orgID", "code")))
    p = players(tok)
    try:
        a = activity(sys.argv[1])
    except Exception as e:  # keep Firestore numbers even if Analytics fails
        print("analytics failed:", e, file=sys.stderr)
        a = None
    print(json.dumps({"teams": s, "players": p, "activity": a}, indent=1))
    if len(sys.argv) > 2:
        path = sys.argv[2]
        data = json.load(open(path))
        old = next((x for x in data["sections"] if x.get("title") == "Teams"), None)
        new = section(s)
        oldinv = next((t for t in (old or {}).get("tiles", []) if t["label"].startswith("Invites sent")), None)
        new["tiles"][3] = invites(a) if a else (oldinv or new["tiles"][3])
        names = ("Teams", "Players (Firestore)", "In-app activity (Analytics)")
        oldact = next((x for x in data["sections"] if x.get("title") == names[2]), None)
        keep = [x for x in data["sections"] if x.get("title") not in names]
        act = activity_section(a) if a else oldact
        data["sections"] = keep + [new, players_section(p)] + ([act] if act else [])
        json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
        open(path, "a").write("\n")
