"""Hand-drawn style pattern schematics in the Cozy Crochet palette.

Every function returns a complete <svg> string with a 640x360 viewBox, so it can
sit inline on a page (crisp at any size) or be rendered to a PNG for og:image.
"""
import math

INK = "#8f4c58"      # outlines
TXT = "#6B2C44"      # labels
SOFT = "#a0566f"     # captions

YARN = {
    "rose": "#d98a98", "blush": "#f2c4cc", "cream": "#fbf3ea", "oat": "#e9d8c6",
    "clay": "#c98f78", "moss": "#a9b79a", "denim": "#9fb3c8", "butter": "#f2d79b",
    "cocoa": "#8a6a5a", "berry": "#b8636f", "sky": "#c9d8e6", "mint": "#cfe0cf",
    "red": "#c75b5b", "pine": "#7f9a7a",
}

BG = {
    "pink": ("#FFE6EE", "#FFD3E1"),
    "cream": ("#fbefe7", "#f2dccf"),
    "oat": ("#f8eee6", "#efdccd"),
    "rose": ("#fdebee", "#f6d6dc"),
    "sage": ("#f2efe6", "#e3e3d2"),
    "sky": ("#eef1f5", "#dfe5ee"),
    "butter": ("#fbf2e2", "#f3e0bd"),
}

_uid = [0]


def _id(prefix):
    _uid[0] += 1
    return f"{prefix}{_uid[0]}"


def wrap(inner, bg="pink", caption="", title=""):
    a, b = BG.get(bg, BG["pink"])
    gid = _id("g")
    cap = ""
    if caption:
        cap = (f'<text x="28" y="336" font-family="Inter, system-ui, sans-serif" font-size="11.5" '
               f'letter-spacing="1.8" fill="{SOFT}" opacity=".85">{caption.upper()}</text>')
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" role="img" '
            f'preserveAspectRatio="xMidYMid meet">{t}'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="640" height="360" fill="url(#{gid})"/>{inner}{cap}</svg>')


def label(x, y, text, size=21, anchor="middle", italic=True, color=TXT):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="Instrument Serif, Georgia, serif" font-size="{size}"'
            f'{style} text-anchor="{anchor}" fill="{color}">{text}</text>')


def dim_h(x1, x2, y, text, above=False):
    """horizontal dimension line with end ticks and a label"""
    ty = y - 9 if above else y + 24
    return (f'<g stroke="{INK}" stroke-width="1.2" opacity=".75" fill="none">'
            f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'
            f'<line x1="{x1}" y1="{y-6}" x2="{x1}" y2="{y+6}"/><line x1="{x2}" y1="{y-6}" x2="{x2}" y2="{y+6}"/></g>'
            + label((x1 + x2) / 2, ty, text))


def dim_v(x, y1, y2, text, side="right"):
    tx = x + 12 if side == "right" else x - 12
    anchor = "start" if side == "right" else "end"
    return (f'<g stroke="{INK}" stroke-width="1.2" opacity=".75" fill="none">'
            f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>'
            f'<line x1="{x-6}" y1="{y1}" x2="{x+6}" y2="{y1}"/><line x1="{x-6}" y1="{y2}" x2="{x+6}" y2="{y2}"/></g>'
            + label(tx, (y1 + y2) / 2 + 7, text, anchor=anchor))


# ---------------------------------------------------------------- hats

