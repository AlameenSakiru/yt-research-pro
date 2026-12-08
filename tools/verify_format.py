"""Second check of one title format: how often does it work, including the channels that got nothing?

Unlike the first scan (most-viewed results, which only shows winners), this reads the
NEWEST uploads for each phrase, so videos with 20 views are counted next to videos with
500,000. It then opens every channel behind them and reads its latest uploads.

Usage:  python3 tools/verify_format.py            collect and print
        python3 tools/verify_format.py --report   print again from the saved file
"""
import json
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from niche_scan import TODAY, channel_facts, parse_joined  # noqa: E402
from yt_check import fetch, initial_data, text, to_number, walk  # noqa: E402
import urllib.parse  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "research_notes" / "Format verification December 2026"
NEWEST = {"week": "CAISBAgDEAE%3D", "month": "CAISBAgEEAE%3D"}
FORMAT = re.compile(r"^\s*(every|all)\b.*\bexplained\b", re.I)
PHRASES = [
    "every color explained", "every colour explained", "every type of explained", "every sign explained",
    "every code explained", "every symbol explained", "every light explained", "every flag explained",
    "every label explained", "every style explained", "every level explained", "every rank explained",
    "every kind of explained", "every explained in 10 minutes", "every explained in 12 minutes",
    "every explained in 15 minutes", "every explained in 8 minutes", "every sound explained",
    "every warning explained", "every button explained", "every marking explained", "every shape explained",
    "every size explained", "every grade explained", "every class explained", "every material explained",
    "every tool explained", "every car explained", "every plane explained", "every weather explained",
    "every food explained", "every house explained", "every road explained", "every uniform explained",
    "every money explained", "every job explained", "every animal explained", "every plant explained",
    "every stone explained", "every knot explained", "every wood explained", "every metal explained",
    "every tire explained", "every battery explained", "every cable explained", "every bridge explained",
    "every roof explained", "every fabric explained", "every tank explained", "every ship explained",
]


def minutes(length):
    p = [int(x) for x in length.split(":")] if length else [0]
    return p[0] * 60 + p[1] if len(p) == 3 else p[0]


def newest(query, when):
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(query)}&sp={NEWEST[when]}"
    data = initial_data(fetch(url))
    rows = []
    for v in walk(data or {}, "videoRenderer"):
        owner = v.get("ownerText", {}).get("runs", [{}])[0]
        rows.append({"title": text(v.get("title")), "views": to_number(text(v.get("viewCountText"))),
                     "age": text(v.get("publishedTimeText")), "length": text(v.get("lengthText")),
                     "channel": owner.get("text", ""), "id": v.get("videoId", ""),
                     "channel_url": owner.get("navigationEndpoint", {}).get("browseEndpoint", {}).get("canonicalBaseUrl", "")})
    return rows


def uploads(url):
    """Latest uploads shown on the channel's Videos tab (about 30)."""
    data = initial_data(fetch("https://www.youtube.com" + url + "/videos"))
    vids = []
    for v in walk(data or {}, "lockupViewModel"):
        s = json.dumps(v)
        parts = re.findall(r'"content": ?"((?:[^"\\]|\\.){1,200})"', s)
        if not parts:
            continue
        parts = [json.loads('"' + x + '"') for x in parts]
        title = parts[0]
        age = next((x for x in parts[1:] if x.endswith("ago")), "")
        views = next((x for x in parts[1:] if re.fullmatch(r"[\d.,]+[KMB]?( views?)?|No views", x)), "0")
        length = next(iter(re.findall(r'"text": ?"(\d+:\d\d(?::\d\d)?)"', s)), "")
        vid = next(iter(re.findall(r'"contentId": ?"([\w-]{11})"', s)), "")
        vids.append({"title": title, "views": to_number(views), "age": age, "length": length, "id": vid})
    return vids


