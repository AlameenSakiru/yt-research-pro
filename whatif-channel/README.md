# Then You Woke Up — channel plan

Animated stories where the viewer is the main character. Each video takes one strange change to your life and follows what happens to you, day by day.

- **Channel name:** Then You Woke Up (handle `@ThenYouWokeUp` was free on 8 December 2026). Second choice: What If Tuesday (`@WhatIfTuesday`, also free).
- **Goal:** 1,000 subscribers and 4,000 public watch hours.
- **Evidence:** `reports/Fair scan of 55 niches December 2026.md`. Of 105 new channels in this niche, 40% had 1,000 subscribers within three months and 25% within 30 days.

## The safe approach

YouTube refuses channels for mass-produced, repetitive or borrowed content. These rules keep us clear of that while keeping what gets the views.

| Rule | Why |
|---|---|
| Every episode is a new, hand-written story with its own characters, places and ending | The repetition rule is about videos that are the same inside, so each one must be different inside |
| The title format changes every video: five formats in rotation, never the same one twice in a row, "What If" at most one video in four | A channel where every title starts the same way looks mass-produced; the search phrase goes in the description instead |
| One steady narrator voice, natural pace, plus your own voice at the start and end of every video | A real person's voice in each video is the clearest sign the channel is not automated |
| Our own drawn characters and scenes only | No Pokémon, anime, superheroes, game characters or other people's footage |
| Clean stories with adult characters | No sexual content and no "crush" or school romance plots, which are the riskiest part of this niche |
| No more than one video a day; aim for one every two days | Several a day is what mass-produced channels do |
| Music and sounds only from the YouTube Audio Library | No copyright claims |
| Set every video to "not made for kids" and write the description ourselves | The stories are for teens and adults; a made-for-kids label switches off comments and most ad income |
| 12 to 16 minutes per video | In the scan, 72% of channels with videos this long reached 1,000 subscribers against 20% for videos under 8 minutes |

## Titles that get views

Taken from the 1,928 videos on new channels in the scan (172 of them passed 100,000 views). The clean winners share three things:

1. **A power or condition anyone understands in five words:** breathe underwater, two hearts, talk to any animal, infinite luck.
2. **A catch or a place that makes it a story:** "…in prison", "…but everyone else had 2 seconds of lag", "…every time you lied".
3. **Short and plain:** almost all are under 60 characters, with no names and no jargon.

Each of our titles has those three things, but the wording rotates through five formats so no two uploads in a row look alike. See `topics.md`.

## Who does what

| Step | Who |
|---|---|
| Story idea, title, script | Claude |
| Animation, captions, thumbnail | Claude (`tools/stick.py`) |
| Narration voice | AI voice from the script (needs a voice tool; see below) |
| Opening and closing lines (about 20 seconds) | You, recorded on your phone |
| Upload, title, description, thumbnail | You, pasted from the episode folder |
| Reading the numbers and choosing the next topics | Claude, from what you report back |

**Voice tool:** this session has no voice generator. Either an ElevenLabs key is added to this environment, or you generate the narration from the script yourself and send the audio file.

## Checkpoints

We look at the numbers and decide, rather than committing blind.

- **After 5 videos:** is any video past 1,000 views? If none, change the titles and thumbnails before making more.
- **After 10 videos:** are subscribers past 200? If not, we stop and rethink the niche.
- **At 1,000 subscribers and 4,000 hours:** apply. If refused, the refusal reason tells us what to change.

## Folders

- `tools/stick.py` — the animation kit.
- `tools/test_clip.py` and `samples/test-clip.mp4` — the 55-second silent style test.
- `topics.md` — the title list.
- `episodes/` — one folder per video with the script and upload text.