def beanie(fill="blush", rib="rose", w_label="", h_label="", style="ribbed", pom=False,
           caption="", bg="pink", title=""):
    f, r = YARN[fill], YARN[rib]
    cid = _id("c")
    # hat outline: straight sides, rounded crown, slight gather at the very top
    path = "M215 292 L215 165 C215 105 262 70 320 66 C378 70 425 105 425 165 L425 292 Z"
    inner = f'<defs><clipPath id="{cid}"><path d="{path}"/></clipPath></defs>'
    inner += f'<path d="{path}" fill="{f}"/>'
    lines = ""
    if style == "ribbed":
        for i in range(0, 17):
            x = 222 + i * 12.5
            bend = (x - 320) * 0.18
            lines += (f'<path d="M{x:.1f} 292 L{x:.1f} 170 Q{x - bend:.1f} 110 320 68" '
                      f'stroke="{r}" stroke-width="2.4" fill="none" opacity=".75"/>')
    else:  # chunky: horizontal ridges on the body, ribbed band at the brim
        for j in range(0, 9):
            y = 238 - j * 19
            lines += (f'<path d="M205 {y} Q320 {y + 9} 435 {y}" stroke="{r}" stroke-width="3" '
                      f'fill="none" opacity=".55" stroke-linecap="round"/>')
        lines += f'<rect x="215" y="250" width="210" height="42" fill="{f}"/>'
        for i in range(0, 15):
            x = 222 + i * 14.5
            lines += f'<line x1="{x:.1f}" y1="254" x2="{x:.1f}" y2="289" stroke="{r}" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
    inner += f'<g clip-path="url(#{cid})">{lines}</g>'
    inner += f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    # gather pucker
    for a in (-55, -25, 0, 25, 55):
        dx, dy = math.sin(math.radians(a)) * 13, -math.cos(math.radians(a)) * 6
        inner += f'<line x1="320" y1="74" x2="{320 + dx:.1f}" y2="{74 + dy + 10:.1f}" stroke="{INK}" stroke-width="1" opacity=".5"/>'
    if pom:
        inner += f'<circle cx="320" cy="56" r="27" fill="{YARN["cream"]}" stroke="{INK}" stroke-width="1.4"/>'
        for k in range(16):
            a = k * 22.5
            x1, y1 = 320 + math.cos(math.radians(a)) * 8, 56 + math.sin(math.radians(a)) * 8
            x2, y2 = 320 + math.cos(math.radians(a)) * 24, 56 + math.sin(math.radians(a)) * 24
            inner += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{YARN["oat"]}" stroke-width="2" stroke-linecap="round"/>'
    if w_label:
        inner += dim_h(215, 425, 314, w_label, above=False).replace('y="338"', 'y="334"')
    if h_label:
        inner += dim_v(462, 66 if not pom else 82, 292, h_label)
    return wrap(inner, bg, caption, title)


def bucket_hat(fill="butter", line="clay", caption="", bg="butter", title="",
               crown_label="", depth_label="", brim_label=""):
    f, l = YARN[fill], YARN[line]
    cid = _id("c")
    body = "M238 104 Q320 92 402 104 L418 214 Q320 226 222 214 Z"
    brim = "M222 206 Q320 222 418 206 Q470 214 512 252 Q320 300 128 252 Q170 214 222 206 Z"
    inner = f'<defs><clipPath id="{cid}"><path d="{body}"/></clipPath><clipPath id="{cid}b"><path d="{brim}"/></clipPath></defs>'
    inner += f'<path d="{brim}" fill="{f}"/>'
    rows = ""
    for j in range(1, 7):
        t = j / 7
        y1 = 214 + t * 40
        rows += f'<path d="M{222 - t * 94:.1f} {206 + t * 46:.1f} Q320 {222 + t * 78:.1f} {418 + t * 94:.1f} {206 + t * 46:.1f}" stroke="{l}" stroke-width="1.6" fill="none" opacity=".55"/>'
    inner += f'<g clip-path="url(#{cid}b)">{rows}</g>'
    inner += f'<path d="{brim}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    inner += f'<path d="{body}" fill="{f}"/>'
    rows = ""
    for j in range(1, 10):
        y = 104 + j * 11.5
        rows += f'<path d="M220 {y:.1f} Q320 {y + 11:.1f} 420 {y:.1f}" stroke="{l}" stroke-width="1.6" fill="none" opacity=".55"/>'
    inner += f'<g clip-path="url(#{cid})">{rows}</g>'
    inner += f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    inner += f'<ellipse cx="320" cy="101" rx="82" ry="10" fill="{f}" stroke="{INK}" stroke-width="1.4"/>'
    if crown_label:
        inner += dim_h(238, 402, 70, crown_label, above=True)
    if depth_label:
        inner += dim_v(440, 104, 214, depth_label)
    if brim_label:
        inner += label(560, 262, brim_label, anchor="middle")
        inner += f'<path d="M520 262 Q505 262 497 252" stroke="{INK}" stroke-width="1" fill="none" opacity=".6"/>'
    return wrap(inner, bg, caption, title)


# ------------------------------------------------------------ flat pieces

