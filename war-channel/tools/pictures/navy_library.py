"""List the photographs in the US Naval Historical Center's "Online Library of Selected Images" (ibiblio mirror).

Usage: python3 navy_library.py start_url out_dir [max_pages]
Follows the pages under the start page's own folder, records every photograph with its caption and photo number,
and saves the pictures. These are official US Navy and National Archives photographs.
"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

UA = 'history-video-research/1.0'

def get(url, binary=False):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r:
                data = r.read()
            return data if binary else data.decode('latin-1')
        except Exception as e:
            if attempt == 2: print('FAILED', url, str(e)[:80], flush=True)
            time.sleep(4)

def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def text2(s):
    """Like text(), but a line break in the page becomes a double space, so the photo number can be cut off cleanly."""
    return re.sub(r'[ \t\r\n]+', ' ', html.unescape(re.sub(r'<[^>]+>', '  ', re.sub(r'(?i)<br\s*/?>', '   ', s)))).replace('   ', '  ').strip() if False else re.sub(r'\s*\|\s*', '  ', re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?i)<br\s*/?>', ' | ', s))))).strip()

def main():
    start, out = sys.argv[1], sys.argv[2]; limit = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    folder = start.rsplit('/', 1)[0] + '/'
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    todo, seen, photos, have = [start], set(), [], set()
    while todo and len(seen) < limit:
        url = todo.pop(0)
        if url in seen: continue
        seen.add(url); page = get(url); time.sleep(1.0)
        if not page: continue
        title = text(re.search(r'<title>(.*?)</title>', page, re.S | re.I).group(1)) if re.search(r'<title>', page, re.I) else ''
        for href in re.findall(r'href="([^"#]+\.html?)"', page, flags=re.I):
            u = urllib.parse.urljoin(url, href)
            if u.startswith(folder) and u not in seen and u not in todo: todo.append(u)
        # each picture's caption sits in the table cell before its link, starting at "Photo #"
        parts = re.split(r'(?i)(<a\s+href="[^"]+\.jpg">)', page)
        for i in range(1, len(parts), 2):
            img = urllib.parse.urljoin(url, re.search(r'(?i)href="([^"]+)"', parts[i]).group(1))
            before = parts[i - 1]; at = before.rfind('Photo #')
            if img in have or at < 0: continue
            have.add(img)
            cap = text(before[at:]); cap = re.split(r'Online Image:', cap)[0].strip()[:900]
            num = re.match(r'Photo #:?\s*(.+?)\s{2,}', text2(before[at:]))
            photos.append({'id': len(photos), 'page': url, 'page_title': title, 'image': img, 'caption': cap, 'photo_number': num.group(1).strip() if num else ''})
        print(f'{len(seen):2d} pages  {len(photos):3d} photos  {url.rsplit("/",1)[1]}', flush=True)
    for p in photos:
        fn = os.path.join(out, 'img', os.path.basename(urllib.parse.urlparse(p['image']).path))
        if not os.path.exists(fn):
            b = get(p['image'], binary=True); time.sleep(0.8)
            if b: open(fn, 'wb').write(b)
        p['file'] = fn if os.path.exists(fn) else None
    json.dump(photos, open(os.path.join(out, 'photos.json'), 'w'), indent=1)
    print('photos', len(photos), 'saved', sum(1 for p in photos if p['file']))

if __name__ == '__main__':
    main()
