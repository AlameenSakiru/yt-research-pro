"""Paper-look test: three scenes from episode 1. Run from this folder: python3 test_clip_paper.py"""
from pathlib import Path

from PIL import ImageDraw

import paper as p
import stick

F = stick.FLOOR
YOU = dict(top=p.ACCENT, hair="spiky", hair_colour=(96, 66, 48))
SAM = dict(top=(128, 158, 136), hair="beanie", hair_colour=(70, 82, 104))
BOSS = dict(top=(118, 126, 140), hair="side", hair_colour=(176, 172, 164), tie=p.INK)


def box(d, x0, y0, x1, y1, fill=None, w=5, r=0):
    d.rounded_rectangle([x0 * 2, y0 * 2, x1 * 2, y1 * 2], radius=r * 2, fill=fill, outline=p.INK, width=w * 2)


def line(d, pts, w=5, colour=p.INK):
    d.line([(x * 2, y * 2) for x, y in pts], fill=colour, width=w * 2, joint="curve")


def floor(d):
    line(d, [(0, F + 8), (p.W, F + 8)], 5)


def clock(d, x, y, hour_dx, hour_dy):
    d.ellipse([(x - 44) * 2, (y - 44) * 2, (x + 44) * 2, (y + 44) * 2], fill=p.WHITE, outline=p.INK, width=10)
    line(d, [(x, y), (x, y - 32)], 4)
    line(d, [(x, y), (x + hour_dx, y + hour_dy)], 6)


def window(d, x, y, w, h):
    box(d, x, y, x + w, y + h, p.WHITE, 5, 6)
    line(d, [(x + w / 2, y), (x + w / 2, y + h)], 4)
    line(d, [(x, y + h / 2), (x + w, y + h / 2)], 4)
    d.ellipse([(x + w * 0.62) * 2, (y + h * 0.14) * 2, (x + w * 0.62 + 46) * 2, (y + h * 0.14 + 46) * 2],
              outline=p.ACCENT, width=10)


def kitchen(d):
    floor(d)
    window(d, 900, 84, 230, 170)
    box(d, 800, 420, 1240, F + 8, p.TONE, 5, 4)                    # counter
    line(d, [(800, 470), (1240, 470)], 4)
    box(d, 850, 352, 960, 420, p.WHITE, 5, 14)                     # toaster
    line(d, [(876, 352), (876, 332), (902, 332), (902, 352)], 4)
    line(d, [(910, 352), (910, 332), (936, 332), (936, 352)], 4)
    box(d, 1050, 384, 1170, 420, p.WHITE, 5, 6)                    # the empty leftovers box
    line(d, [(1042, 384), (1178, 384)], 5)


def office(d):
    floor(d)
    clock(d, 1180, 170, -26, 0)                                    # nine o'clock
    box(d, 900, 430, 1250, 452, p.TONE, 5, 3)                      # desk
    line(d, [(930, 452), (930, F + 8)], 5)
    line(d, [(1220, 452), (1220, F + 8)], 5)
    box(d, 1010, 300, 1190, 410, p.WHITE, 5, 8)                    # monitor
    line(d, [(1100, 410), (1100, 430)], 6)
    box(d, 130, 250, 330, 380, p.WHITE, 5, 2)                      # poster
    f = p.font("type", 44)
    d.text((230 * 2, 300 * 2), "TEAM", font=f, fill=p.INK, anchor="mm")
    d.text((230 * 2, 342 * 2), "WORK", font=f, fill=p.ACCENT, anchor="mm")


MIRROR = (640, 120, 1010, 470)


def bathroom(d):
    floor(d)
    x0, y0, x1, y1 = MIRROR
    box(d, x0 - 10, y0 - 10, x1 + 10, y1 + 10, p.WHITE, 6, 18)     # mirror
    box(d, 700, 505, 950, 540, p.TONE, 5, 10)                      # sink
    line(d, [(825, 540), (825, F + 8)], 6)
    line(d, [(825, 505), (825, 480), (850, 480)], 5)
    for y in (240, 300, 360):                                      # wall tiles
        line(d, [(120, y), (300, y)], 3, p.TONE)
    for x in (120, 180, 240, 300):
        line(d, [(x, 240), (x, 360)], 3, p.TONE)


