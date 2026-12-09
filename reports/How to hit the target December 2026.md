# How to hit the target, 9 December 2026

**Target:** 1,000 subscribers and 4,000 public watch hours, as fast as possible.

**Short answer:** the target is really about 240,000 views, and those views come from one to three hit videos that almost always arrive within a channel's first five uploads. So the plan is to launch with five strong videos, read the result, and then either press on or switch. Uploading more of something that is not working does not rescue a channel.

## What was measured

- 7,514 channels from both scans (55 general niches and 42 history sub-niches) that have a join date and at least three long videos.
- 1,911 of them are 14 to 59 days old with their whole upload history visible. 180 of those have 1,000 or more subscribers ("winners"); 1,731 do not.
- 133,783 video titles for the copied-idea test, and the Shorts tabs of 540 channels.

## 1. The target in numbers

| Question | Answer from the winners |
|---|---|
| Views needed for 1,000 subscribers | About 240,000 (4.2 subscribers per 1,000 views; the same for story and history channels) |
| Long videos they had uploaded | 15 (most between 10 and 20) |
| Uploads per week | About 3 (most between 2 and 4) |
| Usual video length | 16 minutes (most between 10 and 27) |
| Best video | 237,000 views |
| Share of all views from the best video | 42% |
| Share from the best three videos | 76% |

The channels that did not make it had a best video of 246 views and a typical video of 36.

## 2. Watch hours take care of themselves, and the February change matters little

From 1 February 2027 YouTube raises the watch-hour requirement from 4,000 to 8,000. The subscriber requirement stays at 1,000.

Estimated watch hours of the 180 winners, from their views and video lengths:

| If viewers watch on average… | Past 4,000 hours | Past 8,000 hours |
|---|---|---|
| 30% of each video | 168 of 180 | 159 of 180 |
| 15% of each video (pessimistic) | 159 of 180 | 147 of 180 |

So a channel that reaches 1,000 subscribers with long videos has nearly always passed 8,000 hours already. Subscribers are the real hurdle, and missing 31 January costs much less than feared. How long viewers actually watch is not public, which is why two assumptions are shown.

## 3. Winners hit early

Which upload was a winner's first video to pass 10,000 views:

| Video number | Winners |
|---|---|
| Video 1 | 92 of 180 (51%) |
| Video 2 or 3 | 42 (23%) |
| Video 4 to 6 | 24 (13%) |
| Video 7 or later | 10 (6%) |
| Never (grew without a 10,000-view video) | 12 (7%) |

## 4. The first five videos predict the outcome

Channels 30 to 89 days old, grouped by the best of their first five long videos:

| Best of the first five videos | Channels | Reached 1,000 subscribers |
|---|---|---|
| Under 100 views | 299 | 1 (0%) |
| 100 to 999 | 481 | 9 (2%) |
| 1,000 to 9,999 | 196 | 21 (11%) |
| 10,000 to 99,999 | 149 | 58 (39%) |
| 100,000 or more | 105 | 85 (81%) |

Views are as counted today, so an early video that took off late is credited to the early group.

## 5. Uploading more does not rescue a weak start

Channels whose first five videos all stayed under 1,000 views:

| Videos uploaded in total | Channels | Reached 1,000 subscribers |
|---|---|---|
| 5 to 9 | 291 | 1 |
| 10 to 19 | 332 | 3 |
| 20 or more | 157 | 6 |

Of 718 weak starters with at least six videos, 27 later got a video past 10,000 views. 20 of those 27 had changed their topic or title style to get it, and only 6 of the 27 reached 1,000 subscribers.

## 6. Things that do not help

- **Shorts.** 33% of winners post Shorts against 41% of the others. Only 8 of 180 winners got most of their views from Shorts.
- **Copying a proven title.** Videos whose title closely matches an earlier 100,000-view video on another channel pass 10,000 views 9% of the time, the same as videos with no match. Copies made within two weeks do slightly better (14%).
- **Volume.** More than one upload a day did worst in the history scan (6%).
- **Title length, question titles, sticking to one narrow topic.** No measurable difference.

## 7. Things that do help

| Lever | Evidence |
|---|---|
| Niche | "What If You…" stories: 42 of 105 (40%), 25% in the first month. War and military history at 20+ minutes: 8 of 23 (35%). All other history: 5% to 13%. |
| Length | History channels with 20+ minute videos: 13% to 20%, against 4% to 6% for shorter. Story channels with 12+ minute videos: 72%, against 20% under 8 minutes. |
| Pace | Two to four uploads a week. |
| A strong first five | See section 4. |

Of the 55 channels under 30 days old that already have 1,000 subscribers, 14 are what-if story channels, about 10 are war and military history, and 3 are nostalgia.

## 8. The plan

1. **Pick one niche from the two that work:** story videos, or war and military history at 20+ minutes.
2. **Make five videos at full quality before judging anything,** published over about two weeks.
3. **Read the result two weeks after the fifth video:**

| Best of the five | What it means | What we do |
|---|---|---|
| 10,000 views or more | 39% to 81% of such channels reach 1,000 subscribers | Keep going at three videos a week, and make more of whatever the hit was |
| 1,000 to 9,999 | 11% | Keep the niche; change titles, thumbnails and the first 30 seconds for the next five |
| Under 1,000 | 1% to 2% | Stop. Switch to the other niche rather than upload more |

4. **Do not spend effort on Shorts** or on more than one upload a day.

## 9. Limits

- Some "new" channels are run by experienced creators, which may be part of why their first video hits. That cannot be seen from outside.
- The figures describe channels that reached 1,000 subscribers. Approval for monetization is not public.
- Watch hours are estimated, not measured.
- The war-history rate rests on 23 channels.

## Sources for the February 2027 change

- [YouTube Doubles Partner Program Requirements Starting February 2027 (Hypebeast)](https://hypebeast.com/2026/8/youtube-partner-program-doubles-watch-hours-for-2027)
- [YouTube Monetization Requirements Are Changing in 2027 (vidIQ)](https://vidiq.com/ru/blog/post/youtube-partner-program-changes-2027/)
- [YouTube hopes stricter ad eligibility requirements will make Shorts revenue "meaningful" (Tubefilter)](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/)

## Tool

`python3 tools/fast_winners.py`
