"""Fair scan of history and documentary sub-niches for new channels.

Same method as base_rate.py: read the NEWEST uploads for each search phrase (so channels that got
nothing show up next to the successful ones), open every channel, then sort the channels into
sub-niches by what they actually upload (3 or more matching long videos, at least half of their
recent long uploads). A channel can sit in more than one sub-niche.

Usage:  python3 tools/history_scan.py              collect (adds to the saved file; --fresh starts again) and rank
        python3 tools/history_scan.py --rank       rank again from the saved file
        python3 tools/history_scan.py --list "rome"
"""
import json
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from niche_scan import channel_facts, parse_joined  # noqa: E402
from verify_format import minutes, newest, uploads  # noqa: E402

TODAY = datetime(2026, 12, 9)
OUT = Path(__file__).resolve().parent.parent / "research_notes" / "History and documentary scan December 2026"
SAVED = OUT / "channels.json"

SUBS = {
    "ancient rome": (r"\brom(e|an|ans)\b|caesar|gladiator|legion|colosseum|pompeii|emperor",
                     "roman empire documentary|ancient rome explained|life in ancient rome|roman legion explained|julius caesar story|fall of rome explained|roman emperors story|pompeii documentary|gladiators real history|roman army tactics|a day in ancient rome|roman engineering explained"),
    "ancient egypt": (r"egypt|pharaoh|pyramid|tutankhamun|cleopatra|\bnile\b|mumm(y|ies)|ramses",
                      "ancient egypt documentary|pharaohs explained|how the pyramids were built|cleopatra story|tutankhamun documentary|life in ancient egypt|egyptian history explained|ramses documentary|egypt new discovery|mummies explained|ancient egypt for sleep|valley of the kings documentary"),
    "ancient greece and persia": (r"gree(k|ks|ce)\b|sparta|athens|alexander the great|\btroy\b|persia|trojan|macedon",
                                  "ancient greece explained|sparta documentary|alexander the great story|athens history|persian empire documentary|trojan war explained|greek history documentary|spartan life|battle of thermopylae|ancient greece daily life|persian wars explained|macedon history"),
    "medieval life": (r"medieval|middle ages|peasant|knight|castle|feudal|\bserf",
                      "medieval life documentary|what medieval peasants ate|medieval castle life|life of a medieval knight|medieval jobs|medieval hygiene|medieval winter survival|medieval village life|medieval punishment|middle ages explained|medieval food history|a day in medieval life"),
    "vikings and saxons": (r"viking|norse|ragnar|saxon|valhalla|longship",
                           "vikings documentary|viking history explained|viking daily life|viking raids story|norse history|viking ships explained|ragnar real history|anglo saxon history|viking age explained|viking warriors real|vikings in america|great heathen army"),
    "mongols and steppe empires": (r"mongol|genghis|\bkhan\b|steppe|\bhuns?\b|attila|timur|golden horde",
                                   "mongol empire documentary|genghis khan story|mongol invasion explained|how the mongols conquered|attila the hun documentary|timur documentary|golden horde history|mongol army tactics|kublai khan|steppe nomads history|fall of mongol empire|mongols daily life"),
    "ottoman, byzantine and islamic history": (r"ottoman|caliph|islamic|sultan|saladin|crusade|byzantin|constantinople|templar",
                                              "ottoman empire documentary|fall of constantinople|byzantine empire explained|crusades documentary|saladin story|islamic golden age|ottoman sultans|knights templar history|siege of vienna|rise of the ottomans|byzantine history|caliphate history explained"),
    "african history": (r"africa|\bmali\b|mansa|benin|zulu|ethiopia|\bkush|nubia|songhai|carthage|hannibal",
                        "african history documentary|mansa musa story|african kingdoms explained|zulu history|kingdom of kush|ethiopian history|benin kingdom history|carthage documentary|ancient africa civilizations|great zimbabwe|african empires|hannibal documentary"),
    "china and japan history": (r"china|chinese|samurai|japan|shogun|ninja|\bedo\b|\bming\b|\bqing\b|\bhan dynasty|three kingdoms",
                                "ancient china documentary|chinese dynasties explained|samurai history|feudal japan documentary|shogun real history|three kingdoms explained|great wall history|ninja real history|edo japan daily life|qin shi huang|chinese history for sleep|sengoku period explained"),
    "world war 2": (r"ww2|wwii|world war (2|ii|two)|nazi|hitler|d-day|stalingrad|luftwaffe|wehrmacht|\b194[0-5]\b|kamikaze|panzer",
                    "ww2 documentary|ww2 untold stories|world war 2 story|ww2 soldier story|d-day story|battle of stalingrad|ww2 pacific war story|german soldier ww2|ww2 pilot story|ww2 tank battle|what happened after ww2|ww2 for sleep"),
    "world war 1": (r"ww1|wwi\b|world war (1|i|one)\b|great war|trench|\b191[4-8]\b|somme|verdun",
                    "ww1 documentary|world war 1 explained|life in the trenches|battle of the somme|ww1 soldier story|great war history|verdun documentary|ww1 weapons|christmas truce 1914|how ww1 started|ww1 untold stories|ww1 daily life"),
    "cold war and spies": (r"cold war|soviet|ussr|\bkgb\b|\bcia\b|\bspy\b|spies|espionage|berlin wall|nuclear|stasi",
                           "cold war documentary|soviet union explained|kgb stories|cia secret operations|spy story true|berlin wall story|cuban missile crisis|life in the soviet union|cold war secrets|nuclear close calls|famous spies history|stasi history"),
    "american history and frontier": (r"\bamerica|civil war|wild west|frontier|pioneer|cowboy|colonial|oregon trail|gold rush|homestead|appalachia",
                                      "american history documentary|wild west true stories|civil war documentary|oregon trail history|gold rush story|frontier life|pioneer life history|american revolution explained|old west outlaws|colonial america daily life|appalachian history|homesteaders history"),
    "royals and tudors": (r"\bking\b|queen|royal|tudor|henry viii|monarch|victoria|throne|anne boleyn|\bprince|\bduke",
                          "tudor history documentary|henry viii wives|royal family history|queen victoria story|british monarchy history|royal scandals history|anne boleyn story|kings and queens of england|french kings history|mad kings history|royal deaths history|elizabeth i documentary"),
    "lost civilizations and archaeology": (r"lost (city|civili)|civili[sz]ation|archaeolog|ancient (mystery|mysteries|discovery|ruins)|excavat|gobekli|atlantis|sumer|mesopotamia|\bfound\b.*years",
                                          "lost civilizations documentary|archaeological discoveries 2026|ancient mysteries documentary|gobekli tepe explained|sumerians documentary|mesopotamia explained|lost city found|oldest civilization|archaeologists found|ancient ruins discovered|bronze age collapse|indus valley civilization"),
    "maps and geopolitics explainers": (r"\bwhy\b.*(country|countries|border|empire|nation|city|island|state|nobody|empty)|border|geopolit|\bmaps?\b|how .* (bought|lost|took|sold|became a)",
                                        "why this country is so empty|strangest borders explained|geopolitics explained|why is this country poor|how america bought|why nobody lives here|why this city exists|history of borders|map animation history|explained with maps|why this island|land deal that changed history"),
    "business and money history": (r"company|\bbrand|billion|rise and fall|bankrupt|\bscam|fraud|\bceo\b|business|econom|richest|fortune",
                                   "rise and fall of company|business history documentary|how company went bankrupt|richest man in history|economic history explained|brand history documentary|biggest fraud in history|great depression documentary|company collapse explained|how he built an empire business|history of money|financial crisis explained"),
    "historic disasters": (r"disaster|catastroph|explosion|tragedy|eruption|earthquake|\bflood|great fire|chernobyl|crash|collapse of the",
                           "historic disaster documentary|worst disasters in history|chernobyl documentary|engineering disaster explained|volcano eruption history|bridge collapse documentary|great fire history|dam failure documentary|mining disaster story|disaster minute by minute|forgotten disasters|train disaster history"),
    "daily life in the past": (r"what (people|they|life|it was)|life (in|was|of|before)|how (people|they|did people) (lived|survived|ate|slept|bathed|kept|stayed)|hygiene|a day in|ate\b|jobs? that",
                               "what people ate in the past|how people stayed warm history|hygiene in the past|how people slept before electricity|a day in the life history|what life was like in the 1800s|how they survived winter|victorian daily life|what poor people ate|how did people bathe history|life before refrigerators|jobs that no longer exist"),
    "history of inventions and things": (r"invent|history of (the )?[a-z]+$|was (made|invented)|origin of|who invented|evolution of|how .* changed the world",
                                         "who invented history|history of everyday things|invention that changed the world|how it was invented|evolution of technology history|history of the toilet|history of food|inventions timeline|forgotten inventions|history of medicine explained|origin of things|accidental inventions"),
    "history for sleep": (r"sleep|boring history|bedtime|\brelax|to fall",
                          "boring history for sleep|history to fall asleep to|sleepy history|2 hours of history for sleep|calm history bedtime|medieval history for sleep|ancient history sleep story|fall asleep to history documentary|history asmr sleep|unhinged history for sleep|cozy history sleep|3 hours history sleep"),
    "historical biographies": (r"life of|story of|biography|who was|the (man|woman) who|rise of|death of|last days",
                               "biography documentary history|the man who history|life of historical figure|who was documentary|the woman who changed history|last days of|tragic life of history|forgotten heroes history|rise of documentary|napoleon biography|genius who history|story of a king"),
    "outlaws, pirates and mafia": (r"pirate|mafia|outlaw|gangster|bandit|heist|\bmob\b|cartel|capone|blackbeard|smuggl",
                                   "pirate history documentary|golden age of piracy|mafia history documentary|old west outlaws story|famous heists history|al capone documentary|blackbeard real story|gangsters 1920s|mob bosses history|prohibition documentary|pirates real life|bandits history"),
    "exploration and expeditions": (r"expedition|explorer|arctic|antarctic|everest|franklin|shackleton|voyage|stranded|\blost in\b|north pole|south pole",
                                    "lost expedition documentary|franklin expedition|shackleton story|antarctic expedition history|explorers history documentary|everest disaster story|arctic exploration|doomed expedition|age of exploration explained|polar explorers|voyage that went wrong|explorers who vanished"),
    "aviation and space history": (r"apollo|nasa|space race|aircraft|\bplane|pilot|aviation|concorde|shuttle|rocket|\bflight|airline",
                                   "apollo documentary|space race explained|aviation history documentary|concorde story|space shuttle disaster|history of flight|plane that changed history|soviet space program|apollo 13 story|air disaster documentary|famous pilots history|nasa untold stories"),
    "abandoned and forgotten places": (r"abandoned|ghost town|lost (town|village)|forgotten (place|town|city)|\bruins\b|deserted|left behind",
                                       "abandoned places documentary|ghost towns history|abandoned city story|why was it abandoned|forgotten towns america|abandoned mansion history|lost villages|abandoned island history|deserted places|abandoned railway history|ghost town documentary|abandoned theme park history"),
    "weird and dark history": (r"weird|strange|bizarre|dark (history|side|truth)|disturbing|creepy|worst|horrible|horrif|cursed|unhinged|brutal|insane",
                               "weird history facts|dark history documentary|disturbing history|strange history stories|worst jobs in history|bizarre historical events|brutal history|horrible history facts|creepy history stories|insane history|worst punishments history|history's strangest"),
    "medical and plague history": (r"plague|medicine|medical|doctor|surgery|disease|pandemic|asylum|\bcure|black death|hospital|epidemic",
                                   "history of medicine documentary|black death documentary|medical history horrors|victorian surgery|old asylum history|plague history explained|spanish flu documentary|strange medical treatments history|history of surgery|pandemics in history|doctors in history|deadliest diseases history"),
    "aztec, maya, inca and native america": (r"aztec|maya|\binca|mesoamerica|tenochtitlan|conquistador|native american|indigenous|apache|comanche|sioux|cherokee",
                                            "aztec empire documentary|maya civilization explained|inca empire documentary|native american history|fall of tenochtitlan|comanche history|apache history|conquistadors documentary|maya collapse|native american tribes history|aztec daily life|inca engineering"),
    "trains and railways": (r"\btrain|railway|railroad|locomotive|steam engine|\bstation\b|subway|\bmetro\b",
                            "railway history documentary|steam locomotive history|train history explained|transcontinental railroad|abandoned railway|history of the subway|famous trains history|railroad that changed|orient express history|train engineering explained|lost railways|biggest steam locomotive"),
    "how they built it": (r"how (they|did they|was|were|it was) .*buil|engineering|\bbuilt\b|construction|cathedral|\bbridge|\bdam\b|tunnel|megaproject|skyscraper",
                          "how they built it history|ancient engineering explained|how cathedrals were built|how was it built documentary|engineering marvels history|how they built the bridge|megaprojects history|construction history documentary|roman aqueducts explained|how castles were built|panama canal documentary|hoover dam history"),
    "you-are-there history": (r"\byou\b|\byour\b|\bpov\b",
                              "what if you lived in medieval times|could you survive ancient rome|you wake up in 1347|pov you are a medieval peasant|a day as a roman soldier|would you survive the middle ages|your life as a viking|if you were born in ancient egypt|you are a ww2 soldier|your life in the wild west|what your life would be like in the 1800s|could you survive the ice age"),
    "animated and map history": (r"animat|every year|\bmaps?\b|timeline|in \d+ minutes|countryball|oversimplified|cartoon",
                                 "history animated|animated history documentary|history of the world every year|animated battle map|war animated map|history in 10 minutes|oversimplified style history|animated history story|history cartoon explained|empire map timelapse|battle explained animated|simple history animation"),
    "entire history of a place": (r"(entire|complete|full|brief) history|history of [A-Z][a-z]+|origins? of",
                                  "entire history of|complete history of country|history of london|history of a city documentary|history of england explained|history of russia explained|entire history of rome|brief history of|history of india documentary|history of ireland explained|full history of|history of spain explained"),
    "nature and wildlife documentary": (r"wildlife|animals?\b|nature|predator|jungle|safari|birds|species|\bwild\b",
                                        "wildlife documentary|nature documentary 4k|animal documentary|predators documentary|jungle documentary|african safari documentary|animals explained|deep sea creatures documentary|birds documentary|rare animals|animal behavior explained|wild animals story"),
    "space and science documentary": (r"universe|\bspace\b|planet|galaxy|cosmos|black hole|physics|quantum|solar system|\bearth\b",
                                      "space documentary|universe documentary|planets documentary|black holes explained documentary|earth history documentary|science documentary|cosmos explained|solar system documentary|deep space documentary|how the earth formed|life in the universe|space for sleep"),
    "mysteries and unexplained": (r"myster|unexplained|unsolved|vanish|disappear|\bsecret|conspiracy|bermuda|dyatlov|never (found|solved)",
                                  "unsolved mysteries history|historical mysteries documentary|unexplained events|vanished without a trace history|dyatlov pass|mystery documentary|secrets of history|strange disappearances history|mysteries finally solved|ancient unexplained|lost treasure mystery|mysterious places"),
    "prehistory and early humans": (r"prehistor|ice age|neanderthal|stone age|\bhomo\b|early humans|caveman|hunter.gatherer|human evolution|mammoth",
                                    "prehistoric humans documentary|ice age documentary|neanderthals explained|stone age life|human evolution documentary|early humans daily life|how cavemen survived|last ice age|prehistory explained|first humans|hunter gatherers life|stone age for sleep"),
    "religion and church history": (r"bible|biblical|jesus|christian|church|\bpope|saint|israel|vatican|prophet|apostle|moses",
                                    "biblical history documentary|history of christianity|early church history|popes history|bible archaeology|life of jesus history|vatican secrets history|history of the bible|apostles documentary|ancient israel history|reformation explained|saints history"),
    "weapons and military machines": (r"\btank|weapon|sword|rifle|battleship|armou?r|fighter|bomber|artillery|\bguns?\b|warship|aircraft carrier",
                                      "military history documentary|history of weapons|tank history|medieval weapons explained|ww2 weapons|battleship history|fighter planes history|swords history|how armor worked|artillery history|strangest weapons history|warship documentary"),
    "famous battles": (r"battle of|siege of|\bwar of\b|invasion|campaign|conquest|last stand",
                       "battle documentary|battle of explained|siege documentary|famous battles history|battle animated|last stand history|invasion explained|greatest battles|medieval battle documentary|napoleonic battles|battle that changed history|decisive battles"),
    "crime history": (r"murder|killer|ripper|crime|\bcase\b|execution|hanged|poison|trial",
                      "historical true crime|victorian murder|jack the ripper documentary|crime history documentary|old murder cases|executions in history|famous trials history|poisoners history|1800s true crime|medieval crime|historical cold cases|crimes that shocked history"),
}
SUBS = {name: (pattern, phrases.split("|")) for name, (pattern, phrases) in SUBS.items()}


