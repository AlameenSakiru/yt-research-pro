"""Focused check of one niche: which channels get views for a set of search phrases.

Usage: python3 tools/focus.py [--min 20000] [--maxage 180] "phrase one" "phrase two" ...
Prints every channel behind a long video (5 min or more) over the view floor uploaded
in the last month, newest channels first, with subscribers and its best three videos.
"""
import sys
from concurrent.futures import ThreadPoolExecutor

from niche_scan import TODAY, channel_facts, parse_joined
from yt_check import search


def minutes(length):
    p = [int(x) for x in length.split(":")] if length else [0]
    return p[0] * 60 + p[1] if len(p) == 3 else p[0]


def main(argv):
    floor, maxage = 20_000, 10**6
    if "--min" in argv:
        i = argv.index("--min"); floor = int(argv[i + 1]); del argv[i:i + 2]
    if "--maxage" in argv:
        i = argv.index("--maxage"); maxage = int(argv[i + 1]); del argv[i:i + 2]
    jobs = [(q, w) for q in argv for w in ("month", "week")]

    def go(job):
        try:
            return search(job[0], job[1], "views")[:20]
        except SystemExit:
            return []

    vids = {}
    with ThreadPoolExecutor(5) as pool:
        for rows in pool.map(go, jobs):
            for r in rows:
                if (r["id"] and r["channel_url"] and r["views"] >= floor and minutes(r["length"]) >= 5
                        and "Streamed" not in (r["age"] or "")):
                    vids.setdefault(r["id"], r)
    urls = sorted({v["channel_url"] for v in vids.values()})
    with ThreadPoolExecutor(6) as pool:
        facts = dict(zip(urls, pool.map(channel_facts, urls)))
    rows = []
    for u in urls:
        j = parse_joined(facts[u].get("joined") or "")
        age = (TODAY - j).days if j else 10**5
        vs = sorted((v for v in vids.values() if v["channel_url"] == u), key=lambda v: -v["views"])
        rows.append((age, u, facts[u], vs))
    rows.sort(key=lambda r: r[0])
    new = [r for r in rows if r[0] <= 180]
    print(f"{len(vids)} long videos over {floor:,} views from {len(rows)} channels; {len(new)} channels are under 180 days old")
    for age, u, f, vs in rows:
        if age > maxage:
            continue
        print(f'{vs[0]["channel"][:28]:<28} {u:<30} {age:>6}d {f.get("subs") or 0:>10,} subs  {f.get("country") or ""}')
        for v in vs[:3]:
            print(f'      {v["views"]:>9,}  {v["age"]:<12} {v["length"]:>7}  {v["title"][:88]}')


if __name__ == "__main__":
    main(sys.argv[1:])
