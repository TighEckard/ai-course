"""Assemble the library: python3 lib/make.py  ->  out/public/... plus out/render.json for the image renderer."""
import importlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build as B  # noqa: E402
import cats as C  # noqa: E402
import theme as S  # noqa: E402

ROOT = B.ROOT
DATA = os.path.join(ROOT, "data")
OUTDIR = os.path.join(ROOT, "out")


def load_patterns():
    pats = []
    for mod in ("pats_a", "pats_b", "pats_c", "pats_d"):
        try:
            m = importlib.import_module(mod)
        except ModuleNotFoundError:
            continue
        pats += m.PATTERNS
    seen = set()
    for p in pats:
        assert p["slug"] not in seen, p["slug"]
        seen.add(p["slug"])
        for c in p["cats"]:
            assert c in C.CATS, (p["slug"], c)
        assert "—" not in json.dumps({k: v for k, v in p.items() if k != "svg"}, ensure_ascii=False), p["slug"]
    return pats


def load_curated():
    rows = json.load(open(os.path.join(DATA, "curated.json")))
    out, seen = [], set()
    for r in rows:
        u = (r.get("original_url") or "").strip()
        if not u or u in seen or not r.get("image_url"):
            continue
        seen.add(u)
        out.append(r)
    out.sort(key=lambda r: (r["title"].lower(), r["creator_name"].lower()))
    return out


def group_items(c, items):
    """split a category's curated items into its named groups (first match wins)."""
    if not c.get("groups"):
        return [(c["h1"], items, "picks")] if items else []
    buckets = {g[0]: [] for g in c["groups"]}
    for it in items:
        for name, rx in c["groups"]:
            if rx == "__ami__":
                hit = it["category"] in ("amigurumi", "plushies")
            else:
                hit = re.search(rx, it["title"], re.I)
            if hit:
                buckets[name].append(it)
                break
    per = c.get("per_group")
    out = []
    for name, _ in c["groups"]:
        lst = buckets[name]
        if per:
            lst = lst[:per]
        if lst:
            out.append((name, lst, re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")))
    return out


def main():
    pats = load_patterns()
    by_slug = {p["slug"]: p for p in pats}
    apps = json.load(open(os.path.join(DATA, "app_patterns.json")))
    for a in apps:
        a["cats"] = C.APP_CATS[a["slug"]]
    curated = load_curated()

    # sort curated into categories
    cat_items = {k: [] for k in C.CATS}
    for it in curated:
        for k, c in C.CATS.items():
            if c["match"](it):
                cat_items[k].append(it)

    counts, groups_by_cat, originals_by_cat, apps_by_cat = {}, {}, {}, {}
    for k, c in C.CATS.items():
        originals_by_cat[k] = [p for p in pats if k in p["cats"]]
        apps_by_cat[k] = [a for a in apps if k in a["cats"]]
        groups_by_cat[k] = group_items(c, cat_items[k])
        shown = sum(len(g[1]) for g in groups_by_cat[k])
        counts[k] = len(originals_by_cat[k]) + len(apps_by_cat[k]) + shown

    pages = []
    # pattern pages
    for p in pats:
        html = B.pattern_page(p, by_slug, C.CATS)
        B.write(f"free-crochet-patterns/{p['slug']}/index.html", html)
        pages.append(f"/free-crochet-patterns/{p['slug']}")
    # category pages
    for k, c in C.CATS.items():
        n_picks = sum(len(g[1]) for g in groups_by_cat[k])
        cc = dict(c)
        cc["meta"] = c["meta"].replace("{n}", str(counts[k]))
        cc["intro"] = [x.replace("{n}", str(n_picks)) for x in c["intro"]]
        html = B.category_page(cc, originals_by_cat[k], apps_by_cat[k], groups_by_cat[k], C.CATS)
        B.write(f"free-crochet-patterns/{c['slug']}/index.html", html)
        pages.append(f"/free-crochet-patterns/{c['slug']}")
    # hub
    # every tile gets the category's own drawing (same art as its social card), so the
    # grid looks like one set and never depends on someone else's image host
    thumbs = {k: B.img_tag(f"{B.BASE}/img/tile-{c['slug']}.webp", "", 288, 208) for k, c in C.CATS.items()}
    picks, used = [], set()
    for k in ("amigurumi", "christmas", "blankets", "bags", "tops", "flowers"):
        for g in groups_by_cat[k]:
            for it in g[1]:
                if it["original_url"] not in used and not B.is_video(it):
                    picks.append(it)
                    used.add(it["original_url"])
                    break
            else:
                continue
            break
    hub = dict(C.HUB)
    hub["meta"] = hub["meta"].replace("{n}", str(len(curated)))
    html = B.hub_page(hub, C.CATS, pats, apps, picks[:C.HUB_PICKS], counts, thumbs)
    B.write("free-crochet-patterns/index.html", html)
    pages.insert(0, "/free-crochet-patterns")

    # sitemap
    urls = "".join(
        f"<url><loc>{S.SITE}{u}</loc><lastmod>{B.TODAY}</lastmod></url>" for u in pages)
    B.write("sitemap-patterns.xml",
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

    # what the image renderer needs
    render = {
        "patterns": [{"slug": p["slug"], "svg": p["svg"]()} for p in pats],
        "cards": [],
    }
    import svg as V
    art = {"hats": lambda: V.beanie(w_label="", h_label="", caption=""),
           "blankets": lambda: V.blanket("lemon", caption=""),
           "granny": lambda: V.granny_square(solid=True, caption=""),
           "amigurumi": lambda: V.mushroom(caption=""),
           "christmas": lambda: V.tree(caption=""),
           "bags": lambda: V.market_bag(caption=""),
           "scarves": lambda: V.scarf(caption=""),
           "tops": lambda: V.cardigan(caption=""),
           "home": lambda: V.coasters(caption=""),
           "flowers": lambda: V.flower(caption=""),
           "accessories": lambda: V.ear_warmer(caption=""),
           "halloween": lambda: V.pumpkin(caption=""),
           "beginner": lambda: V.dishcloth(caption=""),
           "all": lambda: V.heart(caption="")}
    for k, c in list(C.CATS.items()) + [("all", {"slug": "all", "h1": C.HUB["h1"]})]:
        n = counts.get(k) if k != "all" else len(pats) + len(apps) + len(curated)
        render["cards"].append({"slug": c["slug"], "title": c["h1"], "count": n, "svg": art[k]()})
    with open(os.path.join(OUTDIR, "render.json"), "w") as f:
        json.dump(render, f)

    print(f"{len(pats)} patterns, {len(C.CATS)} categories, {len(curated)} curated, {len(pages)} pages")
    for k in C.CATS:
        print(f"  {k:12s} {counts[k]:4d}  originals {len(originals_by_cat[k])}  apps {len(apps_by_cat[k])}  "
              f"groups {[ (g[0], len(g[1])) for g in groups_by_cat[k]]}")
    # curated items that landed nowhere
    placed = {it["original_url"] for k in C.CATS for g in groups_by_cat[k] for it in g[1]}
    orphans = [it["title"] for it in curated if it["original_url"] not in placed]
    print("unplaced:", len(orphans), orphans[:40])


if __name__ == "__main__":
    main()
