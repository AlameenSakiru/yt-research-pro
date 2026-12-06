"""Version 2 of the episode pictures: a detailed vector illustration rendered in a browser.

The scene is built as SVG (gradients, soft blur, texture), then photographed with
Chromium, so every picture is original artwork made for this channel.

Run from the repository root:

    python3 english-channel/tools/scene_v2.py

Outputs english-channel/brand/sample-frame-v2.png and thumb-ep1-v2.png.
"""
import math
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "brand"
BUILD = ROOT / "build"
W, H = 1920, 1080


def cloud(cx, cy, s, light="#f4f1ec", shade="#c3ccd6", opacity=0.96):
    """A soft cloud: darker underside ellipses, then lighter puffs on top."""
    puffs = [(-150, 18, 120, 46), (-60, -22, 110, 64), (40, -34, 120, 72), (140, -6, 110, 54), (0, 20, 190, 50)]
    out = [f'<g opacity="{opacity}" filter="url(#soft)">']
    for dx, dy, rx, ry in puffs:
        out.append(f'<ellipse cx="{cx + dx * s}" cy="{cy + (dy + 16) * s}" rx="{rx * s}" ry="{ry * s}" fill="{shade}"/>')
    for dx, dy, rx, ry in puffs:
        out.append(f'<ellipse cx="{cx + dx * s}" cy="{cy + dy * s}" rx="{rx * s}" ry="{ry * s}" fill="{light}"/>')
    out.append("</g>")
    return "".join(out)


def ridge(y0, amp, seed, step=40, x0=-40, x1=W + 40):
    """A smooth rolling skyline as an SVG path that closes along the bottom."""
    rnd = random.Random(seed)
    ph = [rnd.random() * 6.28 for _ in range(3)]
    pts = []
    for x in range(x0, x1 + step, step):
        t = x / W
        y = y0 - amp * (0.55 * math.sin(t * 3.1 + ph[0]) + 0.3 * math.sin(t * 7.3 + ph[1]) + 0.15 * math.sin(t * 13 + ph[2]))
        pts.append((x, y))
    d = f"M{pts[0][0]},{pts[0][1]:.1f} " + " ".join(f"L{x},{y:.1f}" for x, y in pts[1:])
    return d + f" L{x1},{H} L{x0},{H} Z", pts


def y_on(pts, x):
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / (xb - xa)
    return pts[-1][1]


def tree(x, y, s, rnd):
    tone = rnd.choice(["#3f7a52", "#4a8a5a", "#366b4b"])
    lit = "#6fae72"
    return (
        f'<ellipse cx="{x + 10 * s}" cy="{y + 2}" rx="{34 * s}" ry="{7 * s}" fill="#1f3d2c" opacity=".28"/>'
        f'<rect x="{x - 4 * s}" y="{y - 40 * s}" width="{8 * s}" height="{42 * s}" rx="{3 * s}" fill="#6b4f3c"/>'
        f'<circle cx="{x - 16 * s}" cy="{y - 52 * s}" r="{24 * s}" fill="{tone}"/>'
        f'<circle cx="{x + 16 * s}" cy="{y - 56 * s}" r="{26 * s}" fill="{tone}"/>'
        f'<circle cx="{x}" cy="{y - 76 * s}" r="{28 * s}" fill="{tone}"/>'
        f'<circle cx="{x - 8 * s}" cy="{y - 84 * s}" r="{16 * s}" fill="{lit}" opacity=".55"/>'
    )


