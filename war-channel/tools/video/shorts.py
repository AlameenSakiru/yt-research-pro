"""Vertical Shorts (1080x1920) cut from a finished episode, with word captions from the voice alignment.

Usage: python3 tools/video/shorts.py episodes/03-bastogne

The episode's edit.py lists SHORTS = [(name, first_anchor, last_anchor, hook_line_1, hook_line_2), ...].
A Short runs from the first anchor to the end of the last anchor's paragraph. The finished episode's picture
(a 4:3 window from the middle of the 16:9 frame) sits under a two-line hook; captions are burned in below it.
Output: <episode>/video/shorts/<name>.mp4
"""
import os, re, sys, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import build
from build import norm, LEAD, TAIL

AMBER = '&H0041A4D9&'      # ASS colours are &HAABBGGRR
WHITE = '&H00DCE8EE&'

def word_times(ep):
    """Every spoken word of the script, as (paragraph line, word, start time in the joined voice sections)."""
    a = json.load(open(os.path.join(ep, 'voice', 'align.json'))); s2t = {int(k): v for k, v in a['s2t'].items()}
    paras = [p.strip() for p in re.split(r'\n\s*\n', open(os.path.join(ep, 'narration.txt')).read()) if p.strip()]
    out = []
    for p, text in enumerate(paras):
        idx = a['pstart'][p]
        for w in text.split():
            n = len(norm(w)); t = next((s2t[j][0] for j in range(idx, idx + 12) if j in s2t), None)
            out.append((2 * p + 1, w, t)); idx += n
    return out

def ass_time(t):
    t = max(0.0, t); return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'

def chunks(words):
    """Captions of up to three words, broken after punctuation."""
    out, cur = [], []
    for w, t in words:
        cur.append((w, t))
        if len(cur) == 3 or re.search(r'[.,;:!?"]$', w) or sum(len(x) for x, _ in cur) > 16:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def main():
    ep = sys.argv[1]; m = build.load(ep)
    sched = build.schedule(ep, m); dur = build.durations(ep, len(m.SHOTS))
    starts, off = [], 0.0                                    # where each section starts in the finished video
    for total, _ in sched: starts.append(off); off += total
    vstart = [sum(dur[:k]) for k in range(len(dur))]        # and in the joined voice sections
    first_line = [int(str(s[0][0]).split(':')[0]) for s in m.SHOTS]
    def section(line): return max(k for k in range(len(first_line)) if first_line[k] <= line)
    def video_t(line, t): k = section(line); return starts[k] + LEAD + (t - vstart[k])
    words = word_times(ep); at = build.clock(ep)
    master = os.path.join(ep, 'video', m.OUTPUT); outdir = os.path.join(ep, 'video', 'shorts'); os.makedirs(outdir, exist_ok=True)
    for name, a0, a1, hook1, hook2 in m.SHORTS:
        l0, l1 = int(a0.split(':')[0]), int(a1.split(':')[0])
        t0 = video_t(l0, at(a0)) - 0.35
        nxt = [w for w in words if w[0] > l1 and w[2] is not None]
        last = [w for w in words if w[0] == l1 and w[2] is not None][-1]
        t1 = video_t(l1, nxt[0][2]) - 0.1 if nxt and section(nxt[0][0]) == section(l1) else video_t(l1, last[2]) + 1.0
        said = [(w, video_t(l, t) - t0) for l, w, t in words if t is not None and l0 <= l <= l1 and video_t(l, t) >= t0 + 0.2]
        lines = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', '',
                 '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
                 f'Style: Hook,Inter ExtraBold,76,{WHITE},{WHITE},&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,60,60,0,1',
                 f'Style: Cap,Inter ExtraBold,74,{WHITE},{WHITE},&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,60,60,0,1',
                 f'Style: Tag,Inter Medium,38,&H0098A4AC&,&H0098A4AC&,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,2,60,60,150,1',
                 '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
        end = ass_time(t1 - t0)
        lines.append(f'Dialogue: 0,0:00:00.00,{end},Hook,,0,0,0,,{{\\pos(540,250)}}{hook1.upper()}\\N{{\\c{AMBER}}}{hook2.upper()}')
        lines.append(f'Dialogue: 0,0:00:00.00,{end},Tag,,0,0,0,,THE FULL STORY IS ON THE CHANNEL')
        cs = chunks(said)
        for i, c in enumerate(cs):
            s = c[0][1]; e = cs[i + 1][0][1] if i + 1 < len(cs) else (t1 - t0)
            txt = ' '.join(w for w, _ in c).strip('"“”').replace('"', '').upper()
            lines.append(f'Dialogue: 1,{ass_time(s)},{ass_time(min(e, s + 2.6))},Cap,,0,0,0,,{{\\pos(540,1520)}}{txt}')
        ass = os.path.join(outdir, name + '.ass'); open(ass, 'w').write('\n'.join(lines) + '\n')
        out = os.path.join(outdir, name + '.mp4'); d = t1 - t0
        vf = (f'[0:v]crop=1440:1080:240:0,scale=1080:810[pic];color=c=0x100f0e:s=1080x1920:r=30:d={d:.2f}[bg];'
              f'[bg][pic]overlay=0:600:shortest=1,ass={ass},fade=t=in:st=0:d=0.3,fade=t=out:st={d - 0.5:.2f}:d=0.5[v];'
              f'[0:a]afade=t=in:st=0:d=0.2,afade=t=out:st={d - 0.5:.2f}:d=0.5[a]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.2f}', '-t', f'{d:.2f}', '-i', master, '-filter_complex', vf,
                        '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
        print(f'{name}: {d:.1f}s  from {t0:.1f}s in the episode  -> {out}')

if __name__ == '__main__':
    main()
