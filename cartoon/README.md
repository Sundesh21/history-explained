# Oddly Invented cartoon style (approved by Sandesh, 28 Dec 2026)

Look at `reference/first-minute-720p.mp4` first: every new cartoon episode should look and sound like it.
**Making an episode? Follow `RUN.md`.** Pushing to `cartoon/episodes/` starts the "Build cartoon episodes" workflow, which publishes a Release. The old Manim episodes stay in `videos/`.

**Voice (approved):** Kokoro `am_michael`, speed 0.98, set per line in `lines.json`.

## The style
- Cut-out puppets: big expressive heads, thick black ink outlines, hard-edged purple shadow, black stick arms and legs, 1970s clothes.
- Detailed, muted sets (lab, office, street, map, storm room) with slow camera pushes, dust in the light and a vignette.
- Shots of about 3-7 seconds. The faces carry the story: eyes move first, then the head. Every shot has one event, often a dry joke.
- Tense cold open, then the year in the sky and a drop to street level. Low strings, sly pizzicato, real sound effects. No captions in the 16:9 version.
- Our own characters only. Never copy another channel's characters or shots. Ray is a generic cartoon, not a likeness.
- CHANNEL.md's accuracy rules still apply. Jokes may be visual; the narration must be true.

## Files
- `kit/art.js`: `head()` (moods in `FACE`, `turn`, `look`, `open` for speech), hair styles, `torso()`, `limb()`, `mitt()`, `cabinet()`, `teletype()`, `dust()`, `vig()`.
- `email-first-minute/film.js` and `film2.js`: 16 shots plus reusable `guy()` (full figure), `hero()` (big machine), `hall()`, `office()`, `storm()`, `usmap()`, `flame()`, `bolt()`, `smoke()`, `sparks()`. Shot start times are in `SH`.
- `lines.json`: narration, voice and the pause after each line (`gap`). `audio.py`: score and sound effects.
- `kit/setup.sh` installs the voice and sounds once; `kit/build.sh <episode folder>` makes the film.

Credits: audio tools from lemo-opuscar (MIT), Kokoro voice (Apache 2.0), VSCO 2 CE and VCSL samples (CC0), Anton font (OFL).

## Full episodes
- `001-first-email/`: the first complete episode (5:59, 75 shots). `film3.js` holds the shots after 1:04; their start times come from the narration words.
- Order of work: voice, `kit/align.py`, `node kit/preview-shots.js <episode>` (writes `shots.json`, needed by `audio.py`, and stills to check), then `audio.py`, `kit/render.js`, and the merge.
- `audio.py` keeps sound effects about 13 dB under the voice while someone is speaking. Run it with `CHECK=1` to measure this.
