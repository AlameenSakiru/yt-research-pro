# Seen From the Other Side

War history, told by the people on the other side of it. World War 2 and the Cold War.

Set up on 9 December 2026. The research behind every choice here is in `reports/` and
`research_notes/War lane study December 2026/`.

## Channel identity

| Item | Value |
| --- | --- |
| Name | Seen From the Other Side |
| Handle | `@SeenFromTheOtherSide` (free on 9 December 2026; no channel uses the name) |
| Profile picture | `brand/logo.png` |
| Banner | `brand/banner.png` |
| Look | Paper and field-map background, real archive photos and film, one red accent |

### Description (paste into the channel's About box)

```
Every war has two sides. Most history is told from one of them.

This channel tells the Second World War and the Cold War through the eyes of the people on the other side: the soldiers, prisoners and ordinary families who met the enemy for the first time and wrote down what they saw.

What did Japanese families expect when the first American troops landed in 1945? What did Soviet soldiers think when they met Americans at the Elbe? What had they been told, and what did they find?

Each film is built from diaries, letters, interviews and official records, with the sources listed in the description. New documentaries every week.
```

### Channel keywords (YouTube Studio, Settings, Channel, Basic info)

```
world war 2 history, ww2 documentary, cold war history, history documentary, what they really thought, the other side of the war, occupation of japan, military history
```

## Rules for every video

These come from the lane study of 159 competitor videos.

1. **The lane.** The moment ordinary people on the other side first met the enemy, or realised what they were up against. Not single battles, not a general's private opinion.
2. **Length.** 20 minutes or more (55 of 123 such videos passed 10,000 views; 1 of 9 under 15 minutes did).
3. **No template.** Use a title idea once or twice, then change it. Repeats fall to hundreds of views.
4. **Never reuse a title that is already out.** Search the title on YouTube the day before publishing.
5. **Sources.** Every claim in the script has a source, and the sources go in the description.
6. **Clean and honest.** No graphic detail. Crimes are named plainly, not dwelt on and not left out.
7. **Real pictures first.** Archive photos and film before anything drawn or generated, and the upload form's question about altered or synthetic content is answered truthfully.

## Video 1

| Item | Value |
| --- | --- |
| Title | What the Japanese Really Thought When the First Americans Landed |
| Title test | (2) Japan Spent Years Fearing This Day. Then the First Americans Stepped Off the Plane. (3) 8 Things That Shocked Japanese Civilians When the Americans Arrived in 1945 |
| Shape | About 21 minutes as written (2,927 words at 140 words a minute) |
| Thumbnail | Real archive photo, the words THEY EXPECTED THE WORST, a small tag JAPAN, AUGUST 1945 |
| Status | Narration, fourth draft (told through Japanese diaries and memories): `episodes/01-first-americans-japan/narration.txt`. Sources, flags and dropped details: `episodes/01-first-americans-japan/sources.md`. Picture plan and pronunciation guide: `episodes/01-first-americans-japan/visuals.md`. Voiceover script in 12 sections: `episodes/01-first-americans-japan/voiceover-script.docx`. Voice recorded 9 December 2026 (18 min 54 s) and cut into `episodes/01-first-americans-japan/voice/01.mp3` to `12.mp3`. Pictures collected 9 December 2026: 84 archive photographs and 5 maps in `episodes/01-first-americans-japan/pictures/`, each with a 1920 by 1080 version in `pictures/framed/`; rights and captions in `pictures/credits.md`; all of them at a glance in `pictures/contact-sheet.jpg`. Video built 9 December 2026 with `tools/video/build.py` from the shot list in `episodes/01-first-americans-japan/edit.py` (55 text cards in `cards/`); the finished file is too large for the repository and is rebuilt with `python3 tools/video/build.py episodes/01-first-americans-japan render` then `join`. Thumbnail: `episodes/01-first-americans-japan/thumbnail.jpg`. Title, description, chapters and tags to paste into YouTube: `episodes/01-first-americans-japan/youtube.md` |

## The five-video test

Five videos, then a decision, using the rule from `reports/How to hit the target December 2026.md`:

| Best of the first five videos | What we do |
| --- | --- |
| 10,000 views or more | Keep going in this lane |
| 1,000 to 9,999 | Keep the lane, change titles and thumbnails |
| All under 1,000 | Stop and switch |

