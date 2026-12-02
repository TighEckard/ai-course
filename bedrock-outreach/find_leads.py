#!/usr/bin/env python3
"""Find large commercial buildings in a US city and a public business email for each.

Data: OpenStreetMap (ODbL) via Nominatim + Overpass; emails from each business's own
public website (contact page). Only business-domain emails are kept; free-mail
addresses (gmail etc.) and national chains are skipped.

usage: find_leads.py "Dallas" TX 40 out.json
"""
import json, math, re, sys, time, urllib.parse
import requests

UA = "BedrockRoofOutreach/1.0 (+https://bedrockroof.com/contact/)"
S = requests.Session(); S.headers["User-Agent"] = UA
OVERPASS = ["https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
BTYPES = "commercial|industrial|retail|warehouse|office|supermarket|manufacture|hotel"
MAX_SCRAPE = 120  # websites tried per city
MIN_M2 = 1500  # ~16,000 sq ft and up: flat-roof commercial size
FREE = {"gmail.com","yahoo.com","hotmail.com","outlook.com","aol.com","icloud.com","live.com",
        "msn.com","comcast.net","att.net","sbcglobal.net","verizon.net","me.com","ymail.com","protonmail.com"}
BAD_LOCAL = re.compile(r"^(no-?reply|donotreply|privacy|abuse|careers?|jobs|hr|recruit|resume|webmaster|postmaster|legal|press|media|unsubscribe|example|test|user|name|email|your)", re.I)
GOOD_LOCAL = ["facilit", "property", "propertymanag", "manager", "maintenance", "building", "operations", "office", "info", "contact", "hello", "admin", "general", "sales"]
SKIP_AMEN = {"atm", "parking", "parking_entrance", "bicycle_parking", "vending_machine", "charging_station", "bench", "waste_basket", "toilets", "post_box", "telephone", "fuel"}
CHAIN_HINTS = ["walmart", "target.com", "homedepot", "lowes", "costco", "samsclub", "kroger", "amazon", "fedex", "ups.com", "usps",
               "/locations", "/location/", "storeid", "store-locator", "/stores/", "/branch", "/data-centers/", "/pages/"]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,10}")


def geocode(city, state):
    r = S.get("https://nominatim.openstreetmap.org/search",
              params={"city": city, "state": state, "country": "USA", "format": "json", "limit": 1}, timeout=30)
    r.raise_for_status(); j = r.json()
    if not j: raise SystemExit(f"city not found: {city}, {state}")
    s, n, w, e = map(float, j[0]["boundingbox"])
    return s, w, n, e


def overpass(q):
    for url in OVERPASS:
        for _ in range(2):
            try:
                r = S.post(url, data={"data": q}, timeout=120)
                if r.status_code == 200: return r.json()["elements"]
                print("overpass", url, r.status_code, file=sys.stderr); time.sleep(8)
            except Exception as ex:
                print("overpass err", url, ex, file=sys.stderr); time.sleep(10)
    raise SystemExit("overpass failed")


def area_m2(pts):
    lat0 = sum(p[0] for p in pts) / len(pts)
    kx = 111320 * math.cos(math.radians(lat0)); ky = 110540
    xy = [(p[1] * kx, p[0] * ky) for p in pts]
    return abs(sum(xy[i][0] * xy[i - 1][1] - xy[i - 1][0] * xy[i][1] for i in range(len(xy)))) / 2


def inside(lat, lon, pts):
    c = False; j = len(pts) - 1
    for i in range(len(pts)):
        yi, xi = pts[i]; yj, xj = pts[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-12) + xi: c = not c
        j = i
    return c


def site_of(t):
    w = t.get("website") or t.get("contact:website") or t.get("url")
    if not w: return None
    if not w.startswith("http"): w = "http://" + w
    return w


def dom(u):
    h = urllib.parse.urlparse(u).hostname or ""
    return h.lower().removeprefix("www.")


def rank_email(e):
    loc = e.split("@")[0].lower()
    for i, g in enumerate(GOOD_LOCAL):
        if g in loc: return i
    return 50  # personal-looking business address (e.g. jsmith@company.com): still a business email


def scrape_emails(site):
    d = dom(site); found = set()
    pages = [site] + [urllib.parse.urljoin(site, p) for p in ("/contact", "/contact-us")]
    for p in pages:
        try:
            r = S.get(p, timeout=8, allow_redirects=True)
            if r.status_code != 200 or "html" not in r.headers.get("content-type", ""): continue
            txt = r.text.replace("&#64;", "@").replace("[at]", "@")
            for e in EMAIL_RE.findall(txt):
                e = re.sub(r"^(u003e|u0040|x3e|3e|20)", "", e.strip(".").lower()); ed = e.split("@")[1]
                if ed.endswith((".png", ".jpg", ".gif", ".webp", ".svg")): continue
                if ed in FREE or BAD_LOCAL.match(e.split("@")[0]): continue
                if not (ed == d or ed.endswith("." + d) or d.endswith("." + ed)): continue
                found.add(e)
        except Exception:
            continue
        if found: break
        time.sleep(1)
    return sorted(found, key=rank_email)