def collect():
    OUT.mkdir(parents=True, exist_ok=True)
    state = json.loads(SAVED.read_text()) if SAVED.exists() and "--fresh" not in sys.argv else {"done": [], "channels": {}}
    data = state["channels"]
    for sub, (pattern, phrases) in SUBS.items():
        if sub in state["done"]:
            continue
        found = set()
        with ThreadPoolExecutor(4) as pool:
            for rows in pool.map(lambda q: newest(q, "month"), phrases):
                for r in rows:
                    if r["channel_url"] and re.search(pattern, r["title"], re.I) and minutes(r["length"]) >= 5:
                        found.add(r["channel_url"])
        new = sorted(u for u in found if u not in data)
        with ThreadPoolExecutor(6) as pool:
            facts = list(pool.map(channel_facts, new))
            ups = list(pool.map(uploads, new))
        for u, f, up in zip(new, facts, ups):
            data[u] = {**f, "found_by": [], "uploads": up}
        for u in found:
            data[u]["found_by"] = sorted(set(data[u]["found_by"]) | {sub})
        state["done"].append(sub)
        SAVED.write_text(json.dumps(state, indent=1))
        print(f"{sub}: {len(found)} channels seen, {len(new)} new, {len(data)} in total", file=sys.stderr, flush=True)
    return data


