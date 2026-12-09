"""Search the Harry S. Truman Library's photograph collection and record each hit with its rights statement.

Usage: python3 truman.py searches.json out_dir            list the records (no pictures)
       python3 truman.py --fetch out_dir                  download the pictures of the records already listed

searches.json is {"section name": ["search words", ...], ...}.
The library states the rights of every photograph on its record page; that statement is saved word for word,
so a picture is only used when the library itself says it is in the public domain.
"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

UA = 'history-video-research/1.0'
SITE = 'https://www.trumanlibrary.gov'

def get(url, binary=False):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=90) as r:
                data = r.read()
            return data if binary else data.decode('utf-8', 'replace')
        except Exception as e:
            if attempt == 2: print('FAILED', url, str(e)[:80], flush=True)
            time.sleep(5)

def text(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def field(body, name, stops):
    m = re.search(re.escape(name) + r'\s+(.*?)\s+(?:' + '|'.join(re.escape(s) for s in stops) + r')', body)
    return m.group(1).strip() if m else ''

def record(path):
    page = get(SITE + path)
    if not page: return None
    at = page.find('block-page-title-block'); body = text(page[at - 40:at + 9000]) if at > 0 else ''
    img = re.search(r'(?:src|href)="(https://catalog\.archives\.gov/[^"]+\.(?:jpg|jpeg|png))"', page)
    return {
        'accession': field(body, 'Accession Number', ['Printer-Friendly', 'NAID', 'Order This']).split(' ')[0],
        'rights': field(body, 'Rights', ['Note: If you use', 'Harry S. Truman Library', 'Attention media']),
        'description': field(body, 'Description', ['Date(s)', 'People Pictured', 'Photographer', 'Related Collection'])[:900],
        'date': field(body, 'Date(s)', ['People Pictured', 'Photographer', 'Related Collection', 'Find', 'Share', '<'])[:60],
        'image': img.group(1) if img else '',
    }

def listing(searches, out):
    os.makedirs(out, exist_ok=True)
    fn = os.path.join(out, 'records.json')
    recs = json.load(open(fn)) if os.path.exists(fn) else {}
    for section, phrases in searches.items():
        for q in phrases:
            page = get(SITE + '/photographs?' + urllib.parse.urlencode({'search': q})); time.sleep(1.5)
            hits = re.findall(r'href="(/photograph-records/[^"]+)"[^>]*>(.*?)</a>', page or '', re.S)
            new = 0
            for path, title in hits:
                if path in recs:
                    if section not in recs[path]['sections']: recs[path]['sections'].append(section)
                    continue
                r = record(path); time.sleep(1.2)
                if not r: continue
                r.update({'page': SITE + path, 'title': text(title), 'sections': [section], 'found_by': q}); recs[path] = r; new += 1
            print(f'{section:12s} {q:38s} hits {len(hits):3d}  new {new}', flush=True)
            json.dump(recs, open(fn, 'w'), indent=1)
    print('records', len(recs), ' public domain', sum(1 for r in recs.values() if 'public domain' in r['rights'].lower()))

def fetch(out):
    fn = os.path.join(out, 'records.json'); recs = json.load(open(fn))
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    for r in recs.values():
        if not r['image'] or not r['accession']: continue
        f = os.path.join(out, 'img', r['accession'] + '.jpg')
        if not os.path.exists(f):
            b = get(r['image'], binary=True); time.sleep(1.0)
            if b: open(f, 'wb').write(b)
        r['file'] = f if os.path.exists(f) else None
    json.dump(recs, open(fn, 'w'), indent=1)
    print('saved', sum(1 for r in recs.values() if r.get('file')), 'of', len(recs))

if __name__ == '__main__':
    if sys.argv[1] == '--fetch': fetch(sys.argv[2])
    else: listing(json.load(open(sys.argv[1])), sys.argv[2])
