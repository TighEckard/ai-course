#!/usr/bin/env python3
"""Make the side-by-side image for each lead: public-domain aerial (USDA NAIP via USGS)
on the left, the same photo with an illustrated new white membrane roof on the right.
usage: render.py leads.json outdir
"""
import io, json, math, os, sys
import requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = requests.Session(); S.headers["User-Agent"] = "BedrockRoofOutreach/1.0 (+https://bedrockroof.com)"
SERVICES = ["https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer/exportImage",
            "https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer/exportImage"]
W, H = 560, 420
R = 6378137.0


def merc(lat, lon):
    return R * math.radians(lon), R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular")]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def fetch(bbox):
    for url in SERVICES:
        try:
            r = S.get(url, params={"bbox": ",".join(f"{v:.2f}" for v in bbox), "bboxSR": 3857, "imageSR": 3857,
                                    "size": f"{W},{H}", "format": "jpg", "f": "image"}, timeout=60)
            if r.ok and r.headers.get("content-type", "").startswith("image"):
                im = Image.open(io.BytesIO(r.content)).convert("RGB")
                if im.getextrema()[0][1] > 20: return im  # not blank
        except Exception as ex:
            print("naip err", ex, file=sys.stderr)
    return None


def label(im, text, sub=None):
    d = ImageDraw.Draw(im, "RGBA"); f = font(17, True); fs = font(13)
    d.rectangle([0, H - (52 if sub else 32), W, H], fill=(20, 24, 28, 200))
    d.text((12, H - (48 if sub else 28)), text, font=f, fill="white")
    if sub: d.text((12, H - 24), sub, font=fs, fill=(220, 220, 220))


def render(L, path):
    pts = [merc(a, b) for a, b in L["geometry"]]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    span = max((max(xs) - min(xs)) / W, (max(ys) - min(ys)) / H) * 1.6  # meters per pixel with margin
    span = max(span, 0.35)
    bbox = (cx - span * W / 2, cy - span * H / 2, cx + span * W / 2, cy + span * H / 2)
    base = fetch(bbox)
    if base is None: return False
    px = [((x - bbox[0]) / span, (bbox[3] - y) / span) for x, y in pts]
    before = base.copy(); after = base.copy()
    # after: new white TPO-style membrane with faint seams, clipped to the footprint
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(px, fill=255)
    roof = Image.new("RGB", (W, H), (234, 236, 233)); rd = ImageDraw.Draw(roof)
    step = max(3.0 / span, 4)  # a seam every ~3 m
    x = 0.0
    while x < W:
        rd.line([(x, 0), (x, H)], fill=(214, 217, 214), width=1); x += step
    roof = roof.filter(ImageFilter.GaussianBlur(0.4))
    after.paste(roof, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.8)))
    ImageDraw.Draw(after).line(px + [px[0]], fill=(150, 152, 150), width=2)
    ImageDraw.Draw(before).line(px + [px[0]], fill=(255, 200, 0), width=2)
    label(before, "Today: public aerial photo", "USDA NAIP imagery, may be a few years old")
    label(after, "Illustration only: new white roof", "Not a photo. Shows what new membrane could look like")
    out = Image.new("RGB", (W * 2 + 12, H), "white")
    out.paste(before, (0, 0)); out.paste(after, (W + 12, 0))
    out.save(path, "JPEG", quality=78, optimize=True, progressive=True)
    return True


def main(leads_path, outdir):
    os.makedirs(outdir, exist_ok=True)
    leads = json.load(open(leads_path))
    for i, L in enumerate(leads):
        p = os.path.join(outdir, f"{L['osm_way']}.jpg")
        L["image"] = os.path.basename(p) if render(L, p) else None
        print(i, L["business"], L["image"], file=sys.stderr)
    json.dump(leads, open(leads_path, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
