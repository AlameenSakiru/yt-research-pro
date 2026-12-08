"""Scan YouTube for niches where new, small channels are getting views right now.

For each search phrase it reads the most-viewed uploads of the last month and week,
then looks up every channel behind a video with real views: subscribers, join date
and total views. A "breakout" is a video with at least MIN_VIEWS views from a channel
that joined YouTube recently or is still small.

Usage:  python3 tools/niche_scan.py            (writes research_notes/Niche scan December 2026/scan.json)
"""
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from yt_check import fetch, search, to_number  # noqa: E402

TODAY = datetime(2026, 12, 6)
MIN_VIEWS = 20_000
OUT = Path(__file__).resolve().parent.parent / "research_notes" / "Niche scan December 2026"

NICHES = {
    # narrated stories and documentaries
    "true survival stories": ["true survival story documentary", "survival story explained"],
    "disasters": ["disaster documentary what went wrong", "engineering disaster explained"],
    "deep ocean and animals": ["deep sea creatures documentary", "animals you never want to meet"],
    "space for sleep": ["space documentary to fall asleep"],
    "history for sleep": ["boring history for sleep", "history to fall asleep to"],
    "mythology": ["greek mythology explained full story"],
    "bible stories": ["bible stories explained", "bible stories for sleep"],
    "stoicism": ["stoic philosophy life lessons"],
    "reddit and revenge stories": ["reddit stories", "revenge stories full story"],
    "hfy sci-fi stories": ["hfy stories"],
    "scary stories": ["true scary stories narration"],
    "missing persons and mysteries": ["missing hiker case solved", "unsolved mysteries documentary"],
    "what if explainers": ["what if scenario explained"],
    "geography explainers": ["why nobody lives here geography", "why this country is empty"],
    "mega projects and engineering": ["megaprojects documentary", "how it was built engineering"],
    "abandoned places": ["abandoned places documentary"],
    "shipwrecks and aviation": ["shipwreck documentary", "plane crash investigation explained"],
    "ancient civilizations": ["ancient civilizations documentary", "lost civilizations"],
    "prehistoric and dinosaurs": ["prehistoric animals documentary"],
    "business stories": ["rise and fall of company documentary", "how this company went bankrupt"],
    "economics explained": ["economy explained why country is poor"],
    "true crime": ["true crime documentary case"],
    "war and military history": ["ww2 documentary battle explained"],
    "biographies": ["life story biography documentary"],
    "psychology": ["psychology facts human behavior", "dark psychology explained"],
    "book summaries": ["book summary audiobook lessons"],
    # older viewers
    "wisdom for older viewers": ["life lessons for seniors over 60", "advice from old people"],
    "retirement and seniors how-to": ["retirement tips for seniors", "phone tips for seniors"],
    # learning
    "slow english family stories": ["slow english story for beginners A2", "good manners vs bad manners slow english"],
    "english conversation practice": ["english conversation practice daily"],
    "other language listening": ["slow spanish story for beginners", "slow french listening practice", "easy german story a2"],
    "kids learning": ["learning videos for toddlers", "moral stories for kids english"],
    "bedtime stories for kids": ["bedtime stories for kids"],
    "math and science explainers": ["math explained simply", "science explained simply"],
    # light formats
    "quizzes": ["general knowledge quiz", "guess the country quiz"],
    "riddles": ["riddles with answers"],
    "comparisons and data": ["size comparison 3d", "comparison probability"],
    "marble and simulations": ["marble race countries", "satisfying simulation"],
    "ambience": ["cozy cabin ambience snow", "rain sounds for sleeping"],
    "music and lofi": ["lofi study music", "relaxing piano music"],
    "study timers": ["study with me pomodoro timer"],
    "meditation and affirmations": ["guided sleep meditation", "morning affirmations"],
    "christian content": ["morning prayer today", "christian motivation sermon"],
    "motivation": ["motivational speech"],
    # how-to
    "ai tool tutorials": ["chatgpt tutorial for beginners", "ai tools you need to try"],
    "software tutorials": ["excel tutorial for beginners", "canva tutorial for beginners"],
    "money basics": ["budgeting for beginners", "passive income ideas"],
    "home and cleaning": ["cleaning motivation", "home organization ideas"],
    "gardening": ["gardening tips for beginners"],
    "cooking": ["easy recipes cheap meals"],
    "crafts": ["crochet tutorial for beginners", "diy crafts easy"],
    "health and fitness": ["healthy habits explained", "walking workout at home"],
    # trend and visual formats
    "ai animal stories": ["ai cat story", "animal rescue story"],
    "animated stories": ["animated story time", "rich vs poor story animation"],
    "pov and history animation": ["pov you are a medieval peasant", "animated history explained"],
    "restoration": ["restoration video"],
    "primitive and building": ["primitive building survival shelter"],
    "farm and country life": ["farm life daily vlog", "countryside life cooking"],
    "walking and driving tours": ["4k walking tour", "4k driving tour"],
    "scenery and drone": ["4k drone scenery relaxing"],
    "trains and cab rides": ["train cab ride 4k"],
    "aquarium and animals live": ["aquarium 4k relaxing"],
    "gaming no commentary": ["longplay no commentary", "minecraft relaxing longplay"],
    "chess and puzzles": ["chess puzzle explained"],
    "cars": ["car restoration abandoned", "car facts explained"],
    "football": ["football stories explained"],
    "celebrity and gossip": ["celebrity story explained"],
    "movie recaps": ["movie recap"],
    "facts compilations": ["facts you didn't know", "interesting facts compilation"],
    "maps and borders": ["strange borders explained", "map explained history"],
    "weather and nature events": ["storm documentary", "volcano eruption explained"],
    "trucks and machines": ["heavy machinery at work", "biggest machines in the world"],
    "factory process": ["how it's made factory process"],
    "street food": ["street food"],
    "tiny homes and cabins": ["tiny house tour", "off grid cabin build"],
    "travel explainers": ["travel guide things to know before you go"],
    "career and jobs": ["job interview tips"],
    "relationships advice": ["relationship advice psychology"],
    "pets how-to": ["dog training tips"],
    "astrology and tarot": ["tarot reading this week"],
    "law and court": ["court case explained", "judge reacts courtroom"],
    "news explainers": ["news explained this week"],
    "tech explainers": ["how it works technology explained"],
    "ships and ocean engineering": ["how ships work explained"],
    "railways and transport": ["why trains explained"],
    "architecture and cities": ["city planning explained", "architecture explained"],
    "food history": ["food history explained"],
    "everyday objects history": ["history of everyday things"],
    "sleep stories for adults": ["sleep story for grown ups"],
    "nostalgia": ["life in the 1970s nostalgia", "things only 80s kids remember"],
}


