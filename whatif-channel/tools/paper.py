"""Paper-collage look: notebook paper, black ink drawings, one accent colour, cut-out stickers.

Characters come from stick.py and are pasted on as stickers (white edge, soft shadow).
Everything here works in 1280x720 picture units.
"""
import math
import random
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import stick

W, H, FPS = 1280, 720, 24
PAPER, CARD, INK, WHITE = (233, 227, 214), (247, 243, 233), (28, 27, 31), (252, 250, 244)
ACCENT = (226, 78, 58)       # one accent colour per episode; episode 1 is red
TONE = (214, 206, 190)       # flat fill for drawn furniture
HERE = Path(__file__).resolve().parent
FONTS = {
    "serif": "/usr/share/fonts/X11/Type1/c0648bt_.pfb",
    "type": "/usr/share/fonts/X11/Type1/c0583bt_.pfb",
    "block": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
    "hand": str(HERE.parent / "assets/fonts/caveat-latin-700-normal.woff"),
}


@lru_cache(maxsize=None)
def font(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


@lru_cache(maxsize=None)
def paper(seed=3):
    """Ruled notebook paper with grain and a margin line."""
    rng = np.random.default_rng(seed)
    grain = rng.normal(0, 4.0, (H, W))
    low = rng.normal(0, 1.0, (H // 24 + 2, W // 24 + 2))
    low = np.asarray(Image.fromarray((low * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC),
                     dtype=np.float32) - 128
    arr = np.array(PAPER, dtype=np.float32)[None, None, :] + (grain + low * 0.05)[:, :, None]
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(62, H, 44):
        d.line([(0, y), (W, y)], fill=(60, 75, 120, 24), width=1)
    d.line([(86, 0), (86, H)], fill=ACCENT + (80,), width=2)
    return img


def layer():
    """A clear double-size sheet to draw on, and its pen. Finish with down()."""
    img = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def down(img):
    return img.resize((W, H), Image.LANCZOS)


def stick_on(base, cut, pos=(0, 0), border=0, shadow=6):
    """Paste a cut-out onto the page with an optional white edge and a soft shadow."""
    alpha = cut.getchannel("A")
    if border:
        grown = alpha.filter(ImageFilter.GaussianBlur(border * 0.7)).point(lambda v: 255 if v > 22 else 0)
        grown = grown.filter(ImageFilter.GaussianBlur(0.8))
        edge = Image.new("RGBA", cut.size, WHITE + (0,))
        edge.putalpha(grown)
        cut = Image.alpha_composite(edge, cut)
        alpha = grown
    if shadow:
        dark = Image.new("RGBA", cut.size, (20, 15, 10, 0))
        dark.putalpha(alpha.filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * 0.36)))
        base.paste(dark, (pos[0] + shadow // 2, pos[1] + shadow), dark)
    base.paste(cut, pos, cut)


def wrap(text, f, width):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if f.getlength(trial) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


@lru_cache(maxsize=None)
def blank_card(w, h, label, seed=1):
    """A torn piece of lighter paper with a small typed label on its top edge."""
    rng = random.Random(seed * 1000 + w + h)
    big = Image.new("RGBA", (w * 2, (h + 14) * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    pts = [(0, 14 * 2), (w * 2, 14 * 2)]
    y = 14 * 2
    while y < (h + 14) * 2 - 30:
        y += rng.randint(16, 34)
        pts.append((w * 2 - rng.randint(0, 7), y))
    x = w * 2
    while x > 0:
        pts.append((x, (h + 14) * 2 - rng.randint(4, 18)))
        x -= rng.randint(10, 26)
    pts.append((0, (h + 14) * 2 - rng.randint(4, 18)))
    d.polygon(pts, fill=CARD)
    img = big.resize((w, h + 14), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    f = font("type", 17)
    tw = int(f.getlength(label)) + 16
    d.rectangle([18, 2, 18 + tw, 26], fill=ACCENT)
    d.text((26, 5), label, font=f, fill=WHITE)
    return img


def card(base, x, y, w, h, label, text, u, seed=1):
    """Caption card. u from 0 to 1 types the text on."""
    img = blank_card(w, h, label, seed).copy()
    d = ImageDraw.Draw(img)
    f = font("serif", 33)
    shown = int(len(text) * min(max(u, 0), 1) + 0.5)
    ty = 46
    for line in wrap(text, f, w - 56):
        part = line[:max(shown, 0)]
        d.text((28, ty), part, font=f, fill=INK)
        shown -= len(line) + 1
        ty += 42
    stick_on(base, img, (x, y), shadow=7)


@lru_cache(maxsize=None)
def tile(ch, style, size, angle):
    f = font("block", size)
    w = int(f.getlength(ch)) + int(size * 0.42)
    h = int(size * 1.3)
    fill, ink = [(INK, WHITE), (ACCENT, INK), (WHITE, INK)][style % 3]
    img = Image.new("RGBA", (w, h), fill + (255,))
    ImageDraw.Draw(img).text((w / 2, h / 2 - size * 0.02), ch, font=f, fill=ink, anchor="mm")
    return img.rotate(angle, Image.BICUBIC, expand=True)


def tiles(base, cx, y, text, t, changed_at=None, size=62, seed=0):
    """A number built from cut-out tiles, centred on cx with its bottom at y. Pops when it changes."""
    beat = int(t * 6)
    parts = []
    for i, ch in enumerate(reversed(text)):
        rng = random.Random(seed * 97 + i * 13 + (beat % 2) * 5)
        parts.append(tile(ch, i + seed, size, round(rng.uniform(-5, 5))))
    parts.reverse()
    gap = -int(size * 0.06)
    w = sum(p.width for p in parts) + gap * (len(parts) - 1)
    h = max(p.height for p in parts)
    strip = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
    x = 4
    for i, p in enumerate(parts):
        strip.alpha_composite(p, (x, 4 + (h - p.height) // 2 + (3 if i % 2 else -3)))
        x += p.width + gap
    if changed_at is not None and 0 <= t - changed_at < 0.4:
        k = 1 + 0.45 * math.sin(math.pi * (t - changed_at) / 0.4)
        strip = strip.resize((int(strip.width * k), int(strip.height * k)), Image.BICUBIC)
    stick_on(base, strip, (int(cx - strip.width / 2), int(y - strip.height)), shadow=6)


def note(base, x, y, text, t, start, angle=-6, size=46, colour=INK):
    """A handwritten note that writes itself from left to right."""
    if t < start:
        return
    f = font("hand", size)
    w, h = int(f.getlength(text)) + 16, int(size * 1.3)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((8, 2), text, font=f, fill=colour)
    u = min((t - start) / max(0.25, len(text) * 0.035), 1)
    img = img.crop((0, 0, max(int(w * u), 1), h)).rotate(angle, Image.BICUBIC, expand=True)
    base.paste(img, (int(x), int(y)), img)


def arrow(d, p0, p1, bend=60, t=1.0, start=0.0, width=5, colour=INK):
    """A hand-drawn curved arrow on a double-size layer. Points are in picture units."""
    if t < start:
        return
    u = min((t - start) / 0.35, 1)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - bend
    pts = []
    for i in range(25):
        s = i / 24 * u
        pts.append((((1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * mx + s * s * p1[0]) * 2,
                    ((1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * my + s * s * p1[1]) * 2))
    d.line(pts, fill=colour, width=width * 2, joint="curve")
    if u >= 1:
        ax, ay = pts[-1]
        bx, by = pts[-4]
        ang = math.atan2(ay - by, ax - bx)
        for side in (-0.5, 0.5):
            d.line([(ax, ay), (ax - 34 * math.cos(ang + side), ay - 34 * math.sin(ang + side))], fill=colour, width=width * 2)


def render(shots, out):
    """shot: dur, scene(d) draws the room once, chars(t) lists characters,
    optional under(img, t), ink(d, t) and over(img, t)."""
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", out],
                          stdin=subprocess.PIPE)
    for n, shot in enumerate(shots):
        base = paper(3 + n).copy()
        room, d = layer()
        shot["scene"](d)
        room = down(room)
        base.paste(room, (0, 0), room)
        for i in range(int(shot["dur"] * FPS)):
            t = i / FPS
            img = base.copy()
            if "under" in shot:
                shot["under"](img, t)
            if "ink" in shot:
                marks, d = layer()
                shot["ink"](d, t)
                marks = down(marks)
                img.paste(marks, (0, 0), marks)
            people, d = layer()
            for c in sorted(shot["chars"](t), key=lambda c: c.get("y", stick.FLOOR)):
                stick.character(d, t, **c)
            stick_on(img, down(people), border=5, shadow=7)
            if "over" in shot:
                shot["over"](img, t)
            z = 1 + 0.045 * stick.ease(t / shot["dur"])
            cw, ch = W / z, H / z
            img = img.resize((W, H), Image.LANCZOS, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
            ff.stdin.write(img.tobytes())
    ff.stdin.close()
    ff.wait()
