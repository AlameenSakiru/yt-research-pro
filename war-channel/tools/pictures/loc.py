"""Search the Library of Congress Prints & Photographs catalogue and fetch chosen pictures with their rights statements.

Usage: python3 loc.py search queries.json out.json      queries.json: {"section": ["phrase", ...], ...}
       python3 loc.py fetch  out.json picks.json pictures_dir
picks.json is a list of {"id": catalogue number (pk), "section": "02-tunisia", "use": "..."}.
A picture is fetched only if the library says "No known restrictions on publication" AND the record shows it is a
US government work (FSA/OWI collection, or a note naming the US Army, Signal Corps, Navy or Office of War Information).
The record's own words go into credits.json. Uses the catalogue's fast JSON search; requests are spaced out.
"""
import io, json, os, sys, time, urllib.parse, urllib.request, urllib.error
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

UA = 'history-video-research/1.0'

def get(url, binary=False):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=120) as r:
                data = r.read()
            return data if binary else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(20 * (attempt + 1)); continue
            print('HTTP', e.code, url[:120], flush=True); return None
        except Exception as e:
            print('ERR', str(e)[:80], flush=True); time.sleep(8)

def search(qfile, out):
    queries = json.load(open(qfile)); res = json.load(open(out)) if os.path.exists(out) else {}
    for sec, qs in queries.items():
        for q in qs:
            d = get('https://www.loc.gov/pictures/search/?' + urllib.parse.urlencode({'q': q, 'fo': 'json', 'c': 100})); time.sleep(3)
            if not d: continue
            n = 0
            for r in d.get('results', []):
                pk = r.get('pk')
                if not pk or pk in res or not (r.get('image') or {}).get('full'): continue
                res[pk] = dict(id=pk, section=sec, query=q, title=r.get('title', ''), date=r.get('created_published_date') or '',
                               collection=r.get('collection') or [], thumb=r['image'].get('thumb'), item=r['links']['item'])
                n += 1
            print(f'{sec:14s} {q[:55]:55s} +{n}', flush=True)
            json.dump(res, open(out, 'w'), indent=1)

GOV = ('u.s. army', 'signal corps', 'usstaf', 'army air forces', 'office of war information', 'farm security administration', 'u.s. navy', 'navy photograph',
       'u.s. government', 'army air forces', 'coast guard')

def fetch(out, picks, root):
    res = json.load(open(out)); picks = json.load(open(picks))
    cpath = os.path.join(root, 'credits.json'); credits = json.load(open(cpath)) if os.path.exists(cpath) else []
    have = {c['file'] for c in credits}
    for p in picks:
        fn = os.path.join(p['section'], f"loc-{p['id'].replace('.', '-')}.jpg")
        if fn in have: continue
        r = res[p['id']]
        d = get(r['item'] + '?fo=json'); time.sleep(3)
        if not d: print('no record', p['id']); continue
        it = d['item']; rights = it.get('rights_information') or ''
        notes = ' '.join(n.get('note') or '' for n in (it.get('notes') or []))
        words = ' '.join([notes, json.dumps(it.get('collections') or []), ' '.join(r['collection']), json.dumps(it.get('creators') or [])]).lower()
        gov = 'fsa' in r['collection'] or any(w in words for w in GOV)
        if 'no known restrictions' not in rights.lower() or not gov:
            print('REFUSED', p['id'], '|', rights[:80], '|', notes[:80]); continue
        rs = (d.get('resources') or [{}])[0]
        url = rs.get('larger') if (rs.get('larger_s') or 0) and (rs.get('larger_s') or 0) < 120e6 else None
        data = get(url, binary=True) if url else None; time.sleep(3)
        if not data and rs.get('large'): data = get(rs['large'], binary=True)
        if not data: print('download failed', p['id']); continue
        im = Image.open(io.BytesIO(data)); im = im.convert('L' if im.mode in ('1', 'L', 'I;16', 'I') else 'RGB')
        if im.width > 2400: im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
        os.makedirs(os.path.join(root, p['section']), exist_ok=True); im.save(os.path.join(root, fn), quality=92)
        credits.append(dict(file=fn, section=p['section'], use=p.get('use', ''), title=r['title'], date=r['date'],
                            source='Library of Congress, ' + r['item'], rights=rights, origin=notes[:200]))
        print('ok', fn, im.size, flush=True)
        json.dump(credits, open(cpath, 'w'), indent=1, ensure_ascii=False)
    with open(os.path.join(root, 'credits.md'), 'w') as f:
        f.write('# Picture credits\n\nEvery picture is a US government photograph that the Library of Congress lists with no known restrictions on publication.\n\n')
        for c in credits:
            f.write(f"- `{c['file']}`: {c['title']} ({c['date']}). {c['source']}. {c['origin']} Rights: {c['rights']}\n")

if __name__ == '__main__':
    {'search': lambda: search(sys.argv[2], sys.argv[3]), 'fetch': lambda: fetch(sys.argv[2], sys.argv[3], sys.argv[4])}[sys.argv[1]]()
