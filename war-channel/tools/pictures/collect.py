"""Copy chosen archive photographs into an episode's pictures folder and keep the credit sheet.

Usage: python3 collect.py navy   photos.json  picks.json pictures_dir
       python3 collect.py army   photos.json  picks.json pictures_dir
       python3 collect.py truman records.json picks.json pictures_dir

picks.json is a list of {"id": ..., "section": "05-landing", "use": "what it is for"}; id is the photo's id in
photos.json (navy), its page number in the book (army) or its accession number (truman). A photograph is refused unless the archive's own words say
it is an official US government photograph (navy) or in the public domain (truman).
Writes pictures_dir/credits.json and pictures_dir/credits.md.
"""
import json, os, re, shutil, sys
from PIL import Image

NAVY_OK = ('Official U.S. Navy Photograph', 'Army Signal Corps Collection', 'Official U.S. Marine Corps Photograph')

def trim_strip(src, dst):
    """The Navy library printed the photo number and a title on a white strip under each picture: cut it off."""
    im = Image.open(src).convert('RGB'); g = im.convert('L'); w, h = im.size; px = g.load(); cut = h
    white = lambda y: sum(1 for x in range(w) if px[x, y] > 225) / w
    for y in range(h - 40, h - 10):   # the strip starts some twenty rows from the bottom: a clean white line, or a sudden jump to white
        if white(y) >= 0.985 or (white(y) >= 0.75 and white(y - 1) < 0.5): cut = y; break
    im.crop((0, 0, w, cut)).save(dst, quality=95)
    return h - cut

def navy(photos, pick):
    p = photos[pick['id']]
    line = next((s for s in NAVY_OK if s in p['caption']), None)
    if not line: return None, 'the archive does not say who took it'
    cap = re.sub(r'^Photo #:\s*', '', p['caption'])
    cap = re.split(r'\s*(?:Official U\.S\.|Photograph from the Army|Image Quality Note)', cap)[0].strip()
    cap = cap.replace(p['photo_number'], '', 1).replace('Surrender of Japan, 1945', '').strip()
    return {'number': p['photo_number'], 'caption': cap, 'source_page': p['page'], 'image_url': p['image'], 'src': p['file'],
            'archive': 'US Naval Historical Center, Online Library of Selected Images (ibiblio mirror); original in the US National Archives',
            'rights': 'Public domain: ' + ('US Army Signal Corps photograph' if 'Army' in line else line.replace('Official ', 'official ').replace('Photograph', 'photograph')) + ', a work of the US government'}, ''

def army(photos, pick):
    p = next((p for p in photos if p['id'] == pick['id']), None)
    if not p: return None, 'not in the list'
    return {'number': p['photo_number'], 'caption': p['caption'], 'source_page': p['page'], 'image_url': p['image'], 'src': p['file'],
            'archive': 'US Army Center of Military History, "The War Against Japan" (United States Army in World War II, Pictorial Record), ibiblio mirror',
            'rights': 'Public domain: ' + p['service'] + ' photograph from Department of Defense files (the book\'s acknowledgements), a work of the US government'}, ''

def truman(records, pick):
    r = next((r for r in records.values() if r['accession'] == pick['id']), None)
    if not r: return None, 'not in the list'
    if 'public domain' not in r['rights'].lower(): return None, 'the library does not call it public domain: ' + r['rights'][:80]
    if not r.get('file'): return None, 'picture not downloaded'
    return {'number': 'Truman Library ' + r['accession'], 'caption': (r['title'] + '. ' + r['description']).strip(), 'date': r.get('date', ''),
            'source_page': r['page'], 'image_url': r['image'], 'src': r['file'], 'archive': 'Harry S. Truman Library & Museum',
            'rights': 'Public domain (the library\'s statement: "' + r['rights'] + '")'}, ''

def main():
    kind, src, picks, out = sys.argv[1], json.load(open(sys.argv[2])), json.load(open(sys.argv[3])), sys.argv[4]
    fn = os.path.join(out, 'credits.json')
    credits = json.load(open(fn)) if os.path.exists(fn) else []
    for pick in picks:
        c, why = {'navy': navy, 'army': army, 'truman': truman}[kind](src, pick)
        if not c: print('REFUSED', pick['id'], why); continue
        name = re.sub(r'[^A-Za-z0-9]+', '-', c['number']).strip('-').lower() + '.jpg'
        rel = os.path.join(pick['section'], name)
        os.makedirs(os.path.join(out, pick['section']), exist_ok=True)
        if kind == 'navy': trim_strip(c.pop('src'), os.path.join(out, rel))
        else: shutil.copyfile(c.pop('src'), os.path.join(out, rel))
        c.update({'file': rel, 'section': pick['section'], 'use': pick['use']})
        credits = [x for x in credits if x['file'] != rel] + [c]
    credits.sort(key=lambda x: x['file'])
    json.dump(credits, open(fn, 'w'), indent=1, ensure_ascii=False)
    with open(os.path.join(out, 'credits.md'), 'w') as f:
        f.write('# Picture credits\n\nEvery photograph kept in this folder, where it came from, and why it is free to use.\n'
                'The caption is the archive\'s own; say no more on screen than it says.\n')
        section = None
        for c in credits:
            if c['section'] != section:
                section = c['section']; f.write(f'\n## {section}\n\n| File | What it shows (archive caption) | Use in the video | Number | Rights |\n|---|---|---|---|---|\n')
            cap = c['caption'].replace('|', '/')
            f.write(f"| `{os.path.basename(c['file'])}` | {cap} | {c['use']} | [{c['number']}]({c['source_page']}) | {c['rights']} |\n")
    print('kept', len(credits))

if __name__ == '__main__':
    main()
