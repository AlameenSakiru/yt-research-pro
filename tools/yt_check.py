"""Check which videos are getting views on YouTube for a search phrase.

Usage:
    python3 tools/yt_check.py "slow english story for beginners" [--when week|month|any] [--sort views|relevance] [--subs]

Reads the public search results page (no account, no API key) and prints, for each
video: views, age, length, channel, and with --subs the channel's subscriber count
and the ratio of views to subscribers. A ratio above 1 on a small channel means the
video reached well beyond the channel's own audience.
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.parse

# Search filter codes used by YouTube's "sp" URL parameter.
SP = {
    ("week", "views"): "CAMSBAgDEAE%3D", ("week", "relevance"): "EgQIAxAB",
    ("month", "views"): "CAMSBAgEEAE%3D", ("month", "relevance"): "EgQIBBAB",
    ("any", "views"): "CAMSAhAB", ("any", "relevance"): "EgIQAQ%3D%3D",
}


def fetch(url):
    out = subprocess.run(
        ["curl", "-sS", "-L", "-m", "40", "-H", "Accept-Language: en-US,en;q=0.9",
         "-H", "User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
         "-H", "Cookie: SOCS=CAI; CONSENT=YES+1", url],
        capture_output=True, text=True)
    return out.stdout


def initial_data(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    return json.loads(m.group(1)) if m else None


def walk(node, key):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == key:
                yield v
            yield from walk(v, key)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v, key)


def text(node):
    if not node:
        return ""
    if "simpleText" in node:
        return node["simpleText"]
    return "".join(r.get("text", "") for r in node.get("runs", []))


def to_number(s):
    m = re.search(r"([\d.,]+)\s*([KMB]?)", s.replace("\xa0", " "))
    if not m:
        return 0
    n = float(m.group(1).replace(",", ""))
    return int(n * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)])


def search(query, when="week", sort="views"):
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(query)}&sp={SP[(when, sort)]}"
    data = initial_data(fetch(url))
    if data is None:
        sys.exit("Could not read the results page (blocked or layout changed).")
    rows = []
    for v in walk(data, "videoRenderer"):
        owner = v.get("ownerText", {}).get("runs", [{}])[0]
        rows.append({
            "title": text(v.get("title")),
            "views": to_number(text(v.get("viewCountText"))),
            "age": text(v.get("publishedTimeText")),
            "length": text(v.get("lengthText")),
            "channel": owner.get("text", ""),
            "channel_url": owner.get("navigationEndpoint", {}).get("browseEndpoint", {}).get("canonicalBaseUrl", ""),
            "id": v.get("videoId", ""),
        })
    return rows


_subs_cache = {}


def subscribers(channel_url):
    if not channel_url:
        return None
    if channel_url not in _subs_cache:
        html = fetch("https://www.youtube.com" + channel_url)
        m = re.search(r'"([\d.,]+[KMB]?) subscribers?"', html)
        _subs_cache[channel_url] = to_number(m.group(1)) if m else None
    return _subs_cache[channel_url]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--when", default="week", choices=["week", "month", "any"])
    ap.add_argument("--sort", default="views", choices=["views", "relevance"])
    ap.add_argument("--subs", action="store_true", help="also look up each channel's subscriber count")
    ap.add_argument("--top", type=int, default=20)
    a = ap.parse_args()
    rows = search(a.query, a.when, a.sort)[: a.top]
    print(f'"{a.query}"  ·  uploaded: {a.when}  ·  sorted by: {a.sort}  ·  {len(rows)} videos')
    for r in rows:
        line = f'{r["views"]:>10,}  {r["age"]:<14} {r["length"]:>8}  '
        if a.subs:
            s = subscribers(r["channel_url"])
            ratio = f'{r["views"] / s:5.1f}x' if s else "    ?"
            line += f'{(f"{s:,}" if s else "?"):>11} subs {ratio}  '
        print(line + f'{r["channel"][:24]:<24}  {r["title"][:70]}')