def _texture(kind, x, y, w, h, color):
    out = ""
    if kind == "lemon":
        for j, yy in enumerate(range(int(y) + 8, int(y + h) - 4, 11)):
            off = 0 if j % 2 == 0 else 6
            for xx in range(int(x) + 6 + off, int(x + w) - 4, 12):
                out += f'<line x1="{xx}" y1="{yy}" x2="{xx + 4}" y2="{yy - 5}" stroke="{color}" stroke-width="2" stroke-linecap="round" opacity=".7"/>'
    elif kind == "chunky":
        for yy in range(int(y) + 10, int(y + h), 20):
            for xx in range(int(x) + 4, int(x + w), 18):
                out += f'<ellipse cx="{xx + 8}" cy="{yy}" rx="8.5" ry="7" fill="none" stroke="{color}" stroke-width="2.2" opacity=".65"/>'
    elif kind == "v":
        for j, yy in enumerate(range(int(y) + 12, int(y + h) - 2, 14)):
            for xx in range(int(x) + 8, int(x + w) - 6, 15):
                out += f'<path d="M{xx} {yy - 8} L{xx + 4.5} {yy} L{xx + 9} {yy - 8}" stroke="{color}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>'
    elif kind == "ridges":
        for yy in range(int(y) + 7, int(y + h), 9):
            out += f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="{color}" stroke-width="3" stroke-linecap="round" opacity=".5"/>'
    elif kind == "ribs":
        for xx in range(int(x) + 6, int(x + w), 9):
            out += f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y + h}" stroke="{color}" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
    elif kind == "grit":
        for j, yy in enumerate(range(int(y) + 9, int(y + h) - 3, 10)):
            off = 0 if j % 2 == 0 else 7
            for xx in range(int(x) + 5 + off, int(x + w) - 5, 14):
                out += (f'<circle cx="{xx}" cy="{yy}" r="2.3" fill="{color}" opacity=".7"/>'
                        f'<line x1="{xx + 4}" y1="{yy + 3}" x2="{xx + 7}" y2="{yy - 5}" stroke="{color}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>')
    return out


def blanket(kind="lemon", fill="oat", line="clay", w_label="", h_label="", caption="", bg="oat",
            title="", border="cream", stripes=None):
    f, l, b = YARN[fill], YARN[line], YARN[border]
    x, y, w, h = 196, 46, 248, 262
    cid = _id("c")
    inner = f'<defs><clipPath id="{cid}"><rect x="{x + 9}" y="{y + 9}" width="{w - 18}" height="{h - 18}"/></clipPath></defs>'
    inner += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{b}" stroke="{INK}" stroke-width="1.6"/>'
    inner += f'<rect x="{x + 9}" y="{y + 9}" width="{w - 18}" height="{h - 18}" fill="{f}"/>'
    if stripes:
        band = (h - 18) / len(stripes)
        for i, c in enumerate(stripes):
            inner += f'<rect x="{x + 9}" y="{y + 9 + i * band:.1f}" width="{w - 18}" height="{band + .5:.1f}" fill="{YARN[c]}"/>'
    inner += f'<g clip-path="url(#{cid})">{_texture(kind, x + 9, y + 9, w - 18, h - 18, l)}</g>'
    inner += f'<rect x="{x + 9}" y="{y + 9}" width="{w - 18}" height="{h - 18}" fill="none" stroke="{INK}" stroke-width=".8" opacity=".5"/>'
    # folded corner hint
    inner += f'<path d="M{x + w} {y + h - 46} L{x + w - 46} {y + h} L{x + w} {y + h} Z" fill="{b}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
    if w_label:
        inner += dim_h(x, x + w, y + h + 16, w_label)
    if h_label:
        inner += dim_v(x + w + 26, y, y + h, h_label)
    return wrap(inner, bg, caption, title)


def scarf(fill="rose", line="berry", caption="", bg="rose", title="", w_label="", l_label=""):
    f, l = YARN[fill], YARN[line]
    cid = _id("c")
    # a long strip laid in a gentle S
    path = "M120 120 C230 70 330 170 470 118 L492 166 C350 222 246 118 142 166 Z"
    inner = f'<defs><clipPath id="{cid}"><path d="{path}"/></clipPath></defs>'
    inner += f'<path d="{path}" fill="{f}"/>'
    ridges = ""
    for k in range(0, 46):
        t = k / 45
        # sample along the strip: interpolate between the two long edges
        x1 = 120 + t * 350
        x2 = 142 + t * 350
        ridges += f'<line x1="{x1:.1f}" y1="{_scurve(t, 0):.1f}" x2="{x2:.1f}" y2="{_scurve(t, 48):.1f}" stroke="{l}" stroke-width="2.2" opacity=".55"/>'
    inner += f'<g clip-path="url(#{cid})">{ridges}</g>'
    inner += f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    # fringe at both ends
    for i in range(7):
        t = i / 6
        fx, fy = 120 + t * 22, 120 + t * 46
        inner += f'<path d="M{fx:.1f} {fy:.1f} q-14 6 -30 26" stroke="{l}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/>'
        gx, gy = 470 + t * 22, 118 + t * 48
        inner += f'<path d="M{gx:.1f} {gy:.1f} q16 -4 34 -22" stroke="{l}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/>'
    if l_label:
        inner += label(320, 262, l_label)
    if w_label:
        inner += label(320, 292, w_label, size=17)
    return wrap(inner, bg, caption, title)


