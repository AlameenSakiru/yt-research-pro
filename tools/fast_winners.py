"""What the channels that reached 1,000 subscribers fastest did, from both saved scans.

Uses only channels whose whole upload history is visible (under 30 long videos), so "first video",
"video number of the first hit" and so on are real, not guesses.

Usage:  python3 tools/fast_winners.py
"""
import json
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from niche_scan import parse_joined  # noqa: E402
from verify_format import minutes  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / "research_notes"
SOURCES = [(ROOT / "Format verification December 2026" / "base_rates.json", datetime(2026, 12, 6), None),
           (ROOT / "History and documentary scan December 2026" / "channels.json", datetime(2026, 12, 9), "channels")]


def days(age):
    """'3d ago', '2w ago', '1mo ago', '5 hours ago' -> days."""
    m = re.search(r"(\d+)\s*(min|h|d|w|mo|y)", age.replace("\xa0", " "))
    if not m:
        return 0
    n, unit = int(m.group(1)), m.group(2)
    return {"min": 0, "h": 0, "d": n, "w": n * 7, "mo": n * 30, "y": n * 365}[unit]


def load():
    rows, seen = [], set()
    for path, today, key in SOURCES:
        data = json.loads(path.read_text())
        data = data[key] if key else data
        for url, c in data.items():
            joined = parse_joined(c.get("joined") or "")
            ups = [u for u in c.get("uploads", []) if minutes(u["length"]) >= 5 and u.get("views") is not None]
            if url in seen or joined is None or len(ups) < 3 or not all(u["title"].isascii() for u in ups[:3]):
                continue
            seen.add(url)
            ups = list(reversed(ups))                       # oldest first
            rows.append({"url": url, "age": (today - joined).days, "subs": c.get("subs") or 0, "total": c.get("total_views") or 0,
                         "all_videos": c.get("videos") or len(ups), "ups": ups, "complete": len(c.get("uploads", [])) < 30,
                         "history": key is not None, "niches": c.get("niches") or c.get("found_by") or []})
    return rows


def med(values):
    values = list(values)
    return statistics.median(values) if values else 0


def quart(values):
    values = sorted(values)
    if len(values) < 4:
        return "-"
    q = statistics.quantiles(values, n=4)
    return f"{q[0]:,.0f} / {q[1]:,.0f} / {q[2]:,.0f}"


