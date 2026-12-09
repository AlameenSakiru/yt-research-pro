"""What separates the history and documentary channels that reached 1,000 subscribers from those that did not.

Reads the file saved by history_scan.py and prints the share with 1,000+ subscribers for each trait,
for channels 14 to 90 days old (change with --min and --max).

Usage:  python3 tools/history_traits.py [--min 14] [--max 90]
"""
import json
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import history_scan as h  # noqa: E402
from verify_format import minutes  # noqa: E402


def arg(name, default):
    return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def bucket(value, edges, labels):
    for edge, label in zip(edges, labels):
        if value < edge:
            return label
    return labels[-1]


TITLE_TRAITS = {
    "starts with a number (a list)": r"^\s*\d+\s",
    "why / how / what question": r"^\s*(why|how|what|who|where|when)\b",
    "speaks to you (you / your)": r"\b(you|your)\b",
    "for sleep": r"sleep|bedtime|boring history",
    "says documentary": r"documentary",
    "says explained": r"explained",
    "entire / complete history": r"(entire|complete|full) (history|story)",
    "dark words (brutal, horrifying, disturbing...)": r"brutal|horrif|disturbing|terrifying|dark|worst|insane|shocking",
    "a year in the title": r"\b(1[0-9]{3}|20[0-2][0-9])\b",
    "a named place or people in capitals": r"\b[A-Z]{4,}\b",
}


def main():
    lo, hi = arg("--min", 14), arg("--max", 90)
    data = json.loads(h.SAVED.read_text())["channels"]
    rows = []
    for url, c in data.items():
        r = h.describe(url, c)
        if not r or not lo <= r["age"] < hi:
            continue
        long = [u for u in c["uploads"] if minutes(u["length"]) >= 5]
        titles = [u["title"] for u in long]
        r["per_week"] = r["videos"] / max(r["age"], 1) * 7
        fits = {s: sum(bool(re.search(p, t, re.I)) for t in titles) / len(titles) for s, (p, _) in h.SUBS.items()}
        r["focus"] = max(fits.values())
        r["main"] = max(fits, key=fits.get)
        for name, pattern in TITLE_TRAITS.items():
            flags = 0 if name.startswith("a named") else re.I
            r[name] = sum(bool(re.search(pattern, t, flags)) for t in titles) / len(titles) >= 0.5
        r["title_len"] = statistics.median(len(t) for t in titles)
        rows.append(r)
    wins = sum(r["subs"] >= 1000 for r in rows)
    print(f"{len(rows)} channels {lo} to {hi} days old; {wins} have 1,000+ subscribers ({wins / len(rows):.0%})\n")

    def table(title, key, order=None):
        groups = {}
        for r in rows:
            groups.setdefault(key(r), []).append(r)
        print(title)
        for label in order or sorted(groups):
            g = groups.get(label, [])
            if g:
                w = sum(r["subs"] >= 1000 for r in g)
                print(f"   {str(label):<44}{w:>4} of {len(g):<5}{w / len(g):>5.0%}   typical views {int(statistics.median(r['typical'] for r in g)):>7,}")
        print()

    lens = ["under 10 min", "10 to 20 min", "20 to 40 min", "40 to 90 min", "90 min or more"]
    table("Video length (the channel's usual long video)", lambda r: bucket(r["length"], [10, 20, 40, 90], lens), lens)
    freq = ["under 2 a week", "2 to 4 a week", "4 to 7 a week", "more than 1 a day"]
    table("Uploads", lambda r: bucket(r["per_week"], [2, 4, 7], freq), freq)
    count = ["under 6 videos", "6 to 14 videos", "15 to 39 videos", "40 or more videos"]
    table("Videos so far", lambda r: bucket(r["videos"], [6, 15, 40], count), count)
    foc = ["mixed topics (under 50% on one sub-niche)", "mostly one sub-niche (50 to 80%)", "one sub-niche only (80% or more)"]
    table("Focus", lambda r: bucket(r["focus"], [0.5, 0.8], foc), foc)
    tl = ["titles under 45 characters", "45 to 60", "60 to 80", "over 80"]
    table("Title length", lambda r: bucket(r["title_len"], [45, 60, 80], tl), tl)
    print("Title habits (half or more of the channel's titles)")
    for name in TITLE_TRAITS:
        for flag, word in ((True, "yes"), (False, "no ")):
            g = [r for r in rows if r[name] == flag]
            if g:
                w = sum(r["subs"] >= 1000 for r in g)
                print(f"   {name:<48}{word}{w:>5} of {len(g):<5}{w / len(g):>5.0%}")
    print()
    table("Country shown on the channel", lambda r: r["country"] if r["country"] in ("United States", "United Kingdom", None) else "other",
          ["United States", "United Kingdom", "other", None])
    print("Winners, newest first")
    for r in sorted((r for r in rows if r["subs"] >= 1000), key=lambda r: r["age"]):
        print(f"   {r['url'].split('/')[-1][:30]:<31}{r['age']:>4}d{r['subs']:>9,} subs{r['videos']:>5} videos{r['total']:>12,} views{r['length']:>5.0f} min  {r['main']}")


if __name__ == "__main__":
    main()