def _scurve(t, off):
    # rough y of the strip's top edge at parameter t (cubic between 120 and 118)
    p0, p1, p2, p3 = 120, 70, 170, 118
    y = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    return y + off


def dishcloth(fill="mint", line="pine", caption="", bg="sage", title="", w_label=""):
    f, l = YARN[fill], YARN[line]
    x, y, s = 214, 64, 212
    cid = _id("c")
    inner = f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{s}" height="{s}"/></clipPath></defs>'
    inner += f'<rect x="{x - 8}" y="{y - 8}" width="{s + 16}" height="{s + 16}" rx="4" fill="{YARN["cream"]}" stroke="{INK}" stroke-width="1.6"/>'
    inner += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{f}"/>'
    inner += f'<g clip-path="url(#{cid})">{_texture("grit", x, y, s, s, l)}</g>'
    inner += f'<path d="M{x + s - 12} {y - 8} q10 -26 26 -6 q-6 10 -14 6" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    if w_label:
        inner += dim_h(x - 8, x + s + 8, y + s + 26, w_label)
    return wrap(inner, bg, caption, title)


def granny_square(solid=True, colors=("rose", "cream", "butter", "blush", "moss", "cream"),
                  caption="", bg="rose", title="", w_label="", size=230, cx=320, cy=176, outline=True):
    """drawn like a real square: rounds of dc posts, ch-2 gaps at the corners"""
    inner = _granny(cx, cy, size, solid, colors, outline)
    if w_label:
        inner += dim_h(cx - size / 2, cx + size / 2, cy + size / 2 + 20, w_label)
    return wrap(inner, bg, caption, title)


def _granny(cx, cy, size, solid, colors, outline=True):
    n = len(colors)
    ring = size / 2 / n
    out = f'<rect x="{cx - size / 2:.1f}" y="{cy - size / 2:.1f}" width="{size:.1f}" height="{size:.1f}" fill="{YARN[colors[-1]]}" opacity=".35"/>'
    for r in range(n, 0, -1):
        half = ring * r
        col = YARN[colors[r - 1]]
        out += f'<rect x="{cx - half:.1f}" y="{cy - half:.1f}" width="{2 * half:.1f}" height="{2 * half:.1f}" fill="{col}"/>'
        # stitch posts on each side of this round
        inner_half = ring * (r - 1)
        mid = (half + inner_half) / 2
        per_side = (4 * r - 1) if solid else 3 * r
        span = 2 * half - ring * 1.1
        for side in range(4):
            for k in range(per_side):
                if not solid and (k % 3 == 0) and k > 0:
                    continue
                t = (k + .5) / per_side
                pos = -span / 2 + t * span
                if side == 0:
                    x1, y1, x2, y2 = cx + pos, cy - half + 2, cx + pos, cy - inner_half - 1
                elif side == 1:
                    x1, y1, x2, y2 = cx + half - 2, cy + pos, cx + inner_half + 1, cy + pos
                elif side == 2:
                    x1, y1, x2, y2 = cx - pos, cy + half - 2, cx - pos, cy + inner_half + 1
                else:
                    x1, y1, x2, y2 = cx - half + 2, cy - pos, cx - inner_half - 1, cy - pos
                out += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1" opacity=".28"/>'
        # corner chain gaps
        for sx in (-1, 1):
            for sy in (-1, 1):
                out += f'<circle cx="{cx + sx * mid:.1f}" cy="{cy + sy * mid:.1f}" r="{max(1.6, ring * .16):.1f}" fill="#fff" opacity=".7"/>'
    if outline:
        out += f'<rect x="{cx - size / 2:.1f}" y="{cy - size / 2:.1f}" width="{size:.1f}" height="{size:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    return out


