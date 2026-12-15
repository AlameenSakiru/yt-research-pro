"""Build an episode's video from its voice files, pictures, maps and an edit list.

Usage: python3 build.py episode_dir cards            draw every text card into episode_dir/cards/
       python3 build.py episode_dir plan             print the shot schedule (start time and length of every shot)
       python3 build.py episode_dir render [1 2 ...] render the named sections (all if none named) into out_dir
       python3 build.py episode_dir join             join the rendered sections into one video
       python3 build.py episode_dir still k t        (dark style) save one finished frame of section k at t seconds
out_dir is the VIDEO_OUT environment variable, or episode_dir/video.

The episode folder holds edit.py (CARDS, CAPTIONS and SHOTS), narration.txt, voice/01.mp3.. and voice/align.json
(the time at which each word of the script is spoken in the full recording). A shot starts at an anchor: a line
number of narration.txt, optionally followed by a colon and the first words of a phrase inside that line.
"""
import importlib.util, json, math, os, re, subprocess, sys, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H, FPS = 1920, 1080, 30
PAPER, INK, RED, SOFT = (232, 224, 206), (30, 29, 33), (196, 58, 44), (92, 86, 80)
T1 = '/usr/share/fonts/X11/Type1/'
ROMAN, ITALIC, BOLD, TYPE, TYPEB = T1 + 'c0648bt_.pfb', T1 + 'c0649bt_.pfb', T1 + 'c0632bt_.pfb', T1 + 'c0583bt_.pfb', T1 + 'c0582bt_.pfb'
LEAD, TAIL, MIX, DIP = 0.6, 1.0, 0.5, 0.4   # silence before and after each section's voice; dissolve; fade at section ends

def F(path, size): return ImageFont.truetype(path, size)

