# Deep Desert Archive: channel plan

Long-form explainers on the world of Dune, timed to Dune: Part Three (in cinemas Friday December 18, 2026). Faceless, book-based, original visuals, no film clips.

The reasoning for this niche, the arithmetic and the odds are in [`reports/YouTube niche for 14 day monetization.md`](../reports/YouTube%20niche%20for%2014%20day%20monetization.md).

## What we are aiming at

| Target | Number | By |
|---|---|---|
| Sprint goal | 1,000 subscribers and 4,000 public watch hours | Monday December 21 (day 14) |
| Views that goal needs | about 45,000 to 130,000 long-form views (3,200 to 9,300 a day) | same |
| Real deadline | same thresholds, application submitted | January 31, 2027 |
| Fallback milestone | 500 subscribers and 3,000 watch hours (fan funding tier) | January 31, 2027 |

The research put the odds of the full sprint goal at roughly 1 to 3%, and 5 to 10% by January 31. Those are estimates, not measurements. From February 1, 2027 YouTube is reported to double the watch-hour bar for new applicants, so the first application has to be clean.

## Channel identity

- **Name:** Deep Desert Archive
- **Handle:** `@DeepDesertArchive` (I could not reach YouTube from here to check it is free; fallbacks: `@SietchArchive`, `@TheDeepDesertArchive`)
- **One-line promise:** The world of Dune, explained from the books, one long episode at a time.
- **Voice:** calm, exact, unhurried. A well-read friend, not a hype channel. No shouting, no "you won't believe".
- **Look:** amber and black desert horizon, a thin sun disc, wide letter-spaced capitals. Files are in [`brand/`](brand/).
- **Audience:** people who saw the two films and want to understand the books before Part Three; mostly US, UK, Canada, Australia; a lot of TV viewing, so long episodes are a feature.

### About text (paste into YouTube Studio)

> Deep Desert Archive explains the world of Frank Herbert's Dune from the books: the history, the factions, the ideas, and what the films changed.
>
> Every episode is written and narrated for this channel. Visuals are original maps, diagrams and artwork. We do not use film footage.
>
> Episodes say clearly what comes from Frank Herbert's six novels, what comes from the later expanded books, and what is our own reading. Spoilers are always announced before they arrive.
>
> New long episodes several times a week in the run-up to Dune: Part Three.
>
> This is an independent fan channel. It is not affiliated with the Herbert estate, Legendary or Warner Bros.

### Channel keywords

`dune lore, dune explained, dune part three, dune messiah explained, frank herbert, dune books, bene gesserit, butlerian jihad, paul atreides, fremen, arrakis, dune history`

## Setup checklist (you, about 45 minutes, before the first upload)

I cannot sign in to YouTube or Google from this session, so these steps are yours.

1. Create the channel on a Google account you control, with the name and handle above.
2. Verify the channel by phone at `youtube.com/verify`. This unlocks videos over 15 minutes and custom thumbnails. Without it episode 1 cannot be uploaded.
3. Turn on 2-Step Verification on the Google account.
4. In YouTube Studio, Settings, Channel, Feature eligibility: start the advanced features verification (ID or video verification, or channel history). It can take days, so start now.
5. Upload `brand/avatar.png` as the picture and `brand/banner.png` as the banner. Paste the About text and keywords.
6. Settings, Channel, Basic info: set your country of residence. Settings, Upload defaults: audience "No, it's not made for kids", category Film & Animation, language English.
7. Create two playlists: "Dune: Before Part Three" and "Dune: Part Three, After the Film".
8. Do not apply for monetization until both thresholds show as met in Studio, Earn.

## How the work is split

| Step | Who | Notes |
|---|---|---|
| Research, episode plan, titles, descriptions, thumbnail design | Claude | In this repository |
| Script first draft | Claude | `episodes/*/script.md`, each with a fact-check list |
| Script revision | You | Read aloud, put it in your own words, check the fact-check list against the books. This step is what makes the channel yours, and it is the main protection at review |
| Narration | You, ideally in your own voice | A phone in a quiet room with a blanket over your head is good enough. If you use text-to-speech, use a paid plan with a commercial licence and vary the delivery |
| Visuals and edit | You, with assets from here | See below |
| Upload, community replies | You | Reply to every comment in the first days |
| Daily numbers | You send them, Claude adjusts the plan | Fill in `tracking.csv` or paste the Studio figures |

### Visuals without film footage

Each script has `VISUAL:` lines per chapter. Build them from:

- Title cards, diagrams and maps generated in this repository (ask me for any diagram a script calls for and I will render it).
- Licensed desert, sky and ocean footage from Pexels or Pixabay (free for commercial use; keep a list of the clip links you used).
- Slow movement on every shot, a shot change at least every 10 to 20 seconds, and on-screen text for names and dates. A static slideshow is one of the things YouTube names as low-effort content.
- Music from the YouTube Audio Library, kept low under the voice.

Never use: clips or stills from the films, trailers or series; AI images of the actors; other creators' footage; book text read out at length.

## Rules we do not break

These either do not count toward the thresholds or put the application at risk.

- No bought views or subscribers, no sub4sub, no engagement groups. Paid ad views do not count toward the thresholds anyway.
- No fake trailers, no "leaked" claims, no title or thumbnail that promises something the episode does not deliver.
- No deleting or unlisting published videos: their watch hours leave the total.
- No copy-paste episode shapes. Each script has its own structure on purpose.
- Mark realistic AI-generated visuals with YouTube's "altered or synthetic content" label if any are ever used.
- Share links only where a community's rules allow it, and as a participant, not as a drop-and-run.

## Reading the numbers

Fill in [`tracking.csv`](tracking.csv) each evening from YouTube Studio (Analytics, Advanced mode).

- **Subscribers per 1,000 views** decides the view target: 1,000,000 divided by that rate. At 8 it is 125,000 views; at 20 it is 50,000.
- **Average view duration** on a 33-minute episode: 8 minutes or more is healthy.
- **Click-through rate:** if an episode is under about 3% after 48 hours and a few thousand impressions, change the thumbnail first, then the title.
- **Day 7 check (Monday December 14):** if no video has passed 1,000 views and conversion is under 8 per 1,000, the 14-day goal is out of reach. Nothing about the conduct changes; we keep publishing toward January 31.

## Files

- [`calendar.md`](calendar.md): the 14-day schedule with title, thumbnail text, description and tags for every upload.
- [`episodes/`](episodes/): scripts and outlines.
- [`shorts/shorts.md`](shorts/shorts.md): five Shorts scripts.
- [`brand/`](brand/): avatar, banner, thumbnails, and the script that generates them.
- [`tracking.csv`](tracking.csv): daily numbers.
