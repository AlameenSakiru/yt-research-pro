"""List the photographs in a chapter of the US Army's pictorial record "The War Against Japan" (ibiblio mirror).

Usage: python3 army_record.py chapter_url out_dir
The book's acknowledgements say every photograph came from the Department of Defense; pages not listed there
under another service are from US Army files. Saves the pictures and out_dir/photos.json.
"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

UA = 'history-video-research/1.0'
OTHER = {  # from Appendix B of the book: pages whose pictures came from another service
    'U.S. Navy': '9 10 11 12 38 39 42 52 53 57 58 84 85 88 89 90 91 94 95 104 115 116 125 192 196 242 243 258 264 269 305 399 445 446 454 455',
    'U.S. Army Air Forces': '35 43 56 80 81 82 83 106 107 122 135 164 165 166 167 170 171 204 209 236 237 251 260 268 270 277 286 287 299 304 306 307 318 319 324 325 361 363 365 387 420 421 422 423 429 433 438 439 440 447 448 449 451 452 453',
    'U.S. Marine Corps': '86 87 91 104 176 205 206 207 208 210 247 249 259 261 281 390 392',
    'U.S. Coast Guard': '123 124 173 177 201 238 239 254 312',
}

def get(url, binary=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=90) as r:
        data = r.read()
    return data if binary else data.decode('latin-1')

def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def main():
    url, out = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    page = get(url); photos = []
    parts = re.split(r'(?is)(<a\s+href="img/[^"]+\.jpg"[^>]*>)', page)
    for i in range(1, len(parts), 2):
        img = urllib.parse.urljoin(url, re.search(r'href="([^"]+)"', parts[i]).group(1))
        plate = re.search(r'-(\d+(?:\.\d)?)\.jpg$', img).group(1); pg = plate.split('.')[0]
        cap = text(re.split(r'(?i)<p align="center">|<a name="page', parts[i + 1])[0])[:900]
        service = next((s for s, pages in OTHER.items() if pg in pages.split()), 'U.S. Army')
        fn = os.path.join(out, 'img', os.path.basename(img))
        if not os.path.exists(fn):
            open(fn, 'wb').write(get(img, binary=True)); time.sleep(0.8)
        photos.append({'id': plate, 'page': url + '#page' + pg, 'image': img, 'caption': cap, 'service': service,
                       'photo_number': 'The War Against Japan p. ' + plate, 'file': fn})
    json.dump(photos, open(os.path.join(out, 'photos.json'), 'w'), indent=1)
    print('photos', len(photos))

if __name__ == '__main__':
    main()