def cow(x, y, s, flip=False):
    g = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
    return g + (
        '<ellipse cx="34" cy="50" rx="44" ry="6" fill="#1f3d2c" opacity=".3"/>'
        '<rect x="6" y="28" width="7" height="22" rx="3" fill="#3b3b44"/><rect x="20" y="28" width="7" height="22" rx="3" fill="#2b2b33"/>'
        '<rect x="46" y="28" width="7" height="22" rx="3" fill="#3b3b44"/><rect x="58" y="28" width="7" height="22" rx="3" fill="#2b2b33"/>'
        '<rect x="0" y="6" width="72" height="30" rx="14" fill="#fbf7ee"/>'
        '<path d="M16,8 q14,-4 20,6 q-2,14 -16,12 q-10,-6 -4,-18z" fill="#2f3040"/>'
        '<ellipse cx="54" cy="26" rx="10" ry="7" fill="#2f3040"/>'
        '<rect x="62" y="-2" width="26" height="22" rx="9" fill="#fbf7ee"/>'
        '<rect x="78" y="8" width="12" height="11" rx="5" fill="#f1b7ae"/>'
        '<circle cx="72" cy="7" r="2.2" fill="#2f3040"/>'
        '<path d="M64,-1 l-5,-7 l8,3z M82,-1 l6,-7 l-9,3z" fill="#e9dfcf"/>'
        '<path d="M0,12 q-9,6 -6,18" stroke="#2f3040" stroke-width="3" fill="none" stroke-linecap="round"/>'
        "</g>"
    )


def house(x, y, s, roof="#c0604c"):
    return (
        f'<rect x="{x}" y="{y - 22 * s}" width="{34 * s}" height="{22 * s}" fill="#f3ead8"/>'
        f'<path d="M{x - 4 * s},{y - 22 * s} L{x + 17 * s},{y - 40 * s} L{x + 38 * s},{y - 22 * s}Z" fill="{roof}"/>'
        f'<rect x="{x + 6 * s}" y="{y - 15 * s}" width="{7 * s}" height="{7 * s}" fill="#f6d27a"/>'
        f'<rect x="{x + 21 * s}" y="{y - 12 * s}" width="{7 * s}" height="{12 * s}" fill="#8a5b47"/>'
    )


def carriage(x, y, length=330, loco=False):
    """One carriage. y is the rail level; the body sits above it."""
    top, body_h = y - 112, 84
    parts = [f'<ellipse cx="{x + length / 2}" cy="{y + 6}" rx="{length / 2 + 6}" ry="9" fill="#18261d" opacity=".35" filter="url(#soft)"/>']
    if loco:
        shape = (f"M{x},{top + 10} q0,-10 10,-10 H{x + length - 110} "
                 f"q62,2 104,58 q8,12 4,{body_h - 58} H{x} Z")
    else:
        shape = f"M{x},{top + 10} q0,-10 10,-10 H{x + length - 10} q10,0 10,10 V{top + body_h} H{x} Z"
    parts.append(f'<path d="{shape}" fill="url(#trainBody)"/>')
    parts.append(f'<rect x="{x}" y="{top + 54}" width="{length - (70 if loco else 0)}" height="9" fill="#f4cf6a"/>')
    parts.append(f'<rect x="{x + 6}" y="{top - 5}" width="{length - (130 if loco else 12)}" height="8" rx="4" fill="#5d2f2a"/>')
    n = 4 if loco else 6
    for i in range(n):
        wx = x + 22 + i * 49
        parts.append(f'<rect x="{wx}" y="{top + 14}" width="38" height="32" rx="6" fill="url(#window)"/>')
        parts.append(f'<path d="M{wx + 4},{top + 44} l14,-28 h8 l-14,28z" fill="#fff" opacity=".28"/>')
    if loco:
        parts.append(f'<path d="M{x + length - 96},{top + 12} q44,4 70,40 h-70z" fill="#bfe0ea"/>')
        parts.append(f'<circle cx="{x + length - 12}" cy="{top + 70}" r="6" fill="#fff6c9"/>')
        parts.append(f'<circle cx="{x + length - 12}" cy="{top + 70}" r="26" fill="#fff6c9" opacity=".35" filter="url(#soft)"/>')
    else:
        parts.append(f'<rect x="{x + length - 30}" y="{top + 12}" width="18" height="{body_h - 20}" rx="4" fill="#b2442f"/>')
    parts.append(f'<rect x="{x + 8}" y="{top + body_h}" width="{length - 16}" height="16" rx="5" fill="#2c313d"/>')
    for wx in (x + 46, x + 96, x + length - 96, x + length - 46):
        parts.append(f'<circle cx="{wx}" cy="{y - 8}" r="13" fill="#1d2029"/><circle cx="{wx}" cy="{y - 8}" r="5" fill="#8d94a3"/>')
    return "".join(parts)