def typed(img, t, label, lines):
    """lines: (start, end, text). One caption card, top left."""
    for start, end, text in lines:
        if start <= t < end:
            p.card(img, 112, 34, 470, 150, label, text, (t - start) / min(len(text) / 30, end - start - 0.3))


def shot_kitchen():
    def chars(t):
        talking = 3.8 <= t < 6.3
        return [dict(x=330, look=(1, 0), eyes="wide" if t > 1.5 else "open", mouth="flat" if t > 1.5 else "smile", **YOU),
                dict(x=650, look=(-1, 0), eyes="happy", mouth="open" if talking else "smile", talk=talking,
                     arms=(60, 20) if talking else (8, 8), phase=1.3, **SAM)]

    def ink(d, t):
        p.arrow(d, (1150, 330), (1118, 374), bend=-6, t=t, start=7.0)

    def over(img, t):
        if t >= 1.2:
            p.tiles(img, 650, F - 345, "3" if t < 6.4 else "4", t, changed_at=1.2 if t < 6.4 else 6.4, seed=1)
        p.note(img, 720, 150, "+1", t, 6.5, angle=8, size=64, colour=p.ACCENT)
        p.note(img, 960, 262, "he ate them.", t, 7.2, angle=-4)
        typed(img, t, "DAY 1  7:42 AM", [(0.3, 3.6, "You wake up on a normal Tuesday."),
                                         (3.8, 8.5, "“I definitely did not eat your leftovers.”")])

    return dict(dur=8.5, scene=kitchen, chars=chars, ink=ink, over=over)


def shot_office():
    def chars(t):
        talking = 3.4 <= t < 5.6
        return [dict(x=560, look=(1, 0), eyes="wide", mouth="flat", **YOU),
                dict(x=800, look=(-1, 0), eyes="happy", mouth="open" if talking else "smile", talk=talking,
                     arms=(100, 100) if talking else (10, 10), phase=0.7, **BOSS)]

    def ink(d, t):
        p.arrow(d, (1090, 84), (1150, 122), bend=14, t=t, start=1.4)

    def over(img, t):
        p.tiles(img, 800, F - 345, "214" if t < 5.8 else "215", t, changed_at=0.0 if t < 5.8 else 5.8, seed=2)
        p.note(img, 930, 40, "nine a.m.!", t, 1.6, angle=-4)
        p.note(img, 910, 168, "+1", t, 5.9, angle=8, size=64, colour=p.ACCENT)
        typed(img, t, "DAY 1  9:00 AM", [(0.3, 3.2, "Your boss. It is nine in the morning."),
                                         (3.4, 7.5, "“We're like a family here.”")])

    return dict(dur=7.5, scene=office, chars=chars, ink=ink, over=over)


def shot_bathroom():
    def chars(t):
        return [dict(x=420, look=(1, 0), eyes="wide", mouth="o" if t > 1.6 else "flat", sweat=t > 3.4, **YOU)]

    def under(img, t):
        """Your reflection, cut to the mirror."""
        sheet, d = p.layer()
        stick.character(d, t, x=825, y=F + 40, s=1.05, look=(-1, 0), eyes="wide", mouth="o" if t > 1.6 else "flat",
                        phase=0.0, **YOU)
        sheet = p.down(sheet).crop(MIRROR)
        img.paste(sheet, MIRROR[:2], sheet)

    def over(img, t):
        if t >= 1.6:
            p.tiles(img, 825, 262, "41", t, changed_at=1.6, size=70, seed=3)
        p.note(img, 1040, 250, "oops.", t, 4.2, angle=-8, size=58)
        typed(img, t, "DAY 1  9:06 AM", [(0.3, 3.0, "So you check your own."),
                                         (3.3, 7.0, "You have been awake for two hours.")])

    return dict(dur=7.0, scene=bathroom, chars=chars, under=under, over=over)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "samples" / "test-clip-paper.mp4"
    shots = [shot_kitchen(), shot_office(), shot_bathroom()]
    p.render(shots, str(out))
    print("wrote", out, f"({sum(s['dur'] for s in shots):.0f} seconds)")
