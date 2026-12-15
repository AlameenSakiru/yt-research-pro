"""The "dark archive" style (video 3 on): full-screen pictures, text laid over them, film grain.

An episode chooses it with STYLE = 'dark' in its edit.py; build.py then hands rendering to this module. The edit list is
read the same way as before (anchors, CARDS, CAPTIONS, SHOTS), but a card is no longer a screen of its own: it is text
laid over whatever picture is on screen at that moment, and the picture keeps moving underneath. A picture stays up until
the next picture replaces it. Names and dates sit in the lower left over a soft shadow; quotes, statements and numbers sit
in the middle while the picture darkens behind them. The note and the reply stay as typed paper slips.

Pictures fill the frame. A photograph close to the frame's shape is cropped to fill it; a tall or square one is shown
whole over a blurred, darkened copy of itself. Everything is graded the same way: black and white with a slight warm
tone, then grain, a faint flicker and a vignette, so archive photographs, maps and text read as one film.
"""
import math, os, subprocess, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops
from build import W, H, FPS, F, wrap, fit, spaced, ROMAN, ITALIC, BOLD, TYPE, TYPEB, LEAD, TAIL, MIX, DIP

BG = (16, 15, 14)
TXT, ACC, SOFT, PAPERC, INKC = (240, 234, 222), (217, 164, 65), (200, 192, 180), (240, 234, 220), (30, 29, 33)
FADE_IN, FADE_OUT = 0.45, 0.35
DIM = {'date': 'low', 'name': 'low', 'quote': 0.62, 'statement': 0.66, 'number': 0.6, 'word': 0.6, 'pair': 0.6,
       'two': 0.74, 'notice': 0.55, 'title': 0.55, 'end': 0.93}

# ---------------------------------------------------------------- the grade

def grade(im, warm=0.22, contrast=True):
    """Black and white with a slight warm tone (photographs)."""
    g = ImageOps.grayscale(im)
    if contrast: g = ImageOps.autocontrast(g, cutoff=1)
    a = np.asarray(g, dtype=np.float32)[:, :, None] / 255.0
    tone = np.array([1.0, 0.94, 0.82], dtype=np.float32)
    rgb = a * ((1 - warm) + warm * tone)
    return Image.fromarray((rgb * 236 + 6).clip(0, 255).astype(np.uint8))

def grade_map(im):
    """Maps keep their colours, a little darker and warmer, so they sit in the same film."""
    a = np.asarray(im.convert('RGB'), dtype=np.float32)
    a = a * np.array([0.70, 0.67, 0.62], dtype=np.float32) + 8
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def fill(im):
    """Fill the frame. Returns the still and a function mapping a point of the picture (fractions) into the frame."""
    w, h = im.size; r = w / h
    if 1.25 <= r <= 2.2:                                  # close to 16:9: crop to fill
        s = max(W / w, H / h); nw, nh = round(w * s), round(h * s); x0, y0 = (nw - W) / 2, (nh - H) / 2
        out = im.resize((nw, nh), Image.LANCZOS).crop((round(x0), round(y0), round(x0) + W, round(y0) + H))
        return out, (lambda fx, fy: (fx * nw - x0, fy * nh - y0))
    s = max(W / w, H / h); bgim = im.resize((round(w * s), round(h * s)), Image.BILINEAR)
    bx, by = (bgim.width - W) // 2, (bgim.height - H) // 2
    bgim = bgim.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(28))
    bgim = Image.fromarray((np.asarray(bgim, dtype=np.float32) * 0.42).astype(np.uint8))
    s = min(W * 0.9 / w, H * 0.94 / h); nw, nh = round(w * s), round(h * s); x, y = (W - nw) // 2, (H - nh) // 2
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle([x + 8, y + 12, x + nw + 8, y + nh + 12], fill=170)
    bgim.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    bgim.paste(im.resize((nw, nh), Image.LANCZOS), (x, y))
    return bgim, (lambda fx, fy: (x + fx * nw, y + fy * nh))

