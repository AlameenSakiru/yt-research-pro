"""Show the new-channel breakouts found by niche_scan.py, long-form and English only.

Usage: python3 tools/scan_detail.py [niche name fragment ...]
"""
import json
import sys
from datetime import datetime
from pathlib import Path

D = json.loads((Path(__file__).resolve().parent.parent / "research_notes/Niche scan December 2026/scan.json").read_text())
TODAY = datetime(2026, 12, 6)


def minutes(s):
    p = [int(x) for x in s.split(":")] if s else [0]
    return (p[-1] + 60 * p[-2] + (3600 * p[-3] if len(p) > 2 else 0)) / 60 if len(p) > 1 else 0


def english(t):
    return sum(c.isascii() for c in t) / max(1, len(t)) > 0.9


def age_days(f):
    try:
        return (TODAY - datetime.strptime(f["joined"], "%b %d, %Y")).days
    except Exception:
        return None


niches = {}
for v in D["videos"]:
    f = D["channels"].get(v["channel_url"]) or {}
    a = age_days(f)
    if v["views"] < 20000 or minutes(v["length"]) < 5 or not english(v["title"]) or a is None or a > 180:
        continue
    ch = niches.setdefault(v["niche"], {}).setdefault(v["channel"], {"f": f, "age": a, "vids": []})
    ch["vids"].append(v)

want = [w.lower() for w in sys.argv[1:]]
summary = []
for niche, chans in niches.items():
    total = sum(len(c["vids"]) for c in chans.values())
    summary.append((len(chans), total, niche))
summary.sort(reverse=True)
if not want:
    print(f'{"niche":<34}{"new channels":>13}{"their videos >=20K":>20}')
    for n, t, niche in summary:
        print(f"{niche:<34}{n:>13}{t:>20}")
else:
    for n, t, niche in summary:
        if not any(w in niche for w in want):
            continue
        print(f"\n=== {niche}: {n} new channels (joined in the last 180 days), {t} long videos over 20K views")
        for name, c in sorted(niches[niche].items(), key=lambda kv: -max(v["views"] for v in kv[1]["vids"])):
            f = c["f"]
            rate = f["subs"] / f["total_views"] * 1000 if f.get("subs") and f.get("total_views") else 0
            print(f'  {name[:28]:<28} {c["age"]:>3}d old  {f.get("subs") or 0:>8,} subs  {f.get("total_views") or 0:>11,} views  {rate:4.1f} subs/1K  {f.get("country") or ""}')
            for v in sorted(c["vids"], key=lambda v: -v["views"])[:3]:
                print(f'      {v["views"]:>10,}  {v["age"]:<11} {v["length"]:>8}  {v["title"][:78]}')
