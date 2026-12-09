import sys, json, urllib.parse
sys.path.insert(0, "tools")
from yt_check import fetch, initial_data, walk, text, to_number, SP
out = {}
for q, when in [("what German soldiers really thought of Americans", "any"),
                ("what German soldiers really thought of Americans", "month"),
                ("what Soviet soldiers really thought of America", "any"),
                ("what Soviet soldiers really thought of America", "month"),
                ("what Japanese soldiers really thought of Americans", "month"),
                ("what German civilians really thought", "month"),
                ("what German prisoners thought of America", "month")]:
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={SP[(when,'views')]}"
    data = initial_data(fetch(url)) or {}
    rows = []
    for v in walk(data, "videoRenderer"):
        owner = v.get("ownerText", {}).get("runs", [{}])[0]
        rows.append({"title": text(v.get("title")), "views": to_number(text(v.get("viewCountText"))),
                     "age": text(v.get("publishedTimeText")), "length": text(v.get("lengthText")),
                     "channel": owner.get("text", ""), "id": v.get("videoId", ""),
                     "channel_url": owner.get("navigationEndpoint", {}).get("browseEndpoint", {}).get("canonicalBaseUrl", "")})
    rows.sort(key=lambda r: -r["views"])
    out[f"{q} | {when}"] = rows
    print(f"\n=== {q} | {when} | {len(rows)}")
    for r in rows[:22]:
        print(f"{r['views']:>10,}  {r['age']:<14} {r['length']:>8}  {r['channel'][:24]:<24} {r['channel_url']:<28} {r['id']}  {r['title'][:95]}")
json.dump(out, open("research_notes/War lane study December 2026/search.json", "w"), indent=1)
