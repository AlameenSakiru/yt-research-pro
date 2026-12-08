"""Test clip: the first minute of "What If You Could See How Many Lies Everyone Told Today?"

Run:  python3 whatif-channel/tools/test_clip.py     (writes whatif-channel/samples/test-clip.mp4)
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw

from stick import FLOOR, H, INK, S, W, badge, box, ease, font, render, room, window

OUT = Path(__file__).resolve().parent.parent / "samples" / "test-clip.mp4"
YOU = dict(top=(247, 196, 50), hair="spiky", hair_colour=(120, 72, 44))
SAM = dict(top=(70, 170, 120), hair="beanie", hair_colour=(220, 90, 70))
BOSS = dict(top=(110, 120, 140), hair="side", hair_colour=(190, 190, 195), tie=(200, 50, 50))
MAYA = dict(top=(240, 120, 160), hair="long", hair_colour=(235, 130, 50))


def tick(t, at, before, after):
    """A counter that jumps at one moment and flashes red for half a second."""
    return dict(number=before if t < at else after, flash=max(0.0, 1 - (t - at) / 0.5) if t >= at else 0.0)


def bg_title():
    img = Image.new("RGB", (W * S, H * S), (52, 38, 110))
    d = ImageDraw.Draw(img)
    for i in range(14):
        a = i * math.pi / 7
        d.polygon([(W * S * 0.78, H * S * 0.55), (W * S * 0.78 + math.cos(a) * 3000, H * S * 0.55 + math.sin(a) * 3000),
                   (W * S * 0.78 + math.cos(a + 0.22) * 3000, H * S * 0.55 + math.sin(a + 0.22) * 3000)], fill=(64, 48, 132))
    box(d, 0, FLOOR - 10, W, H, (40, 28, 90))
    return img


def over_title(img, t):
    d = ImageDraw.Draw(img)
    u = ease(t / 0.5)
    d.text((70, 110 - (1 - u) * 60), "WHAT IF", font=font(150), fill=(255, 221, 60), stroke_width=10, stroke_fill=INK)
    for i, line in enumerate(["you could see how many", "LIES everyone told today?"]):
        if t > 0.5 + i * 0.35:
            d.text((74, 290 + i * 78), line, font=font(62), fill="white", stroke_width=7, stroke_fill=INK)


def bg_bedroom():
    img, d = room((168, 200, 232), (196, 150, 104))
    window(d, 150, 130, 230, 210)
    box(d, 520, 150, 660, 330, (250, 240, 215), 6)                     # poster
    d.ellipse([560 * S, 190 * S, 620 * S, 250 * S], fill=(240, 120, 90))
    box(d, 30, 430, 330, 560, (120, 90, 160), 16)                       # bed
    box(d, 20, 400, 60, 560, (90, 66, 124), 10)
    box(d, 70, 410, 170, 455, (250, 250, 250), 18)                      # pillow
    box(d, 1010, 140, 1200, 550, (232, 222, 205), 6)                    # door
    d.ellipse([1030 * S, 345 * S, 1050 * S, 365 * S], fill=(200, 160, 60))
    return img


def bg_kitchen():
    img, d = room((250, 236, 205), (214, 196, 170))
    box(d, 0, 110, 620, 250, (238, 150, 84), 8)                         # wall cupboards
    for x in (20, 220, 420):
        box(d, x, 126, x + 180, 236, (246, 170, 104), 6)
    box(d, 0, 420, 700, 550, (238, 150, 84), 4)                         # counter
    box(d, 0, 404, 710, 424, (250, 250, 245), 4)
    box(d, 120, 350, 220, 404, (200, 205, 215), 10)                     # toaster
    box(d, 1020, 150, 1230, 550, (225, 232, 238), 14)                   # fridge
    box(d, 1040, 300, 1052, 380, (170, 180, 190), 4)
    window(d, 740, 130, 200, 180)
    return img


def smoke(d, t):
    for i in range(4):
        u = (t * 0.5 + i * 0.25) % 1
        r = (10 + u * 26) * S
        x, y = (170 + math.sin(u * 6 + i) * 14) * S, (350 - u * 150) * S
        g = int(150 + u * 90)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, g))


def bg_bus():
    img, d = room((206, 214, 224), (96, 104, 122))
    box(d, 0, 110, W, 150, (250, 205, 60), 0)                            # hand rail
    for x in range(40, W, 310):
        box(d, x, 190, x + 250, 400, (150, 205, 245), 18)
        box(d, x + 20, 430, x + 230, 550, (64, 96, 170), 14)             # seat backs
    return img


def passing(d, t):
    for i in range(7):
        x = ((i * 260 - t * 420) % (W + 400)) - 200
        h = 60 + (i * 53) % 90
        for wx in range(40, W, 310):                                     # only draw inside the windows
            lo, hi = max(x, wx), min(x + 120, wx + 250)
            if hi > lo:
                box(d, lo, 400 - h, hi, 400, (120, 150, 190))


def bg_office():
    img, d = room((232, 234, 240), (150, 160, 178))
    window(d, 60, 120, 300, 200)
    d.ellipse([420 * S, 110 * S, 520 * S, 210 * S], fill="white", outline=INK, width=6 * S)   # clock at nine
    d.line([(470 * S, 160 * S), (438 * S, 160 * S)], fill=INK, width=7 * S)
    d.line([(470 * S, 160 * S), (470 * S, 122 * S)], fill=INK, width=5 * S)
    box(d, 880, 430, 1240, 448, (190, 150, 110), 4)                      # desk
    box(d, 900, 448, 916, 550, (160, 124, 90))
    box(d, 1204, 448, 1220, 550, (160, 124, 90))
    box(d, 980, 330, 1130, 420, (40, 44, 56), 8)                         # monitor
    box(d, 990, 340, 1120, 410, (110, 190, 240), 4)
    box(d, 1045, 420, 1065, 432, (40, 44, 56))
    box(d, 760, 470, 820, 550, (200, 120, 80), 8)                        # plant pot
    for a in (-0.7, -0.2, 0.3, 0.8):
        d.ellipse([(790 + math.sin(a) * 60 - 22) * S, (440 - math.cos(a) * 70 - 34) * S,
                   (790 + math.sin(a) * 60 + 22) * S, (440 - math.cos(a) * 70 + 34) * S], fill=(80, 170, 110))
    return img


def bg_bathroom():
    img, d = room((190, 226, 222), (232, 236, 238))
    for x in range(0, W, 80):
        d.line([(x * S, 0), (x * S, (FLOOR - 33) * S)], fill=(176, 214, 210), width=3 * S)
    for y in range(0, FLOOR - 33, 80):
        d.line([(0, y * S), (W * S, y * S)], fill=(176, 214, 210), width=3 * S)
    box(d, 380, 60, 900, 520, (250, 250, 250), 30)                       # mirror frame
    box(d, 400, 80, 880, 500, (214, 238, 246), 22)
    d.polygon([(430 * S, 480 * S), (560 * S, 100 * S), (620 * S, 100 * S), (490 * S, 480 * S)], fill=(228, 245, 250))
    box(d, 330, 520, 950, 560, (250, 250, 250), 10)                      # basin shelf
    return img


def hud(img, shot, t):
    if shot.get("day"):
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([34, 30, 220, 92], radius=31, fill=INK)
        d.text((127, 61), shot["day"], font=font(38), fill=(255, 221, 60), anchor="mm")


def walk_in(t, start, end, x0, x1):
    u = ease((t - start) / (end - start))
    return dict(x=x0 + (x1 - x0) * u, walk=(t * 2.2) if 0 < u < 1 else 0.0)


SHOTS = [
    dict(dur=3.6, bg=bg_title, over=over_title, cam=(1, 640, 360, 1.05, 640, 360),
         chars=lambda t: [dict(x=1010, s=1.25, y=FLOOR + 40, eyes="wide", mouth="o", arms=(20, 150), **YOU)],
         extra=lambda d, t: badge(d, 1010, 150 + math.sin(t * 4) * 6, "?", 1.5, (255, 221, 60))),
    dict(dur=7.2, bg=bg_bedroom, day="DAY 1", cam=(1, 640, 360, 1.14, 760, 330),
         chars=lambda t: [
             dict(x=440, eyes="happy" if t < 2.4 else "wide", mouth="smile" if t < 4 else "o",
                  arms=(165, 165) if t < 2.2 else (8, 8), look=(0, 0) if t < 3.2 else (1, 0), **YOU),
             dict(number=3, look=(-1, 0), phase=1.3, arms=(8, 60), **walk_in(t, 2.6, 4.6, 1400, 880), **SAM)],
         caps=[(0.3, 3.0, "You wake up on a normal Tuesday."),
               (3.3, 7.0, "Except there is a number floating over your flatmate's head.")]),
    dict(dur=8.6, bg=bg_kitchen, extra=smoke, day="DAY 1", cam=(1, 640, 360, 1.32, 840, 300),
         chars=lambda t: [
             dict(x=430, eyes="open" if t < 4.3 else "wide", mouth="flat" if t < 4.3 else "o", look=(1, -0.3), **YOU),
             dict(x=840, talk=0.5 < t < 4.1, arms=(8, 120) if t < 4.1 else (8, 8), look=(-1, 0), eyes="happy" if t < 4.1 else "open",
                  phase=1.3, sweat=t > 4.6, **tick(t, 4.3, 3, 4), **SAM)],
         caps=[(0.4, 4.2, "\"Morning! I definitely did not eat your leftovers.\""),
               (4.8, 8.3, "The number goes up. Right as he says it.")]),
    dict(dur=9.0, bg=bg_bus, extra=passing, day="DAY 1", cam=(1, 640, 360, 1.25, 860, 310),
         chars=lambda t: [
             dict(x=150, number=2, top=(150, 110, 200), hair="bun", hair_colour=(70, 50, 40), phase=0.4, arms=(8, 170), look=(1, 0)),
             dict(x=380, number=7, top=(230, 110, 80), hair="cap", hair_colour=(40, 90, 170), phase=2.1, arms=(170, 8), eyes="squint"),
             dict(x=610, number=0, top=(90, 160, 220), hair="long", hair_colour=(60, 40, 30), phase=3.0, arms=(8, 8), eyes="happy"),
             dict(x=860, top=(70, 80, 100), hair="side", hair_colour=(50, 40, 40), phase=0.9, talk=3.5 < t < 6.1,
                  arms=(8, 172), look=(1, 0), **tick(t, 6.3, 11, 12)),
             dict(x=1120, eyes="wide", mouth="flat", look=(-1, -0.3), arms=(170, 8), **YOU)],
         caps=[(0.3, 3.2, "On the bus, everybody has one."),
               (3.5, 6.2, "A man on his phone says, \"I'm five minutes away.\""),
               (6.5, 8.7, "Twelve.")]),
    dict(dur=10.0, bg=bg_office, day="DAY 1", cam=(1, 640, 360, 1.3, 640, 300),
         chars=lambda t: [
             dict(x=380, eyes="wide", mouth="flat", look=(1, -0.4), **YOU),
             dict(x=640, s=1.08, talk=6.4 < t < 8.3, arms=(8, 8) if t < 6.4 else (110, 110), look=(-1, 0), eyes="happy",
                  phase=2.2, **tick(t, 8.5, 214, 215), **BOSS)],
         caps=[(0.3, 2.6, "Then you get to work."),
               (2.9, 6.2, "Your boss is on two hundred and fourteen. It is nine in the morning."),
               (6.4, 9.7, "\"We're like a family here,\" he says.")]),
    dict(dur=8.0, bg=bg_office, day="DAY 1", cam=(1, 640, 360, 1.3, 640, 300),
         chars=lambda t: [
             dict(x=360, eyes="wide", mouth="o", look=(1, -0.3), **YOU),
             dict(x=660, number=0, arms=(8, 150 + math.sin(t * 9) * 22), eyes="happy", look=(-1, 0), phase=1.1, blush=True, **MAYA)],
         caps=[(0.3, 3.4, "And then there's Maya from accounts. Zero."),
               (3.7, 7.7, "Nobody gets to lunchtime on zero.")]),
    dict(dur=8.6, bg=bg_bathroom, day="DAY 1", cam=(1, 640, 360, 1.38, 640, 250),
         chars=lambda t: [dict(x=640, s=1.1, eyes="open" if t < 3.3 else "wide", mouth="flat" if t < 3.3 else "o",
                               look=(0, -0.6), sweat=t > 3.6, **(tick(t, 3.3, 41, 41) if t >= 3.3 else {}), **YOU)],
         caps=[(0.3, 3.0, "You run to the bathroom mirror to check your own."),
               (3.5, 5.2, "Forty-one."),
               (5.5, 8.3, "You have only been awake for two hours.")]),
]

if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    render(SHOTS, str(OUT), hud)
    print("wrote", OUT, f"({sum(s['dur'] for s in SHOTS):.0f} seconds)")
