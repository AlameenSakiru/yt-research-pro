# The "other side" angle in war-history YouTube: what pulls views, what is saturated, what is open (as of 15 December 2026)

Method and data notes (read first):
- View counts, upload ages, lengths and channel names come from YouTube's **public search results pages** (www.youtube.com/results, sorted by view count; filters "any time" and "this year"), read on 15 December 2026 with the repository's own reader (`tools/yt_check.py` logic, no API, no youtubei). Ages such as "3w ago" are relative to 15 December 2026. Each video is cited by its watch URL; the number is what the search page showed that day. Raw results are saved beside this file: `other_side_search_raw_1.json`, `other_side_search_raw_2.json`, `other_side_search_raw_3.json` (about 80 queries).
- Subscriber counts were read from public channel pages on 15 December 2026 where the page showed them; for several channels the count did not appear on the page and is marked unknown.
- A few searches returned zero or one result (for example "Hiroshima survivor story", "Japanese emperor surrender broadcast reaction", "Berliners Berlin Airlift what they thought 1948"). This looks like YouTube returning an empty or changed page for those requests, not a true absence of videos; those topics are treated as unmeasured, not as open.
- Topics already used or reserved by the channel were excluded from the candidate list: Japanese civilians and the first Americans (video 1, which per `episodes/01-first-americans-japan/narration.txt` already covers the Emperor's broadcast and the MacArthur and Hirohito photograph), the Soviet side of the Elbe (video 2), and the reserve "when Japan's sailors realised what they were up against". Ideas checked in the earlier file `War lane study December 2026/topic_ideas_search.json` (U-boats seeing New York, Belenko, Okinawa, East Germans 1989, Italians in Sicily, Yeltsin) are not repeated.

## Which "other side" videos got large views, and which recent ones (2025-2026) did well?

### Takeaway
The "other side" frame is proven at every scale. Older "X from the Japanese/North Vietnamese/Iraqi/Argentine perspective" explainers from big animation channels reach 1 to 20 million views. In 2025-2026 a wave of small, mostly faceless channels using the formula "What [enemy] REALLY thought / said when..." has produced 100,000 to 800,000-view hits within weeks, often on channels with under 10,000 subscribers. The clearest current example is AWM Cold War: 7,190 subscribers, 25 videos, three videos of 109,000 to 232,000 views in the last three weeks. One direct competitor is named **"The Other Side of WW2"**. It has 4,770 subscribers, uploads daily, and one of its videos reached 328,000 views in three weeks. Its name is very close to "Seen From the Other Side".

### Cited Findings
Older large "perspective" videos (proof of long-term demand):
- "The Battle of Midway 1942: Told from the Japanese Perspective (1/3)": Montemayor, 19,773,216 views, 7 years old — [YouTube](https://www.youtube.com/watch?v=Bd8_vO5zrjo)
- "Midway From The Japanese Perspective": Yarnhub, 19,414,435 views, 2 years — [YouTube](https://www.youtube.com/watch?v=fFEqwaRmDZI)
- "Life of a Kamikaze": Yarnhub, 12,385,231 views, 3 years — [YouTube](https://www.youtube.com/watch?v=vN5XQfmols8)
- "Uncensored Nazi Account From Hitler's Invasion of Russia": History Hit, 9,729,332 views, 3 years — [YouTube](https://www.youtube.com/watch?v=Hw-VUaeNmgw)
- "Vietnam War from the North Vietnamese Perspective | Animated History": The Armchair Historian, 6,170,966 views, 6 years — [YouTube](https://www.youtube.com/watch?v=_pgcFqraekE)
- "Gulf War from Iraq's Perspective": The Armchair Historian, 2,540,576 views, 7 years — [YouTube](https://www.youtube.com/watch?v=Wxj-xCiiay0)
- "Falklands War From Argentina's Perspective": The Armchair Historian, 1,773,855 views, 4 years — [YouTube](https://www.youtube.com/watch?v=r0RAeytjXVE)
- "WW2 From the Chinese Perspective": The Armchair Historian, 1,063,015 views, 3 years — [YouTube](https://www.youtube.com/watch?v=tfnycWEaWK4)
- "What German Soldiers thought about Allied Soldiers": EmersusTech, 1,328,868 views, 4 years, 8 min — [YouTube](https://www.youtube.com/watch?v=_69AThNKKM0)
- "Why History Overlooks How Much the Japanese Actually Feared the American…": The Front, 4,640,784 views, 4 years — [YouTube](https://www.youtube.com/watch?v=shZBMjzX9iY); "Why the Americans were so feared by The Japanese": Simple History, 3,216,960 views, 11 months — [YouTube](https://www.youtube.com/watch?v=d3tXkJkgbQw)
- "Pearl Harbor From the Japanese Perspective": TJ3 History, 610,885 views, 1 year — [YouTube](https://www.youtube.com/watch?v=9dOlUOH6Oj8)

Recent hits, 2025-2026 (the "What X really thought / said" wave):
- AWM Cold War (7.19K subscribers, 25 videos on its public page, all uploaded in the last few weeks): "What Soviet Pilots REALLY Thought of American Jets", 232,008 views, 2 weeks — [YouTube](https://www.youtube.com/watch?v=T_8ew6UJrJE); "What Soviet Soldiers REALLY Thought of American Weapons", 158,978 views, 2 weeks — [YouTube](https://www.youtube.com/watch?v=u7GH6YMEkvw); "What Soviet Defectors REALLY Thought When They First Saw America", 109,459 views, 3 weeks — [YouTube](https://www.youtube.com/watch?v=NGfEMrqV75c); channel page — [YouTube](https://www.youtube.com/@AWMColdWar2026/videos)
- Its sister channel AWM Vietnam (subscribers not shown): "What Vietnamese Women REALLY Thought of American Soldiers", 14,684 views, 2 weeks — [YouTube](https://www.youtube.com/watch?v=8VIbWXmPASY); "What North Vietnamese Defectors REALLY Thought of American Soldiers", 12,029 views, 3 weeks — [YouTube](https://www.youtube.com/watch?v=sKBWo_EhdhE). On 15 December 2026 it uploaded "'Don't Burn This' - The Enemy Diary an American Soldier Kept for 35 Years", which is the Dang Thuy Tram story — [channel page](https://www.youtube.com/@AWMVietnam/videos)
- The Other Side of WW2 (4.77K subscribers, 29 videos, roughly one a day): "What Japan's Generals Said When Hiroshima Vanished", 327,827 views, 3 weeks — [YouTube](https://www.youtube.com/watch?v=GjA1uTUSEa0). Its recent titles include "The Day the Americans Arrived in a German Village", "What Japanese Pilots Saw Over Pearl Harbor" and "The Battle of Britain Through German Eyes" — [channel page](https://www.youtube.com/@TheOtherSideofWW2-d8y/videos)
- Warnoctis (1.83K subscribers, 3 videos): "What Germans Really Thought When the First Americans Walked In", 162,371 views, 2 weeks, 21:44 — [YouTube](https://www.youtube.com/watch?v=3LcZVcXQDxk). A near-identical title from "The WWII History" got 46,025 views in 8 days — [YouTube](https://www.youtube.com/watch?v=79j7K7e1qvw)
- True Vietnam Docs (25.9K subscribers): "10 Things NVA Soldiers Couldn't Understand About the Americans", 325,042 views, 3 weeks — [YouTube](https://www.youtube.com/watch?v=xbOksOQ-Smk); "What It Was Like For A NVA Soldier To Face Americans For The First Time", 106,656 views, 2 months — [YouTube](https://www.youtube.com/watch?v=Rw0UkL-omtk)
- Field Diaries (1.46K subscribers): "What German Soldiers Said About the Americans When They Thought No…", 185,587 views, 2 months — [YouTube](https://www.youtube.com/watch?v=NDeAUbpEtz4)
- Retrospect: "German POWs Were Shocked By Their First Sight of America", 811,364 views, 2 months — [YouTube](https://www.youtube.com/watch?v=ScoqodpXbn4)
- The Unwritten War: "They Asked Göring Why Germany Lost to America. He Was Blunt.", 624,733 views, 1 month — [YouTube](https://www.youtube.com/watch?v=Tm8EPoS4rmk); "What Germans Really Said About Hitler When the U.S. Army Asked in 1944", 61,182 views, 9 days — [YouTube](https://www.youtube.com/watch?v=IIJKdFptJOg)
- Legacy of Steel: "7 Things German Soldiers Found Shocking in Captured American Rations", 688,474 views, 2 weeks — [YouTube](https://www.youtube.com/watch?v=aqOKWPzpiMQ); "7 Things German Spies Got Wrong About Being American", 32,735 views, 1 day — [YouTube](https://www.youtube.com/watch?v=5W4n9GtrLy4)
- Military Loadout: "What Japanese Soldiers Wrote In Their Diaries After Facing US Marines", 407,872 views, 7 months, 41:08 — [YouTube](https://www.youtube.com/watch?v=qtYvCzmnmZQ)
- Battles of Britain: "What Korean and Chinese Soldiers Said When They First Fought British Forces", 52,286 views, 10 months — [YouTube](https://www.youtube.com/watch?v=-gE0_fBK4gE); the "Britain At Arms" video "What Argentinian Conscripts Said When They First Fought Brits", 213,298 views, 9 months — [YouTube](https://www.youtube.com/watch?v=NKz-9n7c12I)
- Tales 1940: "The Day Japanese High Command Learned Hiroshima Had Been Destroyed", 484,272 views, 6 months — [YouTube](https://www.youtube.com/watch?v=FQO2XDI6VZw)
- Frontline WW2 Tanks: "What Soviet Tank Crews Said When They Climbed Inside Their First American…", 177,759 views, 1 month — [YouTube](https://www.youtube.com/watch?v=09xiRKhmUgc)
- Willard Melton: "What Japanese Survivors of the Yamato Told American Interrogators", 23,139 views, 12 days, 36:48 — [YouTube](https://www.youtube.com/watch?v=cXLIh8vGSfc)
- The Forgotten Front: "What Chinese Soldiers Said After 17 Days Against the Marines at Chosin", 39,252 views, 2 months — [YouTube](https://www.youtube.com/watch?v=7sPIMksSl_E)

The long tail (most copies fail):
- Searching "what Japanese really thought" (this year) shows dozens of 1,000 to 3,000-view videos, all variations on "What Japanese Commanders Really Thought About US Marines". Examples: 3,121 views — [YouTube](https://www.youtube.com/watch?v=h-vM9lHIoD0); 3,024 — [YouTube](https://www.youtube.com/watch?v=4Ul0tZDp4Vg); 1,403 — [YouTube](https://www.youtube.com/watch?v=aI1Ve7FK_0o)
- The channel's own two videos had 26 and 45 views on 15 December 2026 (4 and 3 days after upload) — `war-channel/channel-log.csv`.

### Inferences
- The proven pattern for a small channel is a specific enemy group, a single moment of contact or realisation, "really thought / said / wrote" wording, and a 20 to 40-minute length. Hits come in bursts: a channel finds one angle (Soviet views of American kit, Germans meeting the first Americans) and three to ten clones appear within days. The first mover takes most of the views (Warnoctis 162K against a clone's 46K).
- Generic "from the X perspective" whole-battle explainers belong to big animation channels (Yarnhub, Armchair Historian). A faceless photo documentary should not try to compete there.
- "The Other Side of WW2" risks being confused with this channel in search and suggestions. That could help or hurt. Avoid their exact topics, and do not use "Through [enemy] Eyes" titles, which they already use.

### Gaps
- Subscriber counts for Retrospect, The Unwritten War, Legacy of Steel, Military Loadout, Tales 1940, Battles of Britain and AWM Vietnam did not appear on their public pages in this pass.
- Click-through and retention for competitor videos cannot be seen publicly.
- Reddit discussion of specific "other side" channels was not found. Only press coverage of AI-made history channels in general turned up (see risk section).

## Which topics are saturated, and which have few or weak videos despite good sources?

### Takeaway
Saturated: German soldiers on Americans; German POWs shocked by America; Göring and Luftwaffe pilots on the P-51; Japanese high command and Hiroshima; captured Japanese soldiers' diaries; "what Japanese commanders thought of the Marines"; Germans meeting the first Americans in 1945 (filled in the last two weeks); Soviet views of Lend-Lease weapons; the Belenko and Yeltsin supermarket stories; Niihau. Open: Japan's surrender envoys and diplomats, Prisoner Number One Kazuo Sakamaki, what the North Korean MiG defector thought of America, Japanese civilians in the US Strategic Bombing Survey interviews, the Soviet side of Poltava, Chinese POWs who refused to go home, Soviet sailors in Alaska (Project Hula), and the Japanese schoolgirls who built balloon bombs. Each of these has published English first-hand sources and US government photographs, but its best current video has under about 5,000 views (or the only big video tells a different angle).

### Cited Findings
Saturated (many videos above 300K, plus clone floods):
- German soldiers on Americans: EmersusTech 1,328,868 — [YouTube](https://www.youtube.com/watch?v=_69AThNKKM0); WW2 Explained "Why German Soldiers Found Americans More Dangerous Than Professional British Troops" 1,123,854 (8 months) — [YouTube](https://www.youtube.com/watch?v=vx0yjOMSlxM); America's Glory "What German Soldiers Said After One Night Against US Marines" 708,055 (5 months) — [YouTube](https://www.youtube.com/watch?v=bi3O_kOFyoQ); "Why German Soldiers Thought Americans Could See Through Stone" 582,816 (3 months) — [YouTube](https://www.youtube.com/watch?v=bIDma4rbzPc)
- German POWs shocked by America: WW2 Tales 1,634,325 (1 year) — [YouTube](https://www.youtube.com/watch?v=gykVp3JJNdI); Retrospect 811,364 (2 months) — [YouTube](https://www.youtube.com/watch?v=ScoqodpXbn4); Obsidian War History 790,689 (6 months) — [YouTube](https://www.youtube.com/watch?v=XE_u-Q2Nkc4); WW2 Dossier 679,995 (7 months) — [YouTube](https://www.youtube.com/watch?v=tmQhv08FJFg); "German Women POWs…" 642,930 (5 months) — [YouTube](https://www.youtube.com/watch?v=2ENXHYBIMBw); WWII Box 625,107 (3 months) — [YouTube](https://www.youtube.com/watch?v=f3HoK01Nlt4)
- Göring and Luftwaffe pilots on the P-51: 624,733 (1 month) — [YouTube](https://www.youtube.com/watch?v=Tm8EPoS4rmk); 442,475 (1 month) — [YouTube](https://www.youtube.com/watch?v=q1t8kMTvDko); 386,595 (7 months) — [YouTube](https://www.youtube.com/watch?v=X4urRPOzpVk); 327,469 (1 year) — [YouTube](https://www.youtube.com/watch?v=3wU63T0kU6E); 318,661 (9 months) — [YouTube](https://www.youtube.com/watch?v=3c2fTPpZGko); 245,771 (3 weeks) — [YouTube](https://www.youtube.com/watch?v=VAq-3fLPKns)
- Japanese high command and the atomic bombs: The Past Of War 929,612 (1 year) — [YouTube](https://www.youtube.com/watch?v=KSJANMwC2lY); Tales 1940 484,272 and 320,552 — [YouTube](https://www.youtube.com/watch?v=FQO2XDI6VZw), [YouTube](https://www.youtube.com/watch?v=IzvGdA0wbaw); The Other Side of WW2 327,827 — [YouTube](https://www.youtube.com/watch?v=GjA1uTUSEa0); Honor Warriors 323,097 — [YouTube](https://www.youtube.com/watch?v=Q2OEZSl2GRQ)
- Captured Japanese soldiers' diaries: 407,872 — [YouTube](https://www.youtube.com/watch?v=qtYvCzmnmZQ); 140,608 — [YouTube](https://www.youtube.com/watch?v=-3rzHhPkdow); 69,246 — [YouTube](https://www.youtube.com/watch?v=RLgr8_nUwZc); 18,031 — [YouTube](https://www.youtube.com/watch?v=y0C02v9SL7Y)
- Germans meeting the first Americans in 1945: Warnoctis 162,371 (2 weeks), a 46,025 clone (8 days), The Unwritten War 61,182 (9 days), and The Other Side of WW2's village video — links above
- Soviet views of Lend-Lease kit: AWM Cold War 232,008 and 158,978; Frontline WW2 Tanks 177,759; Military Loadout P-39 89,506 — [YouTube](https://www.youtube.com/watch?v=mNb0ROkAvac); Frontier Debrief P-39 85,768 — [YouTube](https://www.youtube.com/watch?v=sXRhtVikJMQ); "Soviet Soldiers Couldn't Believe American Spam…" 29,491 — [YouTube](https://www.youtube.com/watch?v=3Ja3K5kclgg)
- The Niihau incident: Dark Docs 675,499 — [YouTube](https://www.youtube.com/watch?v=ZIpaMR9Jdtc); Simple History 419,236 — [YouTube](https://www.youtube.com/watch?v=QS0AMmr5Mps)
- The North Korean MiG defection flight itself: Simple History 884,006 — [YouTube](https://www.youtube.com/watch?v=w53D44R3db4); Fact Fiend 859,754 — [YouTube](https://www.youtube.com/watch?v=t-QOcqkuNJA); ARQUIVO 19 629,089 — [YouTube](https://www.youtube.com/watch?v=LhUwOaeXaB0)

Weak or empty despite good source material:
- Japanese surrender envoys at Ie Shima (19 August 1945): only raw newsreel uploads, 31,450 — [YouTube](https://www.youtube.com/watch?v=5749B46ssTg) and 17,003 — [YouTube](https://www.youtube.com/watch?v=mWG-FkOH-0g). The earlier file also found a 12-minute documentary with 1 view (`topic_ideas_search.json`, id MHgIm1MbQNk).
- The Japanese delegation on the Missouri: "What Japan's Diplomat Told the Emperor After Signing on the Missouri", 225 views, 1 month — [YouTube](https://www.youtube.com/watch?v=zsVI-psdONs); "…What the Japanese Delegation Saw", 15 views — [YouTube](https://www.youtube.com/watch?v=CGmw6qaWghM). Restored Missouri surrender footage, by contrast, has 1,433,863 views — [YouTube](https://www.youtube.com/watch?v=pgI3A1USql8)
- Kazuo Sakamaki: Dark Docs 1,018,880 (7 years; the midget-submarine mission) — [YouTube](https://www.youtube.com/watch?v=TukjMpJ-7d8); "America's First Prisoner of War in World War Two" 3,075 — [YouTube](https://www.youtube.com/watch?v=JBILfJ_rwj0); "Why Japan Sent Five Submarines Into Pearl Harbor…" 1,479 — [YouTube](https://www.youtube.com/watch?v=CzwZeKKH0o8)
- Japanese civilians in the Strategic Bombing Survey interviews: "What Japanese Civilians Really Said About the War When America Asked" 2,645 (1 day) — [YouTube](https://www.youtube.com/watch?v=jWfUVOVt4gY); "Japan's Secret Survey: Its People Envied the B-29" 1,642 (2 months, channel Across the Lines, 336 subscribers) — [YouTube](https://www.youtube.com/watch?v=T3-v4sUSLpE); firebombing of Tokyo from the Japanese side 5,823 — [YouTube](https://www.youtube.com/watch?v=n2LbSRDsCs8)
- Poltava / Operation Frantic: Dark Docs 109,992 (3 years) — [YouTube](https://www.youtube.com/watch?v=_ltnSaJTfN8); DroneScapes 11,151 — [YouTube](https://www.youtube.com/watch?v=YafjoKqx84I); Kozak UA "USA and USSR: Two Different Planets in 1944" 7,674 — [YouTube](https://www.youtube.com/watch?v=FwW9bElHwLs); the rest under 1,600
- Chinese POWs who chose Taiwan: 3,439 — [YouTube](https://www.youtube.com/watch?v=QSee06e_qlI); 1,398 — [YouTube](https://www.youtube.com/watch?v=NKpmOojioWY); 242, 153, 112 and 7 views for four more, all from the last 2 months — raw file 3
- Project Hula (Soviet sailors in Alaska): "Soviet Sailors in America: What Surprised Them Most" 4,288 (1 month) — [YouTube](https://www.youtube.com/watch?v=1uf0rBHHtas); 6,316 — [YouTube](https://www.youtube.com/watch?v=YwHuosUYCJ0); 2,587 — [YouTube](https://www.youtube.com/watch?v=phOhMB1DptQ)
- Japanese balloon-bomb makers: 3,200 — [YouTube](https://www.youtube.com/watch?v=DnezPxMmc7o); 617 — [YouTube](https://www.youtube.com/watch?v=1Z4kk2_Asps); 438 — [YouTube](https://www.youtube.com/watch?v=8u8uS7VhWF0)
- Soviet ferry pilots in Fairbanks (Alaska-Siberia route): every result under 8,000; the recent ones 137, 67 and 47 — [YouTube](https://www.youtube.com/watch?v=4HjggyxwZbs), [YouTube](https://www.youtube.com/watch?v=B58wjOzYhaU), [YouTube](https://www.youtube.com/watch?v=XdWo9nux0yI)
- Iraqi soldiers surrendering in 1991: 143 — [YouTube](https://www.youtube.com/watch?v=XHsU_jwCTto); 74 — [YouTube](https://www.youtube.com/watch?v=pLswlVVLyf0); against The Armchair Historian's 2.54M perspective video
- The Doolittle raid seen from Japan: no Japanese-civilian-side video surfaced; the raid itself got 22,097,195 views on Yarnhub in 1 month — [YouTube](https://www.youtube.com/watch?v=2ZKANCH80-M)
- Italian soldiers and the Americans in 1943: every result under 400 views — raw file 3 (for example [YouTube](https://www.youtube.com/watch?v=MTQ5V8ZkXnc)). This suggests low demand rather than an open gap.

### Inferences
- The best openings are where a large "event" audience already exists (the Japanese surrender, Pearl Harbor, Doolittle, MiG defections) and no one has told the defeated side's first-hand account.
- Korea and the Soviet Alaska topics are open, but their demand signals are weaker: no video above 10K except Dark Docs' Poltava video. Treat them as second-tier.
- Vietnam "NVA / Viet Cong saw Americans" is proven but filling fast (True Vietnam Docs, AWM Vietnam, America's Glory). It is open only for a sharply specific first-hand story.

### Gaps
- Demand for the generic balloon-bomb topic (the American side) was not measured, so the ceiling for the schoolgirl angle is unknown.
- Japanese-side videos about Doolittle may exist under phrasings not searched.

## Ranked candidate topics for "Seen From the Other Side" (15-20)

### Takeaway
The top five, in order: (1) Kazuo Sakamaki, Prisoner Number One; (2) Japan's green-cross surrender envoys; (3) Toshikazu Kase on the Missouri; (4) what North Korean defector No Kum-sok thought of America; (5) Japanese civilians in the US Strategic Bombing Survey interviews. All five rest on English first-hand sources, have US Navy, Army or Air Force photographs, and their best direct competitor has under about 3,000 views. Topics 1 to 3 also follow on naturally from video 1's audience.

Demand estimate key: High = an adjacent event or "really thought" video by a small channel has passed 300K within the last year; Medium = adjacent videos at 20K to 300K; Low = nothing adjacent above 20K. "Competition" means videos on the same angle.

### Cited Findings (ranked list)

1. **Prisoner Number One: the Pearl Harbor submariner who became America's first Japanese POW (Kazuo Sakamaki, December 1941).**
   - Hook: He was meant to die at Pearl Harbor. Instead he woke up on an American beach, the first Japanese prisoner of the war.
   - Sources: Sakamaki's memoir *I Attacked Pearl Harbor* (Association Press 1949, translated by Toru Matsumoto; reissued 2017). It covers his capture, four years in US camps and his return to Japan — [Wikipedia](https://en.wikipedia.org/wiki/Kazuo_Sakamaki); [Hawaii DoD retiree note](https://dod.hawaii.gov/retireenews/files/2016/12/hawaii-guardsmen-capture-prisoner-of-war-number-one-2016-0922.pdf); [Military.com, 8 Dec 2025](https://365.military.com/daily-news/investigations-and-features/2025/12/08/japanese-submariner-who-became-americas-first-wwii-prisoner-after-pearl-harbor.html)
   - Photos: US Navy photographs of his stranded midget submarine are widely reproduced as public domain (to be confirmed in the NHHC catalogue).
   - Competition: Dark Docs 1.02M (the mission, 7 years); POW-angle videos 3,075 and below — see the previous section.
   - Demand: High. Pearl Harbor is evergreen, and "Japanese POWs shocked by America" pulls views (833,243 for "Japanese POWs in Wisconsin…", 10 months — [YouTube](https://www.youtube.com/watch?v=SCZ6adPYj_g)).

2. **The green-cross flight: Japan's surrender envoys meet the Americans (Ie Shima and Manila, 19-20 August 1945).**
   - Hook: Two white bombers painted with green crosses, and sixteen Japanese officers flying into American hands to arrange the surrender.
   - Sources: the delegation was led by Lt Gen Kawabe Torashirō, in two Bettys with green crosses, call signs Bataan 1 and 2, moved on by C-54 to Manila and back on 20 August — [Historic Wings](https://fly.historicwings.com/2015/04/surrender-flight-to-ie-shima/); [Wikipedia, Bataan 1 and Bataan 2](https://EN.wikipedia.com/wiki/Bataan_1_and_Bataan_2). The Japanese-written account is *Reports of General MacArthur*, Vol. II "Japanese Operations", written by Japanese officers from Demobilization Bureau records (public domain US Army publication; full text on HyperWar and the Internet Archive) — [HyperWar](https://www.ibiblio.org/hyperwar/USA/RptsMacA/index.html), [Internet Archive](https://archive.org/stream/ReportsOfGeneralMacarthurJapaneseOperations/ReportsOfGeneralMacarthurJapaneseOperations_djvu.txt)
   - Photos: US Navy photographs of the envoys at Ie Shima are in the NHHC series (for example NH 62866) — [NHHC](https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nhhc-series/nh-series/NH-62000/NH-62866.html); [HyperWar mirror](https://www.ibiblio.org/hyperwar/OnlineLibrary/photos/events/wwii-pac/japansur/js-3a.htm)
   - Competition: newsreel uploads only (31K, 17K); one documentary with 1 view.
   - Demand: Medium-High. Missouri surrender footage has 1.43M views; the channel's own video-1 audience is the natural next click.

3. **Kase on the Missouri: Japan's diplomat expected humiliation. What he wrote about the ceremony (2 September 1945).**
   - Hook: The Japanese delegation walked up the Missouri's gangway expecting to be humiliated in front of the world. One of them wrote down exactly what happened next.
   - Sources: Toshikazu Kase, *Journey to the Missouri* (Yale University Press 1950). Chapter 1 is his "personal impression of the ceremony of surrender on board the U.S.S. Missouri" — [WorldCat](https://search.worldcat.org/fr/title/395571); [Time review 1950](https://content.time.com/time/magazine/article/0,9171,813306,00.html); [Wikipedia](https://en.wikipedia.com/wiki/Toshikazu_Kase). Caveat: one stated aim of the book is to clear the Emperor of responsibility for the war, so the script must say so — same sources.
   - Photos: very many US Navy and Army photographs of the ceremony (public domain).
   - Competition: 225, 35 and 15 views. Note the existing title "Japan Came to Surrender Expecting Humiliation" (35 views); do not reuse it.
   - Demand: Medium-High. Could be merged with topic 2 into one 20-minute "road to the Missouri" film.

4. **What a North Korean MiG pilot thought when he saw America (No Kum-sok, 1953 onward).**
   - Hook: He flew a MiG-15 into an American airbase in 17 minutes. Then he had to find out whether everything he had been taught about America was true.
   - Sources: memoir *A MiG-15 to Freedom* (McFarland 1996, with J. Roger Osterholm; chapters on his interrogation by US officials and life afterwards) — [McFarland](https://mcfarlandbooks.com/?p=13820); [Air & Space Forces Magazine](https://www.airandspaceforces.com/article/0712ltno); [Embry-Riddle](https://lift.erau.edu/minutes-seeking-freedom-led-to-a-lifetime-in-aviation/); [Wikipedia](https://en.Wikipedia.com/wiki/No_Kum-sok)
   - Photos: US Air Force photographs of his MiG-15 at Kimpo are commonly credited as USAF (public domain); to be verified.
   - Competition: the flight is saturated (884K, 860K, 629K), but the "first saw America" angle is unclaimed. AWM Cold War's generic "Soviet Defectors… First Saw America" got 109K in 3 weeks.
   - Demand: High. Title it on the America angle, not the escape.

5. **"What did our bombers do to you?" Japanese civilians interviewed by the US Strategic Bombing Survey, autumn 1945.**
   - Hook: Weeks after the surrender, American researchers knocked on thousands of Japanese doors and asked people what the war had been like under the B-29s.
   - Sources: *The Effects of Strategic Bombing on Japanese Morale* (USSBS Morale Division, June 1947), based mainly on cross-section interviews with civilians, with chapters on evacuation, the atomic bombs and morale control. Public domain; full PDF on HyperWar — [HyperWar PDF](https://ibiblio.org/hyperwar/NHC/NewPDFs/USAAF/United%20States%20Strategic%20Bombing%20Survey/USSBS%20Effects%20of%20Strategic%20Bombing%20Japanese%20Morale.pdf); interviews of several thousand evacuees in 57 cities — [Asia-Pacific Journal, Plung 2021](https://apjjf.org/2021/19/Plung.html)
   - Photos: USSBS and USAAF photographs (public domain).
   - Competition: 2,645, 1,642 and 343 views (two channels, last 2 months).
   - Demand: Medium. Risk: firebombing descriptions must stay non-graphic.

6. **The Doolittle raid seen from the ground in Japan (18 April 1942).**
   - Hook: Japan had been told no enemy plane would ever reach Tokyo. Then, at lunchtime, they did.
   - Sources: not verified in this pass (see Gaps).
   - Photos: US Navy photographs of the B-25 launches from USS Hornet (public domain).
   - Competition: none from the Japanese side surfaced; Yarnhub's raid video has 22.1M views in 1 month.
   - Demand: High, if an English first-hand Japanese source is confirmed.

7. **Stalin's secret police and the American airmen at Poltava (Operation Frantic, 1944).**
   - Hook: In 1944 American bombers lived on Soviet soil. Soviet counter-intelligence watched every handshake.
   - Sources: Serhii Plokhy, *Forgotten Bastards of the Eastern Front* (OUP 2019), built on newly opened Soviet security-service files and CIA records — [Penguin](https://www.penguin.co.uk/books/314301/forgotten-bastards-of-the-eastern-front/9780141991108.html); [HistoryNet review](https://historynet.com/from-russia-with/); [Prospect](https://prospectmagazine.co.uk/magazine/operation-frantic-america-and-russias-joint-plan-to-battle-the-nazis) (uses a "US Air Force photo" of Soviet crews at Poltava)
   - Photos: USAAF photographs (public domain).
   - Competition: Dark Docs 110K (3 years), DroneScapes 11K, Kozak UA 7.7K.
   - Demand: Medium. Thematically close to video 2 (allies turning into enemies), so space it a few videos apart.

8. **The 14,000 Chinese prisoners who refused to go home (Korea, 1953-54).**
   - Hook: China told its soldiers the Americans would kill them if captured. Two-thirds of those captured refused to go back.
   - Sources: David Cheng Chang, *The Hijacked War* (Stanford 2020), built on archives and interviews with former prisoners; 14,220 of more than 21,000 went to Taiwan — [Stanford UP](https://sup.org/books/history/hijacked-war/excerpt/introduction); [Taipei Times](https://www.taipeitimes.com/News/feat/archives/2022/04/28/2003777348)
   - Photos: US Army Korean War photographs (public domain).
   - Competition: six small videos from the last 2 months, best 3,439.
   - Demand: Low-Medium. Risk: camp riots and forced tattooing must be handled plainly.

9. **(Reserve idea, recast) Yamato's last voyage through the eyes of the officer who survived it (April 1945).**
   - Hook: The officers knew the mission was one-way. One survived and wrote it down.
   - Sources: Yoshida Mitsuru, *Requiem for Battleship Yamato* (trans. Richard H. Minear, University of Washington Press 1985; Naval Institute Press 1999) — [Wikipedia](https://en.wikipedia.org/wiki/Requiem_for_Battleship_Yamato); [JAS review](https://resolve.cambridge.org/core/journals/journal-of-asian-studies/article/requiem-for-battleship-yamato-by-yoshida-mitsuru-translated-and-with-an-introduction-by-richard-h-minear-seattle-university-of-washington-press-1985-xxxvi-152-pp-translators-introduction-illustrations-notes-1695/F990DEFA5B8DC81C981BEBF712DEF770)
   - Photos: US Navy aerial photographs of Yamato under attack (public domain).
   - Competition: Willard Melton's "What Japanese Survivors of the Yamato Told American Interrogators", 23K in 12 days; Yarnhub's battle video 9.4M.
   - Demand: Medium-High, but a fresh competitor now holds the "interrogators" angle.

10. **Soviet sailors in Alaska: Project Hula (Cold Bay, April-September 1945).**
    - Hook: Months before Japan surrendered, thousands of Soviet sailors were secretly training on an American base in Alaska.
    - Sources: Richard Russell, *Project HULA* (Naval Historical Center monograph, public domain; full PDF on HyperWar). First trainees arrived 10-14 April 1945; the project ended 4 September 1945 — [HyperWar PDF](https://www.ibiblio.org/hyperwar/NHC/NewPDFs/USA/USA%20Project.Hula.Secret.Soviet-American.Cooperation.WWII.pdf); [Wikipedia](https://en.wikipedia.org/wiki/Project_Hula). Soviet first-hand accounts in English are thin.
    - Photos: US Navy photographs (public domain).
    - Competition: 4,288 (same angle, 1 month), 6,316, 2,587.
    - Demand: Low-Medium.

11. **The schoolgirls who built Japan's balloon bombs (1944-45).**
    - Hook: Japanese schoolgirls glued paper balloons by hand without being told they were weapons aimed at America.
    - Sources: Ross Coen, *Fu-Go: The Curious History of Japan's Balloon Bomb Attack on America* (University of Nebraska Press 2014) — [UW History](https://history.washington.edu/news/2014/10/17/new-book-graduate-student-ross-coen-history-japans-balloon-bomb-attack-america); [nippon.com](https://www.nippon.com/en/japan-topics/c13905/) on the conscripted schoolgirls
    - Photos: US Army and Navy photographs of recovered balloons (public domain).
    - Competition: 3,200 and below.
    - Demand: Low-Medium (unmeasured ceiling). Risk: the Bly, Oregon deaths, which included children.

12. **The first time North Vietnamese soldiers fought Americans (Ia Drang, November 1965).**
    - Hook: Not yet chosen.
    - Sources: RAND's Viet Cong Motivation and Morale interviews (about 2,400 interviews, released 1972) — [Wikipedia](https://en.wikipedia.org/wiki/Viet_Cong_Motivation_and_Morale_Project); [RAND RM-4911](https://www.rand.org/pubs/research_memoranda/RM4911-2.html); [DTIC](https://apps.dtic.mil/sti/pdfs/ADA032417.pdf)
    - Photos: US Army Vietnam photographs (public domain).
    - Competition: True Vietnam Docs 325K and 107K; Vietnam Tales 169K (Ia Drang footage) — [YouTube](https://www.youtube.com/watch?v=e_4ja7R1oBw)
    - Demand: High, but crowded. Only a single named first-hand witness would make it distinct.

13. **The enemy doctor's diary an American kept for 35 years (Dang Thuy Tram, 1968-70).**
    - Hook: An American intelligence officer was told to burn a North Vietnamese doctor's diary. He kept it for 35 years.
    - Sources: *Last Night I Dreamed of Peace* (Random House 2007, trans. Andrew X. Pham); Vietnamese bestseller in 2005; diary kept by Fred Whitehurst — [Wikipedia](https://en.wikipedia.com/wiki/Dang_Thuy_Tram); [NPR](https://www.npr.org/2006/11/15/6492819/a-wartime-diary-touches-vietnamese); [Texas Tech Vietnam Archive](https://www.vietnam.ttu.edu/news/?p=74)
    - Photos: US Army photographs exist for the general setting only; there are few US photographs of her.
    - Competition: Vietnamese-language videos up to 798,571 — [YouTube](https://www.youtube.com/watch?v=q7poBjHO-NI); AWM Vietnam published an English version on 15 December 2026.
    - Demand: Medium. Now contested.

14. **The German saboteurs who landed on Long Island (Operation Pastorius, 1942), told from their side.**
    - Hook: Not yet chosen.
    - Sources: not verified in this pass. FBI records are public.
    - Competition: The Infographics Show 1,405,730 (5 years) — [YouTube](https://www.youtube.com/watch?v=fJuOuw4B0s4); Legacy of Steel 32,735 in 1 day (a hot angle right now).
    - Demand: Medium-High, but competition is rising.

15. **Argentine conscripts in the Falklands (1982).**
    - Hook: Not yet chosen.
    - Competition: 213K, 110K and 89K (Britain At Arms / Battles of Britain).
    - Demand: proven Medium-High.
    - Pictures problem: there are no US government photographs of this war, and British or Argentine images need licensing. Not a fit for this channel's picture model.

16. **Iraqi soldiers who surrendered in 1991.**
    - Competition: 143 and 74 views, against The Armchair Historian's 2.54M perspective video.
    - Photos: US DoD photographs (public domain).
    - Sources: an English first-hand Iraqi source was not verified in this pass. Also outside the channel's stated "WW2 and Cold War" scope.
    - Demand: Medium.

17. **Soviet ferry pilots in Fairbanks (Alaska-Siberia Lend-Lease route, 1942-45).**
    - Competition: every result under 8K.
    - Sources: thin.
    - Demand: Low. Only as a follow-up if Project Hula does well.

18. **What Soviet tank crews and pilots thought of their American machines (Lend-Lease).**
    - Competition: proven but crowded (178K, 159K, 232K, 90K, 86K).
    - Fit: weapon-focused, which is off the channel's "people meeting the enemy" lane. Skip unless built around one memoir.

### Inferences
- Topics 1 to 3 form a natural "Japan 1941-45, first contacts" series. It shares video 1's audience, which helps YouTube recommend videos to people who watched video 1. That fits the five-video test in the README. A good order: video 3 = Sakamaki, video 4 = No Kum-sok (Cold War balance), video 5 = the green-cross envoys and Kase.
- Follow the README rule against templates. The "REALLY thought" phrasing is now heavily cloned (AWM, dozens of small channels). Titles that name a person and a concrete moment (a submarine on a beach, a painted bomber, a MiG on an alert pad) stand out from the clones.

### Gaps
- Doolittle (topic 6): a published English first-hand Japanese civilian account was not confirmed in this pass. Candidates such as the wartime diaries of Japanese writers translated by Donald Keene, or Cook and Cook's *Japan at War: An Oral History*, are not verified here.
- Photo catalogue numbers for Sakamaki's submarine, the Kimpo MiG-15 and Yamato under attack were not looked up. "Public domain US government photographs exist" for these rests on common attribution and must be checked in NHHC, NARA or the National Museum of the US Air Force before scripting.
- A Pastorius first-hand source (for example George Dasch's own book) and Iraqi first-hand sources (for example the US Joint Forces Command "Iraqi Perspectives" study) were not verified.
- Peters and Li's *Voices from the Korean War* (Chinese soldiers' oral histories) was not verified, so the Chinese first-contact-at-Chosin angle is left out of the ranking (best current competitor 39K — [YouTube](https://www.youtube.com/watch?v=7sPIMksSl_E)).

## Which topics are risky (graphic content, glorification, advertiser-friendliness, picture copyright)?

### Takeaway
Avoid or handle with great care: the atomic bombs and survivor testimony, the Tokyo firebombing in detail, the Saipan and Okinawa civilian suicides, the Attu banzai charge and the doctor who killed his patients, Soviet troops in Germany in 1945 (mass rape), kamikaze "last letters" (glorification), and anything on German soldiers that drifts into a "clean Wehrmacht" or SS-admiring tone. YouTube's advertiser rules allow non-graphic historical war content, but graphic detail pushes a video into limited ads. The channel's bigger structural risk is YouTube's "inauthentic content" (mass-produced) monetisation rule, which applies to the faceless, templated war channels this channel competes with.

### Cited Findings
- YouTube's advertiser guidance says educational, documentary or historical value "may change a video's suitability for advertisers", and that its systems don't always get it right. Educational content with non-graphic depictions of the dead is treated more leniently. Implied moment of death or severe harm in a documentary context falls in the limited-ads tier. A January 2026 update made "controversial issues" content eligible for ads when non-graphic and dramatized — [YouTube Help, advertiser-friendly guidelines](https://support.google.com/youtube/answer/6162278?hl=en); [YouTube Help, best practices](https://support.google.com/youtube/answer/9348366?hl=en-JP). (Read through search snippets only; the full tier table was not seen.)
- Violent sexual assault is not allowed even with educational context under the Community Guidelines — [YouTube Help, violent or graphic content](https://support.google.com/youtube/answer/2802008?hl=en-JP). This rules out detail on the Soviet occupation of Germany in 1945; DW's "Women as spoils of war at the end of World War Two" (2,958,936 views) shows the topic's pull — [YouTube](https://www.youtube.com/watch?v=FPksoZ1e6rw).
- From 15 July 2025, YouTube renamed "repetitious content" to "inauthentic content" in Partner Program rules and tightened enforcement against mass-produced, repetitive videos. Channels that keep publishing them can be removed from the programme — [TechCrunch, 9 Jul 2025](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows); [Search Engine Journal](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/)
- Press coverage of AI-made history channels flooding YouTube: [404 Media](https://www.404media.co/ai-generated-boring-history-videos-are-flooding-youtube-and-drowning-out-real-history/); DFRLab on AI-generated channels co-opting war coverage to farm nearly two billion views (23 March 2026) — [DFRLab](https://dfrlab.org/2026/03/23/ai-generated-youtube-channels-co-opt-war-coverage-to-farm-nearly-two-billion-views/); AI-generated Holocaust content — [Cybernews](https://cybernews.com/ai-news/ai-generated-holocaust-content/)
- Glorification risk with kamikaze material: the top kamikaze-letter results include a song upload, 2,967,239 views — [YouTube](https://www.youtube.com/watch?v=AEx5Xv7csAU), and France 24 frames them as "Japan's controversial WWII heroes" — [YouTube](https://www.youtube.com/watch?v=aPJXEsIc1MQ).
- Attu: the Tatsuguchi diary story centres on the last order "to kill every pa[tient]" — [YouTube](https://www.youtube.com/watch?v=Om5rgEZ0Q7o). The subject is graphic by nature.
- Kase's memoir has a stated aim of clearing the Emperor of responsibility — [Time 1950](https://content.time.com/time/magazine/article/0,9171,813306,00.html). Sakamaki's memoir and Plokhy's Soviet-file material need similar framing on reliability. RAND's VC interviews carry known reliability issues: defectors may tell interviewers what they want to hear, and translation passed through French — [Wikipedia](https://en.wikipedia.org/wiki/Viet_Cong_Motivation_and_Morale_Project).

### Inferences
- Pictures: the channel's model (US government photographs) is safe for Japan 1941-45, Korea, Poltava, Project Hula, the Strategic Bombing Survey and Vietnam. It fails for the Falklands (British and Argentine pictures) and the Winter War (Finnish archive pictures; demand there sits in sniper videos anyway, for example Yarnhub's "White Death", 8.1M — [YouTube](https://www.youtube.com/watch?v=Q67tAQDlZVc)). Japanese newspaper photographs (Mainichi, Asahi) should not be assumed free to use in the US without checking.
- Name collision: "The Other Side of WW2" is close to this channel's name. Avoid copying its title styles ("Through German Eyes", "What X Saw Over Y") so viewers do not mistake one channel for the other. Consider "first-hand", "in his own words" or a named witness as the channel's title signature.
- Advertiser safety by topic: topics 1 to 4, 7, 8, 10 and 11 in the ranked list are low-risk. Topic 5 (bombing interviews) and topic 9 (Yamato) are medium and need care with death descriptions. The atomic bombs, Saipan and Okinawa civilians, Attu and Germany 1945 are high-risk. Leave the atomic bombs to the saturated "high command" videos.

### Gaps
- YouTube's full advertiser-friendly tier table could not be read directly (support.google.com was seen only through search snippets).
- No public data shows how YouTube's inauthentic-content enforcement has hit specific "other side" channels in 2026.
- The US copyright status of pre-1957 Japanese press photographs was not researched in this pass.
