import sys, json, re, subprocess, os
words = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2])); script = open(sys.argv[3]).read(); audio = sys.argv[4]; outdir = sys.argv[5]
paras = [p.strip() for p in re.split(r'\n\s*\n', script) if p.strip()]
# section starts come from the episode's voiceover.json (sections[i][1]), passed as the 6th argument
marks = [sec[1] for sec in json.load(open(sys.argv[6]))['sections']]
s2t = {int(k): v for k, v in A['s2t'].items()}
total = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]))
cuts = [0.0]
for m in marks[1:]:
    pi = next(i for i, p in enumerate(paras) if p.startswith(m)); si = A['pstart'][pi]
    lo = max(k for k in s2t if k < si); hi = min(k for k in s2t if k >= si)
    t0, t1 = s2t[lo][1], s2t[hi][0]
    seq = [w for w in words if w['end'] >= t0 - 0.01 and w['start'] <= t1 + 0.01]
    gaps = [(seq[i + 1]['start'] - seq[i]['end'], (seq[i + 1]['start'] + seq[i]['end']) / 2) for i in range(len(seq) - 1)]
    g, c = max(gaps)
    cuts.append(c); print(f'{m[:28]:30s} gap {g:4.2f}s  cut at {c:7.2f}  (matched words {si - lo} before, {hi - si} after)')
cuts.append(total)
os.makedirs(outdir, exist_ok=True)
for k in range(len(marks)):
    a, b = cuts[k], cuts[k + 1]
    out = os.path.join(outdir, f'{k+1:02d}.mp3')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',audio,'-c','copy',out], check=True)
    d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
    print(f'{k+1:02d}.mp3  {int(d//60)}:{d%60:04.1f}')
