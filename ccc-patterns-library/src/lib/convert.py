"""PNG renders -> WebP for pages, JPEG for social cards. python3 lib/convert.py <img dir>"""
import os
import sys
import numpy as np
from PIL import Image

TILE = (288, 208)


def tile_crop(im, pad=1.2):
    """box around the drawing (anything that differs from the background gradient at the row's edges),
    padded and widened to the tile's shape"""
    a = np.asarray(im).astype(int)
    edge = (a[:, :4].mean(axis=1) + a[:, -4:].mean(axis=1)) / 2
    ys, xs = np.where(np.abs(a - edge[:, None, :]).sum(axis=2) > 40)
    W, H = im.size
    if not len(xs):
        return im
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    asp = TILE[0] / TILE[1]
    cw = max((x1 - x0) * pad, (y1 - y0) * pad * asp)
    ch = cw / asp
    if ch > H:
        ch, cw = H, H * asp
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    left = min(max(cx - cw / 2, 0), W - cw)
    top = min(max(cy - ch / 2, 0), H - ch)
    return im.crop((round(left), round(top), round(left + cw), round(top + ch)))


d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".png"):
        continue
    src = os.path.join(d, f)
    base = f[:-4]
    im = Image.open(src).convert("RGB")
    if base.startswith("tile-"):
        # hub category tiles show at about 72x52 css px, so crop in on the drawing
        # and save at 288x208 to stay sharp on 2x screens
        im = tile_crop(im).resize(TILE, Image.LANCZOS)
        im.save(os.path.join(d, base + ".webp"), "WEBP", quality=88, method=4)
    elif base.startswith("cat-"):
        im.save(os.path.join(d, base + ".jpg"), "JPEG", quality=88, optimize=False, progressive=True)
    else:
        im.save(os.path.join(d, base + ".webp"), "WEBP", quality=86, method=4)
        if not base.endswith("-sm"):
            im.save(os.path.join(d, base + ".jpg"), "JPEG", quality=86, progressive=True)
    os.remove(src)
print("converted")
