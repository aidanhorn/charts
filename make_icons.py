#!/usr/bin/env python3
"""Make the "Add to home screen" icons and favicon: a rising line chart on the
site's dark background. Run by hand when the design changes:

    python3 make_icons.py

The chart sits inside the middle 80%, which Android's "maskable" crop never cuts.
"""
import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
BG, GRID, LINE = (13, 17, 23), (48, 54, 61), (242, 169, 0)  # LINE: the Bitcoin chart's #f2a900
POINTS = [(0.0, 0.70), (0.2, 0.55), (0.4, 0.62), (0.6, 0.38), (0.8, 0.45), (1.0, 0.20)]


def icon(px: int, share: float) -> Image.Image:
    s = 4  # draw large, then downsample for smooth lines
    big = px * s
    im = Image.new("RGB", (big, big), BG)
    d = ImageDraw.Draw(im)
    side = big * share
    x0 = y0 = (big - side) / 2
    w = max(1, round(side * 0.012))
    for f in (0.25, 0.5, 0.75, 1.0):
        d.line([(x0, y0 + side * f), (x0 + side, y0 + side * f)], fill=GRID, width=w)
    pts = [(x0 + side * x, y0 + side * y) for x, y in POINTS]
    lw = round(side * 0.07)
    d.line(pts, fill=LINE, width=lw, joint="curve")
    r = lw / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=LINE)
    return im.resize((px, px), Image.LANCZOS)


def main():
    out = os.path.join(ROOT, "assets")
    for name, px, share in (("icon-192.png", 192, 0.7), ("icon-512.png", 512, 0.7),
                            ("apple-touch-icon.png", 180, 0.78), ("favicon-32.png", 32, 0.9)):
        icon(px, share).save(os.path.join(out, name), optimize=True)
    print("icons written to assets/")


if __name__ == "__main__":
    main()