# ---------------------------------------------------------------- text overlays

def _shadowed(layer):
    """A soft dark shadow under every mark of a transparent layer, so text reads over any picture."""
    a = layer.getchannel('A').filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.75))
    sh = Image.new('RGBA', layer.size, (0, 0, 0, 0)); sh.putalpha(a)
    out = Image.new('RGBA', layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (3, 4)); out.alpha_composite(layer)
    return out

def lines_at(d, lines, font, step, x, y, fill, centre=None):
    for i, line in enumerate(lines):
        xx = centre - d.textlength(line, font=font) / 2 if centre is not None else x
        d.text((xx, y + i * step), line, font=font, fill=fill)
    return y + len(lines) * step

def overlay(spec, root):
    """Draw one card as a transparent layer over the picture."""
    k = spec['kind']; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if k == 'date':
        f1 = F(BOLD, 92); y = 830
        if spec.get('small'): y -= 30
        d.rectangle([140, y - 34, 240, y - 28], fill=ACC); d.text((140, y), spec['big'], font=f1, fill=TXT)
        if spec.get('small'): spaced(d, spec['small'].upper(), F(TYPE, 32), 142, y + 118, SOFT, track=5)
    elif k == 'name':
        n = len(spec['lines']); y = 1010 - 46 * n - 120
        d.rectangle([140, y - 34, 240, y - 28], fill=ACC); d.text((140, y), spec['name'], font=F(BOLD, 86), fill=TXT)
        lines_at(d, spec['lines'], F(TYPE, 34), 46, 142, y + 118, SOFT)
    elif k == 'quote':
        font, lines, step = fit(d, spec['text'], ROMAN, 1300, 520, [74, 66, 60, 54, 48, 44], gap=1.36)
        by = wrap(d, spec['by'], F(TYPE, 32), 1300); total = len(lines) * step + 60 + len(by) * 44
        y = 540 - total / 2 + 20
        d.text((250, y - 170), '“', font=F(BOLD, 250), fill=ACC)
        y = lines_at(d, lines, font, step, 310, y, TXT)
        d.rectangle([310, y + 22, 420, y + 27], fill=ACC)
        lines_at(d, by, F(TYPE, 32), 44, 310, y + 46, SOFT)
    elif k == 'statement':
        font, lines, step = fit(d, spec['text'], BOLD, 1500, 600, [100, 90, 80, 70, 62])
        lines_at(d, lines, font, step, 0, 540 - len(lines) * step / 2 - 8, TXT, centre=W / 2)
    elif k == 'number':
        size = spec.get('size', 230); font = F(BOLD, size); y = 290
        d.text((W / 2 - d.textlength(spec['big'], font=font) / 2, y), spec['big'], font=font, fill=ACC)
        lf, lines, step = fit(d, spec['label'], ROMAN, 1300, 300, [62, 54, 48])
        lines_at(d, lines, lf, step, 0, y + size * 1.25 + 30, TXT, centre=W / 2)
    elif k == 'word':
        font = F(BOLD, 240)
        d.text((W / 2 - d.textlength(spec['text'], font=font) / 2, 380), spec['text'], font=font, fill=TXT)
        if spec.get('small'): spaced(d, spec['small'].upper(), F(TYPE, 40), 0, 720, ACC, centre=W / 2)
    elif k == 'pair':
        f1, f2 = F(BOLD, 140), F(ITALIC, 66)
        d.text((W / 2 - d.textlength(spec['big'], font=f1) / 2, 370), spec['big'], font=f1, fill=TXT)
        d.rectangle([W / 2 - 60, 580, W / 2 + 60, 586], fill=ACC)
        d.text((W / 2 - d.textlength(spec['small'], font=f2) / 2, 625), spec['small'], font=f2, fill=ACC)
    elif k == 'two':
        d.line([W / 2, 250, W / 2, 830], fill=SOFT, width=2)
        for i, col in enumerate(spec['cols']):
            if col is None: continue
            cx = 520 if i == 0 else 1400
            spaced(d, col['head'].upper(), F(BOLD, 78), 0, 270, ACC, track=4, centre=cx)
            font, lines, step = fit(d, col['text'], ROMAN, 700, 300, [54, 48, 44], gap=1.36)
            y = lines_at(d, lines, font, step, 0, 410, TXT, centre=cx)
            lines_at(d, wrap(d, col['by'], F(TYPE, 34), 700), F(TYPE, 34), 46, 0, y + 30, SOFT, centre=cx)
        if spec.get('foot'):
            font = F(BOLD, 72); d.text((W / 2 - d.textlength(spec['foot'], font=font) / 2, 880), spec['foot'], font=font, fill=TXT)
    elif k == 'title':
        font, lines, step = fit(d, spec['text'], BOLD, 1500, 520, [108, 96, 86])
        y = 540 - len(lines) * step / 2 - 20
        d.rectangle([W / 2 - 60, y - 46, W / 2 + 60, y - 40], fill=ACC)
        lines_at(d, lines, font, step, 0, y, TXT, centre=W / 2)
    elif k == 'end':
        logo = Image.open(os.path.join(root, '..', '..', 'brand', 'logo.png')).convert('RGB').resize((300, 300), Image.LANCZOS)
        mask = Image.new('L', (300, 300), 0); ImageDraw.Draw(mask).ellipse([0, 0, 299, 299], fill=255)
        im.paste(logo, (W // 2 - 150, 160), mask)
        font = F(BOLD, 96); d.text((W / 2 - d.textlength(spec['name'], font=font) / 2, 510), spec['name'], font=font, fill=TXT)
        spaced(d, spec['line'].upper(), F(TYPE, 44), 0, 660, ACC, centre=W / 2)
        if spec.get('small'):
            font, lines, step = fit(d, spec['small'], ROMAN, 1300, 200, [50, 44])
            lines_at(d, lines, font, step, 0, 770, SOFT, centre=W / 2)
    if k == 'notice':                                     # a typed paper slip, tilted, with its own shadow
        sheet = Image.new('RGB', (1240, 700), (238, 232, 216)); s = ImageDraw.Draw(sheet)
        s.rectangle([0, 0, 1239, 699], outline=INKC, width=3); s.rectangle([18, 18, 1221, 681], outline=INKC, width=1)
        spaced(s, spec['head'].upper(), F(TYPEB, 40), 0, 70, (150, 40, 30), track=5, centre=620)
        s.line([220, 140, 1020, 140], fill=INKC, width=2)
        font, lines, step = fit(s, spec['text'], TYPE, 1040, 420, [58, 52, 46, 42, 38], gap=1.5)
        lines_at(s, lines, font, step, 0, 190 + (420 - len(lines) * step) / 2, INKC, centre=620)
        if spec.get('foot'): spaced(s, spec['foot'], F(TYPE, 30), 0, 630, (100, 94, 86), track=1, centre=620)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle([352, 214, 1592, 914], fill=200); sh.putalpha(m.filter(ImageFilter.GaussianBlur(22)))
        im.alpha_composite(sh)
        rot = sheet.convert('RGBA').rotate(-1.2, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(rot, (330, 176))
        return im
    return _shadowed(im)

def bands(alpha):
    """Rows of the overlay that hold something, top to bottom, as (first, last) pairs: each line arrives on its own."""
    rows = np.flatnonzero((alpha > 40).any(axis=1)); out = []
    for y in rows:
        if out and y - out[-1][1] < 26: out[-1][1] = y
        else: out.append([y, y])
    return [(max(12, y0 - 14), min(H, y1 + 15)) for y0, y1 in out]

# ---------------------------------------------------------------- layers

class Picture:
    """A photograph or map on screen, with a slow camera move, from t0 until t1 (plus the dissolve)."""
    def __init__(self, ep, m, row, t0, t1, index):
        _, kind, ref, opts, _ = row; self.t0, self.t1 = t0, t1 + MIX; self.cut = bool(opts.get('cut'))
        if kind == 'map':
            src = Image.open(os.path.join(ep, 'pictures', 'maps', ref)).convert('RGB').resize((W, H), Image.LANCZOS)
            self.im = src if '-dark.' in ref else grade_map(src); at = lambda fx, fy: (fx * W, fy * H); self.cap = None
        else:
            src = ImageOps.exif_transpose(Image.open(os.path.join(ep, 'pictures', ref))).convert('RGB')
            g = grade_map(src) if ref.startswith('maps/') else grade(src)
            self.im, at = fill(g); self.cap = opts.get('cap', m.CAPTIONS.get(ref))
        mid = (W / 2, H / 2); focus = at(*opts.get('focus', (0.5, 0.5)))
        pick = (zlib.crc32(ref.encode()) + index) % 4
        z = opts.get('zoom', 1.12 + (pick - 1.5) * 0.01)
        if opts.get('out') or (pick == 1 and 'focus' not in opts): a, b = z, 1.0
        else: a, b = opts.get('start', 1.0), z
        if 'focus' not in opts and 'zoom' not in opts and pick == 3:      # a slow sideways drift for variety
            a = b = 1.12; dx = (W - W / a) / 2 - 4; self.ca, self.cb = (mid[0] - dx, mid[1]), (mid[0] + dx, mid[1])
        else:
            lerp = lambda s: tuple(mid[i] + (focus[i] - mid[i]) * (s - 1.0) / max(1e-6, z - 1.0) for i in (0, 1))
            self.ca, self.cb = lerp(a), lerp(b)
        self.a, self.b = a, b
    def frame(self, t):
        u = min(1.0, max(0.0, (t - self.t0) / (self.t1 - self.t0))); u = u * u * (3 - 2 * u) * 0.4 + u * 0.6
        s = self.a + (self.b - self.a) * u; w, h = W / s, H / s
        cx = self.ca[0] + (self.cb[0] - self.ca[0]) * u; cy = self.ca[1] + (self.cb[1] - self.ca[1]) * u
        x0 = min(max(0.0, cx - w / 2), W - w); y0 = min(max(0.0, cy - h / 2), H - h)
        return self.im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))

class Text:
    """A card laid over the picture: fades in line by line, darkens the picture while it is up, fades out."""
    def __init__(self, ep, m, row, t0, t1):
        _, kind, ref, opts, _ = row; spec = m.CARDS[ref]; self.t0, self.t1 = t0, t1
        self.cut = bool(opts.get('cut')); self.kind = spec['kind']; self.dim = DIM.get(self.kind, 0.6)
        ov = overlay(spec, ep); arr = np.asarray(ov, dtype=np.float32) / 255.0
        self.rgb, self.alpha = arr[:, :, :3], arr[:, :, 3:]
        self.rows = bands((self.alpha[:, :, 0] * 255).astype(np.uint8)) if self.kind != 'notice' else [(0, H)]
        self.step = 0.0 if self.cut else min(0.3, max(0.08, (t1 - t0 - 1.5) * 0.4 / max(1, len(self.rows))))
        self.shown = t0 + 0.15 + (len(self.rows) - 1) * self.step + FADE_IN
    def level(self, t):
        """How far the card is up (0 to 1), for the darkening behind it."""
        i = 1.0 if self.cut else min(1.0, max(0.0, (t - self.t0) / FADE_IN))
        o = min(1.0, max(0.0, (self.t1 + FADE_OUT - t) / FADE_OUT))
        return min(i, o)
    def alpha_at(self, t):
        o = min(1.0, max(0.0, (self.t1 + FADE_OUT - t) / FADE_OUT))
        if t >= self.shown or self.cut: return self.rgb, self.alpha * o
        a = np.zeros_like(self.alpha); rgb = np.zeros_like(self.rgb)
        for i, (y0, y1) in enumerate(self.rows):
            e = min(1.0, max(0.0, (t - self.t0 - 0.15 - i * self.step) / FADE_IN))
            if e <= 0: continue
            e = e * e * (3 - 2 * e); dy = round((1 - e) * 12)
            s0 = max(0, y0 - dy); d0 = s0 + dy          # the line slides up into place; nothing above the frame's top edge
            a[d0:y1] = self.alpha[s0:y1 - dy] * e; rgb[d0:y1] = self.rgb[s0:y1 - dy]
        return rgb, a * o

# ---------------------------------------------------------------- frames

_fx = {}
def effects():
    if not _fx:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / math.sqrt(2)
        _fx['vig'] = (1 - np.clip((r - 0.35) / 0.65, 0, 1) ** 1.6 * 0.55)[:, :, None]
        low = np.clip((y / H - 0.42) / 0.58, 0, 1) ** 1.1 * np.clip(1.25 - x / W * 1.1, 0, 1)
        _fx['low'] = (np.clip(low * 1.5, 0, 1) * 0.86)[:, :, None]
        _fx['foot'] = (np.clip((y / H - 0.82) / 0.18, 0, 1) * np.clip((x / W - 0.3) / 0.4, 0, 1) * 0.6)[:, :, None]
        rng = np.random.default_rng(3)
        _fx['grain'] = [rng.normal(0, 6.0, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
        _fx['flick'] = rng.normal(0, 0.012, 100000).astype(np.float32)
    return _fx

def caption_layer(cap):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); size = 28
    while d.textlength(cap, font=F(TYPE, size)) > W - 700 and size > 20: size -= 2
    font = F(TYPE, size); w = d.textlength(cap, font=font)
    d.text((W - 70 - w, H - 70), cap, font=font, fill=SOFT)
    arr = np.asarray(_shadowed(im), dtype=np.float32) / 255.0
    return arr[:, :, :3], arr[:, :, 3:]

HOLD = {'date': 5.0, 'name': 6.5, 'title': 99.0, 'end': 999.0, 'notice': 99.0, 'two': 12.0}

def build_layers(ep, m, rows, total):
    """Split a section's shots into pictures (each up until the next picture) and texts (each up until the next shot)."""
    pics, texts = [], []
    img = [i for i, r in enumerate(rows) if r[1] != 'card']
    if not img: raise SystemExit('a section needs at least one picture in the dark style')
    for j, i in enumerate(img):
        t0 = 0.0 if j == 0 else rows[i][0]
        t1 = rows[img[j + 1]][0] if j + 1 < len(img) else total
        pics.append(Picture(ep, m, rows[i], t0, t1, i))
    cards = [r for r in rows if r[1] == 'card']
    for i, r in enumerate(cards):              # a text stays until the next text, or until its hold runs out; pictures may change beneath it
        t1 = cards[i + 1][0] if i + 1 < len(cards) else total
        hold = r[3].get('hold', HOLD.get(m.CARDS[r[2]]['kind'], 10.0))
        texts.append(Text(ep, m, r, r[0], min(t1, r[0] + hold)))
    return pics, texts

def render(ep, m, sched, k, out):
    total, rows = sched[k]; n = round(total * FPS); fx = effects()
    pics, texts = build_layers(ep, m, rows, total)
    caps = {id(p): caption_layer(p.cap) for p in pics if p.cap}
    video = os.path.join(out, f'section-{k + 1:02d}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-g', '60', video], stdin=subprocess.PIPE)
    seed = zlib.crc32(str(k).encode())
    for f in range(n):
        t = f / FPS
        i = max(j for j, p in enumerate(pics) if p.t0 <= t + 1e-9)
        base = np.asarray(pics[i].frame(t), dtype=np.float32)
        if i > 0 and not pics[i].cut and t - pics[i].t0 < MIX:
            prev = np.asarray(pics[i - 1].frame(t), dtype=np.float32); e = (t - pics[i].t0) / MIX
            base = prev * (1 - e) + base * e
        capfade = min(1.0, max(0.0, (t - pics[i].t0 - 0.6) / 0.6))
        active = [x for x in texts if x.t0 <= t < x.t1 + FADE_OUT]
        dimmed = 0.0
        for x in active:
            lv = x.level(t)
            if x.dim == 'low': base = base * (1 - fx['low'] * lv)
            else: dimmed = max(dimmed, x.dim * lv)
        if dimmed: base = base * (1 - dimmed)
        if id(pics[i]) in caps and capfade > 0:
            crgb, ca = caps[id(pics[i])]; k2 = capfade * (1 - min(1.0, dimmed * 1.6)); ca = ca * k2
            base = base * (1 - fx['foot'] * k2)
            base = base * (1 - ca) + crgb * 255 * ca
        for x in active:
            rgb, a = x.alpha_at(t)
            base = base * (1 - a) + rgb * 255 * a
        g = fx['grain'][(f + seed) % 6]
        base = base * fx['vig'] * (1 + fx['flick'][(f * 7 + seed) % 100000])
        base = base + np.repeat(np.repeat(g, 2, axis=0), 2, axis=1)[:, :, None]
        if t < DIP: base = base * (t / DIP)
        elif total - t < DIP + 0.1: base = base * max(0.0, (total - t - 0.1) / DIP)
        ff.stdin.write(base.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    wav = os.path.join(out, f'section-{k + 1:02d}.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(ep, 'voice', f'{k + 1:02d}.mp3'), '-af',
                    f'adelay={int(LEAD * 1000)}:all=1,apad=whole_dur={n / FPS:.5f},volume=-1.5dB', '-t', f'{n / FPS:.5f}', '-ar', '48000', '-ac', '2', wav], check=True)
    print(f'section {k + 1:02d}: {n / FPS:.1f}s, {len(pics)} pictures, {len(texts)} texts', flush=True)

def plan(sched):
    """Print how long each picture stays on screen, to keep the pace near 4 to 6 seconds a picture."""
    for k, (total, rows) in enumerate(sched):
        img = [r for r in rows if r[1] != 'card']; starts = [0.0] + [r[0] for r in img[1:]] + [total]
        lens = [b - a for a, b in zip(starts, starts[1:])]
        print(f'--- section {k + 1:02d}  {total:.1f}s  {len(img)} pictures, average {total / max(1, len(img)):.1f}s, longest {max(lens):.1f}s')
        for r, L in zip(img, lens):
            if L > 9: print(f'   long: {L:5.1f}s  from {r[4]}  {r[2]}')

def frame_at(ep, m, sched, k, t):
    """One finished frame, for checking the look without rendering a section."""
    total, rows = sched[k]; pics, texts = build_layers(ep, m, rows, total)
    import io
    out = os.path.join(os.environ.get('VIDEO_OUT', os.path.join(ep, 'video')), f'still-{k + 1:02d}-{t:.1f}.png')
    # render a single frame by reusing the loop on a one-frame window
    fxs = effects(); f = round(t * FPS)
    i = max(j for j, p in enumerate(pics) if p.t0 <= t + 1e-9); base = np.asarray(pics[i].frame(t), dtype=np.float32)
    caps = {id(p): caption_layer(p.cap) for p in pics if p.cap}
    active = [x for x in texts if x.t0 <= t < x.t1 + FADE_OUT]; dimmed = 0.0
    for x in active:
        lv = x.level(t)
        if x.dim == 'low': base = base * (1 - fxs['low'] * lv)
        else: dimmed = max(dimmed, x.dim * lv)
    if dimmed: base = base * (1 - dimmed)
    if id(pics[i]) in caps:
        crgb, ca = caps[id(pics[i])]; ca = ca * (1 - min(1.0, dimmed * 1.6)); base = base * (1 - ca) + crgb * 255 * ca
    for x in active:
        rgb, a = x.alpha_at(t); base = base * (1 - a) + rgb * 255 * a
    base = base * fxs['vig'] + np.repeat(np.repeat(fxs['grain'][0], 2, axis=0), 2, axis=1)[:, :, None]
    Image.fromarray(base.clip(0, 255).astype(np.uint8)).save(out); return out
