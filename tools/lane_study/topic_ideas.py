import sys, json, urllib.parse
sys.path.insert(0, "tools")
from yt_check import fetch, initial_data, walk, text, to_number, SP
IDEAS = {
 "A Japan 1945 first Americans": ["what Japanese civilians thought when the Americans arrived 1945", "first American occupation troops land in Japan 1945 documentary"],
 "B Elbe Soviets meet Americans": ["what Soviet soldiers thought when they met the Americans Elbe 1945", "Elbe Day 1945 documentary"],
 "C U-boat crews see New York": ["U-boat crews saw New York lights 1942", "Operation Drumbeat documentary U-boats American coast"],
 "D Belenko supermarket": ["Soviet pilot defector American supermarket Belenko", "Viktor Belenko MiG-25 defection documentary"],
 "E Okinawa Japanese see US fleet": ["what Japanese soldiers thought when they saw the American fleet Okinawa", "Japanese civilians Saipan Okinawa surrendered to Americans expected"],
 "F East Germans first see West 1989": ["what East Germans thought when they first saw West Berlin 1989", "East Germans first time in West supermarket 1989"],
 "G Italians when Americans landed": ["what Italians really thought when the Americans landed Sicily 1943", "Italian soldiers surrendered to Americans Sicily happy"],
 "H Yeltsin supermarket": ["Yeltsin Texas supermarket 1989", "Soviet visitors American supermarket shocked"],
}
out = {}
for idea, qs in IDEAS.items():
    for q in qs:
        for when in ("any", "month"):
            url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={SP[(when,'views')]}"
            data = initial_data(fetch(url)) or {}
            rows = []
            for v in walk(data, "videoRenderer"):
                owner = v.get("ownerText", {}).get("runs", [{}])[0]
                rows.append({"title": text(v.get("title")), "views": to_number(text(v.get("viewCountText"))),
                             "age": text(v.get("publishedTimeText")), "length": text(v.get("lengthText")),
                             "channel": owner.get("text", ""), "id": v.get("videoId", "")})
            rows.sort(key=lambda r: -r["views"])
            out[f"{idea} | {q} | {when}"] = rows
            n = 8 if when == "any" else 7
            print(f"\n=== {idea} | {q} | {when} | {len(rows)}")
            for r in rows[:n]:
                print(f"{r['views']:>10,}  {r['age']:<12} {r['length']:>8}  {r['channel'][:22]:<22} {r['id']}  {r['title'][:90]}")
json.dump(out, open("research_notes/War lane study December 2026/topic_ideas_search.json", "w"), indent=1)
