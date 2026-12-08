"""Small animation kit for the "What If You..." channel.

Draws flat stick-figure characters (round black head, dot eyes, coloured top), simple
rooms, captions and counters, and writes the frames straight into ffmpeg. Everything is
drawn with code, so every picture is original.

A video is a list of shots. Each shot has a length in seconds, a background, a camera
move, a function that returns the characters at time t, and caption lines.
"""
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, S, FPS = 1280, 720, 2, 24
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
INK = (22, 22, 28)
FLOOR = 575  # where feet stand, in 720-high picture units


def font(size):
    return ImageFont.truetype(FONT, int(size))


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def limb(d, a, b, width, colour):
    d.line([a, b], fill=colour, width=int(width))
    r = width / 2
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=colour)


def character(d, t, x, y=FLOOR, s=1.0, top=(240, 190, 40), hair=None, hair_colour=(120, 70, 40), look=(0, 0),
              eyes="open", mouth="smile", arms=(8, 8), talk=False, walk=0.0, number=None, flash=0.0, phase=0.0,
              tie=None, blush=False, sweat=False):
    """One character. x, y are the feet; sizes are in 720-high units and scaled by S here."""
    k = s * S
    bob = math.sin(t * 3.1 + phase) * 2.0 + (math.sin(t * 19) * 2.5 if talk else 0)
    X, Y = x * S, (y + bob * 0.4) * S

    def P(dx, dy):
        return (X + dx * k, Y + dy * k)

    hx, hy = P(look[0] * 4, -250 + bob)
    R = 62 * k
    if hair == "long":  # drawn behind the head
        d.ellipse([hx - R * 1.18, hy - R * 1.05, hx + R * 1.18, hy + R * 1.75], fill=hair_colour)
    # legs
    swing = math.sin(walk * math.pi * 2) * 26
    for side in (-1, 1):
        foot = P(side * 22 + side * swing, 0)
        limb(d, P(side * 18, -100), foot, 16 * k, INK)
        d.ellipse([foot[0] - 20 * k, foot[1] - 9 * k, foot[0] + 20 * k, foot[1] + 9 * k], fill=(245, 245, 245))
    # torso
    d.rounded_rectangle([*P(-46, -202), *P(46, -92)], radius=30 * k, fill=top)
    dark = tuple(int(c * 0.82) for c in top)
    d.rounded_rectangle([*P(-46, -112), *P(46, -92)], radius=10 * k, fill=dark)
    if tie:
        d.polygon([P(-9, -196), P(9, -196), P(13, -130), P(0, -116), P(-13, -130)], fill=tie)
    # arms: angle 0 hangs down, 90 points sideways, 180 straight up
    for side, ang in ((-1, arms[0]), (1, arms[1])):
        a = math.radians(ang + (math.sin(t * 9 + side) * 6 if talk else 0))
        sh = P(side * 44, -184)
        el = (sh[0] + side * math.sin(a) * 52 * k, sh[1] + math.cos(a) * 52 * k)
        hand = (sh[0] + side * math.sin(a) * 98 * k, sh[1] + math.cos(a) * 98 * k)
        limb(d, sh, el, 24 * k, top)
        limb(d, el, hand, 14 * k, INK)
        d.ellipse([hand[0] - 12 * k, hand[1] - 12 * k, hand[0] + 12 * k, hand[1] + 12 * k], fill=INK)
    # head
    d.ellipse([hx - R, hy - R, hx + R, hy + R], fill=INK)
    if hair == "spiky":
        for i in range(-3, 4):
            cx = hx + i * R * 0.27
            d.polygon([(cx - R * 0.2, hy - R * 0.72), (cx + i * R * 0.06, hy - R * (1.38 - abs(i) * 0.08)), (cx + R * 0.2, hy - R * 0.72)], fill=hair_colour)
    elif hair == "cap":
        d.pieslice([hx - R * 1.03, hy - R * 1.08, hx + R * 1.03, hy + R * 0.9], 180, 360, fill=hair_colour)
        d.rounded_rectangle([hx - R * 0.2, hy - R * 0.2, hx + R * 1.5, hy - R * 0.02], radius=6 * k, fill=tuple(int(c * 0.8) for c in hair_colour))
    elif hair == "beanie":
        d.pieslice([hx - R * 1.05, hy - R * 1.15, hx + R * 1.05, hy + R * 0.7], 180, 360, fill=hair_colour)
        d.rounded_rectangle([hx - R * 1.08, hy - R * 0.36, hx + R * 1.08, hy - R * 0.12], radius=8 * k, fill=tuple(int(c * 0.8) for c in hair_colour))
        d.ellipse([hx - R * 0.2, hy - R * 1.4, hx + R * 0.2, hy - R * 1.0], fill=hair_colour)
    elif hair == "bun":
        d.ellipse([hx - R * 0.42, hy - R * 1.55, hx + R * 0.42, hy - R * 0.75], fill=hair_colour)
        d.pieslice([hx - R * 1.04, hy - R * 1.06, hx + R * 1.04, hy + R * 0.5], 180, 360, fill=hair_colour)
    elif hair == "long":
        d.pieslice([hx - R * 1.06, hy - R * 1.08, hx + R * 1.06, hy + R * 0.55], 180, 360, fill=hair_colour)
    elif hair == "side":
        d.pieslice([hx - R * 1.04, hy - R * 1.08, hx + R * 1.04, hy + R * 0.2], 190, 350, fill=hair_colour)
    # face
    ex, ey = look[0] * 9 * k, look[1] * 7 * k
    blink = eyes == "blink" or (eyes in ("open", "wide") and (t + phase * 1.7) % 3.4 < 0.12)
    for side in (-1, 1):
        cx, cy = hx + side * 24 * k + ex, hy - 6 * k + ey
        if blink:
            d.line([(cx - 11 * k, cy), (cx + 11 * k, cy)], fill="white", width=int(5 * k))
        elif eyes == "happy":
            d.arc([cx - 12 * k, cy - 10 * k, cx + 12 * k, cy + 14 * k], 190, 350, fill="white", width=int(6 * k))
        elif eyes == "squint":
            d.ellipse([cx - 11 * k, cy - 5 * k, cx + 11 * k, cy + 5 * k], fill="white")
        else:
            w, h = (13, 17) if eyes == "wide" else (9.5, 13.5)
            d.ellipse([cx - w * k, cy - h * k, cx + w * k, cy + h * k], fill="white")
            if eyes == "wide":
                d.ellipse([cx - 4 * k + ex * 0.3, cy - 4 * k, cx + 4 * k + ex * 0.3, cy + 4 * k], fill=INK)
    mx, my = hx + ex * 0.7, hy + 28 * k + ey * 0.5
    opening = talk and (t * 7.5) % 1 < 0.55
    if opening or mouth == "open":
        d.ellipse([mx - 9 * k, my - 7 * k, mx + 9 * k, my + 9 * k], fill="white")
    elif mouth == "o":
        d.ellipse([mx - 6 * k, my - 6 * k, mx + 6 * k, my + 6 * k], fill="white")
    elif mouth == "flat":
        d.line([(mx - 10 * k, my), (mx + 10 * k, my)], fill="white", width=int(5 * k))
    elif mouth == "frown":
        d.arc([mx - 12 * k, my - 2 * k, mx + 12 * k, my + 16 * k], 200, 340, fill="white", width=int(5 * k))
    else:
        d.arc([mx - 13 * k, my - 12 * k, mx + 13 * k, my + 8 * k], 20, 160, fill="white", width=int(5 * k))
    if blush:
        for side in (-1, 1):
            d.ellipse([hx + side * 40 * k - 9 * k, hy + 12 * k, hx + side * 40 * k + 9 * k, hy + 22 * k], fill=(235, 90, 110))
    if sweat:
        sx, sy = hx + R * 0.9, hy - R * 0.5 + (t * 60 % 30) * k
        d.polygon([(sx, sy - 14 * k), (sx - 8 * k, sy + 4 * k), (sx + 8 * k, sy + 4 * k)], fill=(120, 200, 255))
        d.ellipse([sx - 8 * k, sy - 4 * k, sx + 8 * k, sy + 12 * k], fill=(120, 200, 255))
    if number is not None:
        badge(d, hx / S, (hy - R) / S - 44 * s, str(number), s * (1 + 0.45 * flash),
              (60, 170, 90) if number == 0 else (230, 60, 60) if flash > 0.05 else (255, 255, 255),
              "white" if (number == 0 or flash > 0.05) else INK)