def parse_joined(s):
    try:
        return datetime.strptime(s, "%b %d, %Y")
    except Exception:
        return None


def channel_facts(url):
    """Subscribers, join date and total views from the channel's About page."""
    for attempt in range(2):
        html = fetch("https://www.youtube.com" + url + "/about")
        if len(html) > 50_000:
            break
        time.sleep(2)
    subs = re.search(r'"([\d.,]+[KMB]?) subscribers?"', html)
    views = re.search(r'"viewCountText":"([\d,]+) views"', html) or re.search(r'"([\d,]+) views"', html)
    videos = re.search(r'"videoCountText":"([\d,]+) videos?"', html)
    joined = re.search(r'"Joined ([A-Za-z]+ \d+, \d{4})"', html)
    country = re.search(r'"country":"([^"]+)"', html)
    return {
        "subs": to_number(subs.group(1)) if subs else None,
        "total_views": to_number(views.group(1)) if views else None,
        "videos": to_number(videos.group(1)) if videos else None,
        "joined": joined.group(1) if joined else None,
        "country": country.group(1) if country else None,
    }


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(niche, q, when) for niche, qs in NICHES.items() for q in qs for when in ("month", "week")]

    def do_search(job):
        niche, q, when = job
        try:
            rows = search(q, when, "views")
        except SystemExit:
            rows = []
        return niche, q, when, rows

    videos = {}
    with ThreadPoolExecutor(5) as pool:
        for niche, q, when, rows in pool.map(do_search, jobs):
            for r in rows[:20]:
                if r["id"] and r["age"] and "Streamed" not in r["age"]:
                    r.update(niche=niche, query=q)
                    videos.setdefault(r["id"], r)
    print(len(jobs), "searches,", len(videos), "videos", file=sys.stderr)

    urls = sorted({v["channel_url"] for v in videos.values() if v["views"] >= MIN_VIEWS and v["channel_url"]})
    print(len(urls), "channels to look up", file=sys.stderr)
    with ThreadPoolExecutor(6) as pool:
        facts = dict(zip(urls, pool.map(channel_facts, urls)))
    (OUT / "scan.json").write_text(json.dumps({"videos": list(videos.values()), "channels": facts}, indent=1))
    return videos, facts


def report(videos, facts):
    by = {}
    for v in videos.values():
        n = by.setdefault(v["niche"], {"videos": 0, "big": 0, "new": [], "small": [], "views": []})
        n["videos"] += 1
        if v["views"] < MIN_VIEWS:
            continue
        n["big"] += 1
        n["views"].append(v["views"])
        f = facts.get(v["channel_url"]) or {}
        joined = parse_joined(f.get("joined") or "")
        age = (TODAY - joined).days if joined else None
        item = (v["views"], v["age"], v["length"], f.get("subs"), f.get("joined"), v["channel"], v["title"][:60])
        if age is not None and age <= 180:
            n["new"].append(item)
        elif f.get("subs") is not None and f["subs"] <= 10_000:
            n["small"].append(item)
    rows = []
    for niche, n in by.items():
        new_ch = len({x[5] for x in n["new"]})
        small_ch = len({x[5] for x in n["small"]})
        rows.append((new_ch * 2 + small_ch, niche, n, new_ch, small_ch))
    rows.sort(reverse=True)
    print(f'{"niche":<34}{"videos>=20K":>12}{"new channels":>14}{"small channels":>16}   best new-channel video')
    for score, niche, n, new_ch, small_ch in rows:
        best = max(n["new"], default=None)
        b = f'{best[0]:,} views, {best[1]}, {best[5][:22]} (joined {best[4]}, {best[3]:,} subs)' if best and best[3] else (f'{best[0]:,} views, {best[5][:22]}' if best else "")
        print(f"{niche:<34}{n['big']:>12}{new_ch:>14}{small_ch:>16}   {b}")


if __name__ == "__main__":
    if "--report" in sys.argv:
        d = json.loads((OUT / "scan.json").read_text())
        report({v["id"]: v for v in d["videos"]}, d["channels"])
    else:
        report(*run())
