import json, re, statistics, sys
sys.path.insert(0, "tools")
from verify_format import minutes
d = json.load(open("research_notes/War lane study December 2026/chans.json"))
RULES = [
 ("off-lane", r"stupidest wars|one app|rome\b|france|roman emperors|dumbest|^world$|hollywood|hates its neighbor|leaves out of its history"),
 ("survey", r"every (country|army|enemy)"),
 ("list", r"top \d+|ranked|compared|\bvs\b|^\d+ (times|american|moments|things)|how strong|closest calls"),
 ("food", r"rations|ration bag|spam|coca-cola|hershey|peanut butter|coffee|ice cream|american food|\bate\b|supply (depots|dumps)"),
 ("realreason", r"real reason|stolen gold|gold train|outproduce"),
 ("nazi_after", r"nazi (wives|women|past|gay)|oberheuser|u-boat aces|chauffeur|scientists|driver|japanese women"),
 ("dailylife", r"life (was|behind)|daily life|berlin|christmas|married german|prisoners came home"),
 ("battle", r"uss |until|laughed|rushed|blinded|machine-gun|u-boat that|wake island|d-day pilots|naval battle|feared .mush|hunting nazi|turned away|faced the chinese|tried to take"),
 ("prisoners", r"pows?\b|prisoners?|defectors|sent to live in america"),
 ("moment", r"when did|couldn.t believe|first (saw|americans)|declared war|shocked|no longer beginners"),
 ("ordinary", r"really thought|never told|never said|veterans|europeans|hated fighting|resented|secretly reported"),
 ("leaders", r"hitler|stalin|zhukov|montgomery|churchill|khrushchev|lenin|eisenhower|patton|generals?\b|admirals|officers"),
 ("why", r"^why |^how |^did |kgb|intelligence|history books|what would|what happened|truth about|secretly wrote|really did"),
 ("battle", r".*"),
]
rows = []
for c, v in d.items():
    for u in v["uploads"]:
        if minutes(u["length"]) < 5: continue
        if re.search(r"\d+h ago|^[12]d ago|minutes? ago", u["age"]): continue
        t = u["title"].lower()
        g = next(n for n, p in RULES if re.search(p, t))
        rows.append((g, u["views"], c, u["title"], minutes(u["length"]), u["id"]))
rows = [r for r in rows if r[0] != "off-lane"]
print(len(rows), "videos")
by = {}
for r in rows: by.setdefault(r[0], []).append(r)
for g, rs in sorted(by.items(), key=lambda kv: -sum(1 for r in kv[1] if r[1] >= 10000)/len(kv[1])):
    vs = [r[1] for r in rs]
    print(f"\n## {g}: n={len(rs)} chans={len(set(r[2] for r in rs))}  >=100K {sum(v>=100000 for v in vs)}  >=10K {sum(v>=10000 for v in vs)} ({100*sum(v>=10000 for v in vs)//len(vs)}%)  <1K {sum(v<1000 for v in vs)} ({100*sum(v<1000 for v in vs)//len(vs)}%)  median {statistics.median(vs):,.0f}")
    for r in sorted(rs, key=lambda r: -r[1]):
        print(f"   {r[1]:>8,} {r[4]:>3}m {r[2][2:14]:<12} {r[3][:100]}")
vs=[r[1] for r in rows]; print("\nALL", len(vs), sum(v>=10000 for v in vs), sum(v>=100000 for v in vs), sum(v<1000 for v in vs))
# who is the subject seen by / about America?
am = [r for r in rows if re.search(r"americ|\bus\b|u\.s\.|gis?\b", r[3].lower())]
no = [r for r in rows if r not in am]
for n, s in (("mentions America", am), ("does not", no)):
    v=[r[1] for r in s]; print(n, len(v), ">=10K", sum(x>=10000 for x in v), "<1K", sum(x<1000 for x in v), "median", statistics.median(v))
json.dump(rows, open("research_notes/War lane study December 2026/rows.json","w"))
