# Channel style guide

Every video must follow this. Claude reads it before writing a new episode.

## The format
**History that explains how things work.** Each video tells the true story behind a technology or
idea, and the explanation of how it works comes *inside* the story, not as a lecture.
Length: 3–6 minutes (8–14 scenes). English narration, voice `en-US-AndrewNeural`, rate `+4%`.

## The hook (first 15 seconds)
1. Open on the most dramatic *real* moment: a date, a place, a person, something going wrong.
2. Withhold the meaning. The reveal comes in scene 2.
3. Scene 2 ends by sending us back in time ("to understand why, we have to go back…").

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
- Short sentences. Write numbers as words except years ("ninety-six minutes", "1957").
- Spell abbreviations the way they should be spoken ("TCP slash IP").
- One idea per scene; each scene 12–30 seconds of narration.

## Visual style (pipeline/style.py)
- Dark navy background, cream text, amber accent; red = danger/failure, green = success.
- Titles in Anton, body in Fira Sans, code/terminal text in DejaVu Sans Mono.
- Flat shapes, diagrams, maps, nodes, timelines. No copyrighted images, logos, characters or film clips.
- Keep everything above y = -2.6 (captions live at the bottom).
- Something must move or appear at least every 3–4 seconds.
- Big enough for phones: titles ≥ 54, labels ≥ 24.

## Metadata
- Title: curiosity + specific detail, under 70 characters, no clickbait lies.
- Thumbnail text: 3–6 words, 1–2 highlighted words.
- Description: 2-sentence summary, `{chapters}` placeholder, sources, and the line
  "Narration uses an AI voice. Script researched and reviewed by the channel creator."
