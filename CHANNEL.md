# Channel style guide: Oddly Invented (formerly Origin Files)

Channel name, handle and hashtags live in `channel.json` (change them there only).

Every video must follow this. Claude reads it before writing a new episode.

## The format
**History that explains how things work.** Each video tells the true story behind a technology or
idea, and the explanation of how it works comes *inside* the story, not as a lecture.
Two versions of every episode, built from the same scenes:
**Language: English only.** Narration, captions, on-screen text, titles, descriptions and the thumbnail are all in English.
script.json has `"language": "en"`, `"voice": "en-US-AndrewNeural"`, `"rate": "+4%"` (optionally
`"music": "assets/music/moods/mystery-drone.mp3"`, `"music_volume": 0.12`); metadata.json has `"language": "en"`.
Use videos/005-enigma-poland-en as the model. (The `-hi` folders are an old Hindi format the channel no longer makes.)
- **YouTube episode:** 6–8 minutes, 16:9, 4K. 18–26 scenes, about 1000–1200 words of narration.
- **Vertical version** (TikTok, Instagram Reels, YouTube Shorts, the same file on all three):
  every scene marked `"core": true` in script.json, in order. **Core narration must total
  about 430–450 words** (about 2:40–2:50 with the real voice) so it stays under YouTube Shorts' 3:00 limit.
  The espeak preview voice is SLOWER than the real English voice: a preview vertical video of about 3:00–3:10
  becomes roughly 2:40–2:50 on GitHub (episode 004-en: 383 core words = 2:19).
  Trust the measured length from the GitHub build over the word count.

## The hook (first 15 seconds)
1. Open on the most dramatic *real* moment: a date, a place, a person, something going wrong.
2. Withhold the meaning. The reveal comes in scene 2.
3. Scene 2 ends by sending us back in time ("to understand why, we have to go back…").

## Core vs deep-dive scenes
Write the core scenes first: read in order on their own, they must tell the COMPLETE story
(hook → reveal → problem → breakthrough → payoff), with no reference to anything only a deep-dive
scene says. Then add deep-dive scenes between them for YouTube: more context, people, numbers,
a second twist, how it works in more detail. A deep-dive scene must never be needed to understand
a core scene. The last core scene ends the story cleanly (no "next time" teaser in core scenes;
put the teaser in a final non-core scene).

## Story shape
Hook → reveal → the world before → the problem → people trying → failure or twist →
breakthrough → how it works today (the explanation) → a callback to the hook → tease the next episode.
Open a new question every 30–60 seconds ("But there was a problem nobody saw coming.").

## Accuracy rules (non-negotiable)
- Every date, name, number and quote must be checked against a reliable source
  (official institution pages, academic sources, primary documents). List sources in the description.
- If popular telling is a myth, say so. A "twist" that corrects a myth is great content.
- No invented quotes, no invented dialogue presented as real.
- Avoid politics, religion, war glorification, and tragedies told for shock.

## Writing for the voice
- Natural spoken English: short sentences, plain words, talk to the viewer as "you".
- Years can stay as digits ("1932"); write other numbers the way they should be spoken if the voice
  might misread them ("a hundred and fifty-nine million million million", "thirty-seven seconds").
- cue() phrases must be words copied exactly from that scene's narration, in order.
- One idea per scene; each scene 12–30 seconds of narration.

## Visual style (pipeline/style.py)
- Dark navy background, cream text, amber accent; red = danger/failure, green = success.
- Titles in Anton, body in Fira Sans, code/terminal text in DejaVu Sans Mono (set automatically for `"language": "en"`).
- Flat shapes, diagrams, maps, nodes, timelines. No copyrighted images, logos, characters or film clips.
- Keep everything above y = -2.6 (captions live at the bottom).
- Keep important content within x = -4.5 … 4.5: the vertical short crops the sides.
- Something must move or appear at least every 3–4 seconds.
- Big enough for phones: titles ≥ 54, labels ≥ 24.

## Title + thumbnail (they work as a pair)
- Every episode has a `Thumbnail(Scene)` class in scenes.py: a designed 1280x720 image,
  not a video frame. ONE focal object (big, slightly tilted, high contrast) on one side,
  max 3–4 huge words (Anton) on the other, plus an optional small amber pill (year/place).
  Must read clearly at phone size (about 1/8 scale). No small text.
- The title and thumbnail must NOT repeat each other. Thumbnail = the emotional moment
  ("IT CRASHED"); title = the curious fact that makes you need the story
  ("The First Internet Message Was Only 2 Letters Long").
- Title: under 60 characters, specific, true, no clickbait lies, no ALL CAPS.

## Metadata
- Everything in English: title (under 60 characters), description, chapters, short title/overlay, tags.
  Hashtags: 1–2 topic tags (e.g. `["#enigma", "#cryptography"]`).
- Description: 2-sentence summary, `{chapters}` placeholder, "Sources" with the sources, and the line
  "Narration uses an AI voice. Script researched and reviewed by the channel creator." (add
  "Music: original ambient track made for this channel." when script.json sets music).

## Vertical version (TikTok, Instagram Reels, YouTube Shorts)
Built automatically from the core scenes (cropped to 9:16 with a title band and big captions,
ending on a "Follow for more" card). Keep important content within x = -4.5 … 4.5.
metadata.json `"short"`:
- `title`: the Shorts title, under 60 characters, the curious fact.
- `overlay`: 3–6 big words shown above the video (the hook as a statement).
- Optional `parts` (override which scenes / trims) and `outro` (one closing line); usually leave both out.
Never send viewers to another platform: the same video is posted on YouTube, TikTok and Instagram.

## Hashtags
`channel.json` supplies the brand and niche tags. Each episode adds 1–2 topic tags in
metadata.json `"hashtags"` (e.g. `["#internet", "#ARPANET"]`). Never more than 5 per post.
