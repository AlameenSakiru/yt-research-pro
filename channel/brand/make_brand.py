"""Generate the Deep Desert Archive brand images.

Run from the repository root:  python3 channel/brand/make_brand.py
Outputs avatar.png, banner.png and thumb-ep1..3.png next to this file.
Everything is drawn procedurally, so the artwork is original and free to use.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).parent
FONT_DIR = Path("/usr/share/fonts/opentype/inter")
BLACK = str(FONT_DIR / "InterDisplay-Black.otf")
SEMI = str(FONT_DIR / "Inter-SemiBold.otf")

PALETTES = {
    # sky top, sky horizon, sun, far dune, near dune, accent text
    "amber": ((10, 6, 4), (201, 104, 28), (250, 224, 170), (132, 62, 18), (16, 8, 4), (255, 190, 92)),
    "steel": ((4, 8, 14), (58, 104, 132), (214, 236, 244), (30, 62, 84), (4, 8, 12), (132, 214, 240)),
    "crimson": ((10, 3, 5), (150, 34, 40), (250, 206, 190), (92, 20, 28), (12, 3, 5), (255, 142, 128)),
}


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def scene(w, h, palette="amber", horizon=0.62, sun=(0.72, 0.42, 0.11), seed=7, motif=None):
    """Sky gradient, glowing sun and layered dunes. `sun` is (x, y, radius) as fractions."""
    top, hor, sun_col, far, near, _ = PALETTES[palette]
    rng = np.random.default_rng(seed)
    ys = np.linspace(0, 1, h)[:, None]
    t = np.clip(ys / horizon, 0, 1) ** 1.6
    img = np.zeros((h, w, 3), dtype=np.float32)
    for c in range(3):
        img[..., c] = top[c] + (hor[c] - top[c]) * t

    # Sun with a soft glow.
    sx, sy, sr = sun[0] * w, sun[1] * h, sun[2] * h
    xx, yy = np.meshgrid(np.arange(w), np.arange(h))
    d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
    glow = np.exp(-((d / (sr * 3.2)) ** 2))[..., None]
    img += glow * np.array(lerp(hor, sun_col, 0.6), dtype=np.float32) * 0.55
    disc = np.clip((sr - d) / 2.0 + 0.5, 0, 1)[..., None]
    img = img * (1 - disc) + np.array(sun_col, dtype=np.float32) * disc

    if motif == "rings":  # concentric rings around the sun
        for k in range(1, 5):
            ring = np.exp(-(((d - sr * (1 + 0.55 * k)) / (h * 0.0035)) ** 2))[..., None]
            img += ring * np.array(sun_col, dtype=np.float32) * (0.5 / k)
    if motif == "grid":  # faint circuit-like grid that fades toward the horizon
        step = int(h * 0.075)
        line = ((xx % step) < max(2, h // 400)) | ((yy % step) < max(2, h // 400))
        fade = np.clip(1 - ys / horizon, 0, 1)
        img += (line * fade)[..., None] * np.array(sun_col, dtype=np.float32) * 0.10

    # Dune layers, far to near.
    x = np.linspace(0, 1, w)
    layers = 5
    for i in range(layers):
        f = i / (layers - 1)
        base = horizon + f * (1 - horizon) * 0.72
        amp = (0.035 + 0.06 * f) * h
        curve = np.zeros(w)
        for k in range(1, 5):
            curve += np.sin(x * np.pi * 2 * k * (0.6 + rng.random()) + rng.random() * 6.28) / k
        edge = base * h + curve * amp * 0.45
        mask = np.clip((yy - edge[None, :]) / 1.5, 0, 1)[..., None]
        col = np.array(lerp(far, near, f ** 0.8), dtype=np.float32)
        # Light catches the crest of each dune.
        crest = np.exp(-((yy - edge[None, :]) / (h * 0.012)) ** 2)[..., None] * (1 - f) * 0.5
        shade = col * (1 + crest) + np.array(sun_col, dtype=np.float32) * crest * 0.25
        img = img * (1 - mask) + shade * mask

    img += rng.normal(0, 3.2, img.shape).astype(np.float32)  # film grain
    # Vignette.
    v = 1 - 0.38 * (((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) * 2.0)
    img *= v[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def spaced(draw, xy, text, font, fill, spacing=0.0, anchor="l"):
    """Draw text with extra letter spacing (as a fraction of the font size)."""
    extra = font.size * spacing
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + extra * (len(text) - 1)
    x, y = xy
    if anchor == "m":
        x -= total / 2
    for ch, wd in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += wd + extra
    return total


def shadowed(img, draw_fn, blur=14, offset=(0, 6), strength=210):
    """Draw text with a soft dark shadow underneath so it reads on any background."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer), shadow=True)
    alpha = layer.split()[3].filter(ImageFilter.GaussianBlur(blur))
    alpha = alpha.point(lambda a: min(255, int(a * strength / 128)))
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 255))
    shadow.putalpha(alpha)
    base = img.convert("RGBA")
    base.alpha_composite(shadow, offset)
    top = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(top), shadow=False)
    base.alpha_composite(top)
    return base.convert("RGB")


