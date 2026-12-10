"""Read the channel's public page and log what anyone can see: subscribers, and each video's views.

Usage: python3 check.py @Handle log.csv

One request to the channel's public videos page; no sign-in, no key. Appends one row per video to log.csv and prints
the change since the previous check. Watch hours, click-through rate and retention are not public: those are only in
YouTube Studio. If YouTube answers with a bot check instead of the page, the script says so and logs nothing.
"""
import csv, datetime, json, os, re, sys, urllib.request

def number(text):
    """'1.2K views' -> 1200, '2 views' -> 2, 'No views' -> 0."""
    m = re.search(r'([\d.,]+)\s*([KMB]?)', text or '')
    if not m: return 0
    return round(float(m.group(1).replace(',', '')) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)])

def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
    return out

def read(handle):
    req = urllib.request.Request(f'https://www.youtube.com/{handle}/videos', headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)', 'Accept-Language': 'en-US,en;q=0.9'})
    with urllib.request.urlopen(req, timeout=40) as r: page = r.read().decode('utf-8', 'replace')
    m = re.search(r'var ytInitialData\s*=\s*(\{.+?\});</script>', page, re.S)
    if not m: raise SystemExit('YouTube did not return the channel page (a bot check or an error). Nothing logged.')
    d = json.loads(m.group(1)); subs = None; count = None
    for parts in walk(d, 'metadataParts', []):
        for p in parts:
            t = (p.get('text') or {}).get('content', '')
            if 'subscriber' in t: subs = t
            if re.search(r'\bvideos?$', t): count = t
    videos = []
    for v in walk(d, 'videoRenderer', []):                         # the older page layout
        videos.append((v.get('videoId'), ''.join(r['text'] for r in v.get('title', {}).get('runs', [])), v.get('viewCountText', {}).get('simpleText', ''), v.get('publishedTimeText', {}).get('simpleText', '')))
    for v in walk(d, 'lockupViewModel', []):                       # the newer one
        meta = v.get('metadata', {}).get('lockupMetadataViewModel', {}); texts = [((p.get('text') or {}).get('content', ''), p.get('accessibilityLabel', '')) for parts in walk(meta, 'metadataParts', []) for p in parts]
        views = next((a or t for t, a in texts if 'view' in (a or t).lower()), ''); age = next((a or t for t, a in texts if 'ago' in (a or t)), '')
        videos.append((v.get('contentId'), meta.get('title', {}).get('content', ''), views, age))
    return subs, count, videos

def main():
    handle, log = sys.argv[1], sys.argv[2]; subs, count, videos = read(handle)
    before = {}
    if os.path.exists(log):
        for row in csv.DictReader(open(log, newline='')): before[row['video_id']] = row
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
    new = not os.path.exists(log)
    with open(log, 'a', newline='') as f:
        w = csv.writer(f)
        if new: w.writerow(['checked_utc', 'subscribers', 'video_count', 'video_id', 'title', 'views', 'age'])
        for vid, title, views, age in videos: w.writerow([now, number(subs) if subs else 0, number(count) if count else len(videos), vid, title, number(views), age])
    print(f'{now} UTC  {handle}: {subs or "no subscribers shown"}, {count or str(len(videos)) + " videos listed"}')
    for vid, title, views, age in videos:
        was = before.get(vid); change = f"  ({number(views) - int(was['views']):+d} since {was['checked_utc']})" if was else '  (first check)'
        print(f'  {number(views):>7} views  {age:<14} {title}{change}')

if __name__ == '__main__':
    main()
