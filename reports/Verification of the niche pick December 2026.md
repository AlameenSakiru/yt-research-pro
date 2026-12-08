# Verification of the niche pick, December 8, 2026

The first scan (December 6) recommended "Every X Explained" videos. This second round tested that pick with a fairer method. The result: the pick does not hold up, and the first scan's odds were far too optimistic.

## What was wrong with the first scan

The first scan read the most-viewed videos for each search. That only shows winners. A channel that posted ten videos and got 40 views each never appears, so the niche looked easier than it is.

## The fairer method

- Read the newest uploads for each search phrase instead of the most-viewed (`tools/verify_format.py`, `tools/base_rate.py`). A video with 8 views appears next to one with 800,000.
- Open every channel behind those videos and read its age, subscribers and latest uploads.
- Keep only channels really built on the niche: three or more matching long videos, making up at least half of their recent uploads.
- Count how many reached 1,000 subscribers at each channel age.

About 1,900 channels were read. Raw data: `research_notes/Format verification December 2026/`.

## Result 1: almost nobody gets there in the first month

Share of channels that have reached 1,000 subscribers:

| Niche | Under 30 days old | 14 to 90 days old | 90 days to a year |
|---|---|---|---|
| Every X Explained | 1 of 62 | 8 of 110 (7%) | 27% of 62 |
| Nostalgia for older viewers | 2 of 32 | 9 of 68 (13%) | 38% of 31 |
| Slow English stories | 0 of 10 | 4 of 22 (18%) | 52% of 19 |
| True survival stories | 0 of 10 | 3 of 18 (17%) | 33% of 9 |

- Across the four niches, 3 of 114 channels under 30 days old have 1,000 subscribers. That is under 3%.
- The typical new channel in "Every X Explained" has 7 subscribers after its first month, and its typical video gets 75 views.
- The figures for older channels lean high, because channels that gave up stop uploading and drop out of the sample.
- The samples for English stories and survival stories are small, so their percentages are rough.
- Phone tips for older viewers, science-fiction stories, "never want to meet" animal videos and engineering explainers gave too few channels to judge. Among "never want to meet" channels under 90 days old, 0 of 16 had 1,000 subscribers.

## Result 2: "Every X Explained" is the weakest of the four

- It has the lowest success rate at every channel age.
- It is the most crowded: 128 channels under 90 days old in the sample, against 80 for nostalgia and 25 for English stories.
- Losing channels look the same as winning ones. Their thumbnails and frames use the same labelled-grid style, and they still get about 100 views a video. Good production is not what separates them.
- Three of the winners named in the first report (Field Manual, HUEKEY, Knowledge it is) share the same on-screen layout, and two share an identical picture. They may be one operator, which would make the "many new channels are winning" evidence thinner than it looked.

## Result 3: what the winners have in common

From channels 14 to 90 days old:

- Very few videos is a losing position. Channels with under 6 videos: 0 of 25 across Every X and nostalgia reached 1,000 subscribers.
- Flooding does not help either. Nostalgia channels with 40 or more videos: 0 of 10. English-story channels posting 2 or more a day: 0 of 4.
- The best band is 15 to 39 videos at about one every two days. In nostalgia, 25% of those channels reached 1,000 subscribers.
- Longer videos do better in nostalgia: 23% of channels with videos over 20 minutes reached 1,000 subscribers, against 5% for 9 to 12 minutes.
- A named audience beats a general one. Nostalgia channels that name no country: 3 of 36. Channels about one trade (1970s builders, police): 2 of 3. These are small numbers.

## Nostalgia for older viewers, the strongest candidate on this evidence

Videos of 20 to 40 minutes built on "what life was like" lists for people who grew up in the 1950s to 1970s.

| Channel | Age | Subscribers | Total views | Typical video |
|---|---|---|---|---|
| Lost American TV Nights | 69 days | 4,750 | 974,000 | 14,000 |
| Britain's Forgotten Footprints | 42 days | 4,360 | 1,480,000 | 44,000 |
| Lost American Christmas | 51 days | 3,730 | 1,182,000 | 54,000 |
| Canada Rewind | 66 days | 3,540 | 734,000 | 3,300 |
| Old Grafters | 21 days | 1,570 | 701,000 | 69,000 |
| Way Back Stories (Singapore) | 38 days | 1,440 | 501,000 | 4,400 |
| Ray Hartigan (Australia) | 14 days | 1,240 | 125,000 | 1,750 |

- Subscribers per 1,000 views: about 3 to 5.
- What the videos look like: thumbnails are AI-made photo-style scenes with a bold caption. Inside, they mix AI-made pictures with real old photographs.
- Risks: some use real photographs and TV stills that they probably do not own. One uses an AI-made old man as a fake presenter. AI pictures presented as memories, an AI voice and repeated title patterns are the profile YouTube's "inauthentic content" rule is aimed at.
- Part of the current views is Christmas-driven.
- The viewers lived through the period, so wrong details get noticed.

## Still not known

- Whether any of these channels has been approved for monetization. Video pages could not be read.
- How long viewers stay on each video.
- Whether nostalgia about a country with no such channels yet would find viewers. A quick check for Nigeria found almost no videos and almost no views, which could mean an open gap or no demand.
