"""Download the chosen pictures at editing size and write the credit sheet.

Usage: python3 fetch.py candidates.json picks.json out_dir
picks.json is a list of {"id": candidate id, "section": "01-road", "use": "what it shows / where it goes"}.
Pictures are saved at up to 1920 pixels wide (one of the archive's standard sizes). Writes out_dir/credits.md and out_dir/credits.json.
"""
import json, os, re, sys, time, urllib.request, urllib.error
from sheet import licence_class

# The archive asks automated programs to give a contact. It is read from the PICTURE_CONTACT
# environment variable, set by the channel owner, so that no address is written into this repository.
UA = 'SeenFromTheOtherSide-picture-research/1.0 (%s) python-urllib' % (os.environ.get('PICTURE_CONTACT') or 'no contact set')

def download(url, fn):
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=90) as r: data = r.read()
            open(fn, 'wb').write(data); return len(data)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(int(e.headers.get('Retry-After') or 15) + 5); continue
            return 0 if e.code in (400, 404) else None
        except Exception:
            time.sleep(5)
    return None

def main():
    cands = {c['id']: c for c in json.load(open(sys.argv[1]))}; picks = json.load(open(sys.argv[2])); out = sys.argv[3]
    rows, n = [], {}
    for p in picks:
        c = cands[p['id']]; sec = p['section']; n[sec] = n.get(sec, 0) + 1
        ext = os.path.splitext(c['title'])[1].lower() or '.jpg'
        os.makedirs(os.path.join(out, sec), exist_ok=True)
        fn = os.path.join(out, sec, f"{sec[:2]}-{n[sec]:02d}{'.jpg' if ext in ('.tif', '.tiff', '.png', '.jpeg') and c['w'] > 1920 else ext}")
        original = re.sub(r'/thumb(/.+)/[^/]+$', r'\1', c['thumb'])
        big = re.sub(r'/\d+px-', '/1920px-', c['thumb']) if (c['w'] or 0) > 1920 else original
        if not os.path.exists(fn):
            size = download(big, fn)
            if not size and big != original: size = download(original, fn)
            print(f"{fn}  {'ok' if size else 'FAILED'}  {size}", flush=True); time.sleep(1.5)
            if not size: continue
        rows.append({'file': os.path.relpath(fn, out), 'section': sec, 'use': p['use'], 'title': c['title'], 'page': c['page'], 'licence': c['licence'],
                     'class': licence_class(c), 'artist': c['artist'], 'credit': c['credit'], 'date': c['date'], 'desc': c['desc']})
    json.dump(rows, open(os.path.join(out, 'credits.json'), 'w'), indent=1)
    print('saved', len(rows))

if __name__ == '__main__':
    main()
