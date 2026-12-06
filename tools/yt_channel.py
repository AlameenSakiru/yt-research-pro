"""Print public facts about YouTube channels: subscribers, videos, total views, join date, recent uploads.

Usage: python3 tools/yt_channel.py "/@Handle" ["/@Other" ...]
"""
import re
import sys

from yt_check import fetch, initial_data, text, to_number, walk


def channel(url):
    about = fetch("https://www.youtube.com" + url + "/about")
    info = {"url": url}
    for key, pat in (("subs", r'"([\d.,]+[KMB]?) subscribers?"'), ("videos", r'"([\d.,]+[KMB]?) videos?"'),
                     ("views", r'"([\d,]+) views"'), ("joined", r'"Joined ([A-Za-z]+ \d+, \d{4})"'),
                     ("country", r'"country":"([^"]+)"'), ("kids", r'"isFamilySafe":(true|false)')):
        m = re.search(pat, about)
        info[key] = m.group(1) if m else "?"
    data = initial_data(fetch("https://www.youtube.com" + url + "/videos"))
    vids = []
    if data:
        for v in walk(data, "videoRenderer"):
            vids.append((to_number(text(v.get("viewCountText"))), text(v.get("publishedTimeText")),
                         text(v.get("lengthText")), text(v.get("title"))[:70]))
        if not vids:  # newer layout: title, short view count, age and length are plain strings
            import json
            for v in walk(data, "lockupViewModel"):
                s = json.dumps(v)
                parts = re.findall(r'"content": ?"([^"]{1,120})"', s)
                title = parts[0] if parts else ""
                age = next((x for x in parts[1:] if x.endswith("ago")), "")
                views = next((x for x in parts[1:] if re.fullmatch(r"[\d.,]+[KMB]?( views?)?", x)), "0")
                length = next(iter(re.findall(r'"text": ?"(\d+:\d\d(?::\d\d)?)"', s)), "")
                vids.append((to_number(views), age, length, title[:70]))
    info["recent"] = vids[:12]
    return info


if __name__ == "__main__":
    for u in sys.argv[1:]:
        c = channel(u)
        print(f'\n{c["url"]}  ·  {c["subs"]} subscribers  ·  {c["videos"]} videos  ·  {c["views"]} total views  ·  joined {c["joined"]}  ·  {c["country"]}')
        for views, age, length, title in c["recent"]:
            print(f"  {views:>10,}  {age:<14} {length:>8}  {title}")
