# Niche scan, December 6, 2026

> Correction, December 8: a fairer second check found that the pick below does not hold up and that this report's view of the niche was too optimistic, because it only looked at most-viewed videos. See `Verification of the niche pick December 2026.md`.

This round measured YouTube directly instead of reading articles about it. The question was the one that sank the last niche: where are brand-new, small channels getting views right now?

## How it was measured

- 276 searches across about 95 niches, most-viewed uploads of the last month and the last week (`tools/niche_scan.py`).
- For every channel behind a video with 20,000 or more views, the subscriber count and join date were read from its About page: 1,953 channels.
- A channel counts as new if it joined YouTube in the last 180 days. Only videos of 5 minutes or longer with English titles were counted.
- The leading niches were then checked channel by channel (`tools/yt_channel.py`, `tools/focus.py`) to see whether every video gets views or only one.

Raw data: `research_notes/Niche scan December 2026/scan.json`.

## Pick: "Every X Explained" about everyday things

Videos of 9 to 14 minutes that explain every version of something ordinary people see and wonder about: wire colours, passport colours, beach warning flags, flame colours, house styles.

A focused search for this title format found 46 channels under 180 days old with a long video over 20,000 views. The clearest cases:

| Channel | Age | Subscribers | Videos checked | What they did |
|---|---|---|---|---|
| Field Manual | 62 days | 12,100 | 12 | 4.43M total views. Five videos between 287K and 879K (wire colours, beach flags, passport colours, credit card colours, awareness ribbons); the weakest got 3,100 |
| HomeDiscover | 35 days | 6,710 | 5 | 1.40M total views. Every video over 37K; two over 570K (house styles, interior design styles) |
| HUEKEY | 15 days | 2,340 | 9 | Flame colours 647K, outlet colours 99K, streetlight colours 67K; the rest under 13K |
| Knowledge it is | 27 days | 542 | 9 | Police car colours 123K, flashing patterns 58K; the rest under 10K |
| Walt's Field Notes | 19 days | 214 | 4 | Tornado types: 25K, 28K, 38K |
| Difference Dept | 22 days | 423 | 12 | Weather radar colours 75K, hospital alarms 22K; the rest under 4K |

What the numbers say:

- About 3 subscribers per 1,000 views (Field Manual 2.7, HUEKEY about 2.8, HomeDiscover 4.8). So 1,000 subscribers needs roughly 350,000 views, and at that point the 4,000 watch hours are already covered several times over.
- Most videos do not take off. Of 130 recent videos with this title format, 25% passed 20,000 views and 13% passed 100,000. That sample comes from search results, which favour popular videos, so the real share is lower.
- Topic choice decides it. Everyday things with a hidden meaning win. Narrow lists lose: a channel doing police ranks city by city has 11 of 12 videos under 3,000 views.

## The other candidates

Scores are my judgement out of 10, with speed and monetization safety counted twice.

| Niche | Speed | Safe to monetize | Light work | No expert knowledge | Not crowded | Lasting | Score |
|---|---|---|---|---|---|---|---|
| Every X Explained, everyday things | 8 | 6 | 8 | 8 | 5 | 7 | 7.0 |
| True survival stories | 6 | 7 | 5 | 7 | 6 | 8 | 6.5 |
| How-it-works engineering | 7 | 7 | 4 | 4 | 7 | 8 | 6.4 |
| Phone tips for older viewers | 5 | 8 | 6 | 6 | 4 | 8 | 6.3 |
| HFY science-fiction stories | 7 | 3 | 5 | 8 | 4 | 5 | 5.3 |
| Deep-ocean and prehistoric animals | 5 | 5 | 3 | 6 | 4 | 6 | 4.9 |

- True survival stories: True Survival Stories (57 days, 11,200 subscribers) has one video at 2.0M, but most of its others are under 4,000. The Long Wait (40 days, 1,060 subscribers) has 3 of 7 videos over 70K. Videos are 20 minutes and need many pictures each.
- How-it-works engineering: Trestle is 14 days old with 5,340 subscribers and a 1.01M-view video. It needs accurate moving diagrams of machines, which is the heaviest production on this list.
- Phone tips for older viewers: Porchswing Tech for Seniors (53 days, 26,600 subscribers, about 19 subscribers per 1,000 views) is the best single channel found. But it is the only new channel winning there; the rest of the views go to large, old channels.
- HFY stories: 17 new channels with views, but these are long AI-written, AI-voiced stories, the type most exposed to YouTube's "inauthentic content" refusals.
- Deep-ocean and prehistoric animals: 15 new channels, but under 2.5 subscribers per 1,000 views and most videos get under 5,000 views.

## Not checked

- What the winning videos look like. The network here allows YouTube pages but not its image host, so no thumbnails or frames were viewed.
- Whether any of these channels has been approved for monetization yet.
- How long viewers stay on each video. Watch hours above assume about a third of a 10-minute video.
- Channels that tried this format and got nothing are mostly invisible to search, so the picture leans toward winners.
