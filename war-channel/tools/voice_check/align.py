import sys, json, re, difflib
words = json.load(open(sys.argv[1])); script = open(sys.argv[2]).read()
paras = [p.strip() for p in re.split(r'\n\s*\n', script) if p.strip()]
norm = lambda t: re.findall(r"[a-z']+", t.lower().replace('-', ' ').replace('’', "'"))
sw = []; pstart = []
for p in paras:
    pstart.append(len(sw)); sw += norm(p)
tw = [w['word'] for w in words]
sm = difflib.SequenceMatcher(None, sw, tw, autojunk=False)
ops = sm.get_opcodes()
eq = sum(i2 - i1 for t, i1, i2, j1, j2 in ops if t == 'equal')
print('script words', len(sw), 'heard', len(tw), 'matched', eq, f'{eq/len(sw)*100:.1f}%')
# map script index -> time
s2t = {}
for t, i1, i2, j1, j2 in ops:
    if t == 'equal':
        for k in range(i2 - i1): s2t[i1 + k] = (words[j1 + k]['start'], words[j1 + k]['end'])
def tm(x): return f'{int(x//60)}:{x%60:04.1f}'
print('--- differences (script -> heard)')
for t, i1, i2, j1, j2 in ops:
    if t == 'equal': continue
    at = words[min(j1, len(words)-1)]['start']
    print(f'{tm(at):>7}  {t:8s} [{" ".join(sw[i1:i2])}] -> [{" ".join(tw[j1:j2])}]')
json.dump({'s2t': {str(k): v for k, v in s2t.items()}, 'pstart': pstart, 'n': len(sw)}, open(sys.argv[3], 'w'))
