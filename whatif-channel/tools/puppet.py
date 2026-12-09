"""Cut-paper puppet characters with ink-drawn faces, moved like stop motion.

What makes them look hand-made:
  - every piece is an uneven scissor cut that never changes (fixed per character)
  - each piece shows a darker paper edge under it
  - the pose is held for two frames and nudged slightly each time, as if moved by hand
  - the ink lines of the face are redrawn a few times a second, so they breathe

Draw on a double-size layer (see paper.layer). Positions are in 1280x720 picture units; x, y are the feet.
"""
import math
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageChops

S = 2
FLOOR = 575
INK = (28, 27, 31)
WHITE = (252, 250, 244)

FACES = {  # brows: (inner end, outer end, lift); eyes: how open, or "arc" for a closed happy eye
    "neutral":    dict(brow=(0, 0, 0), eyes=1.0, pupil=5.5, mouth="smile"),
    "happy":      dict(brow=(0, 0, 4), eyes="arc", pupil=5.5, mouth="grin"),
    "shock":      dict(brow=(-2, 0, 13), eyes=1.3, pupil=4.0, mouth="o"),
    "worried":    dict(brow=(-8, 4, 3), eyes=1.05, pupil=5.0, mouth="frown"),
    "suspicious": dict(brow=(6, -2, -7), eyes=0.5, pupil=5.5, mouth="flat"),
    "guilty":     dict(brow=(-6, 3, 2), eyes=0.9, pupil=5.0, mouth="tight"),
    "smug":       dict(brow=(3, -3, 1), eyes=0.55, pupil=5.5, mouth="smirk"),
    "sad":        dict(brow=(-7, 5, 0), eyes=0.85, pupil=5.5, mouth="frown"),
}
TALK = ["open_m", "open_s", "open_l", "open_s", "flat", "open_m", "open_l", "flat"]


def shade(colour, k):
    return tuple(max(0, min(255, int(v * k))) for v in colour)


def rot(p, c, deg):
    a = math.radians(deg)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


def blob(cx, cy, rx, ry, rng, n=18, rough=0.035, a0=0, a1=360):
    """An uneven oval, or part of one, as a list of points."""
    full = a1 - a0 >= 360
    pts = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n if full else n - 1))
        k = 1 + rng.uniform(-rough, rough)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return pts


def cut(d, pts, fill, depth=True):
    """A piece of cut paper with its darker edge showing below and to the right."""
    pts = [(x * S, y * S) for x, y in pts]
    if depth:
        d.polygon([(x + 2.5 * S, y + 3.5 * S) for x, y in pts], fill=shade(fill, 0.68))
    d.polygon(pts, fill=fill)


def strip(d, a, b, w, fill):
    """A paper strip with round ends: arms, legs, neck."""
    for (ox, oy), colour in (((2.5, 3.5), shade(fill, 0.68)), ((0, 0), fill)):
        p0, p1 = ((a[0] + ox) * S, (a[1] + oy) * S), ((b[0] + ox) * S, (b[1] + oy) * S)
        d.line([p0, p1], fill=colour, width=int(w * S))
        r = w * S / 2
        for p in (p0, p1):
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=colour)


def stroke(d, pts, w, rng, colour=INK, wobble=0.7):
    """An ink line that is never quite the same twice."""
    pts = [((x + rng.uniform(-wobble, wobble)) * S, (y + rng.uniform(-wobble, wobble)) * S) for x, y in pts]
    d.line(pts, fill=colour, width=max(2, int(w * S)), joint="curve")
    r = w * S / 2
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=colour)


def arc_points(cx, cy, rx, ry, a0, a1, n=9):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]


