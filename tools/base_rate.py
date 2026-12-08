"""Fair success rate of a niche for new channels, counting the channels that got nothing.

For each niche it reads the NEWEST uploads for a set of search phrases (so unknown channels
show up next to successful ones), opens every channel behind them, keeps the channels that
are really built on that niche (3 or more matching long videos, at least half of their recent
uploads), and reports how many of them reached 1,000 subscribers at each channel age.

Usage:  python3 tools/base_rate.py                 collect all niches and print (adds to the saved file; --fresh starts again)
        python3 tools/base_rate.py --report        print again from the saved file
        python3 tools/base_rate.py --list "hfy"    list the channels of one niche
"""
import json
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from niche_scan import TODAY, channel_facts, parse_joined  # noqa: E402
from verify_format import PHRASES, minutes, newest, share, uploads  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "research_notes" / "Format verification December 2026"
NICHES = {
    "every x explained": (r"^\s*(every|all)\b.*\bexplained\b", PHRASES),
    "true survival stories": (r"surviv|stranded|lost at sea|days alone|left behind|abandoned on", [
        "true survival story", "survival story documentary", "survived days alone", "lost at sea survival story",
        "stranded true story survival", "plane crash survivor story", "survived in the wilderness story",
        "he survived days alone", "she survived days", "left behind survival true story", "survival story explained",
        "true story survival at sea", "survived the impossible true story", "most incredible survival story", "lost in the jungle true story",
        "survived a plane crash alone", "trapped survival story", "castaway true story", "survival true stories narrated",
        "mountain survival story true", "arctic survival true story", "shipwreck survivors true story"]),
    "phone tips for older viewers": (r"senior", [
        "iphone tips for seniors", "phone tips for seniors", "android tips for seniors", "seniors iphone settings",
        "tech tips for seniors", "seniors turn off this setting", "smartphone tips seniors should know",
        "samsung tips for seniors", "every senior should know iphone", "whatsapp tips seniors"]),
    "slow english stories": (r"english", [
        "slow english story", "english story for beginners", "learn english through story", "english listening practice story",
        "a2 english story", "good manners vs bad manners english", "english family story", "simple english story level 1",
        "english story a1", "improve your english story", "english story level 2", "english story level 3", "learn english with stories",
        "english stories for listening", "easy english story", "b1 english story", "english podcast for beginners story",
        "daily routine english story", "english speaking practice story", "slow english listening", "english story with subtitles",
        "family story english learning", "shadowing english story", "english short story beginners", "graded reader english story"]),
    "hfy science-fiction stories": (r"hfy|alien|galactic|humans?\b", [
        "hfy stories", "hfy story", "hfy sci-fi", "humans are space orcs story", "hfy full story",
        "best hfy stories", "hfy war story", "sci-fi hfy audiobook", "hfy", "hfy reddit stories", "hfy humans",
        "humans are deathworlders story", "aliens underestimated humans", "galactic council humans story", "hfy audiobook",
        "sci fi story humans alien war", "hfy short story", "alien shocked humans story", "hfy new story", "humanity sci-fi story narration"]),
    "animals you'd never want to meet": (r"never want to meet|never survive|terrifying|deadliest|scariest", [
        "why you'd never want to meet", "never want to meet prehistoric", "never want to meet animal",
        "why you would never survive prehistoric", "most terrifying prehistoric", "terrifying deep sea creature"]),
    "nostalgia for older viewers": (r"19[4-9]0s|\b[5-9]0s\b|forgotten|remember", [
        "life in the 1970s", "things only 70s kids remember", "1960s things americans remember", "forgotten things from the 1980s",
        "what life was like in the 1950s", "things that disappeared from american homes", "1970s britain working life",
        "forgotten tv shows 1970s", "things from the 1970s that are gone", "1950s life in america", "1980s nostalgia things", "boomers remember",
        "what people ate in the 1960s", "forgotten foods 1970s", "old stores that no longer exist", "1970s childhood memories",
        "forgotten cars 1960s", "life in britain 1960s", "things every 1960s home had", "forgotten restaurants", "school in the 1970s",
        "1980s things we miss", "forgotten candy", "1950s kitchen things"]),
    "how-it-works engineering": (r"^(how|why|the|this)\b.*\b(machine|engine|bridge|built|works?|steam|ship|train|tower|lighthouse|pump|lift|clock|mechanism)", [
        "how it works engineering explained", "how this machine works", "how was it built engineering", "ingenious machine explained",
        "why this bridge never fell", "old engineering genius machine", "the machine that changed", "mechanism explained animation"]),
}
BANDS = (("under 30 days", 0, 30), ("30 to 90 days", 30, 90), ("90 days to a year", 90, 365), ("over a year", 365, 10**6))


