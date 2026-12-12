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


def token(key):
    cred = service_account.Credentials.from_service_account_file(
        key, scopes=["https://www.googleapis.com/auth/datastore"])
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
    docs = listdocs(tok, "users", ("bestClassic", "bestRight", "bestLeft", "bestATW", "teamIDs", "name"))
    s = dict(profiles=len(docs), with_score=0, named=0, on_team=0, best=0, best_atw=0)
    for d in docs:
        f = d.get("fields", {})
        v = lambda k: int(f.get(k, {}).get("integerValue", 0))
        sc = max(v("bestClassic"), v("bestRight"), v("bestLeft"), v("bestATW"))
        s["with_score"] += sc > 0
        s["named"] += bool(f.get("name", {}).get("stringValue"))
        s["on_team"] += bool(f.get("teamIDs", {}).get("arrayValue", {}).get("values"))
        s["best"] = max(s["best"], v("bestClassic"))
        s["best_atw"] = max(s["best_atw"], v("bestATW"))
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
            {"label": "On a team", "value": p["on_team"], "sub": "players who joined or made a team"},
            {"label": "Team clips shared", "value": p["clips"], "sub": "all time"},
            {"label": "Coach assignments", "value": p["assignments"], "sub": f"{p['progress']} player progress records"},
            {"label": "Player reports", "value": p["reports"], "sub": "name reports for review"},
        ],
    }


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
    print(json.dumps({"teams": s, "players": p}, indent=1))
    if len(sys.argv) > 2:
        path = sys.argv[2]
        data = json.load(open(path))
        old = next((x for x in data["sections"] if x.get("title") == "Teams"), None)
        new = section(s)
        if old:  # keep an invite count filled in by the refresh job
            inv = next((t for t in old.get("tiles", []) if t["label"] == "Invites sent"), None)
            if inv and inv["value"] != "n/a":
                new["tiles"][3] = inv
        keep = [x for x in data["sections"] if x.get("title") not in ("Teams", "Players (Firestore)")]
        data["sections"] = keep + [new, players_section(p)]
        json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
        open(path, "a").write("\n")