def granny_blanket(cols=5, rows=6, caption="", bg="cream", title="", w_label="", h_label="",
                   palette=("rose", "butter", "moss", "blush", "denim", "clay")):
    cell = min(250 / rows, 360 / cols)
    W, H = cols * cell, rows * cell
    x0, y0 = 320 - W / 2, 44 + (262 - H) / 2
    inner = f'<rect x="{x0 - 7:.1f}" y="{y0 - 7:.1f}" width="{W + 14:.1f}" height="{H + 14:.1f}" fill="{YARN["cream"]}" stroke="{INK}" stroke-width="1.6"/>'
    k = 0
    for r in range(rows):
        for c in range(cols):
            a = palette[(r * 2 + c) % len(palette)]
            b = palette[(r + c * 3 + 2) % len(palette)]
            cols3 = (a, "cream", b)
            inner += _granny(x0 + c * cell + cell / 2, y0 + r * cell + cell / 2, cell - 2, False, cols3, outline=False)
            k += 1
    inner += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{W:.1f}" height="{H:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>'
    if w_label:
        inner += dim_h(x0 - 7, x0 + W + 7, y0 + H + 22, w_label)
    if h_label:
        inner += dim_v(x0 + W + 30, y0 - 7, y0 + H + 7, h_label)
    return wrap(inner, bg, caption, title)


# ------------------------------------------------------------- in the round

def coasters(caption="", bg="cream", title="", w_label="", colors=("clay", "cream")):
    inner = ""
    for (cx, cy, col, scallop) in ((262, 170, colors[0], False), (388, 196, colors[1], True)):
        R = 92
        if scallop:
            pts = ""
            for k in range(12):
                a0 = k * 30
                pts += _arc_scallop(cx, cy, R, a0, a0 + 30)
            inner += f'<path d="{pts}" fill="{YARN[col]}" stroke="{INK}" stroke-width="1.6"/>'
        else:
            inner += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{YARN[col]}" stroke="{INK}" stroke-width="1.6"/>'
        for rr in (20, 40, 60, 80):
            inner += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{INK}" stroke-width=".8" opacity=".35"/>'
            n = int(rr / 20) * 12
            for k in range(n):
                a = math.radians(k * 360 / n)
                inner += (f'<line x1="{cx + math.cos(a) * (rr - 17):.1f}" y1="{cy + math.sin(a) * (rr - 17):.1f}" '
                          f'x2="{cx + math.cos(a) * (rr - 3):.1f}" y2="{cy + math.sin(a) * (rr - 3):.1f}" stroke="{INK}" stroke-width="1" opacity=".3"/>')
    if w_label:
        inner += dim_h(170, 354, 298, w_label)
    return wrap(inner, bg, caption, title)


def _arc_scallop(cx, cy, R, a0, a1):
    p0 = (cx + math.cos(math.radians(a0)) * R, cy + math.sin(math.radians(a0)) * R)
    p1 = (cx + math.cos(math.radians(a1)) * R, cy + math.sin(math.radians(a1)) * R)
    mid = math.radians((a0 + a1) / 2)
    c = (cx + math.cos(mid) * (R + 16), cy + math.sin(mid) * (R + 16))
    start = f"M{p0[0]:.1f} {p0[1]:.1f} " if a0 == 0 else ""
    return f"{start}Q{c[0]:.1f} {c[1]:.1f} {p1[0]:.1f} {p1[1]:.1f} "


def market_bag(fill="cream", caption="", bg="sage", title="", h_label="", line="moss"):
    cid = _id("c")
    body = "M226 120 L414 120 Q440 220 424 292 Q320 316 216 292 Q200 220 226 120 Z"
    inner = f'<defs><clipPath id="{cid}"><path d="{body}"/></clipPath></defs>'
    # handles
    inner += f'<path d="M248 122 Q250 40 300 40 Q300 80 296 122" fill="none" stroke="{YARN[line]}" stroke-width="12" stroke-linecap="round"/>'
    inner += f'<path d="M344 122 Q340 80 340 40 Q390 40 392 122" fill="none" stroke="{YARN[line]}" stroke-width="12" stroke-linecap="round"/>'
    inner += f'<path d="{body}" fill="{YARN[fill]}" opacity=".55"/>'
    net = ""
    for i in range(-10, 22):
        x = 160 + i * 22
        net += f'<line x1="{x}" y1="132" x2="{x + 120}" y2="320" stroke="{YARN[line]}" stroke-width="2.2" opacity=".9"/>'
        net += f'<line x1="{x + 120}" y1="132" x2="{x}" y2="320" stroke="{YARN[line]}" stroke-width="2.2" opacity=".9"/>'
    inner += f'<g clip-path="url(#{cid})">{net}</g>'
    inner += f'<rect x="223" y="108" width="194" height="24" rx="5" fill="{YARN[line]}" stroke="{INK}" stroke-width="1.4"/>'
    inner += f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="1.4" opacity=".7"/>'
    if h_label:
        inner += dim_v(462, 108, 300, h_label)
    return wrap(inner, bg, caption, title)


# ------------------------------------------------------------- amigurumi

def heart(caption="", bg="pink", title="", w_label="", fill="rose"):
    p = "M320 300 C250 250 188 206 188 148 C188 108 220 84 252 84 C286 84 308 104 320 126 C332 104 354 84 388 84 C420 84 452 108 452 148 C452 206 390 250 320 300 Z"
    cid = _id("c")
    inner = f'<defs><clipPath id="{cid}"><path d="{p}"/></clipPath></defs>'
    inner += f'<path d="{p}" fill="{YARN[fill]}"/>'
    rays = ""
    for a in range(-170, 11, 9):
        rad = math.radians(a)
        rays += f'<line x1="320" y1="128" x2="{320 + math.cos(rad) * 260:.1f}" y2="{128 - math.sin(rad) * 260:.1f}" stroke="{INK}" stroke-width="1.1" opacity=".22"/>'
    inner += f'<g clip-path="url(#{cid})">{rays}</g>'
    inner += f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    inner += f'<path d="M320 300 C258 254 204 212 204 150 C204 116 228 98 252 98" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/>'
    if w_label:
        inner += dim_h(188, 452, 322, w_label)
    return wrap(inner, bg, caption, title)


def mushroom(caption="", bg="rose", title="", h_label="", cap="red", stem="cream"):
    inner = ""
    cid = _id("c")
    stem_p = "M276 300 Q270 240 284 196 L356 196 Q370 240 364 300 Q320 314 276 300 Z"
    inner += f'<defs><clipPath id="{cid}"><path d="{stem_p}"/></clipPath></defs>'
    inner += f'<path d="{stem_p}" fill="{YARN[stem]}" stroke="{INK}" stroke-width="1.6"/>'
    rows = "".join(f'<path d="M270 {y} Q320 {y + 6} 370 {y}" stroke="{INK}" stroke-width=".9" fill="none" opacity=".25"/>' for y in range(206, 306, 9))
    inner += f'<g clip-path="url(#{cid})">{rows}</g>'
    # face on the stem
    inner += f'<circle cx="304" cy="246" r="5" fill="{INK}"/><circle cx="336" cy="246" r="5" fill="{INK}"/>'
    inner += f'<path d="M313 258 Q320 265 327 258" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    inner += f'<ellipse cx="296" cy="257" rx="7" ry="4" fill="{YARN["blush"]}"/><ellipse cx="344" cy="257" rx="7" ry="4" fill="{YARN["blush"]}"/>'
    capp = "M196 204 C196 120 252 72 320 72 C388 72 444 120 444 204 Q320 226 196 204 Z"
    inner += f'<path d="{capp}" fill="{YARN[cap]}" stroke="{INK}" stroke-width="1.6"/>'
    for (x, y, r) in ((262, 132, 15), (330, 104, 12), (392, 146, 16), (300, 176, 10), (370, 186, 9), (232, 182, 9)):
        inner += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YARN["cream"]}" stroke="{INK}" stroke-width="1" opacity=".95"/>'
    inner += f'<path d="M206 204 Q320 224 434 204" stroke="{INK}" stroke-width="1" fill="none" opacity=".5"/>'
    if h_label:
        inner += dim_v(476, 72, 306, h_label)
    return wrap(inner, bg, caption, title)