def main(city, state, n, out):
    s, w, nn, e = geocode(city, state); bbox = f"{s},{w},{nn},{e}"
    print("bbox", bbox, file=sys.stderr)
    bl, pois = [], []
    # tile the city so each Overpass query stays small
    T = 0.15; la = s
    while la < nn:
        lo = w
        while lo < e:
            tb = f"{la},{lo},{min(la+T,nn)},{min(lo+T,e)}"
            try:
                bl += overpass(f'[out:json][timeout:170];way["building"~"^({BTYPES})$"]({tb});out tags geom;')
                pois += overpass(f'[out:json][timeout:170];nwr["name"][~"^(shop|office|craft|amenity|company|healthcare|leisure|tourism)$"~"."]({tb});out tags center;')
            except SystemExit:
                print("tile failed", tb, file=sys.stderr)
            time.sleep(1)
            lo += T
        la += T
    seen_ids = set(); bl = [b for b in bl if not (b["id"] in seen_ids or seen_ids.add(b["id"]))]
    print(len(bl), "buildings", len(pois), "pois", file=sys.stderr)
    big = []
    for b in bl:
        pts = [(g["lat"], g["lon"]) for g in b.get("geometry", [])]
        if len(pts) < 4: continue
        a = area_m2(pts)
        if a >= MIN_M2: big.append((a, b, pts))
    big.sort(key=lambda x: -x[0])
    # index pois by rough grid for speed
    grid = {}
    for p in pois:
        c = p.get("center") or ({"lat": p["lat"], "lon": p["lon"]} if "lat" in p else None)
        if not c: continue
        grid.setdefault((round(c["lat"], 2), round(c["lon"], 2)), []).append((c, p["tags"]))
    leads, seen_dom, scraped = [], set(), [0]
    print("big buildings", len(big), file=sys.stderr)
    for a, b, pts in big:
        if len(leads) >= n: break
        t = b.get("tags", {}); cands = []
        if t.get("name") and (site_of(t) or t.get("email")): cands.append(t)
        la = sum(p[0] for p in pts) / len(pts); lo = sum(p[1] for p in pts) / len(pts)
        inner = []
        near = [pp for dx in (-0.01, 0, 0.01) for dy in (-0.01, 0, 0.01) for pp in grid.get((round(la + dy, 2), round(lo + dx, 2)), [])]
        for c, pt in near:
            if inside(c["lat"], c["lon"], pts) and pt.get("amenity") not in SKIP_AMEN: inner.append(pt)
        names = {x["name"].lower() for x in inner} | ({t["name"].lower()} if t.get("name") else set())
        if len(names) > 1: continue  # multi-tenant (strip mall, office tower): tenants don't own the roof
        cands += [x for x in inner if site_of(x) or x.get("email")]
        for ct in cands:
            if ct.get("brand") or ct.get("brand:wikidata") or ct.get("operator:wikidata"): continue
            st_ = site_of(ct) or ""
            if dom(st_).endswith((".gov", ".edu", ".mil")): continue
            if any(k in st_.lower() for k in CHAIN_HINTS): continue  # national chains: store email isn't the owner
            site = site_of(ct); emails = []
            em = ct.get("email") or ct.get("contact:email")
            if em and em.split("@")[-1].lower() not in FREE: emails = [em.strip().lower()]
            if not emails and site:
                if dom(site) in seen_dom or scraped[0] >= MAX_SCRAPE: continue
                scraped[0] += 1; emails = scrape_emails(site)
            if not emails: continue
            if site: seen_dom.add(dom(site))
            addr = " ".join(x for x in [ct.get("addr:housenumber") or t.get("addr:housenumber"),
                                         ct.get("addr:street") or t.get("addr:street")] if x)
            leads.append({"osm_way": b["id"], "business": ct.get("name"), "website": site, "email": emails[0],
                          "other_emails": emails[1:4], "street": addr, "city": ct.get("addr:city") or city,
                          "state": state, "area_m2": round(a), "sqft": round(a * 10.764, -2),
                          "building_type": t.get("building"), "geometry": pts,
                          "source": "OpenStreetMap contributors (ODbL); email from business website"})
            print(len(leads), ct.get("name"), emails[0], file=sys.stderr)
            break
    # fill missing street addresses by reverse geocoding (1 req/s per Nominatim policy)
    for L in leads:
        if L["street"]: continue
        la = sum(p[0] for p in L["geometry"]) / len(L["geometry"]); lo = sum(p[1] for p in L["geometry"]) / len(L["geometry"])
        try:
            r = S.get("https://nominatim.openstreetmap.org/reverse", params={"lat": la, "lon": lo, "format": "json", "zoom": 18}, timeout=30)
            ad = r.json().get("address", {})
            L["street"] = " ".join(x for x in [ad.get("house_number"), ad.get("road")] if x)
        except Exception: pass
        time.sleep(1.1)
    json.dump(leads, open(out, "w"), indent=1)
    print("leads:", len(leads), file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
