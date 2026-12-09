import sys, json, statistics, re
sys.path.insert(0, "tools")
from verify_format import uploads, minutes
from yt_check import fetch, initial_data, walk
CH = ["/@AWMColdWar2026", "/@WW2LostChronicles1", "/@Warnoctis", "/@TheColdWarThomas", "/@AmericanWarMachine2026",
      "/@HistoryMiscalculated", "/@WW2UncoverTruthReal", "/@BankrolledHistory", "/@TheWWIIHistoryRoom", "/@WinOrWalkUS"]
out = {}
for c in CH:
    ups = uploads(c)
    about = fetch("https://www.youtube.com" + c + "/about")
    subs = re.search(r'"([\d.,]+[KM]?) subscribers"', about)
    joined = re.search(r'Joined ([A-Z][a-z]{2} \d+, \d{4})', about)
    nv = re.search(r'"([\d,]+) videos"', about)
    tv = re.search(r'"([\d,]+) views"', about)
    longs = [u for u in ups if minutes(u["length"]) >= 5]
    med = statistics.median([u["views"] for u in longs]) if longs else 0
    out[c] = {"subs": subs and subs.group(1), "joined": joined and joined.group(1), "videos": nv and nv.group(1),
              "views": tv and tv.group(1), "median": med, "uploads": ups}
    print(f"\n=== {c}  subs {subs and subs.group(1)}  joined {joined and joined.group(1)}  videos {nv and nv.group(1)}  total views {tv and tv.group(1)}  shown {len(ups)}  long {len(longs)}  median {med:,.0f}")
    for u in sorted(longs, key=lambda u: -u["views"]):
        mark = "OUT" if med and u["views"] >= 3 * med else "   "
        print(f"  {mark} {u['views']:>9,} {u['views']/med if med else 0:5.1f}x  {u['age']:<13} {u['length']:>8}  {u['id']}  {u['title'][:100]}")
json.dump(out, open("research_notes/War lane study December 2026/chans.json", "w"), indent=1)