def tree(caption="", bg="cream", title="", h_label=""):
    inner = ""
    cid = _id("c")
    cone = "M320 70 L392 276 Q320 292 248 276 Z"
    inner += f'<rect x="304" y="278" width="32" height="26" rx="5" fill="{YARN["cocoa"]}" stroke="{INK}" stroke-width="1.4"/>'
    inner += f'<defs><clipPath id="{cid}"><path d="{cone}"/></clipPath></defs>'
    inner += f'<path d="{cone}" fill="{YARN["pine"]}"/>'
    rows = "".join(f'<path d="M240 {y} Q320 {y + 10} 400 {y}" stroke="#fff" stroke-width="1" fill="none" opacity=".25"/>' for y in range(84, 290, 10))
    inner += f'<g clip-path="url(#{cid})">{rows}</g>'
    for (y, half) in ((150, 30), (206, 50), (262, 70)):
        sc = ""
        for k in range(int(half * 2 / 10) + 1):
            x = 320 - half + k * 10
            sc += f'<path d="M{x} {y} q5 9 10 0" stroke="{YARN["moss"]}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        inner += sc
    inner += f'<path d="{cone}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    # star
    star = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        r = 20 if k % 2 == 0 else 8.5
        star.append(f"{320 + math.cos(a) * r:.1f},{62 + math.sin(a) * r:.1f}")
    inner += f'<polygon points="{" ".join(star)}" fill="{YARN["butter"]}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    for (x, y, c) in ((300, 130, "red"), (342, 176, "butter"), (296, 236, "red"), (352, 250, "cream"), (330, 116, "cream")):
        inner += f'<circle cx="{x}" cy="{y}" r="5" fill="{YARN[c]}" stroke="{INK}" stroke-width=".8"/>'
    if h_label:
        inner += dim_v(436, 42, 304, h_label)
    return wrap(inner, bg, caption, title)