def describe(url, c, pattern=None):
    """One channel as a row, or None if it does not belong (pattern given) or cannot be dated."""
    joined = parse_joined(c.get("joined") or "")
    long = [u for u in c["uploads"] if minutes(u["length"]) >= 5]
    fit = [u for u in long if re.search(pattern, u["title"], re.I)] if pattern else long
    if joined is None or len(fit) < 3 or len(fit) < 0.5 * len(long) or not all(u["title"].isascii() for u in fit[:3]):
        return None
    settled = [u["views"] or 0 for u in fit if not re.search(r"min|hour|\b[12] days? ago|\b[12]d ago", u["age"])] or [u["views"] or 0 for u in fit]
    return {"url": url, "age": (TODAY - joined).days, "subs": c.get("subs") or 0, "total": c.get("total_views") or 0,
            "videos": c.get("videos") or len(long), "best": max(settled), "typical": int(statistics.median(settled)),
            "length": statistics.median(minutes(u["length"]) for u in fit), "country": c.get("country")}


def members(data, sub):
    rows = [describe(u, c, SUBS[sub][0]) for u, c in data.items()]
    return [r for r in rows if r]


def wilson(wins, n):
    if not n:
        return 0.0
    p = wins / n
    return (p + 1.92 / n - 1.96 * ((p * (1 - p) + 0.96 / n) / n) ** 0.5) / (1 + 3.84 / n)