def avatar():
    s = 1600
    img = scene(s, s, "amber", horizon=0.60, sun=(0.5, 0.40, 0.17), seed=3)
    img.resize((800, 800), Image.LANCZOS).save(OUT / "avatar.png")


def banner():
    w, h = 2560, 1440
    img = scene(w, h, "amber", horizon=0.64, sun=(0.5, 0.36, 0.085), seed=11)
    title = ImageFont.truetype(BLACK, 104)
    tag = ImageFont.truetype(SEMI, 40)
    accent = PALETTES["amber"][5]

    def draw(d, shadow):
        # Safe area for all devices is the centre 1546 x 423.
        spaced(d, (w / 2, h / 2 - 20), "DEEP DESERT ARCHIVE", title, (255, 255, 255), 0.14, "m")
        spaced(d, (w / 2, h / 2 + 120), "THE WORLD OF DUNE, EXPLAINED FROM THE BOOKS", tag,
               (255, 255, 255) if shadow else accent, 0.22, "m")

    shadowed(img, draw, blur=22).save(OUT / "banner.png")


def thumbnail(name, lines, kicker, palette, motif=None, seed=5, sun=(0.80, 0.36, 0.15)):
    w, h = 1280, 720
    img = scene(w * 2, h * 2, palette, horizon=0.66, sun=sun, seed=seed, motif=motif)
    img = img.resize((w, h), Image.LANCZOS)
    # Darken the left side so the text block always has contrast.
    grad = np.linspace(0.78, 0.0, w)[None, :, None] ** 1.3
    arr = np.asarray(img).astype(np.float32) * (1 - grad * 0.8)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    accent = PALETTES[palette][5]
    size = 150 if max(len(l) for l in lines) <= 9 else 124
    big = ImageFont.truetype(BLACK, size)
    small = ImageFont.truetype(SEMI, 30)
    block = len(lines) * size * 0.98
    y0 = (h - block) / 2 - 10

    def draw(d, shadow):
        spaced(d, (64, y0 - 54), kicker, small, (255, 255, 255) if shadow else accent, 0.22)
        for i, line in enumerate(lines):
            colour = (255, 255, 255) if (shadow or i < len(lines) - 1) else accent
            d.text((60, y0 + i * size * 0.98), line, font=big, fill=colour)
        spaced(d, (64, h - 62), "DEEP DESERT ARCHIVE", small, (255, 255, 255), 0.22)

    shadowed(img, draw, blur=10, offset=(0, 5)).save(OUT / f"{name}.png")


if __name__ == "__main__":
    avatar()
    banner()
    thumbnail("thumb-ep1", ["THE STORY", "SO FAR"], "DUNE  ·  BEFORE PART THREE", "amber", seed=5)
    thumbnail("thumb-ep2", ["NO", "COMPUTERS"], "DUNE  ·  THE BUTLERIAN JIHAD", "steel", motif="grid", seed=9)
    thumbnail("thumb-ep3", ["THE 10,000", "YEAR PLAN"], "DUNE  ·  THE BENE GESSERIT", "crimson", motif="rings",
              seed=13, sun=(0.80, 0.38, 0.10))
    print("wrote", sorted(p.name for p in OUT.glob("*.png")))
