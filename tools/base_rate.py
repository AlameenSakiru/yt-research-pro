"""Fair success rate of a niche for new channels, counting the channels that got nothing.

For each niche it reads the NEWEST uploads for a set of search phrases (so unknown channels
show up next to successful ones), opens every channel behind them, keeps the channels that
are really built on that niche (3 or more matching long videos, at least half of their recent
uploads), and reports how many of them reached 1,000 subscribers at each channel age.

Usage:  python3 tools/base_rate.py                 collect all niches and print (adds to the saved file; --fresh starts again)
        python3 tools/base_rate.py --report        print again from the saved file
        python3 tools/base_rate.py --rank          one line per niche, best first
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

# Wider set, added December 9 for the search for a different niche. One newest-first search per phrase.
WIDE = {
    "ambience and fireplace": (r"ambience|fireplace|cozy|rain sounds|thunderstorm", "cozy cabin ambience|fireplace sounds crackling|rain sounds for sleeping|snowy night ambience|coffee shop ambience jazz|thunderstorm sounds sleep|cozy winter ambience|library ambience study|rain on window ambience|cozy reading nook ambience|ocean waves sounds sleep|medieval tavern ambience"),
    "relaxing and study music": (r"lofi|lo-fi|relaxing|piano|jazz|study music|sleep music|calm", "lofi study music|relaxing piano music|sleep music deep|calm jazz music work|study music focus|relaxing guitar music|meditation music relax|soft music for sleeping|bossa nova cafe music|classical music for studying|ambient music focus|peaceful music stress relief"),
    "marble races and simulations": (r"marble|simulation|countries|race", "marble race countries|satisfying simulation|country marble race elimination|physics simulation balls|marble run race|bouncing ball simulation|algodoo marble race|countries battle simulation|satisfying physics simulation 4k|marble race world cup|ball escape simulation|territory war simulation"),
    "quizzes": (r"quiz|guess|trivia|can you|how many", "general knowledge quiz|guess the country quiz|guess the flag quiz|trivia quiz questions|guess the logo quiz|capital cities quiz|guess the song quiz|history quiz questions|guess the movie quiz|geography quiz|food quiz guess|animal quiz guess"),
    "riddles and brain teasers": (r"riddle|brain teaser|puzzle|iq test|can you solve", "riddles with answers|brain teasers iq test|hard riddles|detective riddles|can you solve this puzzle|logic puzzles|tricky riddles|riddles to test your brain|math riddles|emoji puzzle|optical illusions test|who is lying riddle"),
    "comparisons and data": (r"comparison|compar|probability|\bvs\b|size", "size comparison 3d|comparison probability|price comparison|country comparison|speed comparison 3d|comparison data|height comparison|population comparison|biggest comparison|timeline comparison|animal size comparison|universe size comparison"),
    "sleep stories and sleepy history": (r"sleep|fall asleep|bedtime|boring", "boring history for sleep|history to fall asleep to|sleep story for grown ups|bedtime story adults|fall asleep to history|sleepy story|space documentary to fall asleep|sleep stories calm|boring facts to fall asleep|medieval life sleep|ancient history sleep|science for sleep"),
    "bible stories": (r"bible|biblical|jesus|\bgod\b|scripture|testament", "bible stories explained|bible stories for sleep|book of enoch explained|bible story full|old testament explained|bible characters explained|jesus story|biblical history documentary|book of revelation explained|bible mysteries|animated bible story|bible study story"),
    "stoicism and philosophy": (r"stoic|marcus aurelius|philosoph|seneca|nietzsche|wisdom", "stoic philosophy life lessons|marcus aurelius stoicism|stoic rules|philosophy explained|seneca lessons|nietzsche explained|stoicism for hard times|ancient wisdom lessons|schopenhauer|taoism lessons|stoic habits|carl jung explained"),
    "psychology": (r"psycholog|narciss|introvert|mind|behavior|personality", "psychology facts human behavior|dark psychology explained|psychology of people who|narcissist signs|introvert psychology|body language psychology|psychology says|personality psychology|manipulation tactics psychology|psychology of loneliness|signs someone psychology|trauma psychology explained"),
    "motivation": (r"motivat|speech|discipline|mindset|success", "motivational speech|discipline motivation|morning motivation|study motivation|motivational video success|mindset speech|never give up motivation|gym motivation speech|self discipline speech|life changing speech|best motivational speech|wake up motivation"),
    "geography explainers": (r"why (nobody|no one|so few|almost)|geograph|empty|border|lives here", "why nobody lives here|why this country is empty|geography explained|strange borders explained|why no one lives in|geography problem|why is this country so|map explained|most isolated places|why this city exists|country explained geography|weirdest places on earth"),
    "company and brand stories": (r"bankrupt|what happened to|rise and fall|why nobody|is finally|collapse|decline|went wrong|dying", "rise and fall of company|how this company went bankrupt|what happened to brand|why nobody shops at|why nobody eats at|the decline of|company collapse explained|is finally paying for|brand that destroyed itself|why this restaurant chain is dying|the fall of retail|business failure story"),
    "history explainers": (r"history|empire|the fall of|rise and fall|ancient|medieval|century", "entire history of|history explained|the fall of empire|medieval life explained|history documentary|ancient rome explained|what life was like medieval|history of in minutes|forgotten history|history summarized|dark history of|why empire collapsed"),
    "space and astronomy": (r"space|universe|planet|galaxy|black hole|nasa|solar|star|cosmos", "space documentary|universe explained|black hole explained|james webb discovery|planets documentary|what is beyond the universe|solar system explained|nasa discovery|space facts|journey to edge of universe|mars explained|astronomy explained"),
    "what if scenarios": (r"what if|what would happen|what happens if", "what if scenario|what would happen if|what if earth|what if humans|what if the sun|what happens if you|what if history|what if the moon|what if you fell|what if animals|what if everyone|what if alternate history"),
    "mythology": (r"myth|gods?\b|zeus|norse|legend|folklore", "greek mythology explained|norse mythology explained|mythology stories|egyptian mythology|greek gods explained|mythical creatures explained|mythology documentary|japanese folklore|celtic mythology|mythology for sleep|hindu mythology explained|legends explained"),
    "true crime": (r"case|murder|missing|solved|detective|crime|killer|disappear", "true crime documentary|missing person case solved|cold case solved|true crime story|murder mystery case|disappearance case|true crime case explained|unsolved case|interrogation analysis|true crime narration|small town murder case|case that shocked"),
    "scary stories": (r"scary|horror|creepy|true stories|haunt|paranormal", "true scary stories|scary stories narration|creepy stories|horror stories true|camping horror stories|scary stories rain|night shift horror stories|paranormal stories|creepypasta narration|true horror stories compilation|scary reddit stories|haunted true stories"),
    "biographies and life stories": (r"life of|biography|story of|what happened to|untold|tragic", "biography documentary|life story of|tragic life of|what happened to actor|untold story of|rise and fall of celebrity|old hollywood stars|life and death of|forgotten actors|singer life story|the sad story of|legends biography"),
    "advice for older viewers": (r"senior|over 60|after 60|after 70|elderly|retire|old age", "life lessons for seniors|seniors health tips|over 60 advice|retirement mistakes|seniors should never|after 70 habits|old age wisdom|elderly advice|seniors walking exercise|retirement regrets|seniors foods|aging advice"),
    "ai tool tutorials": (r"chatgpt|\bai\b|tutorial|claude|gemini|prompt", "chatgpt tutorial for beginners|ai tools you need|how to use ai|ai tutorial|chatgpt tips|best ai tools|ai automation tutorial|gemini tutorial|claude tutorial|ai for beginners|make money with ai|ai video generator tutorial"),
    "animals and wildlife": (r"animal|predator|lion|shark|wildlife|creature|snake|bear|wolf", "animals documentary|animal facts|predators documentary|wildlife documentary|deadliest animals|animals you never want to meet|strange animals|animal fights explained|deep sea creatures|animal intelligence|rare animals|insects documentary"),
    "disasters and accidents": (r"disaster|collapse|sank|crash|tragedy|explosion|accident|what went wrong", "disaster documentary|engineering disaster explained|what went wrong disaster|bridge collapse explained|industrial accident explained|worst disasters|mining disaster|dam failure|building collapse explained|nuclear accident explained|ship disaster|disaster minute by minute"),
    "engineering and megaprojects": (r"megaproject|engineering|built|bridge|tunnel|\bdam\b|construction|how .* works", "megaprojects documentary|how it was built|engineering explained|biggest construction projects|how tunnels are built|megaproject failure|how bridges work|engineering marvels|how it works machine|construction megaprojects|ancient engineering|impossible engineering"),
    "ancient mysteries and discoveries": (r"ancient|lost|discover|found|archaeolog|mystery|hidden|buried", "ancient civilizations documentary|lost civilizations|archaeological discovery|ancient mystery|scientists found|lost city found|ancient discoveries|hidden under|mysterious discovery|pyramids mystery|ancient technology|buried for years found"),
    "earth and weather events": (r"volcano|earthquake|tsunami|storm|tornado|flood|hurricane|eruption", "volcano eruption explained|storm documentary|tornado documentary|earthquake explained|tsunami documentary|hurricane explained|supervolcano|flood disaster explained|extreme weather explained|natural disasters documentary|biggest earthquake|tornado records"),
    "economics and countries": (r"econom|poor|rich|collapse|crisis|debt|inflation|why .* (is|are)", "economy explained|why country is poor|why country is rich|economic collapse explained|economy crisis explained|how country got rich|economics explained|country economy problem|why economy failing|debt crisis explained|housing crisis explained|inflation explained"),
    "law and courtroom": (r"court|judge|trial|lawyer|sentenc|verdict|law", "court case explained|judge reacts|courtroom moments|trial verdict|lawyer explains|sentencing reaction|court cam|law explained|supreme court explained|judge caprio|legal case story|courtroom drama real"),
    "football stories": (r"football|soccer|messi|ronaldo|premier league|goal|player", "football stories explained|football documentary|what happened to footballer|football legends story|premier league story|forgotten footballers|football history|why this player failed|football tactics explained|world cup story|football club rise and fall|football facts"),
    "cars and vehicles": (r"\bcars?\b|engine|truck|vehicle|automobile|motor", "car facts explained|car history documentary|worst cars ever|why this car failed|car engine explained|forgotten cars|car brand story|car comparison|truck documentary|car reliability|classic cars story|engine explained"),
    "war and military": (r"\bwar\b|battle|ww2|army|tank|soldier|military|navy", "ww2 documentary|battle explained|military history|war documentary|ww2 stories|military explained|tank battle|vietnam war stories|ww1 documentary|naval battle|special forces explained|soldier stories"),
    "reddit and revenge stories": (r"reddit|aita|revenge|cheat|wife|husband|entitled", "reddit stories|revenge stories|aita reddit|cheating stories reddit|entitled parents reddit|reddit relationship stories|pro revenge|malicious compliance reddit|reddit family drama|best reddit stories|reddit updates|nuclear revenge"),
    "book summaries and self-help": (r"book|summary|lessons|habits|audiobook", "book summary|book summary audiobook|lessons from book|atomic habits summary|best books summary|self help book summary|audiobook full|books that changed|psychology book summary|money book summary|book review lessons|habits that changed"),
    "meditation and affirmations": (r"meditation|affirmation|manifest|hypnosis|healing", "guided sleep meditation|morning affirmations|guided meditation|manifestation meditation|sleep hypnosis|positive affirmations|healing meditation|meditation anxiety|i am affirmations|sleep affirmations|10 minute meditation|law of attraction meditation"),
    "prayers and christian talks": (r"prayer|pray|bless|sermon|faith|devotion", "morning prayer today|night prayer|christian motivation|powerful prayer|prayer for healing|daily devotional|sermon today|prayer before sleep|blessing prayer|christian message|psalm prayer|prayer for protection"),
    "study timers": (r"pomodoro|study with me|timer|countdown", "study with me pomodoro|pomodoro timer|study timer|2 hour study with me|countdown timer|study with me rain|focus timer|study with me library|25 5 pomodoro|deep work timer|study with me night|classroom timer"),
    "chess": (r"chess|checkmate|opening|gambit|magnus", "chess puzzle explained|chess game analysis|chess opening explained|chess tricks|magnus carlsen game|chess traps|chess for beginners|brilliant chess moves|chess history|chess strategy|chess endgame|famous chess games"),
    "aviation": (r"flight|pilot|plane|aircraft|air crash|airline|airport|boeing|airbus", "plane crash investigation explained|air crash documentary|flight story pilot|aviation explained|airline rise and fall|aircraft explained|air disaster minute by minute|pilot stories|why planes|aviation history|airport explained|boeing explained"),
    "ship stories and how ships work": (r"ship|titanic|submarine|naval|navy|sank|sunk|sinking|wreck|liner|cruise|warship|battleship|u-boat|vessel|lighthouse|sailor|voyage|ferry|steamship|aircraft carrier|tanker|freighter|lifeboat", "why did the ship sink|ship sinking explained|ocean liner history|great lakes shipwreck|edmund fitzgerald explained|cruise ship disaster story|inside a cruise ship crew|how cruise ships work|container ship explained|cargo ship crew life|aircraft carrier explained|battleship history|warship engineering|age of sail ships explained|how sailing ships worked|life aboard a warship|submarine disaster|lost submarine story|u-boat story|nuclear submarine life|ship engine room|steamship history|ferry disaster|lighthouse history|maritime disaster documentary|maritime history|naval history documentary|shipwreck story|ship graveyard|abandoned ships|ss united states ship|titanic sister ships|what happened to the ship|liner that vanished|ghost ship story|mutiny story ship|shipwreck survivors story|icebreaker ship explained|tugboat how it works|what life was like on a ship"),
    "history stories wide": (r"history|empire|the fall of|rise and fall|ancient|medieval|century|roman|viking|pharaoh|king|queen|dynasty|war\b|civilization|kingdom", "why rome fell explained|roman empire daily life|what medieval peasants ate|medieval castle life|viking history explained|ancient egypt daily life|pharaoh story documentary|byzantine empire explained|ottoman empire history|mongol empire explained|history of england documentary|tudor history story|french revolution explained|napoleon story explained|ancient greece explained|sparta history|persian empire explained|aztec empire history|inca history documentary|silk road history|black death explained|victorian era life|wild west true history|strange history facts|history's worst jobs|forgotten kingdoms|lost civilizations documentary|bronze age collapse|ancient mysteries history|world war 1 explained story|cold war story explained|history of a city|how people survived winter history|what people ate in history|weird medieval laws|royal scandals history|untold history story|history for sleep|boring history for sleep|history you were never taught"),
    "old films and stars wide": (r"hollywood|actor|actress|film|movie|star|cast|sitcom|western|tv show|director|oscar", "old hollywood secrets|golden age hollywood stories|classic hollywood scandals|what happened to 1960s stars|forgotten actresses|forgotten actors 1950s|western stars then and now|classic western movies facts|john wayne stories|classic sitcom facts|1970s tv shows cast|cast then and now 1980s|behind the scenes classic movies|movie mistakes classic films|classic film stars who|actors who hated each other|hollywood feuds|old hollywood tragic stories|last surviving stars|stars who died this year|gunsmoke cast facts|bonanza behind the scenes|i love lucy facts|andy griffith show facts|classic movie trivia|silent film stars|old hollywood love stories|child stars then and now|classic tv secrets|hollywood legends untold|stars over 90 still alive|1950s movie stars|hollywood golden age documentary|classic actors last interview|why hollywood won't cast|famous movie scenes explained|making of classic film|old movie stars rare photos|leading men of old hollywood|actresses of the 1940s"),
    "true crime wide": (r"case|murder|missing|solved|detective|crime|killer|disappear|vanish|cold case|interrogation|heist|fraud|scam|con\b", "cold case solved after years|solved with dna|missing person found|vanished without a trace|true crime documentary new|small town mystery solved|detective breaks case|interrogation breakdown|case solved by one detail|true crime bedtime|true crime story narration|unsolved mystery explained|disappearance solved|heist story explained|famous heist documentary|con artist story|fraud story explained|scam documentary|art theft story|bank robbery true story|identity mystery solved|jane doe identified|genealogy solved case|hiker missing mystery|national park disappearance|strange disappearance story|true crime for sleep|court case explained|trial documentary|wrongful conviction story|prison escape true story|missing 411 story|case that baffled police|crime documentary 2026|the case of|mystery finally solved|who was the|detective story true|forensic files style|crime explained"),
    "ships and the sea": (r"ship|titanic|ocean|submarine|sea\b|naval|sank|wreck", "shipwreck documentary|titanic explained|how ships work|submarine explained|ocean documentary|ship disaster|lost at sea|biggest ships|shipwreck found|deep sea exploration|cruise ship explained|sunken ship story"),
    "dinosaurs and prehistoric life": (r"dinosaur|prehistoric|extinct|ice age|fossil|mammoth", "prehistoric animals documentary|dinosaurs documentary|extinct animals|ice age animals|prehistoric predators|dinosaur facts|life before dinosaurs|prehistoric ocean|evolution documentary|fossil discovery|megafauna|prehistoric earth"),
    "money and personal finance": (r"money|invest|budget|rich|wealth|saving|income|financ", "budgeting for beginners|passive income ideas|how to save money|investing for beginners|money habits|how to get rich|personal finance tips|frugal living|money mistakes|side hustle ideas|retirement savings|financial freedom"),
    "relationships and dating advice": (r"relationship|dating|\bmen\b|women|marriage|love|attract", "relationship advice|dating advice|signs he likes you|why men pull away|marriage advice|psychology of attraction|toxic relationship signs|how to make him miss you|breakup advice|relationship psychology|attachment style|signs she likes you"),
    "old films and stars": (r"hollywood|actor|actress|film|movie|star|cast", "old hollywood stars|classic movie facts|what happened to cast|actors who died|behind the scenes classic film|golden age hollywood|forgotten movie stars|cast then and now|western movie stars|classic tv show facts|movie stars secrets|old movies trivia"),
    "science explained": (r"science|physics|quantum|chemistry|biology|explained|how .* works", "science explained simply|physics explained|quantum physics explained|how the body works|biology explained|chemistry explained|science facts|how brain works|math explained simply|einstein explained|evolution explained|science documentary"),
    "facts and lists": (r"facts|things you|didn't know|top \d+|\d+ (things|facts|most)", "facts you didn't know|interesting facts|top 10 facts|amazing facts|random facts|mind blowing facts|weird facts|fun facts|facts about countries|unbelievable facts|top 10 most|things you didn't know"),
    "health and body": (r"health|body|doctor|vitamin|food|diet|sleep|blood|heart", "health tips explained|what happens to your body|foods you should eat|doctor explains|vitamin deficiency signs|healthy habits|what happens if you eat|blood sugar explained|gut health|sleep health|heart health|signs your body"),
}
WIDE["what-if-you animated stories"] = (r"what if (you|your|every|everyone|nobody|no one|all|only)\b", "what if you had infinite iq|what if you were reborn|what if your crush|what if everyone but you|what if you could|what if nobody could|what if you woke up|what if you survived days|what if you were the only|what if you were born with|what if you had to live with|what if you got stuck|what if you never needed|what if you were trapped|what if every adult disappeared|what if you could read minds|what if you were invisible|what if you had 1000 iq|what if you stopped aging|what if you were the last|what if your parents|what if you switched|what if you found|what if you owned|what if you were level 999|what if you could pause time|what if you were a billionaire kid|what if you could not die|what if your teacher|what if you had unlimited money|what if you lived 1000 years|what if you became|what if you were stranded|what if you lost|what if you got superpowers|what if you ruled|what if everyone forgot you|what if you could rewind|what if you had every|what if you were reincarnated")
for _name, (_pattern, _phrases) in WIDE.items():
    NICHES[_name] = (_pattern, _phrases.split("|"))

BANDS = (("under 30 days", 0, 30), ("30 to 90 days", 30, 90), ("90 days to a year", 90, 365), ("over a year", 365, 10**6))


def collect():
    OUT.mkdir(parents=True, exist_ok=True)
    saved = OUT / "base_rates.json"
    data = json.loads(saved.read_text()) if saved.exists() and "--fresh" not in sys.argv else {}
    done = {n for c in data.values() for n in c["niches"]}
    found = {}  # channel url -> niches it showed up in
    for niche, (pattern, phrases) in NICHES.items():
        if niche in done:
            continue
        jobs = [(q, w) for q in phrases for w in (("month",) if niche in WIDE else ("week", "month"))]
        with ThreadPoolExecutor(4) as pool:
            for rows in pool.map(lambda j: newest(*j), jobs):
                for r in rows:
                    if r["channel_url"] and re.search(pattern, r["title"], re.I) and minutes(r["length"]) >= 5:
                        found.setdefault(r["channel_url"], set()).add(niche)
        print(niche, len([u for u, n in found.items() if niche in n]), "channels seen", file=sys.stderr)
    urls = sorted(u for u in found if u not in data)  # channels already read today are kept as they are
    with ThreadPoolExecutor(6) as pool:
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


def rank(data):
    """One line per niche: channels 14 to 90 days old, and how many of them have 1,000 subscribers."""
    rows = []
    for niche in NICHES:
        m = members(data, niche)
        g = [r for r in m if 14 <= r["age"] < 90]
        young = [r for r in m if r["age"] < 30]
        if not g:
            continue
        wins = sum(r["subs"] >= 1000 for r in g)
        n = len(g)
        p = wins / n  # the "safe" rate below is the low end of the range the true rate probably lies in
        low = (p + 1.92 / n - 1.96 * ((p * (1 - p) + 0.96 / n) / n) ** 0.5) / (1 + 3.84 / n)
        rows.append((low, niche, n, wins, p, int(statistics.median(r["subs"] for r in g)),
                     int(statistics.median(r["typical"] for r in g)), sum(r["best"] >= 20000 for r in g) / n,
                     len(young), sum(r["subs"] >= 1000 for r in young)))
    print(f"{'niche':<34}{'channels':>9}{'1,000+ subs':>12}{'rate':>6}{'safe rate':>10}{'median subs':>12}{'typical video':>14}{'a 20K video':>12}{'  first month':>14}")
    for low, niche, n, wins, p, med, typ, hit, yn, yw in sorted(rows, reverse=True):
        print(f"{niche:<34}{n:>9}{wins:>12}{p:>6.0%}{low:>10.0%}{med:>12,}{typ:>14,}{hit:>12.0%}{f'{yw} of {yn}':>14}")


def listing(data, fragment):
    for niche in NICHES:
        if fragment.lower() in niche:
            print(f"\n{niche}\n   {'channel':<32}{'age':>6}{'subs':>9}{'videos':>8}{'total views':>13}{'best':>10}{'typical':>9}  subs/1K")
            for r in sorted(members(data, niche), key=lambda r: r["age"]):
                rate = f"{1000 * r['subs'] / r['total']:.1f}" if r["total"] > 5000 else "-"
                print(f"   {r['url'][:31]:<32}{r['age']:>5}d{r['subs']:>9,}{r['videos']:>8}{r['total']:>13,}{r['best']:>10,}{r['typical']:>9,}  {rate}")


if __name__ == "__main__":
    if "--rank" in sys.argv:
        rank(json.loads((OUT / "base_rates.json").read_text()))
    elif "--list" in sys.argv:
        listing(json.loads((OUT / "base_rates.json").read_text()), sys.argv[sys.argv.index("--list") + 1])
    else:
        report(json.loads((OUT / "base_rates.json").read_text()) if "--report" in sys.argv else collect())
