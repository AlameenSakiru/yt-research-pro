"""Search Wikimedia Commons for candidate pictures and record their licence details.

Usage: python3 search.py queries.json out_dir
queries.json maps a section name to a list of search phrases.
Writes out_dir/candidates.json and small thumbnails in out_dir/thumbs/.
"""
import json, os, re, sys, time, html, urllib.parse, urllib.request, urllib.error

API = 'https://commons.wikimedia.org/w/api.php'
# The archive asks automated programs to give a contact. It is read from the PICTURE_CONTACT
# environment variable, set by the channel owner, so that no address is written into this repository.
UA = 'SeenFromTheOtherSide-picture-research/1.0 (%s) python-urllib' % (os.environ.get('PICTURE_CONTACT') or 'no contact set')

def get(url, binary=False):
    """One polite request. Waits as long as the site asks when it says to slow down."""
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            return data if binary else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get('Retry-After') or 15) + 5
                print(f'  asked to slow down, waiting {wait}s', flush=True); time.sleep(wait); continue
            print('FAILED', e.code, url[:100], file=sys.stderr, flush=True); return None
        except Exception as e:
            if attempt == 4:
                print('FAILED', url[:100], e, file=sys.stderr, flush=True); return None
            time.sleep(5)
    return None

def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def search(phrase, limit=12):
    q = urllib.parse.urlencode({
        'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': phrase, 'gsrnamespace': 6,
        'gsrlimit': limit, 'prop': 'imageinfo', 'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 320})
    d = get(API + '?' + q) or {}
    out = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
        g = lambda k: clean(m.get(k, {}).get('value', ''))
        out.append({'title': p['title'], 'rank': p.get('index', 99), 'mime': ii.get('mime'), 'w': ii.get('width'), 'h': ii.get('height'),
                    'thumb': ii.get('thumburl'), 'page': ii.get('descriptionurl'), 'licence': g('LicenseShortName'),
                    'usage': g('UsageTerms'), 'artist': g('Artist')[:160], 'credit': g('Credit')[:200], 'date': g('DateTimeOriginal')[:60],
                    'desc': g('ImageDescription')[:400], 'restrictions': g('Restrictions'), 'copyrighted': g('Copyrighted')})
    return sorted(out, key=lambda x: x['rank'])

def main():
    queries = json.load(open(sys.argv[1])); out_dir = sys.argv[2]
    os.makedirs(os.path.join(out_dir, 'thumbs'), exist_ok=True)
    seen, cands = {}, []
    for section, phrases in queries.items():
        for ph in phrases:
            res = search(ph); kept = 0
            for r in res:
                if r['title'] in seen or not r['thumb']: continue
                if (r['mime'] or '').startswith('image/') and min(r['w'] or 0, r['h'] or 0) < 500: continue
                r['section'], r['query'], r['id'] = section, ph, len(cands)
                seen[r['title']] = 1; cands.append(r); kept += 1
            print(f'{section:10s} {ph[:50]:50s} found {len(res):2d} new {kept:2d}', flush=True)
            time.sleep(4)
    json.dump(cands, open(os.path.join(out_dir, 'candidates.json'), 'w'), indent=1)
    for c in cands:
        fn = os.path.join(out_dir, 'thumbs', f"{c['id']:04d}.jpg")
        if not os.path.exists(fn):
            b = get(c['thumb'], binary=True)
            if b: open(fn, 'wb').write(b)
            time.sleep(1.0)
    json.dump(cands, open(os.path.join(out_dir, 'candidates.json'), 'w'), indent=1)
    print('candidates', len(cands), flush=True)

if __name__ == '__main__':
    main()
