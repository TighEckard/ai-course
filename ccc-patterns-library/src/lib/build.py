"""Builds the free pattern library for cozycrochet.club.

    python3 lib/build.py            -> writes everything into out/public/

Pages:
  /free-crochet-patterns                  hub
  /free-crochet-patterns/<category>       roundups (our patterns, app patterns, credited picks)
  /free-crochet-patterns/<pattern-slug>   full original written patterns
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import theme as S  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out", "public")
BASE = "/free-crochet-patterns"
TODAY = "2026-12-15"
ORG = {"@type": "Organization", "@id": "https://cozycrochet.club/#org", "name": "Cozy Crochet Club",
       "url": "https://cozycrochet.club/"}

esc = S.esc


# ---------------------------------------------------------------- text helpers

def inline(text):
    """escape text, then allow [label](url) links and **bold**."""
    out = esc(text)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)

    def link(m):
        label, url = m.group(1), m.group(2)
        ext = url.startswith("http") and "cozycrochet.club" not in url
        extra = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{url}"{extra}>{label}</a>'
    out = re.sub(r"\[([^\]]+?)\]\(([^)\s]+?)\)", link, out)
    return out


LABEL = re.compile(r"^((?:Rnds?|Rows?|Rounds?|Step|R)\s?\d[\w\u2013\-,&\[\]\./ ]{0,40}?:)\s")


def line_html(text):
    """one instruction line: bold the leading 'Row 4:' label, style a trailing {count}."""
    cnt = ""
    m = re.search(r"\s*\{([^{}]+)\}\s*$", text)
    if m:
        cnt = f' <span class="cnt">({esc(m.group(1))})</span>'
        text = text[:m.start()]
    lab = ""
    m = LABEL.match(text)
    if m:
        lab = f"<b>{esc(m.group(1))}</b> "
        text = text[m.end():]
    return lab + inline(text) + cnt


def plain(text):
    """text for JSON-LD: strip markup and count braces."""
    t = re.sub(r"\[([^\]]+?)\]\(([^)\s]+?)\)", r"\1", text)
    t = t.replace("**", "")
    t = re.sub(r"\s*\{([^{}]+)\}\s*$", r" (\1)", t)
    return t


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


# ---------------------------------------------------------------- shared pieces

def crumb(href, text):
    return f'<a class="crumb" href="{href}">{S.icon("left", 14)}{esc(text)}</a>'


def img_tag(src, alt, w, h, lazy=True, cls="", remote=False):
    c = f' class="{cls}"' if cls else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    # a photo hosted elsewhere can go missing; drop it and let the soft tile behind it show
    oe = ' onerror="this.remove()"' if remote else ""
    return f'<img src="{esc(src)}" alt="{esc(alt)}" width="{w}" height="{h}"{ld}{c}{oe}>'


def card_original(p):
    return (
        f'<article class="card"><a class="cover" href="{BASE}/{p["slug"]}" aria-label="{esc(p["name"])}"></a>'
        f'<div class="im">{img_tag(f"{BASE}/img/{p["slug"]}-sm.webp", p["alt"], 640, 360)}</div>'
        f'<span class="badge">free pattern</span>'
        f'<div class="bd"><h3 class="tt">{esc(p["name"])}</h3>'
        f'<p class="mt">{esc(p["level"])} · {esc(p["card_meta"])}</p>'
        f'<p class="ds">{esc(p["dek"])}</p></div></article>'
    )


def card_app(a):
    return (
        f'<article class="card"><a class="cover" href="{a["url"]}" aria-label="{esc(a["title"])}"></a>'
        f'<div class="im">{img_tag(a["image"], a["title"] + " crochet pattern", 640, 360, remote=True)}</div>'
        f'<span class="badge">free in the club</span>'
        f'<div class="bd"><h3 class="tt">{esc(a["title"])}</h3>'
        f'<p class="mt">{esc(a["level"])} · by @cozycrochet</p>'
        f'<p class="ds">{esc(a["desc"])}</p></div></article>'
    )


def is_video(c):
    u = c.get("original_url") or ""
    return "youtube.com" in u or "youtu.be" in u


def card_curated(c):
    vid = is_video(c)
    kind = "video" if vid else "blog"
    badge = f'{S.icon("play", 11)} video' if vid else "written"
    who = esc(c["creator_name"])
    site = c.get("creator_website") or ""
    by = f'by <a href="{esc(site)}" target="_blank" rel="noopener">{who}</a>' if site else f"by {who}"
    desc = c.get("description") or ""
    return (
        f'<article class="card"><a class="cover" href="{esc(c["original_url"])}" target="_blank" rel="noopener" '
        f'aria-label="{esc(c["title"])} by {who} ({kind})"></a>'
        f'<div class="im">{img_tag(c["image_url"], c["title"] + " by " + c["creator_name"], 480, 360, remote=True)}</div>'
        f'<span class="badge">{badge}</span>'
        f'<div class="bd"><h3 class="tt">{esc(c["title"])}</h3>'
        f'<p class="mt by">{by}</p><p class="ds">{esc(desc)}</p></div></article>'
    )


def faq_html(faq):
    items = "".join(
        f'<details><summary>{esc(q)}</summary><div class="a">{inline(a)}</div></details>' for q, a in faq)
    return f'<div class="faq">{items}</div>'


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}


def breadcrumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": S.SITE + u} for i, (n, u) in enumerate(items)]}


def table_html(t):
    head = "".join(f"<th>{esc(c)}</th>" for c in t["cols"])
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    wide = " wide" if len(t["cols"]) >= 5 else ""  # many columns: keep one line per cell and scroll sideways on phones
    return f'<div class="tbl{wide}"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


# ---------------------------------------------------------------- pattern page

def pattern_page(p, by_slug, cats):
    url = f"{BASE}/{p['slug']}"
    cat = cats[p["cats"][0]]
    og = f"{S.SITE}{BASE}/img/{p['slug']}.jpg"
    parts = []
    parts.append(crumb(f"{BASE}/{cat['slug']}", cat["back"]))
    parts.append(f'<div class="hero">{img_tag(f"{BASE}/img/{p["slug"]}.webp", p["alt"], 1280, 720, lazy=False)}</div>')
    parts.append(f'<p class="kick">{esc(p["kicker"])}</p>')
    parts.append(f'<h1>{esc(p["name"])}</h1>')
    parts.append('<p class="by">designed by <a href="/">@cozycrochet</a> · free to read, no sign-up</p>')
    tcats = [c for c in p["cats"] if cats[c]["tag"] != p["level"]]
    tags = "".join(f'<a class="tag{" pink" if i == 0 else ""}" href="{BASE}/{cats[c]["slug"]}">{esc(cats[c]["tag"])}</a>'
                   for i, c in enumerate(tcats))
    lvl = (f'<a class="tag sage" href="{BASE}/beginner">beginner</a>' if p["level"] == "beginner"
           else f'<span class="tag sage">{esc(p["level"])}</span>')
    parts.append(f'<div class="tags">{lvl}{tags}</div>')
    lead = f'<p class="dek">{esc(p["dek"])}</p>' + "".join(f"<p>{inline(x)}</p>" for x in p["about"])
    parts.append(f'<div class="lead">{lead}</div>')
    facts = "".join(f'<div class="r"><span class="k">{esc(k)}</span><span class="v">{inline(v)}</span></div>'
                    for k, v in p["facts"])
    parts.append(f'<div class="facts">{facts}</div>')

    secs = []
    if p.get("sizes"):
        secs.append(("sizes", "sizes", table_html(p["sizes"]) +
                     (f'<p class="note">{inline(p["sizes"]["note"])}</p>' if p["sizes"].get("note") else "")))
    ab = "".join(f"<span><b>{esc(a)}</b> {esc(b)}</span>" for a, b in p["abbr"])
    secs.append(("abbreviations", "abbreviations (us terms)", f'<div class="abbr">{ab}</div>'))
    secs.append(("before-you-start", "before you start",
                 '<ul class="lines notes">' + "".join(f"<li>{inline(n)}</li>" for n in p["notes"]) + "</ul>"))
    body = []
    for s in p["sections"]:
        h = f'<h3 class="sub">{esc(s["h"])}</h3>' if s.get("h") else ""
        intro = f'<p class="si">{inline(s["intro"])}</p>' if s.get("intro") else ""
        lines = '<ol class="lines">' + "".join(f"<li>{line_html(x)}</li>" for x in s["lines"]) + "</ol>"
        tip = f'<p class="note">{inline(s["tip"])}</p>' if s.get("tip") else ""
        body.append(h + intro + lines + tip)
    secs.append(("pattern", "the pattern", "".join(body)))
    if p.get("extras"):
        for e in p["extras"]:
            ex = "".join(f"<p>{inline(x)}</p>" for x in e.get("paras", []))
            if e.get("lines"):
                ex += '<ol class="lines">' + "".join(f"<li>{line_html(x)}</li>" for x in e["lines"]) + "</ol>"
            secs.append((e["id"], e["title"], f'<div class="prose">{ex}</div>'))
    secs.append(("questions", "questions", faq_html(p["faq"])))

    jump = "".join(f'<a href="#{i}">{esc(t.replace(" (us terms)", ""))}</a>' for i, t, _ in secs)
    parts.append(f'<nav class="jump" aria-label="on this page">{jump}<button type="button" onclick="window.print()">{S.icon("print", 13)} print</button></nav>')
    for i, t, h in secs:
        parts.append(f'<section class="sec" id="{i}"><h2 class="st">{esc(t)}</h2>{h}</section>')

    parts.append(S.lounge_cta(
        p.get("cta_title", "made one? show the club"),
        esc(p.get("cta_text", "post your finished piece in the cozy crochet club app, save patterns to your library and "
                             "count rows as you go; it's free.")),
        small="free on iPhone and android"))

    rel = [by_slug[s] for s in p["related"] if s in by_slug][:3]
    if rel:
        parts.append('<section class="sec rel"><h2 class="st">more free patterns</h2><div class="grid">'
                     + "".join(card_original(r) for r in rel) + "</div>"
                     + f'<a class="more" href="{BASE}">all free crochet patterns {S.icon("right", 13)}</a></section>')

    howto = {
        "@type": "HowTo", "@id": S.SITE + url + "#pattern", "name": p["name"] + " crochet pattern",
        "description": p["meta"], "image": og, "url": S.SITE + url,
        "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en",
        "author": ORG, "publisher": {"@id": ORG["@id"]},
        "totalTime": p["iso_time"], "educationalLevel": p["level"],
        "supply": [{"@type": "HowToSupply", "name": x} for x in p["supplies"]],
        "tool": [{"@type": "HowToTool", "name": x} for x in p["tools"]],
        "step": [{"@type": "HowToSection", "name": s.get("h") or p["name"], "itemListElement": [
            {"@type": "HowToStep", "text": plain(x)} for x in s["lines"]]} for s in p["sections"]],
    }
    if p.get("yield_"):
        howto["yield"] = p["yield_"]
    ld = {"@context": "https://schema.org", "@graph": [
        howto,
        breadcrumbs_ld([("Cozy Crochet Club", "/"), ("Free crochet patterns", BASE),
                        (cat["h1"], f"{BASE}/{cat['slug']}"), (p["name"], url)]),
        faq_ld(p["faq"]),
    ]}
    body = f'<article class="art">{"".join(parts)}</article>'
    return S.page(p["seo_title"], p["meta"], S.SITE + url, body, jsonld=ld, og_image=og, og_type="article", og_size=(1280, 720))


# ---------------------------------------------------------------- category page

def category_page(c, originals, apps, groups, cats):
    url = f"{BASE}/{c['slug']}"
    parts = [f'<div class="ph">{crumb(BASE, "free patterns")}<h1>{esc(c["h1"])}</h1>'
             + "".join(f'<p class="intro">{inline(x)}</p>' for x in c["intro"]) + "</div>"]
    chips = "".join(
        f'<a class="chip{" on" if k == c["key"] else ""}" href="{BASE}/{v["slug"]}">{esc(v["chip"])}</a>'
        for k, v in cats.items())
    parts.append(f'<nav class="chips" aria-label="categories"><a class="chip" href="{BASE}">all</a>{chips}</nav>')
    items = []  # for ItemList
    if originals:
        parts.append(f'<section class="blk"><h2 class="st">{esc(c.get("own_title", "our free patterns"))}</h2>'
                     f'<div class="grid">{"".join(card_original(p) for p in originals)}</div></section>')
        items += [(p["name"], S.SITE + f"{BASE}/{p['slug']}") for p in originals]
    if apps:
        parts.append('<section class="blk"><h2 class="st">free in the club app</h2>'
                     f'<p class="sn">full written patterns with photos; open them on the web or in the app.</p>'
                     f'<div class="grid">{"".join(card_app(a) for a in apps)}</div></section>')
        items += [(a["title"], S.SITE + a["url"]) for a in apps]
    if groups:
        n = sum(len(g[1]) for g in groups)
        parts.append(f'<section class="blk"><h2 class="st">{esc(c.get("picks_title", "free patterns we love from other designers"))}</h2>'
                     f'<p class="sn">{n} free patterns by independent designers. each one links to the designer\'s own '
                     'page or video, so they get the visit; thank them in the comments if you make one.</p>')
        if len(groups) > 1:
            jumps = "".join(f'<a href="#{g[2]}">{esc(g[0])}</a>' for g in groups)
            parts.append(f'<nav class="jump">{jumps}</nav>')
        for title, lst, gid in groups:
            h = f'<h3 class="sub" id="{gid}">{esc(title)}</h3>' if len(groups) > 1 else ""
            parts.append(f'{h}<div class="grid">{"".join(card_curated(x) for x in lst)}</div>')
            items += [(x["title"], x["original_url"]) for x in lst]
        parts.append("</section>")
    if c.get("guide"):
        parts.append(f'<section class="blk"><div class="prose">{guide_html(c["guide"])}</div></section>')
    parts.append(f'<section class="blk"><h2 class="st">questions</h2>{faq_html(c["faq"])}</section>')
    parts.append('<div class="blk">' + S.lounge_cta(
        c.get("cta_title", "keep every pattern in one place"),
        esc(c.get("cta_text", "save patterns to your library, track rows and share what you make with the cozy "
                             "crochet club; free on iPhone and android.")),
        pill="free app") + "</div>")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": S.SITE + url, "url": S.SITE + url, "name": c["h1"],
         "description": c["meta"], "inLanguage": "en", "isPartOf": {"@id": "https://cozycrochet.club/#website"},
         "publisher": {"@id": ORG["@id"]}, "dateModified": TODAY,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(items)]}},
        breadcrumbs_ld([("Cozy Crochet Club", "/"), ("Free crochet patterns", BASE), (c["h1"], url)]),
        faq_ld(c["faq"]),
    ]}
    og = f"{S.SITE}{BASE}/img/cat-{c['slug']}.jpg"
    return S.page(c["seo_title"], c["meta"], S.SITE + url, "".join(parts), jsonld=ld, og_image=og)


# ---------------------------------------------------------------- hub

def hub_page(h, cats, originals, apps, picks, counts, thumbs):
    url = BASE
    parts = [f'<div class="ph"><h1>{esc(h["h1"])}</h1>' + "".join(f'<p class="intro">{inline(x)}</p>' for x in h["intro"])
             + "</div>"]
    chips = "".join(f'<a class="chip" href="{BASE}/{v["slug"]}">{esc(v["chip"])}</a>' for v in cats.values())
    parts.append(f'<nav class="chips" aria-label="categories"><a class="chip on" href="{BASE}">all</a>{chips}</nav>')
    tiles = "".join(
        f'<a class="cat" href="{BASE}/{v["slug"]}"><span class="th">{thumbs[k]}</span>'
        f'<span class="tx"><span class="nm">{esc(v["chip"])}</span><span class="ct">{counts[k]} patterns</span></span></a>'
        for k, v in cats.items())
    parts.append(f'<section class="blk"><h2 class="st">browse by category</h2><div class="cats">{tiles}</div></section>')
    parts.append('<section class="blk"><h2 class="st">new from the club</h2>'
                 '<p class="sn">our own patterns, written out in full; every round, every stitch count.</p>'
                 f'<div class="grid">{"".join(card_original(p) for p in originals)}</div></section>')
    parts.append('<section class="blk"><h2 class="st">free in the club app</h2>'
                 '<p class="sn">photo patterns from our designers; open them on the web or in the app.</p>'
                 f'<div class="grid">{"".join(card_app(a) for a in apps)}</div></section>')
    parts.append('<section class="blk"><h2 class="st">picks from other designers</h2>'
                 '<p class="sn">a few favourites from the independent designers in our roundups; each links to their own page.</p>'
                 f'<div class="grid">{"".join(card_curated(x) for x in picks)}</div></section>')
    parts.append(f'<section class="blk"><div class="prose">{guide_html(h["guide"])}</div></section>')
    parts.append(f'<section class="blk"><h2 class="st">questions</h2>{faq_html(h["faq"])}</section>')
    parts.append('<div class="blk">' + S.lounge_cta(
        "your patterns, rows and finished makes in one place",
        "save any pattern to your library, keep a row counter going and share finished pieces with crocheters who get "
        "it; the cozy crochet club app is free.", pill="free app") + "</div>")
    items = [(v["h1"], S.SITE + f"{BASE}/{v['slug']}") for v in cats.values()] + \
            [(p["name"], S.SITE + f"{BASE}/{p['slug']}") for p in originals]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": S.SITE + url, "url": S.SITE + url, "name": h["h1"], "description": h["meta"],
         "inLanguage": "en", "isPartOf": {"@id": "https://cozycrochet.club/#website"}, "publisher": {"@id": ORG["@id"]},
         "dateModified": TODAY,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(items)]}},
        breadcrumbs_ld([("Cozy Crochet Club", "/"), ("Free crochet patterns", BASE)]),
        faq_ld(h["faq"]),
    ]}
    og = f"{S.SITE}{BASE}/img/cat-all.jpg"
    return S.page(h["seo_title"], h["meta"], S.SITE + url, "".join(parts), jsonld=ld, og_image=og)


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return full


def guide_html(blocks):
    """blocks: ("h2", text) | ("p", text) | ("ul", [items]) | ("table", {cols, rows})"""
    out = []
    for kind, val in blocks:
        if kind == "h2":
            out.append(f"<h2>{esc(val)}</h2>")
        elif kind == "h3":
            out.append(f"<h3>{esc(val)}</h3>")
        elif kind == "p":
            out.append(f"<p>{inline(val)}</p>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in val) + "</ul>")
        elif kind == "table":
            out.append(f'<div class="gt">{table_html(val)}</div>')
    return "".join(out)