def scene(train_x=640, seed=11, cars=3):
    rnd = random.Random(seed)
    far, _ = ridge(455, 70, 3)
    far2, _ = ridge(480, 46, 8)
    village, vp = ridge(520, 34, 21)
    mid, mp = ridge(566, 40, 34)
    fore, fp = ridge(712, 26, 55, step=24)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f98b3"/><stop offset=".45" stop-color="#bccbd6"/><stop offset=".62" stop-color="#f3dcc2"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff4d2" stop-opacity=".95"/><stop offset=".35" stop-color="#ffe2a6" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2a6" stop-opacity="0"/></radialGradient>
<linearGradient id="hillA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9d3a8"/><stop offset="1" stop-color="#8cb88c"/></linearGradient>
<linearGradient id="hillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93c088"/><stop offset="1" stop-color="#5f9a6a"/></linearGradient>
<linearGradient id="hillC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c9a63"/><stop offset="1" stop-color="#2f6645"/></linearGradient>
<linearGradient id="bank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fae79"/><stop offset="1" stop-color="#4f8a5c"/></linearGradient>
<linearGradient id="trainBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2664c"/><stop offset=".6" stop-color="#cf4f3a"/><stop offset="1" stop-color="#a83c2e"/></linearGradient>
<linearGradient id="window" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1c2"/><stop offset="1" stop-color="#f7c96b"/></linearGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".34"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".8"><stop offset=".6" stop-color="#0b1420" stop-opacity="0"/><stop offset="1" stop-color="#0b1420" stop-opacity=".38"/></radialGradient>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="softer" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .2  0 0 0 0 .2  0 0 0 .5 -.14"/></filter>
</defs>''')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # Sun breaking through.
    s.append('<circle cx="1420" cy="270" r="330" fill="url(#glow)"/><circle cx="1420" cy="270" r="74" fill="#fff0c4"/>')
    for cx, cy, sc in ((300, 150, 1.25), (860, 110, 0.9), (1120, 300, 1.15), (1720, 150, 1.0), (620, 300, 0.7)):
        s.append(cloud(cx, cy, sc))
    # Distant ranges fade into the haze.
    s.append(f'<path d="{far}" fill="#9fb6c4" opacity=".75"/><path d="{far2}" fill="#a9c2bd" opacity=".9"/>')
    s.append(f'<rect y="380" width="{W}" height="190" fill="url(#mist)"/>')
    # Village hill.
    s.append(f'<path d="{village}" fill="url(#hillA)"/>')
    for i, hx in enumerate((360, 410, 452, 520, 566)):
        s.append(house(hx, y_on(vp, hx + 15) + 6, 1.0 + 0.12 * (i % 2), roof=("#c0604c", "#a9553f")[i % 2]))
    cx = 488
    cy = y_on(vp, cx) + 4
    s.append(f'<rect x="{cx - 9}" y="{cy - 52}" width="18" height="52" fill="#efe6d4"/>'
             f'<path d="M{cx - 12},{cy - 52} L{cx},{cy - 92} L{cx + 12},{cy - 52}Z" fill="#7e8a99"/>')
    for tx in (250, 300, 640, 700, 1150, 1210, 1600):
        s.append(tree(tx, y_on(vp, tx) + 6, 0.5, rnd))
    # Middle hill with fields and hedges.
    s.append(f'<clipPath id="midClip"><path d="{mid}"/></clipPath><path d="{mid}" fill="url(#hillB)"/>')
    s.append('<g clip-path="url(#midClip)" opacity=".85">'
             '<path d="M120,640 L330,520 L560,520 L420,640Z" fill="#e6d77c"/>'
             '<path d="M470,640 L600,522 L800,526 L760,640Z" fill="#a9cf8e"/>'
             '<path d="M1180,640 L1250,520 L1500,516 L1560,640Z" fill="#cfe0a0"/>'
             '<path d="M1600,640 L1560,520 L1800,520 L1920,640Z" fill="#e6d77c"/></g>')
    for hx in range(100, 1900, 14):  # hedgerow along the brow of the hill
        hy = y_on(mp, hx) + 16 + 3 * math.sin(hx / 9)
        s.append(f'<circle cx="{hx}" cy="{hy:.1f}" r="{7 + (hx * 7 % 5)}" fill="#3f7a52"/>')
    for tx, sc in ((180, 0.95), (470, 0.8), (1010, 1.0), (1090, 0.75), (1560, 0.9), (1840, 1.05)):
        s.append(tree(tx, y_on(mp, tx) + 30, sc, rnd))
    s.append(cow(250, 588, 0.82) + cow(420, 600, 0.7, flip=True) + cow(1640, 596, 0.74))
    # Telegraph poles and wires behind the train.
    poles = list(range(60, W + 200, 310))
    for px in poles:
        s.append(f'<rect x="{px}" y="520" width="7" height="150" fill="#5a4a40"/><rect x="{px - 18}" y="530" width="43" height="5" fill="#5a4a40"/>')
    for a, b in zip(poles, poles[1:]):
        s.append(f'<path d="M{a + 3},533 Q{(a + b) / 2},562 {b + 3},533" stroke="#4a4038" stroke-width="1.6" fill="none" opacity=".8"/>')
    # Embankment, ballast, sleepers, rails.
    s.append(f'<path d="M0,668 H{W} V760 H0Z" fill="url(#bank)"/><rect y="662" width="{W}" height="16" fill="#9a8f86"/>')
    for sx in range(0, W, 22):
        s.append(f'<rect x="{sx}" y="668" width="12" height="7" fill="#6e5f55"/>')
    s.append(f'<rect y="664" width="{W}" height="3.5" fill="#3f4450"/>')
    # The train: three carriages and a locomotive heading right.
    for i in range(cars):
        s.append(carriage(train_x + i * 340, 664))
    s.append(carriage(train_x + cars * 340, 664, length=360, loco=True))
    # Foreground meadow with long grass and flowers.
    s.append(f'<path d="{fore}" fill="url(#hillC)"/>')
    for gx in range(-10, W + 10, 9):
        gy = y_on(fp, max(0, min(W, gx)))
        hgt = 16 + rnd.random() * 30
        lean = (rnd.random() - 0.5) * 16
        col = rnd.choice(["#3d7a4f", "#4f8f5a", "#2f6645", "#6aa565"])
        s.append(f'<path d="M{gx - 3},{gy + 6:.1f} Q{gx + lean / 2:.1f},{gy - hgt / 2:.1f} {gx + lean:.1f},{gy - hgt:.1f} Q{gx + lean / 2 + 3:.1f},{gy - hgt / 2:.1f} {gx + 4},{gy + 6:.1f}Z" fill="{col}"/>')
    for _ in range(150):
        fx = rnd.random() * W
        fy = y_on(fp, fx) + 14 + rnd.random() * 300
        r = 2.5 + rnd.random() * 3.5
        col = rnd.choice(["#fff7e0", "#f6d05e", "#f08a7a", "#fff7e0"])
        s.append(f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{r:.1f}" fill="{col}" opacity=".9"/>')
    for px in range(40, 700, 110):  # fence
        py = y_on(fp, px) + 44
        s.append(f'<rect x="{px}" y="{py - 62}" width="12" height="74" rx="3" fill="#7b5a44"/>')
    s.append(f'<path d="M40,{y_on(fp, 40) + 2} L700,{y_on(fp, 700) + 2}" stroke="#8a6a52" stroke-width="7"/>'
             f'<path d="M40,{y_on(fp, 40) + 24} L700,{y_on(fp, 700) + 24}" stroke="#8a6a52" stroke-width="7"/>')
    # Rain, grain and vignette.
    for _ in range(420):
        rx, ry = rnd.random() * (W + 200), rnd.random() * H
        ln = 26 + rnd.random() * 40
        s.append(f'<line x1="{rx:.0f}" y1="{ry:.0f}" x2="{rx - ln * 0.32:.0f}" y2="{ry + ln:.0f}" stroke="#fff" '
                 f'stroke-width="{1.2 + rnd.random() * 1.6:.1f}" stroke-linecap="round" opacity="{0.18 + rnd.random() * 0.42:.2f}"/>')
    s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".55"/><rect width="{W}" height="{H}" fill="url(#vig)"/>')
    s.append("</svg>")
    return "".join(s)


CSS = """
*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}
.stage{position:relative;overflow:hidden;background:#2a5c40}.stage svg{position:absolute;left:0;top:0}
.chip{position:absolute;left:56px;top:48px;display:flex;align-items:center;gap:20px;background:rgba(253,248,238,.95);
 border-radius:40px;padding:10px 34px 10px 10px;font-weight:650;font-size:30px;color:#262c3a;box-shadow:0 10px 30px rgba(20,30,45,.22)}
.lvl{background:#d6523e;color:#fdf8ee;border-radius:30px;padding:8px 22px;font-weight:800}
.dot{opacity:.4}
.panel{position:absolute;left:56px;right:56px;bottom:48px;height:292px;background:rgba(253,248,238,.965);border-radius:40px;
 padding:42px 64px;box-shadow:0 24px 70px rgba(15,25,40,.35);color:#262c3a}
.prev{font-size:38px;font-weight:500;color:#a3a096;margin-bottom:14px}
.now{font-size:70px;font-weight:700;line-height:1.16;letter-spacing:-.01em}
.now b{color:#d6523e;font-weight:800}
.bar{position:absolute;left:64px;right:64px;bottom:34px;height:10px;border-radius:5px;background:#e6dece}
.bar i{display:block;height:100%;border-radius:5px;background:#d6523e}
.card{position:absolute;left:44px;top:44px;bottom:44px;width:690px;background:rgba(253,248,238,.97);border-radius:44px;
 padding:50px 54px;box-shadow:0 24px 70px rgba(15,25,40,.4);color:#232836}
.kick{font-size:33px;font-weight:800;color:#d6523e;letter-spacing:.06em}
.title{font-family:'Inter Display',Inter,sans-serif;font-weight:900;font-size:124px;line-height:.98;margin-top:22px;letter-spacing:-.02em}
.pills{position:absolute;left:54px;bottom:50px;display:flex;gap:16px}
.pill{border-radius:40px;padding:14px 30px;font-weight:900;font-size:40px}
.pill.a{background:#d6523e;color:#fdf8ee}.pill.b{background:#232836;color:#fdf8ee}
"""


def frame_html(svg, title, level, part, prev, now, progress):
    return (f"<html><head><style>{CSS}</style></head><body><div class='stage' style='width:1920px;height:1080px'>"
            f"<div style='position:absolute;left:0;top:-130px'>{svg}</div>"
            f"<div class='chip'><span class='lvl'>{level}</span>{title}<span class='dot'>•</span>{part}</div>"
            f"<div class='panel'><div class='prev'>{prev}</div><div class='now'>{now}</div>"
            f"<div class='bar'><i style='width:{progress * 100:.0f}%'></i></div></div></div></body></html>")


def thumb_html(svg, kicker, title_lines, level, minutes):
    scale = 720 / 1080
    return (f"<html><head><style>{CSS}</style></head><body><div class='stage' style='width:1280px;height:720px'>"
            f"<div style='position:absolute;left:0;top:-70px;transform:scale({scale * 1.1});transform-origin:0 0'>{svg}</div>"
            f"<div class='card'><div class='kick'>{kicker}</div><div class='title'>{'<br>'.join(title_lines)}</div>"
            f"<div class='pills'><span class='pill a'>{level}</span><span class='pill b'>{minutes}</span></div></div>"
            "</div></body></html>")


def shoot(html, width, height, out):
    BUILD.mkdir(exist_ok=True)
    page = BUILD / (out.stem + ".html")
    page.write_text(html)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          f"const p=await b.newPage({{viewport:{{width:{width},height:{height}}}}});"
          f"await p.goto('file://{page}');await p.screenshot({{path:'{out}'}});await b.close();}})();")
    subprocess.run(["node", "-e", js], check=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    shoot(frame_html(scene(train_x=420), "The Wrong Train", "A2", "Part 2", "There are no cars. There are no streets.",
                     "There are only green fields, and trees, and <b>cows</b>.", 0.31), 1920, 1080, OUT / "sample-frame-v2.png")
    shoot(thumb_html(scene(train_x=940, cars=1), "SLOW ENGLISH STORY", ["THE", "WRONG", "TRAIN"], "LEVEL A2", "25 MIN"),
          1280, 720, OUT / "thumb-ep1-v2.png")
    print("wrote", OUT / "sample-frame-v2.png", OUT / "thumb-ep1-v2.png")
