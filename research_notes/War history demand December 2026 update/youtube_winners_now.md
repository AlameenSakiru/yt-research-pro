# War and military history on YouTube: what is winning now (about 15 Oct to 15 Dec 2026)

Method and reliability notes (applies to every section):
- Main evidence: public channel `/videos` pages for 164 war, military and history channels, fetched 2026-12-15 between about 01:15 and 01:35 UTC. They covered 1,798 recent war-related uploads across 133 channels. Also used: 28 public YouTube search-results pages filtered to "this month, sorted by views", fetched the same night. The raw data is saved next to this file as `live_channels_2026-12-15.json` and `search_month_by_views_2026-12-15.json`.
- "Age" is YouTube's own relative label at fetch time. "2mo ago" can mean about 45 to 75 days, so items marked 2mo are at the edge of the 60-day window. View counts are YouTube's rounded figures (for example 1.5M).
- **Outlier ratio (xN)** = the video's views divided by the median views of that channel's latest (up to 30) uploads.
- Subscriber counts come from the channel header on 2026-12-15. The `subs` field in the earlier `History and documentary scan December 2026/channels.json` is unreliable for many channels and was not used. For example, it lists Tasting History at 41,100 (live: 4.55M), Simple History at 60,600 (live: 5.12M) and The War They Filmed at 25 (live: 11.5K).
- The sample is biased toward channels I already knew or found by search, so the topic statistics describe this sample, not all of YouTube.
- No watch pages and no internal API were used.
- Two external pages could not be reached from this environment: thenextweb.com and dfrlab.org (not in the network allowlist). Web-search snippets are used where noted.

## 1. Which WW2, WW1, Cold War, Vietnam, Korea, Napoleonic, ancient and modern-war videos from the last 60 days have the most views, and on which channels?

### Takeaway
WW2 still produces the largest absolute numbers by far, led by animated air and armour battles on Yarnhub (9.5M to 22M per video). The wars with the most top-view videos are: WW2 Pacific (Pearl Harbor, Doolittle Raid, Midway, island battles), the Eastern Front, and Nazi-justice stories. Outside WW2, the strongest single videos are long "full story" documentaries from big channels: a WW1 1914 compilation (3.5M), Vietnam (1.6M), Soviet-Afghan War (2.0M), the First Crusade (2.3M) and Königgrätz 1866 (2.5M). Small channels also broke through on the Six-Day War (1.6M), the Battle of Arsuf (1.5M) and Vietnam booby traps (1.4M).

### Cited findings