def ear_warmer(caption="", bg="pink", title="", w_label="", fill="berry", line="rose"):
    cid = _id("c")
    cx, cy = 320, 176
    ring = (f"M{cx - 160} {cy} a160 100 0 1 0 320 0 a160 100 0 1 0 -320 0 Z "
            f"M{cx - 122} {cy} a122 66 0 1 1 244 0 a122 66 0 1 1 -244 0 Z")
    inner = f'<defs><clipPath id="{cid}"><path d="{ring}" clip-rule="evenodd"/></clipPath></defs>'
    inner += f'<path d="{ring}" fill="{YARN[fill]}" fill-rule="evenodd"/>'
    ribs = ""
    for k in range(72):
        a = math.radians(k * 5)
        ribs += (f'<line x1="{cx + math.cos(a) * 118:.1f}" y1="{cy + math.sin(a) * 62:.1f}" '
                 f'x2="{cx + math.cos(a) * 166:.1f}" y2="{cy + math.sin(a) * 104:.1f}" stroke="{YARN[line]}" stroke-width="3" opacity=".6"/>')
    inner += f'<g clip-path="url(#{cid})">{ribs}</g>'
    inner += f'<path d="{ring}" fill="none" stroke="{INK}" stroke-width="1.6" fill-rule="evenodd"/>'
    # the twist at the front: two interlocking folds
    tw = cy + 83
    inner += (f'<path d="M296 {tw - 22} Q320 {tw + 4} 344 {tw - 22} L348 {tw + 18} Q320 {tw - 4} 292 {tw + 18} Z" '
              f'fill="{YARN[fill]}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
    inner += f'<path d="M300 {tw - 14} Q320 {tw + 6} 340 {tw - 14}" fill="none" stroke="{YARN[line]}" stroke-width="2.4" opacity=".8"/>'
    inner += f'<path d="M300 {tw + 12} Q320 {tw - 4} 340 {tw + 12}" fill="none" stroke="{YARN[line]}" stroke-width="2.4" opacity=".8"/>'
    if w_label:
        inner += label(320, 58, w_label)
    return wrap(inner, bg, caption, title)


def gloves(caption="", bg="cream", title="", l_label="", fill="clay", line="oat"):
    inner = ""
    for (dx, flip) in ((228, 1), (412, -1)):
        cid = _id("c")
        p = (f"M{dx - 58} 300 L{dx - 58} 120 Q{dx - 58} 96 {dx - 34} 96 L{dx + 34} 96 Q{dx + 58} 96 {dx + 58} 120 "
             f"L{dx + 58} 300 Z")
        inner += f'<defs><clipPath id="{cid}"><path d="{p}"/></clipPath></defs>'
        inner += f'<path d="{p}" fill="{YARN[fill]}"/>'
        ribs = "".join(f'<line x1="{x}" y1="90" x2="{x}" y2="306" stroke="{YARN[line]}" stroke-width="3" opacity=".6"/>' for x in range(dx - 56, dx + 60, 9))
        inner += f'<g clip-path="url(#{cid})">{ribs}</g>'
        inner += f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
        tx = dx + 58 * flip
        inner += f'<ellipse cx="{tx}" cy="150" rx="7" ry="20" fill="{YARN["cream"]}" stroke="{INK}" stroke-width="1.3"/>'
    if l_label:
        inner += dim_v(500, 96, 300, l_label)
    return wrap(inner, bg, caption, title)



# ------------------------------------------------------------- category cards

def pumpkin(caption="", bg="butter", title=""):
    inner = ""
    cx, cy = 320, 200
    lobes = [(-78, 62, 92), (78, 62, 92), (-40, 74, 104), (40, 74, 104), (0, 70, 108)]
    for dx, rx, ry in lobes:
        inner += (f'<ellipse cx="{cx + dx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#e3995e" stroke="{INK}" '
                  f'stroke-width="1.5"/>')
    for dx in (-108, -60, -20, 20, 60, 108):
        inner += (f'<path d="M{cx + dx * .55} {cy - 92} Q{cx + dx} {cy} {cx + dx * .55} {cy + 96}" stroke="{INK}" '
                  f'stroke-width="1" fill="none" opacity=".3"/>')
    inner += (f'<path d="M314 108 Q310 84 322 66 L334 70 Q326 88 330 108 Z" fill="{YARN["cocoa"]}" stroke="{INK}" '
              f'stroke-width="1.4" stroke-linejoin="round"/>')
    inner += (f'<path d="M330 92 Q366 64 398 82 Q372 110 334 100 Z" fill="{YARN["moss"]}" stroke="{INK}" '
              f'stroke-width="1.3" stroke-linejoin="round"/>')
    inner += f'<path d="M336 97 Q364 86 390 84" stroke="{INK}" stroke-width="1" fill="none" opacity=".5"/>'
    return wrap(inner, bg, caption, title)


def flower(caption="", bg="pink", title="", petal="rose", centre="butter"):
    inner = ""
    cx, cy = 320, 150
    inner += f'<path d="M320 196 Q312 262 322 316" stroke="{YARN["pine"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    inner += (f'<path d="M318 262 Q270 236 246 256 Q276 286 318 270 Z" fill="{YARN["moss"]}" stroke="{INK}" '
              f'stroke-width="1.3" stroke-linejoin="round"/>')
    inner += (f'<path d="M322 288 Q368 262 394 280 Q364 310 322 296 Z" fill="{YARN["moss"]}" stroke="{INK}" '
              f'stroke-width="1.3" stroke-linejoin="round"/>')
    for k in range(6):
        a = math.radians(k * 60 - 90)
        px, py = cx + math.cos(a) * 46, cy + math.sin(a) * 46
        inner += (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="34" ry="26" transform="rotate({k * 60 - 90} {px:.1f} '
                  f'{py:.1f})" fill="{YARN[petal]}" stroke="{INK}" stroke-width="1.4"/>')
        inner += (f'<line x1="{cx + math.cos(a) * 26:.1f}" y1="{cy + math.sin(a) * 26:.1f}" x2="{cx + math.cos(a) * 70:.1f}" '
                  f'y2="{cy + math.sin(a) * 70:.1f}" stroke="{INK}" stroke-width="1" opacity=".25"/>')
    inner += f'<circle cx="{cx}" cy="{cy}" r="26" fill="{YARN[centre]}" stroke="{INK}" stroke-width="1.4"/>'
    for k in range(10):
        a = math.radians(k * 36)
        inner += f'<circle cx="{cx + math.cos(a) * 14:.1f}" cy="{cy + math.sin(a) * 14:.1f}" r="2.2" fill="{INK}" opacity=".35"/>'
    return wrap(inner, bg, caption, title)