Videos 2 to 5 are chosen one at a time, each checked on YouTube first the way video 1 was.

## Video 2

The meeting of Soviet and American soldiers on the Elbe, 25 April 1945, told from the Soviet side. Chosen 10 December 2026 (`episodes/02-elbe/research/topic-check.md`). Research brief, with every moment marked by how far it is checked: `episodes/02-elbe/research/brief.md`. Working notes beside it: `soviet-side.md`, `timeline-and-aftermath.md`, `pictures.md`. Research closed 11 December 2026 (brief marked FINAL). Script written 11 December 2026: `episodes/02-elbe/narration.txt` (3,085 words, about 20 minutes, 12 sections), sources in `sources.md`, picture plan in `visuals.md`, voiceover script for ElevenLabs in `voiceover-script.docx` (built with `node tools/voiceover_script.js episodes/02-elbe`). Voice recorded 11 December 2026 (20 min 1 s, one take) and cut into `episodes/02-elbe/voice/01.mp3` to `12.mp3`. Pictures collected 11 December 2026: 19 public-domain US government photographs and 2 period maps in `episodes/02-elbe/pictures/` (credits in `pictures/credits.md`), plus 5 maps drawn with `tools/maps_elbe.py`. Edit list: `episodes/02-elbe/edit.py` (69 cards). Video built 11 December 2026 (20 min 23 s); the file is too large for the repository and is rebuilt with `python3 tools/video/build.py episodes/02-elbe render` then `join`. Title, description and chapters: `episodes/02-elbe/youtube.md`.

## Video 3

The siege of Bastogne, December 1944, told from the German side: the two officers who carried the surrender note on 22 December, and the commanders behind it. Chosen 15 December 2026 after `reports/War history demand December 2026 update.md` (in the repository root). Research closed 15 December 2026: `episodes/03-bastogne/research/brief.md` (FINAL), with `german-side.md`, `timeline-and-us-side.md`, `topic-check.md`, `pictures.md` and `army-photos.json` beside it. Working title: Two German Officers Walked Into Bastogne With a Surrender Note | Battle of the Bulge. Target: publish by 20 to 21 December.

Still in reserve: when Japan's sailors realised what they were up against.

## Who does what

| You | Claude |
| --- | --- |
| Create the channel and paste in the name, handle, pictures and description | Research and topic checks |
| Verify the channel by phone | Script with sources |
| Record your voice lines, or choose the narration voice | Pictures, maps, editing plan, thumbnail |
| Upload and publish | Title, description, chapters, tags |
| Send the view numbers after each video | Read the numbers and decide the next video |

## Setting up the channel on YouTube

Menu names can differ a little between phone and computer.

1. Sign in to YouTube, open `youtube.com/account`, choose "Add or manage your channel(s)", then "Create a channel". This makes a separate channel under the same email.
2. Name it **Seen From the Other Side**.
3. In YouTube Studio open Customization. Set the handle to `@SeenFromTheOtherSide`, upload `brand/logo.png` as the picture and `brand/banner.png` as the banner, and paste the description.
4. Open `youtube.com/verify` and verify by phone. Without this YouTube does not allow videos over 15 minutes or custom thumbnails, and every video here is over 15 minutes.
5. In Settings, Channel: pick your country, paste the keywords, and under Advanced settings choose "No, set this channel as not made for kids".

## Still open

- **Narration voice.** No voice tool is connected to this workspace. Either you record the narration, or a voice service key is added in the environment's settings.
- **Archive pictures.** Video 1's pictures come from three sources that answer from this workspace: the US Navy's online photo library and the US Army's pictorial record (both on the ibiblio mirror), and the Truman Library. Wikimedia Commons refuses downloads from here until a contact address is set as `PICTURE_CONTACT` in the environment's settings; 444 candidates found there are listed in `episodes/01-first-americans-japan/pictures/candidates.json` and would fill the remaining gaps (a Tokyo crowd at the broadcast, wartime posters, ration queues, school lunches).

## Channel checks

The channel is live at `@SeenFromTheOtherSide`; video 1 went up on 9 December 2026. `python3 tools/channel/check.py @SeenFromTheOtherSide channel-log.csv` (run from `war-channel/`) reads the channel's public page and appends each video's views to `channel-log.csv`. It sees only what any visitor sees: views and, once shown, subscribers. Watch hours, click-through rate and retention are only in YouTube Studio.