def main():
    rows = load()
    print(f"{len(rows)} channels with a join date and 3 or more long videos\n")
    pool = [r for r in rows if r["complete"] and 14 <= r["age"] < 60]
    win = [r for r in pool if r["subs"] >= 1000]
    lose = [r for r in pool if r["subs"] < 1000]
    print(f"Channels 14 to 59 days old with their whole history visible: {len(pool)}; winners {len(win)}, others {len(lose)}\n")

    def profile(name, g):
        print(name, f"({len(g)} channels)   low quarter / middle / high quarter")
        print("   long videos uploaded          ", quart(len(r["ups"]) for r in g))
        print("   long videos per week          ", quart(len(r["ups"]) / max(r["age"], 1) * 7 * 10 for r in g), "(tenths)")
        print("   usual video length, minutes   ", quart(med(minutes(u["length"]) for u in r["ups"]) for r in g))
        print("   best video, views             ", quart(max(u["views"] for u in r["ups"]) for r in g))
        print("   typical video, views          ", quart(med(u["views"] for u in r["ups"]) for r in g))
        print("   total views                   ", quart(r["total"] for r in g))
        share = [max(u["views"] for u in r["ups"]) / max(sum(u["views"] for u in r["ups"]), 1) for r in g]
        print(f"   share of views from the single best video: middle {med(share):.0%}")
        top3 = [sum(sorted((u["views"] for u in r["ups"]), reverse=True)[:3]) / max(sum(u["views"] for u in r["ups"]), 1) for r in g]
        print(f"   share of views from the best three videos: middle {med(top3):.0%}")
        print()

    profile("WINNERS", win)
    profile("OTHERS", lose)

    print("Winners: which video number was the first to pass 10,000 views")
    first = []
    for r in win:
        idx = next((i + 1 for i, u in enumerate(r["ups"]) if u["views"] >= 10000), None)
        first.append(idx)
    hit = [f for f in first if f]
    for lab, lo, hi in [("video 1", 1, 1), ("video 2 or 3", 2, 3), ("video 4 to 6", 4, 6), ("video 7 to 10", 7, 10), ("video 11 or later", 11, 99)]:
        n = sum(lo <= f <= hi for f in hit)
        print(f"   {lab:<20}{n:>4} of {len(win)}  {n / len(win):.0%}")
    print(f"   {'no video over 10,000':<20}{len(win) - len(hit):>4} of {len(win)}  {(len(win) - len(hit)) / len(win):.0%}\n")

    print("Winners: subscribers gained per 1,000 views, and views it took per 1,000 subscribers")
    for lab, f in [("story channels (what-if)", lambda r: not r["history"] and any("what" in n for n in r["niches"])),
                   ("history and documentary", lambda r: r["history"]), ("all winners", lambda r: True)]:
        g = [r for r in win if f(r) and r["total"] > 5000]
        if g:
            rate = med(1000 * r["subs"] / r["total"] for r in g)
            print(f"   {lab:<28}{len(g):>4} channels   {rate:.1f} subscribers per 1,000 views   about {1000 / rate * 1000:,.0f} views per 1,000 subscribers")
    print()

    print("Winners: rough watch hours so far, if viewers watch 30% of each video on average")
    hours = [sum(u["views"] * minutes(u["length"]) * 0.30 / 60 for u in r["ups"]) for r in win]
    print("   low quarter / middle / high quarter:", quart(hours))
    print(f"   winners already past 4,000 hours on that assumption: {sum(h >= 4000 for h in hours)} of {len(win)}")
    for lab, f in [("usual video under 12 minutes", lambda r: med(minutes(u["length"]) for u in r["ups"]) < 12),
                   ("12 to 20 minutes", lambda r: 12 <= med(minutes(u["length"]) for u in r["ups"]) < 20),
                   ("20 minutes or longer", lambda r: med(minutes(u["length"]) for u in r["ups"]) >= 20)]:
        g = [h for r, h in zip(win, hours) if f(r)]
        if g:
            print(f"      {lab:<30}{sum(h >= 4000 for h in g):>3} of {len(g):<4} past 4,000 hours; middle {med(g):,.0f} hours")
    print()

    print("Early signal: best of a channel's FIRST FIVE long videos (views today), channels 30 to 89 days old")
    older = [r for r in rows if r["complete"] and 30 <= r["age"] < 90 and len(r["ups"]) >= 5]
    for lab, lo, hi in [("under 100 views", 0, 100), ("100 to 999", 100, 1000), ("1,000 to 9,999", 1000, 10000),
                        ("10,000 to 99,999", 10000, 100000), ("100,000 or more", 100000, 10**12)]:
        g = [r for r in older if lo <= max(u["views"] for u in r["ups"][:5]) < hi]
        w = sum(r["subs"] >= 1000 for r in g)
        print(f"   {lab:<20}{len(g):>5} channels   {w:>4} reached 1,000 subscribers  {w / max(len(g), 1):.0%}")
    print()

    print("Does uploading more rescue a channel? Channels 30 to 89 days old whose first five videos all stayed under 1,000 views")
    weak = [r for r in older if max(u["views"] for u in r["ups"][:5]) < 1000]
    for lab, lo, hi in [("5 to 9 videos", 5, 10), ("10 to 19 videos", 10, 20), ("20 or more videos", 20, 99)]:
        g = [r for r in weak if lo <= len(r["ups"]) < hi]
        w = sum(r["subs"] >= 1000 for r in g)
        later = sum(max(u["views"] for u in r["ups"][5:]) >= 10000 for r in g if len(r["ups"]) > 5)
        print(f"   {lab:<20}{len(g):>5} channels   {w:>3} reached 1,000 subscribers ({w / max(len(g), 1):.0%});  {later} later got a video past 10,000 views")
    print()

    print("Fastest winners (under 30 days old)")
    fast = sorted((r for r in rows if r["age"] < 30 and r["subs"] >= 1000 and r["subs"] < 2_000_000), key=lambda r: r["age"])
    for r in fast:
        best = max(r["ups"], key=lambda u: u["views"])
        print(f"   {r['url'].split('/')[-1][:24]:<25}{r['age']:>3}d {r['subs']:>7,} subs {len(r['ups']):>3} long videos  "
              f"{med(minutes(u['length']) for u in r['ups']):>4.0f} min   best {best['views']:>9,}  {best['title'][:60]}")
    json.dump([r["url"] for r in fast], open(ROOT / "fast_winner_urls.json", "w"))


if __name__ == "__main__":
    main()