def badge(d, x, y, label, s=1.0, fill=(255, 255, 255), ink=INK):
    f = font(44 * s * S)
    w = d.textlength(label, font=f) + 44 * s * S
    h = 62 * s * S
    X, Y = x * S, y * S
    d.rounded_rectangle([X - w / 2 - 5 * S, Y - h / 2 - 5 * S, X + w / 2 + 5 * S, Y + h / 2 + 5 * S], radius=h / 2 + 5 * S, fill=INK)
    d.rounded_rectangle([X - w / 2, Y - h / 2, X + w / 2, Y + h / 2], radius=h / 2, fill=fill)
    d.text((X, Y), label, font=f, fill=ink, anchor="mm")
    d.polygon([(X - 12 * s * S, Y + h / 2 + 3 * S), (X + 12 * s * S, Y + h / 2 + 3 * S), (X, Y + h / 2 + 20 * s * S)], fill=INK)


def box(d, x0, y0, x1, y1, fill, radius=0, outline=None, width=0):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=radius * S, fill=fill, outline=outline, width=int(width * S))


def room(wall, floor, skirting=None):
    img = Image.new("RGB", (W * S, H * S), wall)
    d = ImageDraw.Draw(img)
    box(d, 0, FLOOR - 25, W, H, floor)
    box(d, 0, FLOOR - 33, W, FLOOR - 25, skirting or tuple(int(c * 0.85) for c in wall))
    return img, d