_tex = {}
def texture(base, seed=7, amount=1.4):
    """The channel's paper: a flat colour with fine grain and soft blotches."""
    key = (base, seed)
    if key not in _tex:
        rng = np.random.default_rng(seed)
        grain = rng.normal(0, amount, (H, W))
        low = rng.normal(0, 1.0, (H // 60 + 2, W // 60 + 2))
        low = np.asarray(Image.fromarray((low * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32) - 128
        arr = np.array(base, dtype=np.float32)[None, None, :] + (grain + low * 0.035)[:, :, None]
        _tex[key] = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    return _tex[key].copy()

def wrap(d, text, font, width):
    lines = []
    for para in text.split('\n'):
        line = ''
        for word in para.split():
            trial = (line + ' ' + word).strip()
            if d.textlength(trial, font=font) <= width or not line: line = trial
            else: lines.append(line); line = word
        lines.append(line)
    return lines

def fit(d, text, path, width, height, sizes, gap=1.32):
    for size in sizes:
        font = F(path, size); lines = wrap(d, text, font, width)
        if len(lines) * size * gap <= height: break
    return font, lines, size * gap

def block(d, lines, font, step, x, y, fill, centre=None):
    for i, line in enumerate(lines):
        xx = centre - d.textlength(line, font=font) / 2 if centre is not None else x
        d.text((xx, y + i * step), line, font=font, fill=fill)
    return y + len(lines) * step

def spaced(d, text, font, x, y, fill, track=6, centre=None):
    width = sum(d.textlength(c, font=font) + track for c in text) - track
    xx = centre - width / 2 if centre is not None else x
    for c in text:
        d.text((xx, y), c, font=font, fill=fill); xx += d.textlength(c, font=font) + track

def card(spec, root):
    """Draw one text card. spec['kind'] picks the layout."""
    k = spec['kind']; dark = k == 'statement'
    im = texture(INK if dark else PAPER, seed=11 if dark else 7); d = ImageDraw.Draw(im)
    fg = PAPER if dark else INK
    if k == 'date':
        font, lines, step = fit(d, spec['big'], BOLD, 1500, 300, [150, 130, 110, 96])
        y = 540 - (len(lines) * step + (70 if spec.get('small') else 0)) / 2 - 20
        d.rectangle([W / 2 - 60, y - 46, W / 2 + 60, y - 40], fill=RED)
        y = block(d, lines, font, step, 0, y, fg, centre=W / 2)
        if spec.get('small'): spaced(d, spec['small'].upper(), F(TYPE, 44), 0, y + 18, SOFT, centre=W / 2)
    elif k == 'statement':
        font, lines, step = fit(d, spec['text'], BOLD, 1400, 560, [104, 92, 80, 70, 62])
        block(d, lines, font, step, 0, 540 - len(lines) * step / 2 - 8, fg, centre=W / 2)
    elif k == 'quote':
        font, lines, step = fit(d, spec['text'], ROMAN, 1360, 560, [92, 82, 72, 64, 56, 50, 44], gap=1.36)
        total = len(lines) * step + 120
        y = 540 - total / 2
        d.text((250, y - 150), '“', font=F(BOLD, 300), fill=RED)
        y = block(d, lines, font, step, 290, y + 20, fg)
        d.rectangle([290, y + 26, 410, y + 31], fill=RED)
        block(d, wrap(d, spec['by'], F(TYPE, 40), 1300), F(TYPE, 40), 52, 290, y + 52, SOFT)
    elif k == 'name':
        y = 380
        d.rectangle([290, y - 40, 410, y - 34], fill=RED)
        d.text((290, y), spec['name'], font=F(BOLD, 120), fill=fg)
        block(d, spec['lines'], F(TYPE, 46), 70, 290, y + 180, SOFT)
    elif k == 'number':
        font = F(BOLD, spec.get('size', 230)); y = 300
        d.text((W / 2 - d.textlength(spec['big'], font=font) / 2, y), spec['big'], font=font, fill=RED)
        lf, lines, step = fit(d, spec['label'], ROMAN, 1300, 300, [64, 56, 48])
        block(d, lines, lf, step, 0, y + spec.get('size', 230) * 1.25 + 30, fg, centre=W / 2)
    elif k == 'word':
        font = F(BOLD, 260)
        d.text((W / 2 - d.textlength(spec['text'], font=font) / 2, 380), spec['text'], font=font, fill=fg)
        if spec.get('small'): spaced(d, spec['small'].upper(), F(TYPE, 44), 0, 740, SOFT, centre=W / 2)
    elif k == 'notice':
        sheet = Image.new('RGB', (1240, 700), (244, 240, 228)); s = ImageDraw.Draw(sheet)
        s.rectangle([0, 0, 1239, 699], outline=INK, width=3); s.rectangle([18, 18, 1221, 681], outline=INK, width=1)
        spaced(s, spec['head'].upper(), F(TYPEB, 40), 0, 70, RED, track=5, centre=620)
        s.line([220, 140, 1020, 140], fill=INK, width=2)
        font, lines, step = fit(s, spec['text'], TYPE, 1040, 420, [58, 52, 46, 42, 38], gap=1.5)
        block(s, lines, font, step, 0, 190 + (420 - len(lines) * step) / 2, INK, centre=620)
        if spec.get('foot'): spaced(s, spec['foot'], F(TYPE, 30), 0, 630, SOFT, track=1, centre=620)
        shadow = Image.new('L', (W, H), 0); ImageDraw.Draw(shadow).rectangle([352, 204, 1592, 904], fill=120)
        im.paste(Image.new('RGB', (W, H), (60, 50, 40)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(16)))
        im.paste(sheet.rotate(-1.2, expand=True, fillcolor=None, resample=Image.BICUBIC), (330, 176), sheet.convert('L').point(lambda v: 255).rotate(-1.2, expand=True, resample=Image.BICUBIC))
    elif k == 'two':
        d.line([W / 2, 250, W / 2, 830], fill=SOFT, width=2)
        for i, col in enumerate(spec['cols']):
            if col is None: continue
            cx = 520 if i == 0 else 1400
            spaced(d, col['head'].upper(), F(BOLD, 84), 0, 270, RED, track=4, centre=cx)
            font, lines, step = fit(d, col['text'], ROMAN, 700, 300, [54, 48, 44], gap=1.36)
            y = block(d, lines, font, step, 0, 420, fg, centre=cx)
            block(d, wrap(d, col['by'], F(TYPE, 38), 700), F(TYPE, 38), 50, 0, y + 30, SOFT, centre=cx)
        if spec.get('foot'):
            font = F(BOLD, 76); d.text((W / 2 - d.textlength(spec['foot'], font=font) / 2, 880), spec['foot'], font=font, fill=fg)
    elif k == 'pair':     # two short lines, one above the other, the second in red
        f1, f2 = F(BOLD, 150), F(ITALIC, 76)
        d.text((W / 2 - d.textlength(spec['big'], font=f1) / 2, 360), spec['big'], font=f1, fill=fg)
        d.rectangle([W / 2 - 60, 580, W / 2 + 60, 586], fill=RED)
        d.text((W / 2 - d.textlength(spec['small'], font=f2) / 2, 630), spec['small'], font=f2, fill=RED)
    elif k == 'title':
        font, lines, step = fit(d, spec['text'], BOLD, 1500, 520, [112, 100, 88])
        y = 540 - len(lines) * step / 2 - 20
        d.rectangle([W / 2 - 60, y - 46, W / 2 + 60, y - 40], fill=RED)
        block(d, lines, font, step, 0, y, fg, centre=W / 2)
    elif k == 'end':
        logo = Image.open(os.path.join(root, '..', '..', 'brand', 'logo.png')).convert('RGB').resize((300, 300), Image.LANCZOS)
        mask = Image.new('L', (300, 300), 0); ImageDraw.Draw(mask).ellipse([0, 0, 299, 299], fill=255)
        im.paste(logo, (W // 2 - 150, 170), mask)
        font = F(BOLD, 96); d.text((W / 2 - d.textlength(spec['name'], font=font) / 2, 520), spec['name'], font=font, fill=fg)
        spaced(d, spec['line'].upper(), F(TYPE, 44), 0, 670, RED, centre=W / 2)
        if spec.get('small'):
            font, lines, step = fit(d, spec['small'], ROMAN, 1300, 200, [52, 46])
            block(d, lines, font, step, 0, 780, SOFT, centre=W / 2)
    return im

BAND = 100   # height of the still caption strip at the foot of a photograph

def plate(path, cap=None):
    """A photograph on the paper background. Returns the frame, the photo's box, and the caption strip (or None).

    The strip is pasted on after the zoom, so the caption stays still and whole while the photograph moves above it."""
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    room = H - BAND if cap else H
    scale = min(1700 / im.width, (room - 100) / im.height, 2.4)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    bg = texture(PAPER); x = (W - im.width) // 2; y = (room - im.height) // 2
    strip = None
    if cap:
        strip = bg.crop((0, H - BAND - 24, W, H)); d = ImageDraw.Draw(strip); size = 38
        while d.textlength(cap, font=F(TYPE, size)) > W - 160 and size > 26: size -= 2
        font = F(TYPE, size); d.text(((W - d.textlength(cap, font=font)) / 2, 24 + (BAND - size) / 2 - 8), cap, font=font, fill=SOFT)
        fade = Image.new('L', strip.size, 255); fd = ImageDraw.Draw(fade)
        for i in range(24): fd.line([(0, i), (W, i)], fill=round(255 * i / 24))
        strip.putalpha(fade)
    shadow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(shadow).rectangle([x + 10, y + 14, x + im.width + 10, y + im.height + 14], fill=120)
    bg.paste(Image.new('RGB', (W, H), (60, 50, 40)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(bg); d.rectangle([x - 6, y - 6, x + im.width + 5, y + im.height + 5], fill=(250, 247, 240), outline=INK, width=1)
    bg.paste(im, (x, y))
    return bg, (x, y, x + im.width, y + im.height), strip

# ---------------------------------------------------------------- timing

def load(ep):
    spec = importlib.util.spec_from_file_location('edit', os.path.join(ep, 'edit.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

norm = lambda t: re.findall(r"[a-z']+", t.lower().replace('-', ' ').replace('’', "'"))

def clock(ep):
    """Returns a function giving the time, in the full recording, at which an anchor is spoken."""
    a = json.load(open(os.path.join(ep, 'voice', 'align.json'))); s2t = {int(k): v for k, v in a['s2t'].items()}; pstart = a['pstart']
    paras = [p.strip() for p in re.split(r'\n\s*\n', open(os.path.join(ep, 'narration.txt')).read()) if p.strip()]
    def at(anchor):
        line, _, phrase = str(anchor).partition(':'); p = (int(line) - 1) // 2; idx = pstart[p]
        if phrase:
            words, want = norm(paras[p]), norm(phrase)
            hit = next((i for i in range(len(words)) if words[i:i + len(want)] == want), None)
            if hit is None: raise SystemExit(f'phrase not found in line {line}: {phrase}')
            idx += hit
        for j in range(idx, idx + 12):
            if j in s2t: return s2t[j][0]
        raise SystemExit(f'no timing near {anchor}')
    return at

def durations(ep, n):
    return [float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(ep, 'voice', f'{k:02d}.mp3')]))
            for k in range(1, n + 1)]

def schedule(ep, m):
    """For every section: its length in seconds and its shots as (start, kind, ref, options), times from the section's first frame."""
    at = clock(ep); dur = durations(ep, len(m.SHOTS)); out = []; offset = 0.0
    for k, shots in enumerate(m.SHOTS):
        total = LEAD + dur[k] + (m.LAST_TAIL if k == len(m.SHOTS) - 1 else TAIL); rows = []
        for i, s in enumerate(shots):
            anchor, kind, ref = s[0], s[1], s[2]; opts = s[3] if len(s) > 3 else {}
            t = 0.0 if i == 0 else max(0.0, at(anchor) - offset + LEAD - 0.25 + opts.get('shift', 0))
            rows.append([t, kind, ref, opts, anchor])
        for same in ([r for r in rows if r[1] == 'card'], [r for r in rows if r[1] != 'card']):
            for i in range(len(same) - 1):
                if same[i + 1][0] - same[i][0] < 1.2: print(f'  WARNING section {k + 1}: shot at {same[i][4]} lasts {same[i + 1][0] - same[i][0]:.1f}s')
        out.append((total, rows)); offset += dur[k]
    return out

# ---------------------------------------------------------------- drawing frames

def bands(im, blank):
    """The rows of a card that hold something (a line of text, a rule, a slip of paper), top to bottom, as (first, last) row pairs."""
    diff = np.abs(np.asarray(im, dtype=np.int16) - np.asarray(blank, dtype=np.int16)).max(axis=2) > 28
    rows = np.flatnonzero(diff.any(axis=1)); out = []
    for y in rows:
        if out and y - out[-1][1] < 26: out[-1][1] = y
        else: out.append([y, y])
    return [(max(12, y0 - 12), min(H, y1 + 13)) for y0, y1 in out]

_vig = []
def vignette():
    """A soft darkening toward the corners, as a lens gives."""
    if not _vig:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / math.sqrt(2)
        _vig.append(Image.fromarray((np.clip((r - 0.5) / 0.5, 0, 1) ** 2 * 54).astype(np.uint8)))
        _vig.append(Image.new('RGB', (W, H), (18, 14, 10)))
    return _vig

class Shot:
    """One shot: a still image, a camera move across it, and (for cards) the lines of text arriving one after another."""
    def __init__(self, ep, m, row, end, index):
        self.t0, kind, ref, opts, _ = row; self.t1 = end + MIX; self.kind = kind
        self.strip = None; self.rows = None; self.cut = bool(opts.get('cut')); mid = (W / 2, H / 2)
        if kind == 'card':
            spec = m.CARDS[ref]; dark = spec['kind'] == 'statement'; self.cut = self.cut or dark
            self.im = card(spec, ep); a, b, ca, cb = 1.0, 1.02, mid, mid
            self.blank = np.asarray(texture(INK if dark else PAPER, seed=11 if dark else 7), dtype=np.float32)
            self.full = np.asarray(self.im, dtype=np.float32); self.rows = bands(self.im, self.blank)
            self.step = min(0.32, max(0.08, (end - self.t0 - 1.5) * 0.4 / max(1, len(self.rows))))
            self.shown = self.t0 + 0.2 + (len(self.rows) - 1) * self.step + 0.5
        elif kind == 'map':
            self.im = Image.open(os.path.join(ep, 'pictures', 'maps', ref)).convert('RGB').resize((W, H), Image.LANCZOS)
            fx, fy = opts.get('focus', (0.5, 0.5)); a, b, ca, cb = 1.0, opts.get('zoom', 1.12), mid, (fx * W, fy * H)
        else:
            cap = opts.get('cap', m.CAPTIONS.get(ref)); self.im, box, self.strip = plate(os.path.join(ep, 'pictures', ref), cap)
            long = self.t1 - self.t0 > 12; pw, ph = box[2] - box[0], box[3] - box[1]
            fx, fy = opts.get('focus', (0.5, 0.5)); focus = (box[0] + fx * pw, box[1] + fy * ph)
            pick = (zlib.crc32(ref.encode()) + index) % 5
            if any(k in opts for k in ('focus', 'zoom', 'out', 'start')) or pick in (0, 1, 3):
                z = opts.get('zoom', (1.11 if long else 1.07) + (pick - 2) * 0.008)
                if opts.get('out') or (pick == 1 and 'focus' not in opts): a, b = z, 1.0
                else: a, b = opts.get('start', 1.0), z
                at = lambda s: tuple(mid[i] + (focus[i] - mid[i]) * (s - 1.0) / max(1e-6, z - 1.0) for i in (0, 1))
                ca, cb = at(a), at(b)
            else:                                   # a slow pan along the photograph's longer side
                a = b = 1.09; vw, vh = W / a, H / a; sign = 1 if pick == 2 else -1
                if pw >= ph: d = min((W - vw) / 2, max(0.0, (vw - pw) / 2) + 36); ca, cb = (focus[0] - sign * d, focus[1]), (focus[0] + sign * d, focus[1])
                else: d = min((H - vh) / 2, max(0.0, (vh - ph) / 2) + 30); ca, cb = (focus[0], focus[1] + sign * d), (focus[0], focus[1] - sign * d)
        self.a, self.b, self.ca, self.cb = a, b, ca, cb
    def still(self, t):
        """The card as it stands at time t: each line fades up and settles into place a moment after the one above it."""
        if self.rows is None or t >= self.shown: return self.im
        arr = self.blank.copy()
        for i, (y0, y1) in enumerate(self.rows):
            e = min(1.0, max(0.0, (t - self.t0 - 0.2 - i * self.step) / 0.5))
            if e <= 0: continue
            e = e * e * (3 - 2 * e); d = round((1 - e) * 10)
            arr[y0:y1] = self.blank[y0:y1] * (1 - e) + self.full[y0 - d:y1 - d] * e
        return Image.fromarray(arr.astype(np.uint8))
    def frame(self, t):
        u = min(1.0, max(0.0, (t - self.t0) / (self.t1 - self.t0))); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5
        s = self.a + (self.b - self.a) * u; w, h = W / s, H / s
        cx = self.ca[0] + (self.cb[0] - self.ca[0]) * u; cy = self.ca[1] + (self.cb[1] - self.ca[1]) * u
        x0 = min(max(0.0, cx - w / 2), W - w); y0 = min(max(0.0, cy - h / 2), H - h)
        out = self.still(t).resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
        if self.strip is not None: out.paste(self.strip, (0, H - self.strip.height), self.strip)
        return out

def render(ep, m, sched, k, out):
    total, rows = sched[k]; n = round(total * FPS); paper = Image.new('RGB', (W, H), PAPER); mask, dark = vignette()
    shots = [Shot(ep, m, r, rows[i + 1][0] if i + 1 < len(rows) else total, i) for i, r in enumerate(rows)]
    video = os.path.join(out, f'section-{k + 1:02d}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-pix_fmt', 'yuv420p', '-g', '60', video], stdin=subprocess.PIPE)
    i = 0
    for f in range(n):
        t = f / FPS
        while i + 1 < len(shots) and t >= shots[i + 1].t0: i += 1
        fr = shots[i].frame(t)
        if i > 0 and not shots[i].cut and t - shots[i].t0 < MIX: fr = Image.blend(shots[i - 1].frame(t), fr, (t - shots[i].t0) / MIX)   # dissolve, unless the shot cuts in
        fr.paste(dark, (0, 0), mask)
        if t < DIP: fr = Image.blend(paper, fr, t / DIP)
        elif total - t < DIP + 0.1: fr = Image.blend(paper, fr, max(0.0, (total - t - 0.1) / DIP))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    wav = os.path.join(out, f'section-{k + 1:02d}.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(ep, 'voice', f'{k + 1:02d}.mp3'), '-af',
                    f'adelay={int(LEAD * 1000)}:all=1,apad=whole_dur={n / FPS:.5f},volume=-1.5dB', '-t', f'{n / FPS:.5f}', '-ar', '48000', '-ac', '2', wav], check=True)
    print(f'section {k + 1:02d}: {n / FPS:.1f}s, {len(shots)} shots', flush=True)

# Quiet room tone laid under the whole voice track, so the gaps between sentences are a room's hush and not dead digital silence.
TONE = 'anoisesrc=color=brown:sample_rate=48000:amplitude=0.5:seed=5,highpass=f=70,lowpass=f=4200,volume=-28dB,aformat=channel_layouts=stereo'

def join(ep, m, out):
    n = len(m.SHOTS)
    with open(os.path.join(out, 'video.txt'), 'w') as f: f.writelines(f"file 'section-{k:02d}.mp4'\n" for k in range(1, n + 1))
    with open(os.path.join(out, 'audio.txt'), 'w') as f: f.writelines(f"file 'section-{k:02d}.wav'\n" for k in range(1, n + 1))
    final = os.path.join(out, m.OUTPUT)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(out, 'video.txt'), '-f', 'concat', '-safe', '0', '-i',
                    os.path.join(out, 'audio.txt'), '-filter_complex', f'{TONE}[tone];[1:a][tone]amix=inputs=2:duration=first:normalize=0[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final], check=True)
    print('written', final)

def main():
    ep, what = os.path.abspath(sys.argv[1]), sys.argv[2]; m = load(ep)
    out = os.environ.get('VIDEO_OUT', os.path.join(ep, 'video')); os.makedirs(out, exist_ok=True)
    dark = getattr(m, 'STYLE', 'paper') == 'dark'    # video 3 on: full-screen pictures with text over them (tools/video/dark.py)
    if dark: import dark as D
    if what == 'cards':
        os.makedirs(os.path.join(ep, 'cards'), exist_ok=True)
        for name, spec in m.CARDS.items():
            if dark:
                im = Image.new('RGBA', (W, H), (70, 66, 60, 255)); im.alpha_composite(D.overlay(spec, ep)); im.convert('RGB').save(os.path.join(ep, 'cards', name + '.png'))
            else: card(spec, ep).save(os.path.join(ep, 'cards', name + '.png'))
        print(len(m.CARDS), 'cards'); return
    sched = schedule(ep, m)
    if dark and what == 'plan': D.plan(sched); return
    if dark and what == 'still': print(D.frame_at(ep, m, sched, int(sys.argv[3]) - 1, float(sys.argv[4]))); return
    if dark and what == 'render':
        for k in ([int(x) - 1 for x in sys.argv[3:]] or range(len(sched))): D.render(ep, m, sched, k, out)
        return
    if what == 'plan':
        for k, (total, rows) in enumerate(sched):
            print(f'--- section {k + 1:02d}  {total:.1f}s')
            for i, r in enumerate(rows):
                end = rows[i + 1][0] if i + 1 < len(rows) else total
                print(f'  {r[0]:6.1f}  {end - r[0]:5.1f}s  {r[1]:5s} {r[2]}')
    elif what == 'render':
        for k in ([int(x) - 1 for x in sys.argv[3:]] or range(len(sched))): render(ep, m, sched, k, out)
    elif what == 'join': join(ep, m, out)

if __name__ == '__main__':
    main()
