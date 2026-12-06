"""Draw the pictures for the English listening channel.

Everything is drawn with code (flat shapes and colours), so every picture is
original and free to use in monetized videos. Run from the repository root:

    python3 english-channel/tools/scene.py

It writes a sample video frame and the episode 1 thumbnail to english-channel/brand/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent.parent / "brand"
FONTS = Path("/usr/share/fonts/opentype/inter")
BLACK = str(FONTS / "InterDisplay-Black.otf")
BOLD = str(FONTS / "Inter-SemiBold.otf")
MEDIUM = str(FONTS / "Inter-Medium.otf")

INK = (38, 44, 58)
CREAM = (252, 247, 236)
RED = (214, 82, 62)
YELLOW = (247, 196, 76)
S = 2  # draw at twice the size, then shrink, for smooth edges


def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return img


def hill(d, w, h, base, height, colour, shift=0.0):
    """One rolling hill band drawn as a filled polygon."""
    import math
    pts = [(0, h)]
    for x in range(0, w + 1, 8):
        y = base - height * (0.5 + 0.5 * math.sin(x / w * math.pi * 2.3 + shift)) \
            - height * 0.25 * math.sin(x / w * math.pi * 5.1 + shift * 2)
        pts.append((x, y))
    pts.append((w, h))
    d.polygon(pts, fill=colour)


def tree(d, x, y, r, trunk=(110, 82, 62), leaf=(74, 130, 92)):
    d.rectangle([x - r * 0.12, y - r * 0.2, x + r * 0.12, y + r * 1.1], fill=trunk)
    d.ellipse([x - r, y - r * 1.6, x + r, y + r * 0.4], fill=leaf)


def cow(d, x, y, s):
    d.rounded_rectangle([x, y, x + 60 * s, y + 32 * s], radius=10 * s, fill=CREAM)
    d.ellipse([x + 12 * s, y + 6 * s, x + 30 * s, y + 20 * s], fill=INK)
    d.rounded_rectangle([x + 52 * s, y - 6 * s, x + 76 * s, y + 16 * s], radius=6 * s, fill=CREAM)
    for lx in (8, 22, 40, 52):
        d.rectangle([x + lx * s, y + 30 * s, x + (lx + 5) * s, y + 46 * s], fill=INK)


def train(d, x, y, s, cars=4):
    """A simple side-on train: red carriages with cream window bands."""
    cw, ch, gap = 300 * s, 110 * s, 14 * s
    for i in range(cars):
        cx = x + i * (cw + gap)
        d.rounded_rectangle([cx, y, cx + cw, y + ch], radius=22 * s, fill=RED)
        d.rectangle([cx, y + ch * 0.62, cx + cw, y + ch * 0.74], fill=YELLOW)
        for k in range(4):
            wx = cx + 26 * s + k * 66 * s
            d.rounded_rectangle([wx, y + 20 * s, wx + 48 * s, y + 58 * s], radius=8 * s, fill=(210, 232, 240))
        for wx in (cx + 50 * s, cx + cw - 90 * s):
            d.ellipse([wx, y + ch - 14 * s, wx + 40 * s, y + ch + 26 * s], fill=INK)
    d.rectangle([0, y + ch + 24 * s, 99999, y + ch + 32 * s], fill=(96, 84, 78))


def countryside(w, h, rain=True, train_x=0.06, cars=4):
    """The episode 1 scene: grey morning sky, hills, cows and a red train."""
    img = gradient(w, h, (196, 208, 220), (236, 228, 214))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.70, h * 0.10, w * 0.70 + h * 0.20, h * 0.30], fill=(250, 226, 170))  # pale sun
    for cx, cy, r in ((0.16, 0.16, 0.10), (0.26, 0.19, 0.08), (0.64, 0.20, 0.11), (0.76, 0.24, 0.09)):
        d.ellipse([w * cx - h * r * 1.6, h * cy - h * r * 0.6, w * cx + h * r * 1.6, h * cy + h * r * 0.6],
                  fill=(232, 236, 240))
    hill(d, w, h, h * 0.62, h * 0.16, (150, 186, 150), 0.4)
    hill(d, w, h, h * 0.70, h * 0.12, (120, 168, 124), 2.1)
    for tx in (0.08, 0.31, 0.55, 0.90):
        tree(d, w * tx, h * 0.585, h * 0.035)
    cow(d, w * 0.18, h * 0.615, h / 900)
    cow(d, w * 0.62, h * 0.60, h / 1000)
    hill(d, w, h, h * 0.83, h * 0.07, (96, 150, 104), 4.0)
    train(d, w * train_x, h * 0.66, h / 1080 * 0.9, cars)
    d.rectangle([0, h * 0.80, w, h], fill=(96, 150, 104))
    if rain:
        import random
        rnd = random.Random(4)
        for _ in range(170):
            x, y = rnd.random() * w, rnd.random() * h * 0.78
            d.line([x, y, x - h * 0.012, y + h * 0.035], fill=(255, 255, 255), width=max(2, h // 500))
    return img


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines


def video_frame(background, title, level, part, sentence, progress, previous=""):
    """One 1920x1080 video frame: picture on top, the spoken sentence in a panel below."""
    w, h = 1920 * S, 1080 * S
    # The picture fills the area above the text panel; the ground colour continues below it.
    img = Image.new("RGB", (w, h), background.getpixel((5, background.height - 5)))
    img.paste(background.resize((w, 790 * S), Image.LANCZOS), (0, 0))
    d = ImageDraw.Draw(img)
    # Header chip.
    f_small = ImageFont.truetype(BOLD, 30 * S)
    label = f"{title}   ·   {part}"
    d.rounded_rectangle([48 * S, 40 * S, 48 * S + d.textlength(label, font=f_small) + 150 * S, 104 * S],
                        radius=32 * S, fill=CREAM)
    d.rounded_rectangle([56 * S, 48 * S, 140 * S, 96 * S], radius=24 * S, fill=RED)
    d.text((98 * S, 72 * S), level, font=f_small, fill=CREAM, anchor="mm")
    d.text((160 * S, 72 * S), label, font=f_small, fill=INK, anchor="lm")
    # Text panel.
    top = 690 * S
    d.rounded_rectangle([48 * S, top, w - 48 * S, h - 48 * S], radius=36 * S, fill=CREAM)
    f_prev = ImageFont.truetype(MEDIUM, 40 * S)
    f_main = ImageFont.truetype(BOLD, 74 * S)
    if previous:
        d.text((110 * S, top + 44 * S), previous, font=f_prev, fill=(150, 150, 150))
    lines = wrap(d, sentence, f_main, w - 220 * S)
    y = top + 110 * S + (2 - len(lines)) * 44 * S
    for line in lines:
        d.text((110 * S, y), line, font=f_main, fill=INK)
        y += 92 * S
    # Progress bar.
    bx0, bx1, by = 110 * S, w - 110 * S, h - 84 * S
    d.rounded_rectangle([bx0, by, bx1, by + 10 * S], radius=5 * S, fill=(226, 218, 204))
    d.rounded_rectangle([bx0, by, bx0 + (bx1 - bx0) * progress, by + 10 * S], radius=5 * S, fill=RED)
    return img.resize((1920, 1080), Image.LANCZOS)


def thumbnail(background, lines, level, kicker):
    w, h = 1280 * S, 720 * S
    img = background.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40 * S, 40 * S, 760 * S, h - 40 * S], radius=40 * S, fill=CREAM)
    f_k = ImageFont.truetype(BOLD, 34 * S)
    f_big = ImageFont.truetype(BLACK, 112 * S)
    d.text((90 * S, 96 * S), kicker, font=f_k, fill=RED)
    y = 150 * S
    for line in lines:
        d.text((86 * S, y), line, font=f_big, fill=INK)
        y += 116 * S
    d.rounded_rectangle([90 * S, h - 170 * S, 330 * S, h - 86 * S], radius=42 * S, fill=RED)
    d.text((210 * S, h - 128 * S), level, font=ImageFont.truetype(BLACK, 46 * S), fill=CREAM, anchor="mm")
    return img.resize((1280, 720), Image.LANCZOS)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    video_frame(countryside(1920 * S, 790 * S), "The Wrong Train", "A2", "Part 2", "There are only green fields, and trees, and cows.",
                0.31, previous="There are no cars. There are no streets.").save(OUT / "sample-frame.png")
    thumbnail(countryside(1280 * S, 720 * S, train_x=0.63, cars=2), ["THE", "WRONG", "TRAIN"], "LEVEL A2", "SLOW ENGLISH STORY").save(OUT / "thumb-ep1.png")
    print("wrote", sorted(p.name for p in OUT.glob("*.png")))
