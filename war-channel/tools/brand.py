"""Draw the channel's profile picture and banner.

    python3 war-channel/tools/brand.py

Writes brand/logo.png (800x800) and brand/banner.png (2560x1440, everything important inside
the centre 1546x423 strip that YouTube shows on every screen).
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "brand"
PAPER, INK, RED = (232, 224, 206), (30, 29, 33), (196, 58, 44)
SERIF = "/usr/share/fonts/X11/Type1/c0648bt_.pfb"      # Charter
TYPE = "/usr/share/fonts/X11/Type1/c0583bt_.pfb"       # Courier 10 Pitch


def texture(w, h, base, seed=7, amount=5.0):
    rng = np.random.default_rng(seed)
    grain = rng.normal(0, amount, (h, w))
    low = rng.normal(0, 1.0, (h // 60 + 2, w // 60 + 2))
    low = np.asarray(Image.fromarray((low * 40 + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC),
                     dtype=np.float32) - 128
    arr = np.array(base, dtype=np.float32)[None, None, :] + (grain + low * 0.04)[:, :, None]
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def eye(d, cx, cy, w, colour, bg, width):
    """An almond eye outline with a solid iris and a small highlight."""
    h = w * 0.30
    top = [(cx - w / 2 + w * t, cy - h * math.sin(math.pi * t)) for t in np.linspace(0, 1, 60)]
    bottom = [(cx + w / 2 - w * t, cy + h * math.sin(math.pi * t)) for t in np.linspace(0, 1, 60)]
    d.line(top + bottom[1:] + top[1:3], fill=colour, width=width, joint="curve")
    r = h * 0.80
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.ellipse([cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38], fill=bg)


def dashed(d, pts, colour, width, dash=46, gap=30):
    """A dashed line along a list of points."""
    run, on = 0.0, True
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        pos = 0.0
        while pos < seg:
            step = min((dash if on else gap) - run, seg - pos)
            if on:
                a, b = pos / seg, (pos + step) / seg
                d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)],
                       fill=colour, width=width)
            pos += step
            run += step
            if run >= (dash if on else gap) - 1e-6:
                run, on = 0.0, not on


def logo():
    S = 1600                                   # drawn double size, then halved
    light, dark = texture(S, S, PAPER, 3), texture(S, S, INK, 4, 3.0)
    # the eye is drawn twice, once in each colour scheme, and each half keeps its own
    for img, fg, bg in ((light, INK, PAPER), (dark, PAPER, INK)):
        eye(ImageDraw.Draw(img), S / 2, S / 2, S * 0.74, fg, bg, 46)
    img = light.copy()
    img.paste(dark.crop((0, 0, S // 2, S)), (0, 0))
    d = ImageDraw.Draw(img)
    dashed(d, [(S / 2, 0), (S / 2, S)], RED, 18, dash=70, gap=44)
    img.resize((800, 800), Image.LANCZOS).save(OUT / "logo.png")


def banner():
    W, H = 2560, 1440
    img = texture(W, H, PAPER, 11)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 160):                 # faint map grid
        d.line([(x, 0), (x, H)], fill=(60, 70, 90, 26), width=2)
    for y in range(0, H, 160):
        d.line([(0, y), (W, y)], fill=(60, 70, 90, 26), width=2)
    for i in range(7):                         # contour lines, as on a field map
        pts = [(x, 230 + i * 170 + 60 * math.sin(x / 310 + i * 1.3) + 34 * math.sin(x / 97 + i)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=(120, 96, 70, 46), width=3, joint="curve")
    # everything below sits inside the centre strip (x 507-2053, y 508-931)
    title = ImageFont.truetype(SERIF, 106)
    small = ImageFont.truetype(TYPE, 40)
    tag = ImageFont.truetype(TYPE, 32)
    text = "SEEN FROM THE OTHER SIDE"
    w = d.textlength(text, font=title)
    d.text(((W - w) / 2, 548), text, font=title, fill=INK + (255,))
    line = "War history, told by the people on the other side of it."
    w2 = d.textlength(line, font=small)
    d.text(((W - w2) / 2, 692), line, font=small, fill=(70, 62, 54, 255))
    front = [(x, 838 + 20 * math.sin(x / 240)) for x in range(560, 2010, 20)]
    dashed(d, front, RED + (255,), 8)
    d.text((600, 782), "THEIR SIDE", font=tag, fill=RED + (255,))
    d.text((1790, 868), "OUR SIDE", font=tag, fill=RED + (255,))
    img.save(OUT / "banner.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    logo()
    banner()
