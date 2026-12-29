# Oddly Invented: how to make a cartoon episode (follow this for every scheduled run)

Sandesh approved this style and voice on 28 Dec 2026. **Watch the model first:** `cartoon/reference/first-minute-720p.mp4` (take frames from it),
and read `cartoon/episodes/002-internet-worm/` in full. It is the template: copy its structure, never its story, jokes or shots.
CHANNEL.md's accuracy rules apply. Its language, voice, visual style and scene rules are for the OLD format: ignore them here.

## What one run delivers
- `episode.mp4`: 16:9, 5 to 7 minutes (about 780 to 950 words). `short.mp4`: 9:16, the opening 50 to 70 seconds of the same film.
- `thumbnail.jpg`, `cover.jpg`, `captions.srt` and `upload.md` (title, description, chapters, tags and post text for every platform).
GitHub renders all of this and publishes a Release. The session writes the episode, previews it and checks it.

## Steps
1. **Topic.** Take the first unchecked line in `topics.md`. The folder is `cartoon/episodes/NNN-slug` (next number after the highest one).
   **Angle (since 29 Dec 2026):** Sandesh's best-viewed videos promise a disaster or a twist ("Why Europe's New Rocket Blew Itself Up", "Everyone Credits Turing. But Poland Broke Enigma").
   Look for that angle in every topic, lighter ones too: what went wrong, what was nearly lost, or what everyone gets wrong. Open on that moment and put it in the title and thumbnail.
   It must be true: never exaggerate damage, blame or credit. Where people died, be respectful, make no jokes about it, and don't use it as the hook.
2. **Research** with web search. Open at least three good sources. Check every date, name, number and quote. Where sources disagree, say so in the script or leave it out.
   Take extra care with living people: reported facts only, no invented motives or quotes. Avoid politics, religion and tragedies told for laughs.
3. **Script** in `lines.json`: one or two sentences per line, `"voice": "am_michael", "speed": 0.98`, and `gap` = the pause after it (0.35 to 0.6; 0.8 to 1.0 at the end of a scene; 1.5 to 2.6 for a joke that needs a stare).
   - Lines 0 to about 8 are the Short: a complete little story that starts with something going wrong and ends on a payoff. Then a gap of about 1.9.
   - Then the world before, the problem, the attempts, the twist, how it works, what happened next, and one line that ties it to the viewer's own day.
   - Dry, calm and plain. Short sentences. Write years and numbers as words. One question or surprise every 30 seconds.
   - The last line is "Next time. ..." for the next unchecked topic, with `gap` 9.0 (room for YouTube's end screen). For those last 8 seconds show "ODDLY INVENTED" big at the top with "THANKS FOR WATCHING" smaller under it, the episode's character in the middle, and empty space left and right.
   - Add unusual names to `PRON` in `kit/align.py` (CMU phonemes). "no pronunciation for ..." in the output means you missed one.
4. **Draw** `film.js`: 45 to 60 shots, each 2 to 9 seconds, timed with `at0(line, 'word', k)` so pictures land on words. Use what is in `kit/art.js` and `kit/cast.js`
   (`guy`, `closeup`, `head`, `crt`, `hero`, `hall`, `office`, `room`, `house`, `door`, `usmap`, `flame`, `smoke`, `sparks`, `card`, `say`, `rays`, `cam`, `scene`, ...), and add new sets, props and characters for this story.
   - Every shot has an event: something changes between its first and last frame. Eyes move before the head, and a big line gets a silent stare after it.
   - Vary the framing: close-up, two-shot, wide, object, map, full-screen word. Never more than two similar shots in a row.
   - Give each episode one memorable recurring character or object of its own (episode 002 has a polite worm in a top hat).
   - `SHOTS([[start, fn, {z, x}], ...])`: `z` and `x` frame the vertical cut and are needed only for shots inside the Short. `z` 1.1 to 1.3 for one face, 0.8 to 0.95 for two people.
   - Set `SHORT = {title: [two short lines], tail: [time, 'final words'], end: time}`, and define `thumbnail()` (1280x720) and `cover()` (1080x1920): one big face, three or four huge words.
   - Original characters only. No logos, no real likenesses, nothing copied from another channel. No gore.
5. **Sound** in `audio.py` (helpers are listed at the top of `kit/score.py`): a different mood for each section, a sound on every visible action, silence before a joke lands.
6. **Post text** in `meta.json`: same fields as episode 002. Title under 60 characters, true, and different from the thumbnail words. `check` lists what Sandesh should double-check.
7. **Preview:**
   ```
   export LEMO=$HOME/lemo-opuscar; sh cartoon/kit/setup.sh        # once per session, about 1 GB
   pip install --break-system-packages -q pocketsphinx numpy scipy soundfile
   sh cartoon/kit/build.sh cartoon/episodes/NNN-slug preview
   ```
   It must end with "pack ok" and no "PAGE ERROR" or "SHOT ERROR". The voice must be 10 dB or more over the background.
   Tile `st/s_*.jpg` into contact sheets and LOOK at them, plus `MODE=tall node cartoon/kit/make.js <episode> still ...` for the Short and `out/thumbnail.jpg` and `out/cover.jpg`.
   Fix: text or props covering faces, cut-off words, empty frames, things too small, anything factually wrong in a picture (maps, dates, equipment). Then look again.
8. **Push** to `main` (never commit `out/`, `voice/` or `st/`): tick the topic in `topics.md` with the folder name; commit message `New cartoon episode: <title>`.
   This starts "Build cartoon episodes". Wait for it (up to 60 minutes). If it fails, read the log, fix it and push again.
9. **Check the Release** `cartoon-NNN-slug`: all files present, episode 5 to 7 minutes, Short under 70 seconds. Download both videos and look at frames from them.
10. **Tell Sandesh** in plain English: title, two-line summary, lengths, Release link, what to double-check, and that he should watch once with sound.

If something blocks you, do not invent a workaround. Say what is blocked and what he needs to do.