def cardigan(caption="", bg="sage", title="", fill="moss", line="cream"):
    cid = _id("c")
    body = ("M236 96 L290 84 Q320 120 350 84 L404 96 L470 200 L436 222 L408 176 L408 306 L232 306 L232 176 "
            "L204 222 L170 200 Z")
    inner = f'<defs><clipPath id="{cid}"><path d="{body}"/></clipPath></defs>'
    inner += f'<path d="{body}" fill="{YARN[fill]}"/>'
    ribs = "".join(f'<line x1="{x}" y1="80" x2="{x}" y2="310" stroke="{YARN[line]}" stroke-width="2" opacity=".35"/>'
                   for x in range(172, 470, 10))
    inner += f'<g clip-path="url(#{cid})">{ribs}</g>'
    inner += f'<rect x="232" y="286" width="176" height="20" fill="{YARN[fill]}" stroke="{INK}" stroke-width="1.2"/>'
    inner += "".join(f'<line x1="{x}" y1="288" x2="{x}" y2="304" stroke="{INK}" stroke-width="1" opacity=".35"/>'
                     for x in range(238, 406, 7))
    inner += f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    inner += f'<path d="M290 84 Q320 120 350 84 M320 112 L320 306" stroke="{INK}" stroke-width="1.4" fill="none"/>'
    for y in (140, 180, 220, 260):
        inner += f'<circle cx="331" cy="{y}" r="5" fill="{YARN["butter"]}" stroke="{INK}" stroke-width="1"/>'
    return wrap(inner, bg, caption, title)


def svg_to_data_uri(svg):
    import base64
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
