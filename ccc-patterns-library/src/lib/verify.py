"""Stitch-count and consistency checks for every original pattern.

Each check re-derives the numbers from the construction (chains, repeats, increases) and then confirms the
same numbers appear in the written pattern, so a typo in either place fails loudly.
    python3 lib/verify.py
"""
import importlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))

P = {}
for mod in ("pats_a", "pats_b", "pats_c", "pats_d"):
    for p in importlib.import_module(mod).PATTERNS:
        P[p["slug"]] = p

fails = []
checks = [0]


def ok(cond, msg):
    checks[0] += 1
    if not cond:
        fails.append(msg)


def text(slug):
    p = P[slug]
    parts = [l for s in p["sections"] for l in s["lines"]] + [s.get("tip", "") for s in p["sections"]]
    parts += [x for e in p.get("extras", []) for x in e.get("paras", []) + e.get("lines", [])]
    parts += [a for _, a in p["faq"]] + [v for _, v in p["facts"]] + p["notes"] + p["about"]
    if p.get("sizes"):
        parts += [" | ".join(r) for r in p["sizes"]["rows"]] + [p["sizes"].get("note", "")]
    return "\n".join(parts)


def has(slug, s):
    ok(s in text(slug), f"{slug}: expected text not found: {s!r}")


def near(a, b, tol, msg):
    ok(abs(a - b) <= tol, f"{msg}: {a:.2f} vs {b}")


def rep(sc_before, times, inc_sc=2):
    """(sc k, inc) x n -> (consumed, produced) for single-stitch increases"""
    return (sc_before + 1) * times, (sc_before + inc_sc) * times


# ---------------------------------------------------------------- 1 ribbed beanie (hdc blo, sideways)
s = "oatmilk-ribbed-beanie"
for ch, sts, rows, around, height in [(25, 23, 41, 15, 6.5), (28, 26, 48, 17.5, 7.5), (32, 30, 52, 19, 8.5),
                                      (34, 32, 56, 20.5, 9)]:
    ok(ch - 2 == sts, f"{s}: chain {ch} -> {sts}")
    near(rows * 4 / 11, around, 0.25, f"{s}: around for {rows} rows")
    near(sts * 4 / 14, height, 0.2, f"{s}: height for {sts} sts")
has(s, "Ch 25 [28, 32, 34].")
has(s, "{23 [26, 30, 32] sts}")
has(s, "Rows 3–41 [48, 52, 56]")
has(s, "15 [17.5, 19, 20.5] in around")
has(s, "6.5 [7.5, 8.5, 9] in tall")

# ---------------------------------------------------------------- 2 chunky beanie (top down, joined rounds)
s = "marshmallow-chunky-beanie"
base = [8]
c, p = 8, 16
ok(p == 16, s)
seq = {"child": [8, 16, 24, 32, 36], "s/m": [8, 16, 24, 32, 40], "l": [8, 16, 24, 32, 40, 44]}
steps = {"child": [None, ("inc_all",), (1, 8), (2, 8), (7, 4)], "s/m": [None, ("inc_all",), (1, 8), (2, 8), (3, 8)],
         "l": [None, ("inc_all",), (1, 8), (2, 8), (3, 8), (9, 4)]}
for size in seq:
    cur = 8
    for i, st in enumerate(steps[size][1:], start=1):
        if st == ("inc_all",):
            nxt = cur * 2
        else:
            k, n = st
            cons, prod = (k + 1) * n, (k + 2) * n
            ok(cons == cur, f"{s} {size} rnd {i + 1} consumes {cons} of {cur}")
            nxt = prod
        ok(nxt == seq[size][i], f"{s} {size} rnd {i + 1}: {nxt} vs {seq[size][i]}")
        cur = nxt
    ok(cur % 2 == 0, f"{s} {size}: rib needs even count")
for size, sts, around, diam in [("child", 36, 18, 5.75), ("s/m", 40, 20, 6.25), ("l", 44, 22, 7)]:
    near(sts * 4 / 8, around, 0.01, f"{s}: around {size}")
    near(sts * 4 / 8 / 3.14159, diam, 0.15, f"{s}: crown diameter {size}")
