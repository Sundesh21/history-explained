# Channel style guide

Every video must follow this. Claude reads it before writing a new episode.

## The format
**History that explains how things work.** Each video tells the true story behind a technology or
idea, and the explanation of how it works comes *inside* the story, not as a lecture.
Length: 3–4 minutes (9–12 scenes, about 450–600 words of narration). English narration, voice `en-US-AndrewNeural`, rate `+4%`.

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

## Title + thumbnail (they work as a pair)
- Every episode has a `Thumbnail(Scene)` class in scenes.py: a designed 1280x720 image,
  not a video frame. ONE focal object (big, slightly tilted, high contrast) on one side,
  max 3–4 huge words in Anton on the other, plus an optional small amber pill (year/place).
  Must read clearly at phone size (about 1/8 scale). No small text.
- The title and thumbnail must NOT repeat each other. Thumbnail = the emotional moment
  ("IT CRASHED"); title = the curious fact that makes you need the story
  ("The First Internet Message Was Only 2 Letters Long").
- Title: under 60 characters, specific, true, no clickbait lies, no ALL CAPS.

## Metadata
- Description: 2-sentence summary, `{chapters}` placeholder, sources, and the line
  "Narration uses an AI voice. Script researched and reviewed by the channel creator."