def collect():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(q, w) for q in PHRASES for w in NEWEST]
    sample = {}
    with ThreadPoolExecutor(4) as pool:
        for rows in pool.map(lambda j: newest(*j), jobs):
            for r in rows:
                if r["id"] and r["channel_url"] and FORMAT.search(r["title"]) and 5 <= minutes(r["length"]) <= 30 \
                        and "Streamed" not in r["age"] and r["title"].isascii():
                    sample.setdefault(r["id"], r)
    urls = sorted({v["channel_url"] for v in sample.values()})
    print(len(jobs), "searches,", len(sample), "videos,", len(urls), "channels", file=sys.stderr)
    with ThreadPoolExecutor(4) as pool:
        facts = dict(zip(urls, pool.map(channel_facts, urls)))
        ups = dict(zip(urls, pool.map(uploads, urls)))
    data = {"sample": list(sample.values()), "channels": {u: {**facts[u], "uploads": ups[u]} for u in urls}}
    (OUT / "data.json").write_text(json.dumps(data, indent=1))
    return data


def share(values, floor):
    return f"{100 * sum(v >= floor for v in values) // max(1, len(values))}%"


def days(age):
    m = re.match(r"(\d+)\s*(\w+)", age.replace("\xa0", " "))
    if not m:
        return None
    n, unit = int(m.group(1)), m.group(2)
    return n * {"mi": 0, "ho": 0, "da": 1, "we": 7, "mo": 30, "ye": 365}.get(unit[:2], 0)


def report(data):
    sample = [v for v in data["sample"] if (days(v["age"]) or 0) >= 3]  # give each video 3 days to find viewers
    views = [v["views"] for v in sample]
    print(f"\nA. Newest-first sample: {len(sample)} videos in this format, 3 to 31 days old")
    for floor in (1_000, 5_000, 20_000, 100_000):
        print(f"   {floor:>7,} views or more: {share(views, floor)}")
    print(f"   median {int(statistics.median(views)):,} views")

    rows = []
    for url, c in data["channels"].items():
        j = parse_joined(c.get("joined") or "")
        ups = [u for u in c["uploads"] if 5 <= minutes(u["length"]) <= 30]
        fmt = [u for u in ups if FORMAT.search(u["title"])]
        if j is None or len(fmt) < 3 or len(fmt) < 0.5 * len(ups):
            continue  # not a channel built on this format
        rows.append({"url": url, "age": (TODAY - j).days, "subs": c.get("subs") or 0, "total": c.get("total_views") or 0,
                     "n": c.get("videos") or len(ups), "fmt": fmt,
                     "best": max(u["views"] for u in fmt), "median": int(statistics.median(u["views"] for u in fmt))})
    print(f"\nB. Channels built on this format (3 or more such videos, at least half of their uploads): {len(rows)}")
    for label, lo, hi in (("under 30 days old", 0, 30), ("30 to 90 days old", 30, 90), ("90 to 365 days old", 90, 365), ("over a year old", 365, 10**6)):
        g = [r for r in rows if lo <= r["age"] < hi]
        if not g:
            continue
        subs = [r["subs"] for r in g]
        print(f"   {label}: {len(g)} channels · 1,000+ subscribers: {share(subs, 1000)} · any video over 20K: {share([r['best'] for r in g], 20000)}"
              f" · median subscribers {int(statistics.median(subs)):,} · median views of a typical video {int(statistics.median(r['median'] for r in g)):,}")
    print("\nC. Every format channel under 90 days old, newest first")
    print(f"   {'channel':<30}{'age':>5}{'subs':>9}{'videos':>8}{'total views':>13}{'best':>10}{'typical':>9}  subs/1K")
    for r in sorted((r for r in rows if r["age"] < 90), key=lambda r: r["age"]):
        rate = f"{1000 * r['subs'] / r['total']:.1f}" if r["total"] > 5000 else "-"
        print(f"   {r['url'][:29]:<30}{r['age']:>4}d{r['subs']:>9,}{r['n']:>8}{r['total']:>13,}{r['best']:>10,}{r['median']:>9,}  {rate}")
    return rows


if __name__ == "__main__":
    report(json.loads((OUT / "data.json").read_text()) if "--report" in sys.argv else collect())