def collect():
    OUT.mkdir(parents=True, exist_ok=True)
    found = {}  # channel url -> niches it showed up in
    for niche, (pattern, phrases) in NICHES.items():
        jobs = [(q, w) for q in phrases for w in ("week", "month")]
        with ThreadPoolExecutor(4) as pool:
            for rows in pool.map(lambda j: newest(*j), jobs):
                for r in rows:
                    if r["channel_url"] and re.search(pattern, r["title"], re.I) and minutes(r["length"]) >= 5:
                        found.setdefault(r["channel_url"], set()).add(niche)
        print(niche, len([u for u, n in found.items() if niche in n]), "channels seen", file=sys.stderr)
    saved = OUT / "base_rates.json"
    data = json.loads(saved.read_text()) if saved.exists() and "--fresh" not in sys.argv else {}
    urls = sorted(u for u in found if u not in data)  # channels already read today are kept as they are
    with ThreadPoolExecutor(4) as pool:
        facts = dict(zip(urls, pool.map(channel_facts, urls)))
        ups = dict(zip(urls, pool.map(uploads, urls)))
    data.update({u: {**facts[u], "niches": [], "uploads": ups[u]} for u in urls})
    for u, niches in found.items():
        data[u]["niches"] = sorted(set(data[u]["niches"]) | niches)
    (OUT / "base_rates.json").write_text(json.dumps(data, indent=1))
    return data


def members(data, niche):
    pattern = NICHES[niche][0]
    rows = []
    for url, c in data.items():
        if niche not in c["niches"]:
            continue
        joined = parse_joined(c.get("joined") or "")
        long = [u for u in c["uploads"] if minutes(u["length"]) >= 5]
        fit = [u for u in long if re.search(pattern, u["title"], re.I)]
        if joined is None or len(fit) < 3 or len(fit) < 0.5 * len(long) or not all(u["title"].isascii() for u in fit[:3]):
            continue
        settled = [u["views"] for u in fit if not re.search(r"min|hour|\b[12] days? ago|\b[12]d ago", u["age"])] or [u["views"] for u in fit]
        rows.append({"url": url, "age": (TODAY - joined).days, "subs": c.get("subs") or 0, "total": c.get("total_views") or 0,
                     "videos": c.get("videos") or len(long), "best": max(settled), "typical": int(statistics.median(settled))})
    return rows


def report(data):
    print(f"\n{'niche':<34}{'channel age':<20}{'channels':>9}{'1,000+ subs':>13}{'a video over 20K':>18}{'median subs':>13}{'typical video':>15}")
    for niche in NICHES:
        rows = members(data, niche)
        for label, lo, hi in BANDS:
            g = [r for r in rows if lo <= r["age"] < hi]
            if g:
                print(f"{niche:<34}{label:<20}{len(g):>9}{share([r['subs'] for r in g], 1000):>13}{share([r['best'] for r in g], 20000):>18}"
                      f"{int(statistics.median(r['subs'] for r in g)):>13,}{int(statistics.median(r['typical'] for r in g)):>15,}")
            niche = ""
    return data


def listing(data, fragment):
    for niche in NICHES:
        if fragment.lower() in niche:
            print(f"\n{niche}\n   {'channel':<32}{'age':>6}{'subs':>9}{'videos':>8}{'total views':>13}{'best':>10}{'typical':>9}  subs/1K")
            for r in sorted(members(data, niche), key=lambda r: r["age"]):
                rate = f"{1000 * r['subs'] / r['total']:.1f}" if r["total"] > 5000 else "-"
                print(f"   {r['url'][:31]:<32}{r['age']:>5}d{r['subs']:>9,}{r['videos']:>8}{r['total']:>13,}{r['best']:>10,}{r['typical']:>9,}  {rate}")


if __name__ == "__main__":
    if "--list" in sys.argv:
        listing(json.loads((OUT / "base_rates.json").read_text()), sys.argv[sys.argv.index("--list") + 1])
    else:
        report(json.loads((OUT / "base_rates.json").read_text()) if "--report" in sys.argv else collect())