def rank(data):
    everyone = [r for r in (describe(u, c) for u, c in data.items()) if r]
    print(f"{len(data)} channels read, {len(everyone)} with dated long-video uploads\n")
    print(f"{'sub-niche':<40}{'14-90 days':>11}{'1,000+':>8}{'rate':>6}{'safe':>6}{'under 30d':>11}{'90d-1yr':>10}{'typical views':>15}{'minutes':>9}")
    rows = []
    for sub in SUBS:
        m = members(data, sub)
        g = [r for r in m if 14 <= r["age"] < 90]
        y = [r for r in m if r["age"] < 30]
        o = [r for r in m if 90 <= r["age"] < 365]
        if not g:
            continue
        wins = sum(r["subs"] >= 1000 for r in g)
        rows.append((wilson(wins, len(g)), sub, len(g), wins, f"{sum(r['subs'] >= 1000 for r in y)} of {len(y)}",
                     f"{sum(r['subs'] >= 1000 for r in o)} of {len(o)}", int(statistics.median(r["typical"] for r in g)),
                     statistics.median(r["length"] for r in g)))
    for low, sub, n, wins, young, old, typ, mins in sorted(rows, reverse=True):
        print(f"{sub:<40}{n:>11}{wins:>8}{wins / n:>6.0%}{low:>6.0%}{young:>11}{old:>10}{typ:>15,}{mins:>9.0f}")
    g = [r for r in everyone if 14 <= r["age"] < 90]
    wins = sum(r["subs"] >= 1000 for r in g)
    print(f"\n{'ALL history and documentary channels':<40}{len(g):>11}{wins:>8}{wins / max(len(g), 1):>6.0%}{wilson(wins, len(g)):>6.0%}")


def listing(data, fragment):
    for sub in SUBS:
        if fragment.lower() in sub:
            print(f"\n{sub}\n   {'channel':<34}{'age':>6}{'subs':>9}{'videos':>8}{'total views':>13}{'best':>11}{'typical':>9}{'min':>5}")
            for r in sorted(members(data, sub), key=lambda r: r["age"]):
                print(f"   {r['url'].split('/')[-1][:33]:<34}{r['age']:>5}d{r['subs']:>9,}{r['videos']:>8}{r['total']:>13,}{r['best']:>11,}{r['typical']:>9,}{r['length']:>5.0f}")


if __name__ == "__main__":
    if "--list" in sys.argv:
        listing(json.loads(SAVED.read_text())["channels"], sys.argv[sys.argv.index("--list") + 1])
    else:
        rank(json.loads(SAVED.read_text())["channels"] if "--rank" in sys.argv else collect())