def puppet(d, t, x, y=FLOOR, s=0.85, skin=(222, 170, 128), hair="short", hair_colour=(62, 46, 40), top=(226, 78, 58),
           legs=(58, 64, 84), shoes=(244, 240, 230), face="neutral", look=(0, 0), talk=False, tilt=0.0, lean=0.0,
           arms=((6, 4), (6, 4)), sleeves="short", detail=None, sweat=False, seed=1):
    f12 = int(t * 12)
    tq = f12 / 12                                    # the pose changes 12 times a second, not 24
    hold = random.Random(seed * 7919 + f12)          # a small placement error on every new pose
    fixed = random.Random(seed)                      # the scissor cuts never change
    boil = random.Random(seed * 31 + int(t * 6))     # ink is redrawn six times a second

    lean = lean + math.sin(tq * 1.3 + seed) * 1.1 + hold.uniform(-0.35, 0.35)
    tilt = tilt + math.sin(tq * 0.9 + seed * 2) * 1.6 + hold.uniform(-0.6, 0.6) + (math.sin(tq * 15) * 2.4 if talk else 0)
    breathe = math.sin(tq * 2.2 + seed) * 1.6
    lx, ly = look

    def P(px, py):
        return (x + px * s, y + py * s)

    hip = P(0, -150)

    def B(px, py):                                   # a point on the body, which leans from the hips
        return rot(P(px, py), hip, lean)

    neck = B(0, -262 - breathe)

    def Hd(px, py):                                  # a point on the head, which tilts from the neck
        return rot((neck[0] + px * s, neck[1] + py * s), neck, lean + tilt)

    def HD(pts):
        return [Hd(px, py) for px, py in pts]

    hc = (0, -66)                                    # centre of the head, measured from the neck

    # hair that sits behind the head
    if hair == "long":
        cut(d, HD(blob(0, -34, 70, 88, fixed, 20, 0.03)), hair_colour)

    # legs and shoes
    for sg in (-1, 1):
        foot = P(sg * 19, -9)
        strip(d, B(sg * 17, -148), foot, 21 * s, legs)
        cut(d, [(foot[0] + px * s, foot[1] + py * s) for px, py in blob(sg * 5 + lx * 3, 2, 25, 11, fixed, 12, 0.04)], shoes)
    cut(d, [B(px, py) for px, py in [(-45, -166), (45, -166), (41, -128), (-41, -128)]], legs)

    # body
    body = [(-40, -270), (-49, -258), (-51, -238), (-45, -150), (45, -150), (51, -238), (49, -258), (40, -270)]
    body = [(px + fixed.uniform(-1.4, 1.4), py + fixed.uniform(-1.4, 1.4) - (breathe if py < -200 else 0)) for px, py in body]
    cut(d, [B(px, py) for px, py in body], top)
    if detail == "hoodie":
        stroke(d, [B(-22, -196), B(-17, -176), B(17, -176), B(22, -196)], 2.6 * s, boil, shade(top, 0.62))
        for sg in (-1, 1):
            stroke(d, [B(sg * 7, -262), B(sg * 8, -232)], 2.4 * s, boil, WHITE)
    if detail == "tee":
        stroke(d, [B(-15, -267), B(0, -257), B(15, -267)], 2.6 * s, boil, shade(top, 0.62))
    if detail == "cardigan":
        cut(d, [B(-8, -270), B(8, -270), B(5, -150), B(-5, -150)], WHITE, depth=False)
        for py in (-240, -212, -184):
            d.ellipse([(B(0, py)[0] - 3 * s) * S, (B(0, py)[1] - 3 * s) * S, (B(0, py)[0] + 3 * s) * S, (B(0, py)[1] + 3 * s) * S],
                      fill=shade(top, 0.6))

    # neck, ears, head
    strip(d, B(0, -258), Hd(0, -16), 21 * s, shade(skin, 0.9))
    if detail == "tie":
        cut(d, [B(-20, -272), B(0, -254), B(20, -272), B(12, -276), B(-12, -276)], WHITE, depth=False)
        cut(d, [B(0, -258), B(8, -246), B(5, -196), B(0, -184), B(-5, -196), B(-8, -246)], INK, depth=False)
    for sg in (-1, 1):
        cut(d, HD(blob(sg * 56, -62, 8, 12, fixed, 8, 0.05)), shade(skin, 0.93), depth=False)
    cut(d, HD(blob(hc[0], hc[1], 56, 60, fixed, 20, 0.028)), skin)

    # hair on top
    cx, cy = hc
    if hair in ("short", "bun", "long"):
        outer = blob(cx, cy, 60, 64, fixed, 13, 0.03, 192, 348)
        teeth = 6 if hair != "long" else 2
        fringe = []
        for i in range(teeth * 2 + 1):
            fx = 54 - 108 * i / (teeth * 2)
            base = -98 + (14 if hair == "long" else 0) * (i / (teeth * 2))
            fringe.append((fx, base + (11 if i % 2 else 0) + fixed.uniform(-2, 2)))
        cut(d, HD(outer + fringe), hair_colour)
        if hair == "bun":
            cut(d, HD(blob(0, -138, 21, 19, fixed, 12, 0.06)), hair_colour)
    elif hair == "beanie":
        cut(d, HD(blob(0, -150, 12, 12, fixed, 10, 0.08)), shade(hair_colour, 1.25))
        cut(d, HD(blob(cx, cy, 62, 78, fixed, 13, 0.02, 188, 352) + [(60, -84), (-60, -84)]), hair_colour)
        cut(d, HD([(-62, -100), (62, -100), (61, -78), (-61, -78)]), shade(hair_colour, 1.25))
        for i in range(-4, 5):
            stroke(d, [Hd(i * 13, -97), Hd(i * 13, -81)], 1.6 * s, boil, shade(hair_colour, 0.8), 0.3)
    elif hair == "side":                              # thinning on top, fuller at the sides
        top_edge = blob(cx, cy, 58, 62, fixed, 13, 0.025, 196, 344)
        under = [(50, -92), (30, -108), (0, -114), (-30, -108), (-50, -92)]
        cut(d, HD(top_edge + [(px, py + fixed.uniform(-2, 2)) for px, py in under]), hair_colour)
        for sg in (-1, 1):
            cut(d, HD(blob(sg * 52, -74, 11, 20, fixed, 9, 0.06)), hair_colour, depth=False)
    elif hair == "curly":
        for i in range(10):
            a = math.radians(188 + 164 * i / 9)
            cut(d, HD(blob(cx + 54 * math.cos(a), cy + 56 * math.sin(a), 19, 19, fixed, 9, 0.08)), hair_colour)

    # face, drawn in ink
    f = FACES[face]
    blink = f12 % 41 in (0, 1) and f["eyes"] != "arc"
    inner, outer, lift = f["brow"]
    for sg in (-1, 1):
        ex, ey = sg * 21 + lx * 3.5, -72 + ly * 2.5
        c = Hd(ex, ey)
        if f["eyes"] == "arc":
            stroke(d, HD(arc_points(ex, ey + 3, 11, 9, 200, 340, 7)), 3.4 * s, boil)
        elif blink:
            stroke(d, [Hd(ex - 10, ey + 1), Hd(ex + 10, ey + 1)], 3.2 * s, boil)
        else:
            op = f["eyes"]
            rx, ry = 11.5 * s * (1.12 if op > 1.2 else 1), 13.5 * s * min(op, 1.3)
            d.ellipse([(c[0] - rx) * S, (c[1] - ry) * S, (c[0] + rx) * S, (c[1] + ry) * S], fill=WHITE, outline=INK,
                      width=int(2.6 * s * S))
            pr = f["pupil"] * s
            pc = Hd(ex + lx * 4.5, ey + ly * 3.5 + (2 if op < 0.7 else 0))
            d.ellipse([(pc[0] - pr) * S, (pc[1] - pr) * S, (pc[0] + pr) * S, (pc[1] + pr) * S], fill=INK)
            if op < 0.7:                              # a heavy lid
                stroke(d, [Hd(ex - 13, ey - 13.5 * op), Hd(ex + 13, ey - 13.5 * op)], 3.4 * s, boil)
        by = -99 - lift - (5 if blink else 0)
        stroke(d, [Hd(sg * 9 + lx * 2, by + inner), Hd(sg * 22 + lx * 2, by + (inner + outer) / 2 - 1.5),
                   Hd(sg * 35 + lx * 2, by + outer)], 4.2 * s, boil, shade(hair_colour, 0.75) if hair != "beanie" else INK)
    nx = lx * 5
    stroke(d, [Hd(nx + 1, -64), Hd(nx + 6 * (1 if lx >= 0 else -1), -52), Hd(nx - 1, -50)], 2.6 * s, boil, shade(skin, 0.62))

    mx, my = lx * 4, -33 + ly * 1.5
    mouth = TALK[(f12 // 1) % len(TALK)] if talk else f["mouth"]
    if mouth == "smile":
        stroke(d, HD(arc_points(mx, my - 6, 13, 8, 20, 160, 7)), 3.2 * s, boil)
    elif mouth == "grin":
        pts = HD(arc_points(mx, my - 7, 17, 15, 0, 180, 11))
        d.polygon([(px * S, py * S) for px, py in pts], fill=WHITE)
        stroke(d, pts + [pts[0]], 3.0 * s, boil)
    elif mouth == "flat":
        stroke(d, [Hd(mx - 11, my), Hd(mx + 11, my + 1)], 3.2 * s, boil)
    elif mouth == "tight":
        stroke(d, [Hd(mx - 7, my + 1), Hd(mx, my - 1), Hd(mx + 7, my + 1)], 3.2 * s, boil)
    elif mouth == "frown":
        stroke(d, HD(arc_points(mx, my + 6, 12, 7, 200, 340, 7)), 3.2 * s, boil)
    elif mouth == "smirk":
        stroke(d, [Hd(mx - 11, my + 2), Hd(mx + 3, my + 2), Hd(mx + 12, my - 5)], 3.2 * s, boil)
    elif mouth == "o":
        c = Hd(mx, my + 2)
        d.ellipse([(c[0] - 8 * s) * S, (c[1] - 10 * s) * S, (c[0] + 8 * s) * S, (c[1] + 10 * s) * S], fill=(70, 30, 34),
                  outline=INK, width=int(2.6 * s * S))
    else:                                             # talking shapes
        depth_ = {"open_s": 7, "open_m": 12, "open_l": 18}[mouth]
        pts = HD(arc_points(mx, my - 5, 13, depth_, 0, 180, 9))
        d.polygon([(px * S, py * S) for px, py in pts], fill=(70, 30, 34))
        stroke(d, pts + [pts[0]], 2.8 * s, boil)
    if sweat:
        cut(d, HD([(50, -112), (56, -98), (50, -92), (44, -98)]), (150, 190, 215), depth=False)

    # arms, in front of the body
    for sg, (a, b) in zip((-1, 1), arms):
        a += hold.uniform(-1.2, 1.2)
        b += hold.uniform(-1.5, 1.5)
        sh = B(sg * 47, -254 - breathe)
        d1 = (math.sin(math.radians(a)) * sg, math.cos(math.radians(a)))
        d2 = (math.sin(math.radians(a + b)) * sg, math.cos(math.radians(a + b)))
        el = (sh[0] + d1[0] * 52 * s, sh[1] + d1[1] * 52 * s)
        hand = (el[0] + d2[0] * 48 * s, el[1] + d2[1] * 48 * s)
        strip(d, el, hand, 18 * s, top if sleeves == "long" else skin)
        strip(d, sh, el, 22 * s, top)
        cut(d, [(hand[0] + px * s, hand[1] + py * s) for px, py in blob(0, 0, 13, 13, fixed, 10, 0.06)], skin)


@lru_cache(maxsize=None)
def grain(w, h):
    """Paper fibre, multiplied over the puppets so they are not flat colour."""
    rng = np.random.default_rng(11)
    fine = rng.normal(0, 7, (h, w))
    fibre = rng.normal(0, 1, (h, w // 6 + 1))
    fibre = np.repeat(fibre, 6, axis=1)[:, :w] * 4
    return Image.fromarray((244 + fine + fibre).clip(200, 255).astype(np.uint8)).convert("RGB")


def textured(cut_out):
    """Give a finished cut-out the paper grain. Takes and returns a picture with a clear background."""
    alpha = cut_out.getchannel("A")
    rgb = ImageChops.multiply(cut_out.convert("RGB"), grain(*cut_out.size))
    rgb.putalpha(alpha)
    return rgb