def window(d, x, y, w, h, sky=(150, 205, 245), sun=True):
    box(d, x - 8, y - 8, x + w + 8, y + h + 8, (250, 250, 245), 6)
    box(d, x, y, x + w, y + h, sky, 2)
    if sun:
        d.ellipse([(x + w * 0.62) * S, (y + h * 0.18) * S, (x + w * 0.62 + 46) * S, (y + h * 0.18 + 46) * S], fill=(255, 225, 120))
    box(d, x + w / 2 - 3, y, x + w / 2 + 3, y + h, (250, 250, 245))
    box(d, x, y + h / 2 - 3, x + w, y + h / 2 + 3, (250, 250, 245))


def caption(img, text, u):
    """Caption near the bottom; words turn yellow as they are spoken (u runs 0 to 1 through the line)."""
    d = ImageDraw.Draw(img)
    f = font(44)
    words = text.split()
    lines, cur = [], []
    for w in words:
        if d.textlength(" ".join(cur + [w]), font=f) > W - 220:
            lines.append(cur)
            cur = []
        cur.append(w)
    lines.append(cur)
    said = int(u * len(words) * 1.15) + 1
    n = 0
    y = H - 58 - (len(lines) - 1) * 54
    for line in lines:
        x = (W - d.textlength(" ".join(line), font=f)) / 2
        for w in line:
            d.text((x, y), w, font=f, fill=(255, 221, 60) if n < said else "white", stroke_width=6, stroke_fill=INK)
            x += d.textlength(w + " ", font=f)
            n += 1
        y += 54


def render(shots, out, hud=None):
    """Draw every frame and pipe it to ffmpeg."""
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", out],
                          stdin=subprocess.PIPE)
    for shot in shots:
        base = shot["bg"]()
        frames = int(shot["dur"] * FPS)
        for i in range(frames):
            t = i / FPS
            img = base.copy()
            d = ImageDraw.Draw(img)
            if "extra" in shot:
                shot["extra"](d, t)
            for c in sorted(shot["chars"](t), key=lambda c: c.get("y", FLOOR)):
                character(d, t, **c)
            z0, x0, y0, z1, x1, y1 = shot.get("cam", (1, W / 2, H / 2, 1.06, W / 2, H / 2))
            u = ease(t / shot["dur"])
            z, cx, cy = z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            cw, ch = W * S / z, H * S / z
            left = min(max(cx * S - cw / 2, 0), W * S - cw)
            top = min(max(cy * S - ch / 2, 0), H * S - ch)
            img = img.resize((W, H), Image.LANCZOS, box=(left, top, left + cw, top + ch))
            if "over" in shot:
                shot["over"](img, t)
            for start, end, text in shot.get("caps", []):
                if start <= t < end:
                    caption(img, text, (t - start) / (end - start))
            if hud:
                hud(img, shot, t)
            ff.stdin.write(img.tobytes())
    ff.stdin.close()
    ff.wait()