**WW2: big channels**
- Yarnhub (3.5M subs, median 2.2M), all animated, 16 to 20 minutes long:
  - "When the US Hit Tokyo After Pearl Harbor": 22M, 1mo, 19:44 (x10).
  - "When Ha-Go Tanks Ambushed M3 Stuarts": 12M, 2mo, 18:57.
  - "When Tigers and Joseph Stalin Clashed": 9.5M, 4w, 16:40.
  - "When 37 Nazi Jets fought 1000 B-17s": 6.5M, 6d, 17:01.
  - Source: [Yarnhub /videos, 2026-12-15](https://www.youtube.com/@Yarnhub/videos)
- Imperial War Museums (889K subs, median 219K):
  - "What Was The Turning Point of WW2?": 3.1M, 2mo, 17:20 (x14).
  - "The Reason Japan Lost WWII": 1.6M, 2w, 24:26 (x7).
  - "Why America Couldn't Succeed in Vietnam": 727K, 3w.
  - Source: [IWM /videos](https://www.youtube.com/@ImperialWarMuseums/videos)
- Tasting History (4.55M subs, median 1.05M), WW2 rations theme:
  - "What Italian Soldiers Ate in World War II": 3.4M, 2mo.
  - "Feeding the German Wehrmacht of World War 2": 2.0M, 3w, 33:39.
  - "Feeding the British Troops of World War 2": 1.6M, 1mo.
  - "Salt Pork - The Ration of Soldiers, Sailors, & Pioneers": 1.9M, 6d.
  - Source: [Tasting History /videos](https://www.youtube.com/@TastingHistory/videos)
- Mark Felton Productions (2.44M subs, median 389K):
  - "The Eagle's Nest Fire - Erasing History at Obersalzberg": 1.8M, 1mo, 14:46.
  - "Hitler At The Front - Dangerous Visits 1938-39": 1.2M, 8d.
  - "Last Battle of WWII - February 1946!": 1.2M, 2w, 7:43.
  - Source: [Mark Felton /videos](https://www.youtube.com/@MarkFeltonProductions/videos)
- Atrium (423K subs): "The Manhunt for Josef Mengele", 2.5M, 2w, 24:12. — [Atrium /videos](https://www.youtube.com/@AtriumExplores/videos)
- World at War (1.36M subs, median 488K):
  - "Das Reich's Darkest Crimes ... 4K (UNCENSORED)": 1.5M, 3w, 43:32.
  - "Life in 1945 Berlin Ruins: Chaos, Crime And Teen Gangs": 737K, 2w.
  - "1940: The Fall of France (UNCENSORED)": 967K, 1mo.
  - Source: [World at War /videos](https://www.youtube.com/@worldatwar/videos)
- Epic History (3.24M subs, median 784K):
  - "Road to WW2: 1931-39": 1.2M, 13d, 2:01:50.
  - "World War 2: 1940 (Part 1)": 752K, 3d.
  - Source: [Epic History /videos](https://www.youtube.com/@EpichistoryTv/videos)
- World History (562K subs, median 226K):
  - "The SS Were Laughing — Then Came American Revenge: Malmedy": 1.1M, 11d, 16:13.
  - "Gestapo Chief Escaped Justice for 26 Years—Then the Stasi Found Him": 693K, 3w.
  - Source: [World History /videos](https://www.youtube.com/@WorldHistoryVideos/videos)
- BattleGuide (516K subs, median 378K), "No AI" tagged:
  - "The Destruction of Kampfgruppe Peiper (No AI Documentary)": 1.2M, 2mo.
  - "Band of Brothers: The REAL Battle of Bloody Gulch (No AI Documentary)": 1.1M, 2mo.
  - "Only Three Survived: The True Story of the Goettge Patrol": 911K, 1mo.
  - Source: [BattleGuide /videos](https://www.youtube.com/@BattleGuideVT/videos)
- War Stories (1.38M subs, median 64K): "Sink The Bismarck: The Final 24 Hours", 1.0M, 2w, 46:44 (x15.6). — [War Stories /videos](https://www.youtube.com/@WarStoriesChannel/videos)
- Yesterday (208K subs, median 841K): "Why WW2 Still Terrifies Historians", 1.2M, 3w, 1:46:37. — [Yesterday /videos](https://www.youtube.com/@official-yesterday/videos)

**WW2: small or new channels with million-view videos**
- The War They Filmed (11.5K subs, joined 22 Oct 2026, 10 long videos visible), "Real Color Footage" Pacific and D-Day series:
  - "Midway 1942": 1.5M, 1mo.
  - "Pearl Harbor: The Film They Shot That Morning": 1.5M, 1mo.
  - "Tarawa 1943 in Real Color": 1.3M.
  - "D-Day: The Real Footage They Almost Lost": 838K.
  - "Iwo Jima 1945": 742K.
  - "Saipan 1944": 464K, 2w.
  - The newest uploads are weaker: Peleliu 139K at 12d, Tinian 31K at 4d.
  - Source: [The War They Filmed /videos](https://www.youtube.com/@TheWarTheyFilmed/videos)
- Pure WW2 (81.6K subs, median 24.5K):
  - "1944, D-Day | Episode 1: Overlord Begins": 1.2M, 2mo, 46:34 (x49).
  - "Pervitin: The Drug Behind the Blitzkrieg": 738K, 1mo, 50:28 (x30).
  - "Barbarossa 1941 Episode 1: Summer": 548K, 3w.
  - "Women under the Third Reich Ep 1": 545K.
  - Source: [Pure WW2 /videos](https://www.youtube.com/@PureWW2/videos)
- Immersive Past (9.29K subs, median 11.2K):
  - "A U-Boat Vanished in 1945. It Was Found 46 Years Later Off New Jersey.": 1.8M, 1mo, 22:05 (x161).
  - "Hitler's Last Soldier Hid in America for 40 Years. The FBI Couldn't Find Him.": 1.5M, 4w, 15:46 (x134).
  - Source: [Immersive Past /videos](https://www.youtube.com/@ImmersivePast/videos)
- Lived Inside (15.2K subs, joined 1 Oct 2026, median 185K):
  - "The Real Life Inside a T-34 in the Russian Winter": 1.3M, 1mo, 23:45.
  - "Three Months Inside a German Tiger Tank": 691K, 3w.
  - Source: [Lived Inside /videos](https://www.youtube.com/@livedinside/videos)

**WW1**
- World at War: "1914: The Outbreak of the Great War (UNCENSORED) (Colorized)", 3.5M, 2w, 44:36 (x7.2), the top WW1 video found. — [World at War /videos](https://www.youtube.com/@worldatwar/videos)
- BBC Timestamp (14.6M subs): "Breathtaking WW1 battlefield uncovers a soldier untouched since the war", 11M, 1mo, 10:07. This was seen in the 9 Dec scan, not re-fetched on 15 Dec. — [BBC Timestamp /videos](https://www.youtube.com/@BBCTimestamp/videos) (data from `History and documentary scan December 2026/channels.json`)
- BattleGuide: "The Boys at the Station: How Many Came Home? (No AI - WW1 Documentary)", 986K, 1mo, 41:50. — [BattleGuide /videos](https://www.youtube.com/@BattleGuideVT/videos)
- History Matters (1.92M subs): "Why did Kaiser Wilhelm II abdicate in 1918?", 830K, 3w, 8:08. — [History Matters /videos](https://www.youtube.com/@HistoryMatters/videos)
- Earth Uncovered (196K subs, median 11K): "Watch WW1 Airplane Manufacture in 1917-1918 Restored Film", 754K, 2mo, 44:49 (x68). — [Earth Uncovered /videos](https://www.youtube.com/@EarthUncoveredonyoutube/videos)
- Machines of War (14.2K subs): "Inside the First Tank: Mark I", 705K, 3w, 5:43. — [Machines of War /videos](https://www.youtube.com/@Machines_of_War/videos)
- Survive History (419K subs): "These WW1 Movie Tactics Would Get Everyone Killed", 672K, 1mo, 39:38. — [Survive History /videos](https://www.youtube.com/@survivehistory/videos)
- The Great War (1.89M subs, median 413K): "1915 - The Deadliest Year of WW1? (Full Documentary)", 504K, 2mo, 2:55:13. "Eastern Front of WW1 1914-1918", 422K, 1mo, 2:57:19. Both are below the channel median. — [The Great War /videos](https://www.youtube.com/@TheGreatWar/videos)
- StormofSteel (37.5K subs): "The Bloody Reality of Germany's WW1 Stormtroopers", 262K, 1mo, 57:27. — [StormofSteel /videos](https://www.youtube.com/@StormofSteelOG/videos)

**Cold War**
- Real Time History (774K subs): "Soviet War in Afghanistan 1979-1989 (Full Documentary)", 2.0M, 2mo, 1:33:27. — [Real Time History /videos](https://www.youtube.com/@realtimehistory/videos)
- Brofessor Stein (397K subs): "How Every Powerful Soviet General Died", 1.4M, 2mo, 13:31. — [Brofessor Stein /videos](https://www.youtube.com/@BrofessorStein/videos)
- The Cold War (457K subs, median 30K): "How Yuri Andropov Tried to Save the Soviet Union Part 1", 530K, 2mo (x17.7). — [The Cold War /videos](https://www.youtube.com/@TheColdWarTV/videos)
- Dark Skies (701K subs): "The 2,000 Mph Titanium Bomber With ONE Fatal Flaw", 492K, 3w. — [Dark Skies /videos](https://www.youtube.com/@DarkDocsSkies/videos)
- Not A Pound For Air To Ground (116K subs): "Westland Wyvern", 448K, 2mo, 40:25. — [notapound /videos](https://www.youtube.com/@notapound/videos)
- Axis Testimony (1.23K subs, joined 19 Nov 2026): "In 1980, They Asked Two Panzer Generals How to Stop a Soviet Invasion...", 357K, 4d, 10:51 (x516). — [Axis Testimony /videos](https://www.youtube.com/@AxisTestimony/videos)
- AWM Cold War (7.19K subs, joined 18 Nov 2026): "When Did the Soviet Generals Realize They Had Lost the Cold War to America?", 259K, 3w (x31). — [AWM Cold War /videos](https://www.youtube.com/@AWMColdWar2026/videos)

**Vietnam**
- World at War: "The Full Story of the Vietnam War", 1.6M, 1mo, 2:07:48. — [World at War /videos](https://www.youtube.com/@worldatwar/videos)
- The Merciless (16.3K subs, joined Dec 2025, 8 videos):
  - "The Deadliest Booby Traps of the Vietnam War": 1.4M, 1mo, 49:19.
  - "The Most Terrifying Job in the Vietnam War": 222K (9 Dec scan).
  - Source: [The Merciless /videos](https://www.youtube.com/@MercilessHistoryOfficial/videos)
- The Entire War (11K subs, joined 30 Sep 2026): "The ENTIRE History of the Vietnam War in 17 Minutes", 1.1M, 1mo (x44). — [The Entire War /videos](https://www.youtube.com/@TheEntireWar/videos)
- Steve1989MREInfo: "1968 Vietnam LRP Beef with Rice Review", 1.0M, 13d. — [YouTube search "vietnam war", month, by views](https://www.youtube.com/results?search_query=vietnam+war)
- Other Vietnam videos:
  - BattleGuide "The Truth Behind the Vietnam War's Most Famous Photo (No AI)": 430K, 4d.
  - The Armchair Historian "Mỹ Lai Massacre": 424K, 2mo.
  - Sources: [BattleGuide](https://www.youtube.com/@BattleGuideVT/videos); [Armchair Historian](https://www.youtube.com/@TheArmchairHistorian/videos)

**Korea**
- The Armchair Historian (2.54M subs): "Korea Under Japanese Rule", 829K, 1mo. — [Armchair Historian /videos](https://www.youtube.com/@TheArmchairHistorian/videos)
- The Entire War: "The Korean War Explained in 17 Minutes", 372K, 1mo (x15). — [The Entire War /videos](https://www.youtube.com/@TheEntireWar/videos)
- Markets of the Past (127K subs, joined Apr 2026): "Why North Korea Still Hasn't Invaded South Korea", 355K, 12d (x7.7). — [Markets of the Past /videos](https://www.youtube.com/@MarketsofthePast/videos)
- A Korean War history search for this month is dominated by present-day North Korea content, for example Cappy Army "Korea is About to Explode" at 926K, 2w. — [search "korean war", month, by views](https://www.youtube.com/results?search_query=korean+war)

**Napoleonic and 18th to 19th century**
- HistoryMarche (1.34M subs): "How One Rifle Destroyed the Austrian Empire: Battle of Königgrätz, 1866", 2.5M, 2mo, 32:38 (x7.8). — [HistoryMarche /videos](https://www.youtube.com/@HistoryMarche/videos)
- History Matters: "Why didn't Napoleon just stop?", 1.7M, 1mo, 8:11. — [History Matters /videos](https://www.youtube.com/@HistoryMatters/videos)
- Epic History:
  - "The Battle of Waterloo": 1.4M, 1mo, 35:13.
  - "Seven Years' War - Part 1": 928K, 11d.
  - Source: [Epic History /videos](https://www.youtube.com/@EpichistoryTv/videos)
- Real Time History: "The Failed US Invasion of Canada 1812", 608K, 2mo. — [Real Time History /videos](https://www.youtube.com/@realtimehistory/videos)
- Small channels:
  - Grand Maneuver (2.3K subs): "Wellington vs Napoleon's Youngest Marshal | Salamanca 1812", 260K, 2w (x9).
  - THE WAY OF WAR (3.36K subs): "Davout's 3 Greatest Moves", 144K, 2w. "Suvorov's 3 Greatest Moves", 161K, 1mo.
  - Kings and Generals: "How Napoleon Changed America Without Invading It", 236K, 6d.
  - Sources: [Grand Maneuver](https://www.youtube.com/@GrandManeuver/videos); [meiram_eng](https://www.youtube.com/@meiram_eng/videos); [search "napoleon battle"](https://www.youtube.com/results?search_query=napoleon+battle)

**Ancient and medieval**
- Epic History: "The First Crusade", 2.3M, 3w, 29:17. — [Epic History /videos](https://www.youtube.com/@EpichistoryTv/videos)
- Verdane (1.4K subs, joined 1 Nov 2026):
  - "How Richard the Lionheart CRUSHED Saladin's 30,000 in Just 17 Minutes | Battle Of Arsuf": 1.5M, 2w, 13:01 (x196).
  - "The Secret Weapon That DESTROYED the Mongol Horde | Ain Jalut": 187K, 3d.
  - Source: [Verdane /videos](https://www.youtube.com/@VerdaneYT/videos)
- Serious History (876K subs): "Battles that Ended Eras in History [NO AI]", 1.3M, 2w. — [Serious History /videos](https://www.youtube.com/@SeriousHistory/videos)
- The History Squad (520K subs): "Did Medieval Longbowmen Aim for the Feet? We Put It to the Test", 1.0M, 1mo (x10.5). — [History Squad /videos](https://www.youtube.com/@TheHistorySquad/videos)
- History Hit (2.03M subs): "How Robert the Bruce Humiliated England | Bannockburn 1314", 916K, 2mo, 50:17. — [History Hit /videos](https://www.youtube.com/@HistoryHit/videos)
- Bone Witness (4.18K subs, joined 2 Nov 2026): "They Found 1,185 Bodies Still Wearing Their Armour", 783K, 1mo (x33). — [Bone Witness /videos](https://www.youtube.com/@BoneWitness-r6y/videos)
- The Golden History (5.52K subs): "The Secret Behind the Roman Soldier's Incredible Endurance", 444K, 2mo, 8:52 (x247). The channel then posted "I can't do this anymore: Goodbye YouTube" (379K). — [Golden History /videos](https://www.youtube.com/@goldenhistory-n9h/videos)
- Other Roman videos:
  - TimeWarp "The BRUTAL Way Roman Legions Actually Fought": 474K, 3w, 1:34:20.
  - Kings and Generals "Why and How Rome Destroyed Carthage": 356K, 8d.
  - Roman Notebook (4.6K subs) "How Rome Fed 100,000 Soldiers During War": 216K.
  - Sources: [search "roman legion battle"](https://www.youtube.com/results?search_query=roman+legion+battle); [Roman Notebook](https://www.youtube.com/@Roman_Notebook/videos)

**Modern wars and current conflicts**
- Cappy Army (979K subs, median 667K):
  - "Haiti's Gangs Are Already Begging for a Ceasefire": 4.5M, 3w.
  - "The Russian Air Force is Losing Control of the Sky": 2.5M.
  - Source: [Cappy Army /videos](https://www.youtube.com/@ChrisCappy/videos)
- WarFronts (1.49M subs, median 664K):
  - "Ukraine is Taking Back Territory…Fast.": 2.5M, 1mo.
  - Many videos at 1.3M.
  - Source: [WarFronts /videos](https://www.youtube.com/@warographics643/videos)
- Battle Calendar (3.63K subs, joined 16 Nov 2026, 8 videos):
  - "The Six Day War Explained (Day by Day)": 1.6M, 3w, 21:53 (x219).
  - "The ENTIRE Yom Kippur War (Day by Day) in 23 Minutes": 115K, 9d.
  - Source: [Battle Calendar /videos](https://www.youtube.com/@BattleCalendar/videos)
- Historically (1.69M subs): "The Gulf Wars [No AI]", 1.4M, 11d, 27:37. This is below its 2.4M median. — [Historically /videos](https://www.youtube.com/@HeyHistorically/videos)
- Frontline by ITN (752K subs): "Raw Falklands War Combat Footage Never Broadcast (1982) | HD Restoration", 1.2M, 2mo (x7.5). — [Frontline by ITN /videos](https://www.youtube.com/@FrontlinebyITN/videos)

**Benchmark channels that are flat or lagging**
- The Operations Room (1.45M subs, median 557K): only 2 uploads in the window. "German Paratroopers Land Gliders on a Mountain to Rescue Mussolini", 444K, 2w. — [Operations Room /videos](https://www.youtube.com/@TheOperationsRoom/videos)
- Kings and Generals (4.23M subs, median 312K): best is "Largest Land Battle Before WWI Caused the First Russian Revolution", 793K, 1mo. — [K&G /videos](https://www.youtube.com/@KingsandGenerals/videos)
- Simple History (5.12M subs, median 303K):
  - "Gun Tricks that can give you an Advantage in Combat": 1.3M, 2mo, 34:30.
  - "This Gas Mask Has a Rhino Horn": 1.2M, 1mo, 9:12.
  - Source: [Simple History /videos](https://www.youtube.com/@Simplehistory/videos)
- Military History Visualized (787K subs, median 39K): "Aiming at Weak Spots in WW2?", 239K, 13d. — [MHV /videos](https://www.youtube.com/@MilitaryHistoryVisualized/videos)
- Dark Docs (1.21M subs, median 195K):
  - "The Man Who Taught America True Violence": 1.8M, 2mo.
  - "The SS Officer So Dangerous They Made Him a Green Beret": 682K, 3w.
  - Source: [Dark Docs /videos](https://www.youtube.com/@DarkDocs/videos)
- WW2TV (103K subs): median 2.4K, best recent video 8.7K. — [WW2TV /videos](https://www.youtube.com/@WW2TV/videos)
- Historigraph (530K subs): no uploads in the last 60 days (latest is 4mo old). — [Historigraph /videos](https://www.youtube.com/@Historigraph/videos)
- Timeline (5.92M subs, median 54K): its best recent videos are not about war. — [Timeline /videos](https://www.youtube.com/@TimelineChannel/videos)
- Real Stories (6.77M subs, median 21K): mostly crime, not war. — [Real Stories /videos](https://www.youtube.com/@RealStories/videos)
- The History Guy (1.65M subs, median 45K): best recent videos are not about war. — [The History Guy /videos](https://www.youtube.com/@TheHistoryGuyChannel/videos)

### Inferences
- In this sample, Yarnhub's animated "When X clashed with Y" battle videos are in a different league from everyone else (median 2.2M). The ceiling for WW2 air and armour combat stories is an order of magnitude above other formats.
- The Pacific War is the most "hot" WW2 theatre right now:
  - Yarnhub's Doolittle video reached 22M.
  - The War They Filmed's Pearl Harbor and Midway videos reached 1.5M each.
  - IWM "Reason Japan Lost" reached 1.6M.
  - Many small channels are covering Guadalcanal, the Philippine Sea and Japanese perspectives.
  - The Pearl Harbor anniversary (7 Dec) may be inflating this. That is an inference, not tested.
- Non-WW2 eras win mainly through two routes. Big channels' long "full story" documentaries are one. The other is single-battle hooks with a number in the title, such as "30,000 in 17 minutes" or "1,185 bodies".

### Gaps
- No public per-video view history, so views per day can only be estimated from the age label. The two snapshots (9 Dec and 15 Dec) give some growth data; see question 3.
- Fat Electrician, Hoog and Sandy Gin could not be checked: every handle I guessed returned a different channel or a 404. Their recent numbers are missing.
- BBC Timestamp's 11M WW1 video comes from the 9 Dec scan only.

## 2. Which small or new channels (under 1 year old or under 50K subscribers) had breakout war-history videos recently, and with what topic and title?

### Takeaway
There are at least 40 channels under 50K subscribers with a war-history video above 100K views in the window. Many are under 2 months old. The recurring breakout recipes are:
- restored "real colour footage" of a specific battle;
- "lost and found" remains or wrecks decades later;
- "what the enemy thought / found strange about Americans";
- "inside the machine" crew-life and vehicle explainers;
- Nazi "final fate / justice" stories;
- "entire war in N minutes" and day-by-day map explainers;
- military-tradition explainers such as salutes and ranks.

Several of the new channels hit early and then fade, so a single hit is common and staying power is rare.

### Cited findings

All figures are views (channel subscribers, join date or age, outlier ratio) as of 2026-12-15, taken from each channel's `/videos` page.

**Channels under 1 year old**
- Battle Calendar (3.63K subs, joined 16 Nov 2026): "The Six Day War Explained (Day by Day)", 1.6M, 3w, 21:53 (x219). — [link](https://www.youtube.com/@BattleCalendar/videos)
- Verdane (1.4K subs, joined 1 Nov 2026): "How Richard the Lionheart CRUSHED Saladin's 30,000 in Just 17 Minutes | Battle Of Arsuf", 1.5M, 2w, 13:01 (x196). — [link](https://www.youtube.com/@VerdaneYT/videos)
- The War They Filmed (11.5K subs, joined 22 Oct 2026), "| Real Color Footage" Pacific and D-Day series:
  - Midway 1.5M, Pearl Harbor 1.5M, Tarawa 1.3M, D-Day 838K, Iwo Jima 742K, all about 1mo.
  - Later entries decline: Okinawa 311K (3w), Saipan 464K (2w), Guam 146K (2w), Peleliu 139K (12d), Tinian 31K (4d).
  - Source: [link](https://www.youtube.com/@TheWarTheyFilmed/videos)
- The Merciless (16.3K subs, joined 21 Dec 2025, 8 videos):
  - "The Deadliest Booby Traps of the Vietnam War": 1.4M, 49:19.
  - "Vlad the Impaler's Most Brutal Punishments": 1.0M.
  - Source: [link](https://www.youtube.com/@MercilessHistoryOfficial/videos)
- Lived Inside (15.2K subs, joined 1 Oct 2026, median 185K):
  - "The Real Life Inside a T-34 in the Russian Winter": 1.3M.
  - "Three Months Inside a German Tiger Tank": 691K.
  - "One Night Inside a Lancaster Bomber": 317K.
  - "How 5 Men Really Lived Inside a Sherman Tank": 311K.
  - "How 10 Men Really Lived Inside a B-17": 297K.
  - All are about 22 to 24 minutes. Source: [link](https://www.youtube.com/@livedinside/videos)
- The Entire War (11K subs, joined 30 Sep 2026):
  - "The ENTIRE History of the Vietnam War in 17 Minutes": 1.1M (x44).
  - "The Korean War Explained in 17 Minutes": 372K.
  - Source: [link](https://www.youtube.com/@TheEntireWar/videos)
- Archive in Minutes (29.7K subs, joined 30 Sep 2026):
  - "The ENTIRE History of the SS in 16 Minutes": 992K (x30).
  - "...MI6 in 11 Minutes": 334K.
  - "...Soviet Afghan War in 9 Minutes": 326K.
  - "...Beria in 15 Minutes": 310K.
  - "...Nuremberg Trials in 21 Minutes": 279K.
  - Source: [link](https://www.youtube.com/@ArchiveInMinutes/videos)
- VEIN Material (29.1K subs, joined 21 Aug 2026, median 88K), materials science of weapons, 30 to 39 minutes:
  - "How Solid Copper Cuts Through Tank Armor Like Water": 2.9M (x33).
  - "Why Doesn't a 30,000-Pound Bunker Buster Shatter?": 852K.
  - "The Zero Was Made of a Metal America Didn't Have, Until It Captured One": 576K, 9d.
  - "Why Did the Nazis Risk Everything to Ship 65 Tons of Mercury to Japan?": 544K.
  - Source: [link](https://www.youtube.com/@VEIN.Materials/videos)
- Bone Witness (4.18K subs, joined 2 Nov 2026):
  - "They Found 1,185 Bodies Still Wearing Their Armour": 783K (x33).
  - "They Found 129 Roman Soldiers, But Something Was Very Wrong": 155K.
  - Source: [link](https://www.youtube.com/@BoneWitness-r6y/videos)
- Legacy of Steel (2.3K subs, joined 3 Sep 2026, median 1K):
  - "7 Things German Soldiers Found Shocking in Captured American Rations": 688K, 2w (x679).
  - "What Did German WW2 Soldiers Actually Do All Day?": 251K.
  - "Why the Germans Found American Soldiers So Dangerous": 169K, 4d.
  - Source: [link](https://www.youtube.com/@LegacyOfSteeel/videos)
- Hindsight Command (1.72K subs, joined 28 Oct 2026): "11 Things American Soldiers Did That Made No Sense to the Germans", 651K in 3 days, 19:21 (x283). — [link](https://www.youtube.com/@Hindsight_com/videos)
- agandite (3.3K subs, joined 7 Nov 2026), "How every X died / final fate" listicles, 8 to 15 minutes:
  - "The Final Fates of Women Close to Hitler": 529K.
  - "The Final Fate of Every Nazi Hunted by Israel": 453K.
  - "How Every Man Who Tried to Kill Hitler Died": 278K.
  - Source: [link](https://www.youtube.com/@agandite/videos)
- The Other Side of WW2 (4.77K subs, joined 26 Oct 2026), German and Japanese viewpoint:
  - "What German Soldiers Saw on D-Day Morning": 442K.
  - "How Germans Reacted When Hitler Declared War on America": 358K, 48:26.
  - "What Japan's Generals Said When Hiroshima Vanished": 327K.
  - "The Battle of Britain Through German Eyes": 133K, 1d.
  - Source: [link](https://www.youtube.com/@TheOtherSideofWW2-d8y/videos)
- Hidden Warworks (2.9K subs, joined 28 Sep 2026), "What It Was Like to..." crew-position stories:
  - P-39 Airacobra: 484K (x21).
  - F4U Corsair: 241K.
  - D-Day glider: 233K.
  - Source: [link](https://www.youtube.com/@Hidden_Warworks/videos)
- WWII Answered (2.46K subs, joined 24 Oct 2026):
  - "They Asked Hitler's Secretary What He Was Like in Private. She Named One Habit.": 399K, 9d, 12:02 (x114).
  - "American Agents Found Hitler's Sister in 1945...": 300K.
  - Source: [link](https://www.youtube.com/@WWIIAnswered/videos)
- Axis Testimony (1.23K subs, joined 19 Nov 2026):
  - "In 1980, They Asked Two Panzer Generals How to Stop a Soviet Invasion. They Left One Road Open.": 357K, 4d.
  - "They Asked Hitler's Stuka Ace to Judge America's A-10. He Named One Mistake.": 187K.
  - Source: [link](https://www.youtube.com/@AxisTestimony/videos)
- Still Inside Films (1.97K subs, joined 30 Oct 2026):
  - "Workers Dug a Power Line Trench in Germany After 78 Years — An American Soldier Was Still There": 411K (x37).
  - "They Tore Down a Building on Tarawa After 75 Years — 30 Marines Were Still Under It": 221K.
  - Source: [link](https://www.youtube.com/@StillInsideFilms/videos)
- Brought Home (929 subs, joined 22 Nov 2026):
  - "A WWII Pilot Vanished in Germany in 1945. 71 Years Later, They Found Him Under a Tree": 175K, 8:06.
  - "...52 Men Were Still Inside [an Alaskan glacier]": 115K.
  - Source: [link](https://www.youtube.com/@BroughtHome/videos)
- The Real Archive (3.96K subs, joined 9 Nov 2026):
  - "The ENTIRE Story of D-Day in 17 Minutes": 386K.
  - "...Pearl Harbor in 13 Minutes": 272K.
  - "...Guadalcanal in 31 Minutes": 251K, 7d.
  - Source: [link](https://www.youtube.com/@TheRealArchivehq/videos)
- Bankrolled History (6.32K subs, joined 26 Sep 2026), "The Real Reason..." series about Nazi money and escape, about 28 minutes each:
  - "The Real Reason Argentina Welcomed German Men": 766K (x59).
  - "...Germany Got Rich After Losing the War": 448K.
  - "...Mengele Was Never Caught": 426K.
  - Source: [link](https://www.youtube.com/@BankrolledHistory/videos)
- History Miscalculated (4.65K subs, joined 25 Sep 2026):
  - "How Every Country Teaches World War II": 451K.
  - "What Every Army Thought of American Soldiers": 301K.
  - Source: [link](https://www.youtube.com/@HistoryMiscalculated/videos)
- American War Machine (19.5K subs, joined Apr 2026, median 4K):
  - "What British Women REALLY Thought of American Soldiers in WW2": 306K.
  - "5 Moments The British COULDN'T Believe America's Real Contribution to WW2": 245K, 10d.
  - Source: [link](https://www.youtube.com/@AmericanWarMachine2026/videos)
- AWM Cold War (7.19K subs, joined 18 Nov 2026):
  - "When Did the Soviet Generals Realize They Had Lost the Cold War to America?": 259K.
  - "What Soviet Pilots REALLY Thought of American Jets": 232K.
  - Source: [link](https://www.youtube.com/@AWMColdWar2026/videos)
- WW2 Lost Chronicles (4.87K subs, joined 14 Nov 2026):
  - "How Germans Actually Reacted When Hitler Declared War on America": 164K, 55:05.
  - "A German POW Expected to Dig His Own Grave...": 147K.
  - Source: [link](https://www.youtube.com/@WW2LostChronicles1/videos)
- Casual Tactics (6.26K subs, joined Jun 2026), how-it-works explainers of 8 to 9 minutes:
  - "How Military Discharges Actually Work": 626K.
  - "How British Military Ranks Actually Work": 402K.
  - "How Military Ranks Actually Work": 2.5M (9 Dec scan, 1mo).
  - Source: [link](https://www.youtube.com/@CasTact/videos)
- Machines Weapons of History (1.24K subs, joined Oct 2026): "M Gerät: The Legendary Big Bertha of World War I", 258K. — [link](https://www.youtube.com/@MachinesWeaponsofHistory/videos)
- Battle Hypothesis (471 subs, joined 26 Nov 2026): "What If 25 Maus Tanks Defended Berlin?", 247K, 2w (x55). — [link](https://www.youtube.com/@BattleHypothesis/videos)
- The Day It Changed (1.48K subs, joined 22 Oct 2026): "Kamikaze Attacks on Film: The 10 Worst of WW2", 437K, 3w, against a median of 175 views. — [link](https://www.youtube.com/@TheDayItChangedMedia/videos)
- History Unleashed (3.44K subs, joined Oct 2026): "The ENTIRE History Of Adolf Hitler In 18 Minutes", 388K. — [link](https://www.youtube.com/@HistoryUnleashedYoutube/videos)
- History Suitcase (5.12K subs, joined 31 Oct 2026): "Every Major War and How It Ended", 432K, 47:02. — [link](https://www.youtube.com/@HistorySuitcase/videos)
- Mr. WWII (1.19K subs, joined Oct 2026): "Captured German Women Feared the Worst—Then Americans Handed Them THIS!", 368K (x237). — [link](https://www.youtube.com/@MrWWIISHOW/videos)
- Freaky History (2.57K subs, joined 23 Oct 2026):
  - "The 9 Rarest and Most Bizarre Nazi Relics Ever Uncovered": 406K.
  - "10 Terrifying Nazi Discoveries Found Decades After WWII": 214K, 3d.
  - Source: [link](https://www.youtube.com/@FreakyHistoryChannel/videos)
- As Japan Recorded It (4.6K subs, joined 10 Oct 2026): "Why Didn't Japan Invade Hawaii? (Japanese Records)", 185K. — [link](https://www.youtube.com/@AsJapanRecordedIt/videos)
- Purrlock History (100 subs, joined 8 Nov 2026): "Herta Oberheuser walked free, until her victims found her", 217K, 6:13 (x1269). — [link](https://www.youtube.com/@PurrlockHistory/videos)

**Older channels with under 50K subscribers**
- Immersive Past (9.29K subs, joined 2011):
  - "A U-Boat Vanished in 1945...": 1.8M.
  - "Hitler's Last Soldier Hid in America for 40 Years...": 1.5M.
  - "A Submarine Vanished in 1942...": 390K.
  - "USS Yorktown ... What Did a Robot Find in Her Hangar 83 Years Later?": 286K, 10d.
  - Source: [link](https://www.youtube.com/@ImmersivePast/videos)
- Dog Tag Files (1.39K subs, joined Mar 2024): "Why Even a 4-Star General Has to Salute This Soldier", 1.3M, 2w, 10:00 (x839). — [link](https://www.youtube.com/@DogTagFiles/videos)
- Foxhole Files (2.73K subs):
  - "7 Things US Special Forces Found Strange About the British SAS": 637K (x91).
  - "7 Things US Marines Found Strange About Britain's Royal Marines": 392K.
  - Source: [link](https://www.youtube.com/@FoxholeFiles-e1j/videos)
- treadnik (2.15K subs, 3D vehicle explainers of about 10 to 11 minutes):
  - "Why Did This Tiny Tank Carry Six Guns? (3D)": 855K, 13d.
  - "How the Schwerer Gustav Fired a 7-Tonne Shell (3D)": 754K, 2w.
  - Source: [link](https://www.youtube.com/@treadnik/videos)
- Machines of War (14.2K subs), about one "Inside the [tank]" video per day:
  - "Merkava: The Tank Built Around Its Crew": 713K, 4d.
  - "Inside the First Tank: Mark I": 705K.
  - "Inside the Object 279": 529K.
  - "Inside the ZSU-57-2": 467K.
  - Source: [link](https://www.youtube.com/@Machines_of_War/videos)
- History Hangover (17.6K subs, median 8.6K): "The German Soldiers Who Found Their Families Gone 10 Years After World War II Ended", 684K, 2mo (x80). — [link](https://www.youtube.com/@HistoryHangover-yt/videos)
- Walking4History (6.99K subs): "WWII Ended 81 Years Ago. Why Are We Still Burying Its Dead?", 425K, 2w, 9:21 (x77). — [link](https://www.youtube.com/@Walking4History/videos)
- Doodle History (4.59K subs): "8 Things German Soldiers Found Strange About American Soldiers", 349K. — [link](https://www.youtube.com/@DoodleHistoryy/videos)
- Deep War History (3.14K subs):
  - "The Biggest Carrier Battle in History: Philippine Sea 1944": 360K.
  - "Why Japan Lost Guadalcanal": 234K.
  - Source: [link](https://www.youtube.com/@DeepWarHistory/videos)
- Iron Vault (5.83K subs), "They Asked [Galland / Speer / Keitel] ..." series:
  - Galland on the P-51: 245K.
  - Speer: 235K.
  - "What Happened To The Auschwitz Commandant's Children": 216K.
  - Source: [link](https://www.youtube.com/@Ironvault0/videos)
- Captive Reality (1.51K subs), German POWs in America: 223K and 199K. — [link](https://www.youtube.com/@CaptiveRealityWWII/videos)
- vintageplanes (13.1K subs): "German Pilots Were Handed a Captured B-17 — What They Found Inside Shocked Them", 202K, 10d (x300). — [link](https://www.youtube.com/@vintageplanes/videos)
- Burn History (1.7K subs), executions with "*Warning REAL FOOTAGE":
  - "How The Commandant Of Auschwitz Was Executed": 193K in 2 days.
  - "Why Captured German Generals Were Executed": 176K.
  - Source: [link](https://www.youtube.com/@Burnhistory69/videos)
- dave.history (16.7K subs), short explainers of 3 to 8 minutes:
  - "Why Did German Soldiers Have Lines On Their Collars?": 365K, 3:31.
  - "Why Did The Kettenkrad Have Tracks And A Wheel?": 201K.
  - Source: [link](https://www.youtube.com/@dave.history/videos)

**Mid-size comparison (50K to 200K subscribers)**
- Pure WW2 (81.6K subs): D-Day Ep 1, 1.2M (x49). — [link](https://www.youtube.com/@PureWW2/videos)
- History Inside (101K subs): "Why So Many German Soldiers Joined the French Foreign Legion After WW2", 504K (x10.6). — [link](https://www.youtube.com/@HistoryInsideWW2/videos)
- WarshipDesigns (90.8K subs, median 250K):
  - "The German Navy's Zeppelin War": 587K.
  - "Warships Destroyed by Sheer Incompetence": 555K.
  - Many titles tagged "(No AI)".
  - Source: [link](https://www.youtube.com/@WarshipDesigns/videos)

### Inferences
- Breakouts on new channels often come within the first 10 to 20 uploads (Battle Calendar has 8 videos; Verdane has 10). But the series often decays: The War They Filmed fell from 1.5M to 31K per video within 5 weeks. A hit topic does not guarantee the follow-ups.
- "Number + concrete object + time gap" titles recur across lost-and-found channels (Immersive Past, Still Inside Films, Brought Home, Bone Witness), for example "...Found 46 Years Later", "After 78 Years — ... Was Still There" and "1,185 Bodies".
- "They Asked [German or Japanese figure]..." is a new micro-format. Iron Vault, WWII Answered, Axis Testimony and History's Back Pages all launched variants in October and November 2026, each with 150K to 400K hits.

### Gaps
- No reliable public data on retention or revenue for these channels.
- Subscriber growth is known only for the channels also in the 9 Dec file. Examples:
  - American War Machine: 9.01K to 19.5K.
  - WW2 Lost Chronicles: 3.14K to 4.87K.
  - AWM Cold War: 6.74K to 7.19K.
  - Source: [`War lane study December 2026/chans.json`](file:///home/user/yt-research-pro/research_notes/War%20lane%20study%20December%202026/chans.json) vs the live pages.
- Whether a channel is AI-voiced or faceless was not verified (watch pages were not opened).

## 3. Which topics are being covered by several channels at once right now (demand signal), and which seem saturated?

### Takeaway
The strongest multi-channel demand with healthy medians is:
- WW2 machines and crew life ("Inside the X", 3D, materials and weapons science);
- the Pacific War (Pearl Harbor, Doolittle, Midway, the island battles);
- WWII remains and wrecks found decades later;
- Nazi "fate and justice" stories.

The most cloned and saturated formats are:
- "What German or Soviet soldiers REALLY thought of / found strange about Americans";
- "ENTIRE history of X in N minutes".

Both have many channels, a low median and a few huge winners. Several identical titles appeared on two or more channels within weeks.

### Cited findings

**Tag counts.** Regex tags on 1,798 recent war uploads from 133 channels in my 15 Dec sample (my own computation from the channel pages listed above, raw file `live_channels_2026-12-15.json`):

| Tag | Videos | Channels | Median views | Videos ≥250K |
|---|---|---|---|---|
| Machines, weapons, "inside the X" | 240 | 70 | 42.5K | 46 |
| Nazi fates, justice, war crimes | 165 | 71 | 37K | 30 |
| Eastern Front and Soviet | 160 | 61 | 26K | 37 |
| Pacific theatre | 234 | 54 | 9.5K | 25 |
| Enemy-perception titles ("thought / found strange / couldn't believe / reacted") | 121 | 36 | 16K | 14 |
| "Entire history / in N minutes" | 79 | 18 | 16K | 8 |
| Found or discovered remains | 87 | 29 | 37K | 15 |
| Real or colour archival footage | 120 | 21 | 34K | 22 |
| Modern conflicts (Ukraine, Iran, Haiti etc) | 45 | 21 | 81K | 18 |
| WW1 | 41 | 22 | 119K | 9 |
| Ancient and medieval | 40 | 16 | 84.5K | 9 |
| Napoleonic and 18th to 19th century | 26 | 10 | 44K | 4 |
| Vietnam | 24 | 17 | 21.5K | 6 |
| Korea | 20 | 17 | 61K | 7 |

**The same story on several channels at once**
- **"How Germans reacted when Hitler declared war on America":**
  - The Other Side of WW2: 358K, 2w, 48:26.
  - WW2 Lost Chronicles: 164K, 55:05 (it was 120K on 9 Dec).
  - Sources: [Other Side of WW2](https://www.youtube.com/@TheOtherSideofWW2-d8y/videos); [WW2 Lost Chronicles](https://www.youtube.com/@WW2LostChronicles1/videos)
- **"What Germans Really Thought When the First Americans Walked In":**
  - Warnoctis: 162K (it was 105K on 9 Dec).
  - TheWWIIHistoryRoom: 26K on 9 Dec. That channel no longer resolves on 15 Dec.
  - Sources: [Warnoctis](https://www.youtube.com/@Warnoctis/videos); `War lane study December 2026/chans.json`
- **Mengele:**
  - Atrium "The Manhunt for Josef Mengele": 2.5M.
  - Bankrolled History "The Real Reason Mengele Was Never Caught": 426K.
  - Sources: [Atrium](https://www.youtube.com/@AtriumExplores/videos); [Bankrolled](https://www.youtube.com/@BankrolledHistory/videos)
- **Herta Oberheuser:**
  - Purrlock History: 217K, 6:13.
  - WW2 Lost Chronicles: 25K, 1:12:55 (9 Dec).
  - The search for "war crimes trial nazi" shows the same title on both. — [search "war crimes trial nazi"](https://www.youtube.com/results?search_query=war+crimes+trial+nazi)
- **Bismarck's final hours:**
  - War Stories: 1.0M.
  - History Hit "Bismarck: Secret Files": 478K.
  - Timeline "Bismarck's Final 24 Hours": 475K (9 Dec scan).
  - Hidden Warworks "Catalina Hunting the Bismarck": 176K.
  - Sources: [War Stories](https://www.youtube.com/@WarStoriesChannel/videos); [History Hit](https://www.youtube.com/@HistoryHit/videos); [Hidden Warworks](https://www.youtube.com/@Hidden_Warworks/videos)
- **Pearl Harbor and the Doolittle Raid, December cluster:**
  - Yarnhub Doolittle: 22M.
  - The War They Filmed Pearl Harbor: 1.5M.
  - The Real Archive Pearl Harbor in 13 min: 272K.
  - War Stories "Minute By Minute: ... Pearl Harbor": 280K, 8d.
  - WarshipDesigns "Inside the Japanese Plan for Pearl Harbor (No AI)": 112K, 7d.
  - Lived Inside "How B-25 Crews Really Lived the Doolittle Raid": 224K.
  - As Japan Recorded It "Why Couldn't Japan Stop the Doolittle Raid?": 119K.
  - Sources: channel pages above.
- **Guadalcanal:**
  - The Real Archive: 251K.
  - Deep War History: 234K.
  - BattleGuide Goettge Patrol: 911K.
  - Sources: [Real Archive](https://www.youtube.com/@TheRealArchivehq/videos); [Deep War History](https://www.youtube.com/@DeepWarHistory/videos); [BattleGuide](https://www.youtube.com/@BattleGuideVT/videos)
- **German vs American rations:**
  - Tasting History Wehrmacht: 2.0M.
  - Legacy of Steel: 688K, plus the reverse angle at 106K.
  - WW2 Uncover Truth (506 subs): 369K.
  - Sources: [Tasting History](https://www.youtube.com/@TastingHistory/videos); [Legacy of Steel](https://www.youtube.com/@LegacyOfSteeel/videos); [WW2 Uncover Truth](https://www.youtube.com/@WW2UncoverTruthReal/videos)
- **"Final reckoning" for Nazi collaborators and SS:** World History ran a whole series. Examples:
  - Dutch 714K, Gestapo chief 693K, Norway 538K (9 Dec), Malmedy 1.1M.
  - Source: [World History](https://www.youtube.com/@WorldHistoryVideos/videos)
- **Tank interiors:** daily output on Machines of War (22 uploads in about 4 weeks), plus treadnik (3D), Lived Inside, The Chieftain's Hatch ("BA-10M" 292K) and Military History Visualized. — [Machines of War](https://www.youtube.com/@Machines_of_War/videos); [Chieftain's Hatch](https://www.youtube.com/@TheChieftainsHatch/videos)

**Saturation and fade signals in the "what X really thought of Americans" lane (6-day change, 9 Dec to 15 Dec)**
- AWM Cold War's top video: 259K to 259K, zero growth.
- History Miscalculated: 450K to 451K.
- The Cold War Desk with Thomas: top video 28K to 30K.
- WinOrWalkUS: its two top videos from 9 Dec (111K and 80K) are no longer in the channel's latest-30 list.
- Warnoctis: listed 12 videos on 9 Dec and shows only 3 on 15 Dec.
- Sources: [AWM Cold War](https://www.youtube.com/@AWMColdWar2026/videos); [History Miscalculated](https://www.youtube.com/@HistoryMiscalculated/videos); [WinOrWalkUS](https://www.youtube.com/@WinOrWalkUS/videos); [Warnoctis](https://www.youtube.com/@Warnoctis/videos); 9 Dec values from `War lane study December 2026/chans.json`
- Counter-example in the same lane, still growing:
  - American War Machine "5 Moments The British COULDN'T Believe...": 125K to 245K in 6 days.
  - Subscribers: 9.01K to 19.5K.
  - Source: [American War Machine](https://www.youtube.com/@AmericanWarMachine2026/videos)

**Platform context (web search snippets only; pages not fetchable here)**
- YouTube is cracking down on "inauthentic" or mass-produced AI content. A search summary reports that in January 2026 YouTube terminated or wiped 16 channels with 35M combined subscribers. — [TheNextWeb, June 2026](https://thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage) (snippet only)
- AI-generated "boring history" sleep videos are flooding recommendations. — [404 Media](https://www.404media.co/ai-generated-boring-history-videos-are-flooding-youtube-and-drowning-out-real-history/)
- AI-generated channels farmed nearly two billion views from war coverage. — [DFRLab, March 2026](https://dfrlab.org/2026/03/23/ai-generated-youtube-channels-co-opt-war-coverage-to-farm-nearly-two-billion-views/) (snippet only)

### Inferences
- The best demand-to-supply ratio is in topics with a high median and a moderate channel count:
  - WW1: median 119K over 22 channels.
  - Ancient and medieval battle hooks: median 84.5K.
  - Modern conflicts: median 81K.
  - Machines and weapons: median 42.5K over 70 channels, but 46 videos at 250K or more.
  - Lost and found remains: median 37K, 15 videos at 250K or more.
- The Pacific theatre and "enemy perception" titles have many channels but low medians (9.5K and 16K). Supply has outrun demand there. Only distinctive packaging breaks out, such as real colour footage or a specific object or ration.
- Several identical titles appearing within days suggests template-following among new faceless channels. The deletions and missing videos on Warnoctis, TheWWIIHistoryRoom and WinOrWalkUS fit either channel self-deletion or enforcement; the cause is unknown.

### Gaps
- My topic tags are keyword-based and overlap. One video can count in several tags.
- No external keyword-volume data was found for late 2026. The vidIQ trending page I found was last updated August 2026. — [vidIQ trending](https://vidiq.com/youtube-trending/)
- The cause of the vanished videos (owner deletion, copyright, or enforcement) cannot be told from public pages.

## 4. What lengths (minutes) do the winning videos have?

### Takeaway
Winners cluster at 10 to 30 minutes, with a median of about 22 to 24 minutes. Small-channel outliers are slightly shorter (median about 20 minutes). Very long (70+ minute) videos win almost only on established channels, as "full documentaries". Under-10-minute videos win mainly for explainers on how ranks or gear work.

### Cited findings

Length buckets from my 15 Dec channel-page sample (`live_channels_2026-12-15.json`):

| Group | Videos | Median length | <10 min | 10–20 | 20–30 | 30–45 | 45–70 | 70+ |
|---|---|---|---|---|---|---|---|---|
| All recent war uploads | 1,798 | 22.6 min | 128 | 606 | 470 | 332 | 189 | 73 |
| Videos ≥250K views | 299 | 22.1 min | 30 | 98 | 74 | 53 | 31 | 13 |
| Videos ≥1M views | 54 | 24.4 min | 2 | 15 | 18 | 11 | 4 | 4 |
| Outliers on channels <200K subs (≥5x median, ≥100K views) | 165 | 19.6 min | 16 | 68 | 47 | 21 | 13 | 0 |

Typical lengths by format:
- Yarnhub animated battles: 16 to 20 minutes. — [Yarnhub](https://www.youtube.com/@Yarnhub/videos)
- "Entire war in N minutes": 9 to 31 minutes. — [Archive in Minutes](https://www.youtube.com/@ArchiveInMinutes/videos); [Real Archive](https://www.youtube.com/@TheRealArchivehq/videos)
- Machines of War tank interiors: 5 to 17 minutes. treadnik 3D: 10 to 11 minutes. VEIN Material: 30 to 39 minutes. — [Machines of War](https://www.youtube.com/@Machines_of_War/videos); [VEIN](https://www.youtube.com/@VEIN.Materials/videos)
- The War They Filmed real-colour footage: 27 to 34 minutes. Pure WW2 episodes: 45 to 51 minutes. — [TWTF](https://www.youtube.com/@TheWarTheyFilmed/videos); [Pure WW2](https://www.youtube.com/@PureWW2/videos)
- Long full documentaries that won:
  - Epic History "Road to WW2": 2:01:50, 1.2M.
  - World at War "Full Story of the Vietnam War": 2:07:48, 1.6M.
  - Real Time History Soviet-Afghan War: 1:33:27, 2.0M.
  - Yesterday "Why WW2 Still Terrifies Historians": 1:46:37, 1.2M.
  - The Great War "1915": 2:55:13, 504K.
  - Kings and Generals "American Civil War: The Complete Story": 8:49:56, 378K (search page).
  - Sources: channel pages above; [search "civil war battle"](https://www.youtube.com/results?search_query=civil+war+battle)
- Short winners:
  - Mark Felton "Last Battle of WWII - February 1946!": 7:43, 1.2M.
  - Casual Tactics rank explainers: 8 to 9 minutes, 400K to 2.5M.
  - Dog Tag Files salute: 10:00, 1.3M.
  - dave.history collar lines: 3:31, 365K.
  - Sources: [Mark Felton](https://www.youtube.com/@MarkFeltonProductions/videos); [CasTact](https://www.youtube.com/@CasTact/videos); [Dog Tag Files](https://www.youtube.com/@DogTagFiles/videos); [dave.history](https://www.youtube.com/@dave.history/videos)

### Inferences
- For a small channel, 15 to 30 minutes is the evidence-backed range. 45+ minute "episode" documentaries can work (Pure WW2, The Merciless at 49 minutes, WW2 Lost Chronicles at 51 to 55 minutes), but they are a minority of the outliers. None of the small-channel outliers in this sample is longer than 70 minutes.

### Gaps
- No watch-time or retention data, so it is unknown whether longer winners earn more watch hours per view.

## 5. Visible growth of sub-genres: first-hand accounts, the enemy's side, war crimes, last stands, survival, weapons and vehicles, maps and animated battles, sleep and long-form history, Shorts

### Takeaway
Clearly growing: weapons and vehicles (especially "inside the machine", 3D and materials science), the enemy's side and testimony framing, Nazi war-crimes and justice stories, and restored colour or archival footage. Animated battles stay at the top through Yarnhub, while some older animated or map channels publish less often. "History for sleep" war content shows weak current numbers. Shorts show little visible traction for war channels. "Last stand" and "first-hand account" as literal search labels returned almost nothing in history this month, but the underlying stories win under other titles. A visible "No AI" title tag has spread among established documentary channels.

### Cited findings

**Weapons and vehicles (growing).** Examples:
- VEIN Material: 2.9M.
- Machines of War: 713K.
- treadnik: 855K.
- Lived Inside: 1.3M.
- Simple History "Gun Tricks": 1.3M.
- Forgotten Weapons "Japan's Cold War Battle Rifle: Howa Type 64": 834K.
- Dark Skies Cold War jets: 459K to 492K.
- Sources: [Forgotten Weapons](https://www.youtube.com/@ForgottenWeapons/videos); [Dark Skies](https://www.youtube.com/@DarkDocsSkies/videos); other channel pages above.
- A month-filtered "tank documentary" search is led by Yarnhub (9.5M), VEIN (2.9M) and Lived Inside (691K). — [search "tank documentary"](https://www.youtube.com/results?search_query=tank+documentary)

**From the enemy's side (growing but crowded).** Channels: The Other Side of WW2 (442K, 358K, 327K), As Japan Recorded It, Axis Testimony, Iron Vault and Shadows of Conflicts:
- "A German Panzer Division Marched Into the Largest Soviet Airborne Drop of the War": 168K, 52:26.
- "We Were the Last Men on the East Bank | The Frozen Hell of Nikopol, 1944": 142K, 58:46.
- Sources: [Shadows of Conflicts](https://www.youtube.com/@ShadowsofConflicts/videos); others above.
- The "japanese soldiers ww2" month search shows 5 or more Japanese-perspective titles at 165K to 328K. — [search "japanese soldiers ww2"](https://www.youtube.com/results?search_query=japanese+soldiers+ww2)

**First-hand accounts.** The literal query "soldier first hand account" (this month, by views) peaks at 41K. The second result was War Stories "Everything Pearl Harbor Survivors Experienced... Rare Firsthand" at 25K. — [search](https://www.youtube.com/results?search_query=soldier+first+hand+account). Testimony works when framed as "They Asked [named figure]... He/She Named One X" (Iron Vault, WWII Answered, Axis Testimony: 187K to 399K).

**War crimes and justice (strong, crowded).**
- World at War "Das Reich's Darkest Crimes ... (UNCENSORED)": 1.5M.
- Atrium Mengele: 2.5M.
- World History "Final Reckoning" series: 500K to 1.1M.
- Burn History "*Warning REAL FOOTAGE" executions: 113K to 193K on a 1.7K-sub channel.
- Past Fortress "When the Nazi from Schindler's List Was Hanged": 159K.
- Sources: [search "war crimes trial nazi"](https://www.youtube.com/results?search_query=war+crimes+trial+nazi); channel pages above.

**Last stands.** The "last stand" month search returned no history videos in its top 12 (games, MrBeast, trailers). — [search "last stand"](https://www.youtube.com/results?search_query=last+stand). Last-stand stories do win under other titles:
- BattleGuide "Only Three Survived: The True Story of the Goettge Patrol": 911K.
- Mark Felton "Last Battle of WWII - February 1946!": 1.2M.
- Sources: [BattleGuide](https://www.youtube.com/@BattleGuideVT/videos); [Mark Felton](https://www.youtube.com/@MarkFeltonProductions/videos)

**Survival and daily-life hardship (growing).**
- Lived Inside "The Real Life Inside a T-34 in the Russian Winter": 1.3M.
- Behind the Rifle (891 subs) "7 Reasons Why German Soldiers Slept Outdoors on Freezing Nights": 113K.
- Warm Inside History (2.48K subs) "How 8 Men Ate, Slept & Survived at −72°F Inside a Soviet Snow Cruiser": 1.6M, 3w (9 Dec scan).
- Sources: [Lived Inside](https://www.youtube.com/@livedinside/videos); [Behind the Rifle](https://www.youtube.com/@BehindtheRifle/videos); `History and documentary scan December 2026/channels.json`

**Maps and animated battles.**
- Yarnhub dominates (6.5M to 22M).
- The Operations Room is posting less often (2 uploads in 60 days, 444K and 473K, below its 557K median).
- Eastory: 1 upload (410K).
- Kings and Generals' median is 312K on 4.23M subscribers.
- New map formats work: Battle Calendar "Day by Day" at 1.6M, and History Analyzed Like Chess (3.82K subs) "Napoleon's Invasion of Russia, Analyzed Like Chess" at 145K in 4:33.
- Sources: [Operations Room](https://www.youtube.com/@TheOperationsRoom/videos); [Eastory](https://www.youtube.com/@eastory/videos); [History Analyzed Like Chess](https://www.youtube.com/@HistoryAnalyzedLikeChess/videos)

**Sleep and long-form history.** The "history for sleep war" month search found these war-relevant results:
- Behind the Rifle (64K): not a sleep video.
- "What Life Was Like for a German Prisoner of War in America | War History for Sleep": 8.8K.
- "Soviet Union: The Rise and Fall of a Superpower | History For Sleep": 4.1K.
- Source: [search "history for sleep war"](https://www.youtube.com/results?search_query=history+for+sleep+war)
- Long-form "full documentary" is strong on big channels (see question 4).

**Shorts (weak evidence of traction).**
- In the 9 Dec Shorts check of 540 young channels:
  - The War They Filmed: 35 Shorts totalling about 174K views, against about 6.5M long-form views.
  - Warm Inside History: 42 Shorts, 7.4K views, against 1.97M long-form.
  - The fast-growing war channels (AWM Cold War, WW2 Lost Chronicles, WWII Answered, Warnoctis, The Real Archive) had 0 Shorts.
  - Source: [`research_notes/shorts_check.json`](file:///home/user/yt-research-pro/research_notes/shorts_check.json)
- On 15 Dec, The War They Filmed's Shorts tab showed Shorts at 97 to 573 views. — [TWTF /shorts](https://www.youtube.com/@TheWarTheyFilmed/shorts)

**"No AI" title tag (new).** Seen on:
- BattleGuide: "(No AI Documentary)" on its 0.4M to 1.2M videos.
- WarshipDesigns: "(No AI)".
- Historically: "The Gulf Wars [No AI]", 1.4M.
- Serious History: "[NO AI]", 1.3M.
- BlueJay: "How to Survive the Civil War: Union Edition [NO AI]", 1.25M (search).
- Sources: [BattleGuide](https://www.youtube.com/@BattleGuideVT/videos); [WarshipDesigns](https://www.youtube.com/@WarshipDesigns/videos); [Historically](https://www.youtube.com/@HeyHistorically/videos); [Serious History](https://www.youtube.com/@SeriousHistory/videos); [search "civil war battle"](https://www.youtube.com/results?search_query=civil+war+battle)
- A web search found no article describing this as a named trend. — [404 Media on AI history videos](https://www.404media.co/ai-generated-boring-history-videos-are-flooding-youtube-and-drowning-out-real-history/)

**"Real colour / restored footage" (growing).**
- The War They Filmed: 1.5M.
- DroneScapes (603K subs) restored WWII colour compilations: 566K to 875K (search pages).
- Live Fire Film (438 subs) "The Fighter Pilots Who Filmed Normandy Through Their Gun Sights": 129K.
- Infinite Chapter Saga (467 subs) "Rare Color Footage Filmed From a B-17 Cockpit": 159K.
- Frontline by ITN raw Falklands footage: 1.2M.
- Sources: [DroneScapes](https://www.youtube.com/@Dronescapes/videos); [Live Fire Film](https://www.youtube.com/@LiveFireFilm/videos); [Infinite Chapter Saga](https://www.youtube.com/@InfiniteChapterSaga/videos)

### Inferences
- The sub-genres growing fastest on small channels are concrete, sensory ones: what was inside, what they ate, how they slept, what was found. Abstract strategic analysis grows less.
- Shorts do not appear to be the growth engine in this niche. The new winners are long-form-only.
- "No AI" tagging by established channels suggests audiences, or at least creators, now treat human-made provenance as a selling point. This could disadvantage obviously synthetic faceless channels. It is an inference; there is no data on whether the tag itself raises CTR.

### Gaps
- The Shorts tab could not be parsed reliably for most channels. Shorts conclusions rest mainly on the 9 Dec check.
- The sleep-history conclusion rests on a single month-filtered search and may miss sleep channels that rank poorly in search but do well in browse.
- AI and faceless status was not verified for any channel. Enforcement events were confirmed only through search-result snippets, because thenextweb.com and dfrlab.org are outside the allowlist.