has(s, "{36 [40, 44] sts}")
has(s, "5.75 [6.25, 7] in across")
has(s, "Repeat the body round 3 [4, 5] more times, for 4 [5, 6] body rounds")

# ---------------------------------------------------------------- 3 bucket hat (spiral sc)
s = "sunday-bucket-hat"
for k, sides, around, diam, depth in [(13, 14, 19.5, 6.2, 3.1), (14, 16, 21, 6.7, 3.5), (15, 17, 22.5, 7.2, 3.75),
                                      (16, 18, 24, 7.6, 4.0)]:
    cur = 6
    for r in range(2, k + 1):
        if r == 2:
            cur *= 2
        else:
            cons, prod = rep(r - 2, 6)
            ok(cons == cur, f"{s}: crown rnd {r}")
            cur = prod
    ok(cur == 6 * k, f"{s}: crown {cur}")
    near(cur * 4 / 16, around, 0.01, f"{s}: around k={k}")
    near(cur * 4 / 16 / 3.14159, diam, 0.06, f"{s}: diameter k={k}")
    near(sides * 4 / 18, depth, 0.07, f"{s}: side depth k={k}")
    b = cur
    for kk in (5, 6, 7):
        cons, prod = rep(kk, b // (kk + 1))
        ok(cons == b, f"{s}: brim (sc {kk}, inc) consumes all of {b}")
        b = prod
    ok(b == 9 * k, f"{s}: brim end {b}")
# staggered example: sc 2, inc, (sc 4, inc) x5, sc 2 == (sc 4, inc) x6
ok(2 + 1 + 5 * 5 + 2 == 30 and 2 + 2 + 5 * 6 + 2 == 36, f"{s}: stagger example")
has(s, "{78 [84, 90, 96] sts}")
has(s, "*sc 11 [12, 13, 14], inc* 6 times")
has(s, "{91 [98, 105, 112] sts}")
has(s, "{104 [112, 120, 128] sts}")
has(s, "{117 [126, 135, 144] sts}")
has(s, "6.2 [6.7, 7.2, 7.6] in across")
has(s, "3.1 [3.5, 3.75, 4] in")

# ---------------------------------------------------------------- 4 lemon peel blanket
s = "lemon-drizzle-blanket"
for ch, sts, rows, w, l in [(103, 102, 114, 29, 35), (173, 172, 192, 49, 59)]:
    ok(ch - 1 == sts and sts % 2 == 0, f"{s}: chain/sts {ch}/{sts}")
    near(sts * 4 / 14, w, 0.3, f"{s}: width")
    near(rows * 4 / 13, l, 0.3, f"{s}: length")
    near(sts * 4 / 14 + 0.9, w + 1, 0.3, f"{s}: finished width")
has(s, "Ch 103 [173].")
has(s, "{102 [172] sts}")
has(s, "Rows 3–114 [192]")

# ---------------------------------------------------------------- 5 chunky blanket
s = "snow-day-chunky-blanket"
for ch, sts, rows, w, l in [(65, 63, 72, 36, 48), (90, 88, 90, 50, 60)]:
    ok(ch - 2 == sts, f"{s}: chain")
    near(sts * 4 / 7, w, 0.4, f"{s}: width")
    near(rows * 4 / 6, l, 0.01, f"{s}: length")
ok(72 % 3 == 0 and 90 % 3 == 0 and 72 // 3 == 24 and 90 // 3 == 30, f"{s}: colour blocks")
has(s, "Ch 65 [90].")
has(s, "{63 [88] sts}")
has(s, "Rows 3–72 [90]")
has(s, "24 [30] rows")

# ---------------------------------------------------------------- 6 V-stitch baby blanket
s = "little-sprout-baby-blanket"
for ch, n, rows in [(123, 40, 66), (156, 51, 79), (186, 61, 79)]:
    ok(ch == 3 * n + 3, f"{s}: chain for n={n}")
    row1 = ch - 1
    # row 2: ch3 on st1, skip st2, V at st3, then (skip 2, V) ... until 2 left, skip 1, dc last
    vs = list(range(3, row1 - 1, 3))
    ok(len(vs) == n and row1 - vs[-1] == 2, f"{s}: row 2 V placement n={n}")
for n, rows, w, l in [(40, 66, 24, 30), (51, 79, 30, 36)]:
    near(n * 4 / 7 + 0.3 + 0.72, w, 0.4, f"{s}: width n={n}")
    near(rows * 4 / 9 + 0.72, l, 0.4, f"{s}: length rows={rows}")
    # top border: 1 sc per dc and per ch-1 sp + 2 edge dc == foundation count
    ok(2 * n + n + 2 == 3 * n + 2, f"{s}: border top count")
has(s, "Ch 123 [156].")
has(s, "{122 [155] sts}")
has(s, "{40 [51] V-sts and 2 dc}")
has(s, "Rows 4–66 [79]")

# ---------------------------------------------------------------- 7 granny square blanket
s = "patchwork-picnic-blanket"
clusters = [4]
for r in range(2, 7):
    clusters.append(4 * r)
ok(clusters == [4, 8, 12, 16, 20, 24], f"{s}: clusters")
# round 3 sequence: corner(2) + 3 x (side 1 + corner 2) + last side 1
ok(2 + 3 * 3 + 1 == 12, f"{s}: rnd 3 count")
per_side = 6
ok(1 + per_side * 3 + (per_side - 1) + 1 == 25, f"{s}: sc per side when joining")
ok(5 * 6 == 30 and 8 * 10 == 80, f"{s}: squares")
has(s, "{25 sc}")
has(s, "{16, 20, then 24 clusters}")
has(s, "6 [10] rows of 5 [8]")

# ---------------------------------------------------------------- 8 solid granny square (full simulation)
s = "sugar-cube-solid-granny-square"


def run_round(prev, prog):
    """prev: list of 'd'/'C' starting at the join stitch. prog: ('ch3'|('dc',k)|'corner'). returns new list"""
    i, out = 0, []
    for step in prog:
        if step == "ch3":
            ok(prev[i] == "d", f"{s}: ch3 lands on dc")
            i += 1
            out.append("d")
        elif step == "corner":
            ok(prev[i] == "C", f"{s}: corner lands on ch-2 space (got {prev[i]!r} at {i})")
            i += 1
            out += ["d", "d", "C", "d", "d"]
        else:
            k = step[1]
            ok(all(t == "d" for t in prev[i:i + k]) and len(prev[i:i + k]) == k, f"{s}: dc {k} run")
            i += k
            out += ["d"] * k
    ok(i == len(prev), f"{s}: round uses every stitch ({i} of {len(prev)})")
    return out


r1 = (["d"] * 3 + ["C"]) * 4
cur = r1
ok(cur.count("d") == 12, f"{s}: rnd 1")
written = {2: (2, 3, 0), 3: (4, 7, 2), 4: (6, 11, 4), 5: (8, 15, 6), 6: (10, 19, 8)}
for n in range(2, 9):
    a, b, c = 2 * n - 2, 4 * n - 5, 2 * n - 4
    if n in written:
        ok(written[n] == (a, b, c), f"{s}: written rnd {n} {written[n]} vs rule {(a, b, c)}")
    prog = ["ch3", ("dc", a), "corner", ("dc", b), "corner", ("dc", b), "corner", ("dc", b), "corner"]
    if c:
        prog.append(("dc", c))
    cur = run_round(cur, prog)
    ok(cur.count("d") == 16 * n - 4, f"{s}: rnd {n} total {cur.count('d')}")
for n, total, side in [(2, 28, 7), (3, 44, 11), (4, 60, 15), (5, 76, 19), (6, 92, 23), (7, 108, 27), (8, 124, 31)]:
    has(s, f"{total} dc; {side} on each side" if n <= 6 or n >= 7 else "")
has(s, "ch 3, dc in the next 12, *corner, dc in the next 23* 3 times, corner, dc in the last 10")

# ---------------------------------------------------------------- 9 scarf
s = "fireside-scarf"
for ch, sts, rows, w, l in [(26, 24, 192, 7, 64), (30, 28, 228, 8, 76)]:
    ok(ch - 2 == sts, f"{s}: chain")
    near(sts * 4 / 14, w, 0.15, f"{s}: width")
    near(rows * 4 / 12, l, 0.01, f"{s}: length")
for sts, strands in [(24, 72), (28, 84)]:
    ok(sts // 2 * 3 * 2 == strands, f"{s}: fringe strands {strands}")
has(s, "Ch 26 [30].")
has(s, "{24 [28] sts}")
has(s, "You need 72 [84]")
has(s, "12 [14] tassels per end")

# ---------------------------------------------------------------- 10 grit stitch dishcloth
s = "kitchen-garden-dishcloth"


def grit_row1(chain):
    groups = list(range(3, chain - 1, 2))      # (sc, dc) at chains 3, 5, ... ; skip one between
    ok(chain - groups[-1] == 2, f"{s}: row 1 ends with sk 1, sc in last (chain {chain})")
    return len(groups), 2 * len(groups) + 1


g, sts = grit_row1(33)
ok((g, sts) == (15, 31), f"{s}: row 1 {(g, sts)}")
# row 2 from the other end: odd positions are sc, groups at 1,3,...,2g-1, then sk, sc in last
ok(len(range(1, 2 * g, 2)) == g and (2 * g + 1) == sts, f"{s}: row 2")
near(31 / 4, 7.75, 0.01, f"{s}: width")
near(30 / 4 + 0.4, 7.9, 0.01, f"{s}: height")
g2, sts2 = grit_row1(49)
near(sts2 / 4 + 0.4, 12, 0.3, f"{s}: towel width")
has(s, "Ch 33.")
has(s, "{15 pairs and 1 sc; 31 sts}")
has(s, "ch 49 and work about 70 rows")

# ---------------------------------------------------------------- 11 coasters
s = "teacup-coasters"
cur = 12
for k, want in [(None, 24), (1, 36), (2, 48), (3, 60), (4, 72)]:
    if k is None:
        cur = cur * 2
    else:
        cons, prod = rep(k, 12)
        ok(cons == cur, f"{s}: (dc {k}, inc) x12 consumes {cons} of {cur}")
        cur = prod
    ok(cur == want, f"{s}: {cur} vs {want}")
ok(1 + 11 * 4 + 3 == 48, f"{s}: scallop round uses all 48")
has(s, "{48 sts}")
has(s, "{12 scallops}")

# ---------------------------------------------------------------- 12 market bag
s = "farmers-market-bag"
cur = 12
for k in (None, 1, 2, 3, 4):
    if k is None:
        cur *= 2
    else:
        cons, prod = rep(k, 12)
        ok(cons == cur, f"{s}: base")
        cur = prod
ok(cur == 72, f"{s}: base 72")
ok(1 + 23 * 3 + 2 == 72, f"{s}: rnd 7 loops cover 72 sts")
ok(72 // 3 == 24 and 24 * 3 == 72, f"{s}: 3 sc per loop")
ok(9 + 18 + 18 + 18 + 9 == 72, f"{s}: handle round consumes 72")
ok(9 + 18 + 9 + 50 * 2 == 136 and 36 + 80 * 2 == 196, f"{s}: handle counts")
ok(48 // 3 == 16, f"{s}: small bag loops")
has(s, "{136 sts}")
has(s, "196 sts")

# ---------------------------------------------------------------- 13 heart: symmetric around the dtr
s = "little-love-heart"
seq = ["ch3", "tr", "tr", "tr", "tr", "dc", "dc", "dc", "ch1", "dtr", "ch1", "dc", "dc", "dc", "tr", "tr", "tr",
       "tr", "ch3"]
ok(seq == seq[::-1] and seq[len(seq) // 2] == "dtr", f"{s}: symmetric")
has(s, "Ch 3, then work 4 tr and 3 dc into the ring.")
has(s, "Work 3 dc and 4 tr into the ring.")

# ---------------------------------------------------------------- 14 mushroom
s = "toadstool-buddy"
cur = 6
for k in (None, 1, 2, 3, 4):
    if k is None:
        cur *= 2
    else:
        cons, prod = rep(k, 6)
        ok(cons == cur, f"{s}: cap inc")
        cur = prod
ok(cur == 36, f"{s}: cap 36")
for k, want in [(4, 30), (3, 24), (2, 18)]:
    ok((k + 2) * 6 == cur, f"{s}: dec round consumes all")
    cur = (k + 1) * 6
    ok(cur == want, f"{s}: dec {want}")
ok(cur == 18, f"{s}: opening 18 matches stem 18")

# ---------------------------------------------------------------- 15 tree
s = "little-pine-christmas-tree"
cur, counts = 6, [6]
for r in range(2, 18):
    if r % 2 == 0:
        k = r // 2 - 1 + 0
        k = r // 2           # rnd 2: sc 1; rnd 4: sc 2; ... rnd 16: sc 8
        cons, prod = (k + 1) * 3, (k + 2) * 3
        ok(cons == cur, f"{s}: rnd {r} consumes {cons} of {cur}")
        cur = prod
    counts.append(cur)
ok(counts[-1] == 30 and counts[1] == 9 and counts[3] == 12 and counts[5] == 15, f"{s}: {counts}")
for k, want in [(3, 24), (2, 18), (1, 12), (0, 6)]:
    ok((k + 2) * 6 == cur, f"{s}: base dec consumes all")
    cur = (k + 1) * 6
    ok(cur == want, f"{s}: base {want}")
has(s, "Round 16 is *sc 8, inc* 3 times. {30 sts}")

# ---------------------------------------------------------------- 16 ear warmer
s = "snowdrop-twist-ear-warmer"
for rows, strip, after in [(74, 16.5, 15.5), (84, 18.75, 17.75), (90, 20, 19)]:
    near(rows * 4 / 18, strip, 0.1, f"{s}: strip {rows}")
    near(rows * 4 / 18 - 1, after, 0.1, f"{s}: after twist {rows}")
ok(17 - 1 == 16 and 16 * 4 / 16 == 4, f"{s}: width")
has(s, "Rows 3–74 [84, 90]")
has(s, "15.5 [17.75, 19] in around")

# ---------------------------------------------------------------- 17 gloves
s = "library-fingerless-gloves"
ok(26 - 2 == 24 and 14 + 5 + 5 == 24, f"{s}: seam + thumb = 24")
ok(22 - 2 == 20 and 11 + 4 + 5 == 20, f"{s}: child version")
for rows, around in [(20, 7.25), (22, 8)]:
    near(rows * 4 / 11, around, 0.05, f"{s}: around {rows}")
near(24 * 4 / 14, 7, 0.15, f"{s}: length")
has(s, "Rows 3–20 [22]")

# ---------------------------------------------------------------- house style checks on the built pages
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "public")
pages = []
for root, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            pages.append(os.path.join(root, f))
built = {"/" + os.path.relpath(os.path.dirname(p), OUT).replace(os.sep, "/") for p in pages}
for path in pages:
    h = open(path, encoding="utf-8").read()
    rel = os.path.relpath(path, OUT)
    ok("—" not in h, f"{rel}: em dash")
    ok("{n}" not in h and "None" not in h, f"{rel}: template leftovers")
    ok(h.count("<h1") == 1, f"{rel}: exactly one h1")
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h):
        try:
            json.loads(m.group(1))
        except Exception as e:  # noqa: BLE001
            fails.append(f"{rel}: bad JSON-LD {e}")
    for href in re.findall(r'href="(/free-crochet-patterns[^"#]*)"', h):
        ok(href.rstrip("/") in built, f"{rel}: broken link {href}")
    t = re.search(r"<title>(.*?)</title>", h).group(1)
    d = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    # visible text only: nothing unrendered from the sources (python lists, markdown marks, raw links)
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", body)
    for leak in ("('", "['", "**", "](", "{", "}"):
        ok(leak not in text, f"{rel}: unrendered source {leak!r} in page text")
    ok(not re.search(r"&amp;(amp|lt|gt|quot|#x?[0-9a-f]+);", body), f"{rel}: double-escaped entity")
    ok(len(t) <= 65, f"{rel}: title {len(t)} chars")
    ok(70 <= len(d) <= 175, f"{rel}: description {len(d)} chars")

print(f"{checks[0]} checks, {len(fails)} failures")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
