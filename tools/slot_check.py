"""Which nostalgia slots (one country, one kind of working life) are open?

For each slot it reads the most-viewed and the newest uploads of the last month for a few
search phrases, keeps long videos whose title names both a past decade and the slot, and
prints demand (views those videos got) next to supply (how many channels are making them).

Usage:  python3 tools/slot_check.py            collect and print
        python3 tools/slot_check.py --report   print again from the saved file
        python3 tools/slot_check.py --show "lorry"   list the videos found for one slot
"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verify_format import minutes, newest  # noqa: E402
from yt_check import search  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "research_notes" / "Nostalgia slots December 2026"
DECADE = re.compile(r"19[3-8]\d|\b[4-8]0s\b|\bold days\b|back then|used to", re.I)
UK = r"brit|england|english|\buk\b|scot|wales|welsh|london|yorkshire|lancashire|northern"
US = r"americ|\bu\.?s\.?a?\b"
SLOTS = {
    # Britain, by trade
    "UK coal miners": (UK, r"miner|\bpits?\b|colliery|coal", ["1970s british coal miners life", "life down the pit 1960s britain", "what british miners did every day 1970s"]),
    "UK lorry drivers": (UK, r"lorr|haulage|trucker|transport caf", ["1970s british lorry drivers life", "lorry driving britain 1960s what it was like", "transport cafe 1970s britain lorry"]),
    "UK railway workers": (UK, r"rail|steam|signal|engine driver|station", ["1960s british railwaymen life", "working on british rail 1970s what it was like", "steam engine driver fireman life 1950s britain"]),
    "UK factory and mill": (UK, r"factor|\bmills?\b|assembly|shop floor", ["1970s british factory life", "working in a mill 1960s britain", "british car factory 1970s workers life"]),
    "UK docks and shipyards": (UK, r"dock|shipyard|shipbuild", ["1960s british dockers life", "shipyard workers 1970s britain clyde tyne", "working on the docks 1950s britain"]),
    "UK farm life": (UK, r"farm", ["1960s british farm life", "farming in britain 1950s what it was like", "british farm workers 1970s"]),
    "UK nurses and hospitals": (UK, r"nurs|hospital|matron|\bnhs\b", ["1960s british nurses life", "nhs hospital 1970s what it was like", "being a nurse in 1960s britain matron"]),
    "UK shops and high street": (UK, r"shop|high street|woolworth|market|grocer", ["1970s british shop workers", "british high street 1960s shops", "working in a shop 1960s britain"]),
    "UK pubs": (UK, r"\bpubs?\b|landlord|barmaid", ["1970s british pub life", "british pubs 1960s what it was like", "pub landlord 1970s britain"]),
    "UK army and national service": (UK, r"national service|army|squadd|soldier|\braf\b|navy", ["national service britain 1950s what it was like", "british army life 1970s squaddie", "royal navy life 1960s"]),
    "UK buses": (UK, r"\bbus(es)?\b|conductor", ["1960s british bus conductors", "british buses 1970s drivers conductors life", "bus conductor britain what it was like"]),
    "UK police": (UK, r"police|bobby|bobbies|copper|constable", ["1970s british police life", "british bobby on the beat 1960s", "being a policeman in 1970s britain"]),
    "UK doorstep trades": (UK, r"milkm|postm|coalm|dustm|rag.and.bone|window cleaner|delivery", ["1960s british milkman life", "tradesmen who came to your door 1960s britain", "postman coalman dustman 1970s britain"]),
    "UK fishing and trawlers": (UK, r"trawl|fisher|fishing", ["1970s british trawlermen life", "hull grimsby trawlers 1960s", "british fishermen 1960s what it was like"]),
    "UK steelworks": (UK, r"steel|foundry|furnace", ["1970s british steelworkers life", "sheffield steelworks 1960s", "working in a british foundry 1960s"]),
    "UK garages and motors": (UK, r"garage|mechanic|petrol|motor", ["1970s british garage mechanics", "british petrol station 1960s", "working in a garage 1970s britain"]),
    "UK builders": (UK, r"build|brick|site|apprentic|workm|navv", ["1970s british building site", "british builders 1960s life", "apprentice 1970s britain trades"]),
    "UK office and typing pool": (UK, r"office|typing|secretar|clerk", ["1960s british office life", "typing pool 1960s britain", "working in an office 1970s britain"]),
    "UK school days": (UK, r"school|teacher", ["1960s british school days", "british school 1970s what it was like", "teachers 1960s britain cane"]),
    "UK housewives and home": (UK, r"housewi|\bmums?\b|mother|washday|kitchen", ["1960s british housewife day", "british mum 1950s washday", "housewives 1970s britain what it was like"]),
    # America, by trade
    "US truckers": (US, r"truck", ["1970s american truckers life", "trucking in the 1970s what it was like", "truck stops 1970s america"]),
    "US factory and auto workers": (US, r"factor|assembly|auto ?work|plant|steel|mill", ["1970s american factory workers life", "detroit auto workers 1960s", "steel mill workers 1970s america"]),
    "US farm life": (US, r"farm", ["1950s american farm life", "farm families 1960s america what it was like", "growing up on a farm 1960s america"]),
    "US railroad": (US, r"railroad|train", ["1960s american railroad workers life", "railroad life 1950s america", "working on the railroad 1970s"]),
    "US diners and waitresses": (US, r"diner|waitress|soda", ["1960s american diner waitress", "diners 1950s america what it was like", "working at a diner 1970s"]),
    "US gas stations": (US, r"gas station|service station|full.service", ["1960s gas station attendants america", "full service gas stations 1970s", "working at a gas station 1960s"]),
    "US firefighters": (US, r"fire", ["1970s american firefighters life", "firemen 1960s america what it was like", "firehouse 1970s"]),
    "US nurses and hospitals": (US, r"nurs|hospital", ["1960s american nurses life", "hospitals in the 1970s america what it was like", "being a nurse in the 1960s"]),
    "US construction": (US, r"construct|ironwork|build|carpenter", ["1970s american construction workers", "ironworkers 1960s america", "building trades 1970s america what it was like"]),
    "US mechanics and garages": (US, r"mechanic|garage|shop", ["1970s american auto mechanics", "garage 1960s america mechanic life", "working on cars 1970s"]),
    "US coal miners": (US, r"miner|coal|mine", ["1960s american coal miners life", "appalachia coal town 1970s", "coal miners 1950s america what it was like"]),
    "US loggers": (US, r"logg|lumber|timber", ["1960s american loggers life", "logging camp 1950s", "lumberjacks 1970s what it was like"]),
    "US military life": (US, r"army|soldier|navy|marine|\bgi\b|boot camp|draft", ["army life 1970s america what it was like", "boot camp 1960s", "drafted 1960s america soldier life"]),
    "US mailmen and milkmen": (US, r"milkm|mailm|paperboy|delivery", ["1960s american milkman", "mailman 1970s america", "paperboy 1960s america"]),
    "US department stores": (US, r"store|sears|woolworth|mall|five.and.dime", ["1960s american department store workers", "sears 1970s what it was like", "working retail 1970s america"]),
    "US school days": (US, r"school|teacher", ["1960s american school days", "teachers 1970s america what it was like", "school in the 1960s america"]),
    # other countries, general
    "Ireland": (r"ireland|irish|dublin", r".", ["1970s ireland life what it was like", "growing up in ireland 1960s", "things only irish people who grew up in the 70s remember"]),
    "Scotland": (r"scot|glasgow|edinburgh", r".", ["1970s scotland life what it was like", "growing up in glasgow 1960s", "things only scots who grew up in the 70s remember"]),
    "Wales": (r"wales|welsh|valleys", r".", ["1970s wales life what it was like", "growing up in the welsh valleys 1960s", "things only welsh people remember 1970s"]),
    "New Zealand": (r"zealand|kiwi|\bnz\b", r".", ["1970s new zealand life what it was like", "growing up in new zealand 1960s", "things only kiwis who grew up in the 70s remember"]),
    "South Africa": (r"south africa", r".", ["1970s south africa life what it was like", "growing up in south africa 1980s", "things only south africans who grew up in the 80s remember"]),
    "Australia": (r"aussie|australia", r".", ["1970s australia life what it was like", "growing up in australia 1960s", "things only aussies who grew up in the 70s remember"]),
    "Canada": (r"canad", r".", ["1970s canada life what it was like", "growing up in canada 1960s", "things only canadians who grew up in the 70s remember"]),
    # regions and cities, general
    "Yorkshire": (r"yorkshire|leeds|sheffield|bradford|hull", r".", ["growing up in Yorkshire in the 1970s", "1960s Yorkshire life what it was like", "things only people who grew up in Yorkshire in the 70s remember"]),
    "Liverpool": (r"liverpool|scouse|mersey", r".", ["growing up in Liverpool in the 1970s", "1960s Liverpool life what it was like", "things only people who grew up in Liverpool in the 70s remember"]),
    "Manchester": (r"manchester|salford|mancunian", r".", ["growing up in Manchester in the 1970s", "1960s Manchester life what it was like", "things only people who grew up in Manchester in the 70s remember"]),
    "North East England": (r"newcastle|geordie|tyneside|sunderland|north east", r".", ["growing up in North East in the 1970s", "1960s North East life what it was like", "things only people who grew up in North East in the 70s remember"]),
    "Glasgow": (r"glasgow|glaswegian", r".", ["growing up in Glasgow in the 1970s", "1960s Glasgow life what it was like", "things only people who grew up in Glasgow in the 70s remember"]),
    "London": (r"london|east end|cockney", r".", ["growing up in London in the 1970s", "1960s London life what it was like", "things only people who grew up in London in the 70s remember"]),
    "Birmingham and Black Country": (r"birmingham|brummie|black country|midlands", r".", ["growing up in Birmingham in the 1970s", "1960s Birmingham life what it was like", "things only people who grew up in Birmingham in the 70s remember"]),
    "Northern Ireland": (r"belfast|northern ireland|ulster", r".", ["growing up in Northern Ireland in the 1970s", "1960s Northern Ireland life what it was like", "things only people who grew up in Northern Ireland in the 70s remember"]),
    "Dublin": (r"dublin", r".", ["growing up in Dublin in the 1970s", "1960s Dublin life what it was like", "things only people who grew up in Dublin in the 70s remember"]),
    "Cornwall and Devon": (r"cornwall|cornish|devon", r".", ["growing up in Cornwall in the 1970s", "1960s Cornwall life what it was like", "things only people who grew up in Cornwall in the 70s remember"]),
    "Texas": (r"texas|houston|dallas", r".", ["growing up in Texas in the 1970s", "1960s Texas life what it was like", "things only people who grew up in Texas in the 70s remember"]),
    "Ohio": (r"ohio|cleveland|cincinnati", r".", ["growing up in Ohio in the 1970s", "1960s Ohio life what it was like", "things only people who grew up in Ohio in the 70s remember"]),
    "Pennsylvania": (r"pennsylvania|pittsburgh|philadelphia|philly", r".", ["growing up in Pennsylvania in the 1970s", "1960s Pennsylvania life what it was like", "things only people who grew up in Pennsylvania in the 70s remember"]),
    "New York City": (r"new york|brooklyn|bronx|queens|nyc", r".", ["growing up in New York City in the 1970s", "1960s New York City life what it was like", "things only people who grew up in New York City in the 70s remember"]),
    "Chicago": (r"chicago", r".", ["growing up in Chicago in the 1970s", "1960s Chicago life what it was like", "things only people who grew up in Chicago in the 70s remember"]),
    "Boston and New England": (r"boston|new england|massachusetts", r".", ["growing up in Boston in the 1970s", "1960s Boston life what it was like", "things only people who grew up in Boston in the 70s remember"]),
    "Michigan and Detroit": (r"michigan|detroit", r".", ["growing up in Michigan in the 1970s", "1960s Michigan life what it was like", "things only people who grew up in Michigan in the 70s remember"]),
    "California": (r"california|los angeles|san francisco", r".", ["growing up in California in the 1970s", "1960s California life what it was like", "things only people who grew up in California in the 70s remember"]),
    "The Midwest": (r"midwest|minnesota|wisconsin|iowa", r".", ["growing up in The Midwest in the 1970s", "1960s The Midwest life what it was like", "things only people who grew up in The Midwest in the 70s remember"]),
    "The South": (r"\bsouth(ern)?\b|alabama|georgia|mississippi|tennessee", r".", ["growing up in The South in the 1970s", "1960s The South life what it was like", "things only people who grew up in The South in the 70s remember"]),
    "Appalachia": (r"appalachia|west virginia|kentucky", r".", ["growing up in Appalachia in the 1970s", "1960s Appalachia life what it was like", "things only people who grew up in Appalachia in the 70s remember"]),
    "New Jersey": (r"new jersey|jersey shore", r".", ["growing up in New Jersey in the 1970s", "1960s New Jersey life what it was like", "things only people who grew up in New Jersey in the 70s remember"]),
    "Florida": (r"florida|miami", r".", ["growing up in Florida in the 1970s", "1960s Florida life what it was like", "things only people who grew up in Florida in the 70s remember"]),
    "Jamaica": (r"jamaica", r".", ["growing up in Jamaica in the 1970s", "1960s Jamaica life what it was like", "things only people who grew up in Jamaica in the 70s remember"]),
    "India": (r"india|bombay|delhi|calcutta", r".", ["growing up in India in the 1970s", "1960s India life what it was like", "things only people who grew up in India in the 70s remember"]),
    "Hong Kong": (r"hong kong", r".", ["growing up in Hong Kong in the 1970s", "1960s Hong Kong life what it was like", "things only people who grew up in Hong Kong in the 70s remember"]),
    "Malaysia": (r"malaysia|kuala lumpur|penang", r".", ["growing up in Malaysia in the 1970s", "1960s Malaysia life what it was like", "things only people who grew up in Malaysia in the 70s remember"]),
    "Philippines": (r"philippin|manila|pinoy", r".", ["growing up in Philippines in the 1970s", "1960s Philippines life what it was like", "things only people who grew up in Philippines in the 70s remember"]),
    "Kenya": (r"kenya|nairobi", r".", ["growing up in Kenya in the 1970s", "1960s Kenya life what it was like", "things only people who grew up in Kenya in the 70s remember"]),
    "Nigeria": (r"nigeria|lagos", r".", ["growing up in Nigeria in the 1970s", "1960s Nigeria life what it was like", "things only people who grew up in Nigeria in the 70s remember"]),
    "Newfoundland and Maritimes": (r"newfoundland|nova scotia|maritime", r".", ["growing up in Newfoundland in the 1970s", "1960s Newfoundland life what it was like", "things only people who grew up in Newfoundland in the 70s remember"]),
    "Quebec and Montreal": (r"quebec|montreal", r".", ["growing up in Quebec in the 1970s", "1960s Quebec life what it was like", "things only people who grew up in Quebec in the 70s remember"]),
    "Toronto and Ontario": (r"toronto|ontario", r".", ["growing up in Toronto in the 1970s", "1960s Toronto life what it was like", "things only people who grew up in Toronto in the 70s remember"]),
    "Sydney": (r"sydney", r".", ["growing up in Sydney in the 1970s", "1960s Sydney life what it was like", "things only people who grew up in Sydney in the 70s remember"]),
    "Melbourne": (r"melbourne", r".", ["growing up in Melbourne in the 1970s", "1960s Melbourne life what it was like", "things only people who grew up in Melbourne in the 70s remember"]),
}


def collect():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(slot, q, how) for slot, (_, _, qs) in SLOTS.items() for q in qs for how in ("top", "new")]

    def go(job):
        slot, q, how = job
        try:
            rows = search(q, "month", "views") if how == "top" else newest(q, "month")
        except SystemExit:
            rows = []
        return slot, how, rows

    found = {slot: {} for slot in SLOTS}
    with ThreadPoolExecutor(4) as pool:
        for slot, how, rows in pool.map(go, jobs):
            place, what, _ = SLOTS[slot]
            for r in rows:
                t = r["title"]
                if r["id"] and minutes(r["length"]) >= 8 and t.isascii() and DECADE.search(t) \
                        and re.search(place, t, re.I) and re.search(what, t, re.I):
                    found[slot].setdefault(r["id"], r)
    data = {slot: list(v.values()) for slot, v in found.items()}
    (OUT / "slots.json").write_text(json.dumps(data, indent=1))
    return data


def report(data):
    rows = []
    for slot, vids in data.items():
        views = sorted((v["views"] for v in vids), reverse=True)
        channels = {v["channel_url"] for v in vids}
        over = sum(v >= 20_000 for v in views)
        rows.append((over / max(1, len(channels)), slot, len(vids), len(channels), over, views[0] if views else 0,
                     views[len(views) // 2] if views else 0))
    print(f"{'slot':<30}{'videos':>7}{'channels':>9}{'over 20K':>9}{'best':>11}{'middle':>9}   videos over 20K per channel")
    for score, slot, n, ch, over, best, mid in sorted(rows, reverse=True):
        print(f"{slot:<30}{n:>7}{ch:>9}{over:>9}{best:>11,}{mid:>9,}   {score:.2f}")


def show(data, fragment):
    for slot, vids in data.items():
        if fragment.lower() in slot.lower():
            print(f"\n{slot}")
            for v in sorted(vids, key=lambda v: -v["views"]):
                print(f'  {v["views"]:>9,}  {v["age"]:<12} {v["length"]:>8}  {v["channel"][:26]:<26}  {v["title"][:90]}')


if __name__ == "__main__":
    if "--show" in sys.argv:
        show(json.loads((OUT / "slots.json").read_text()), sys.argv[sys.argv.index("--show") + 1])
    else:
        report(json.loads((OUT / "slots.json").read_text()) if "--report" in sys.argv else collect())
