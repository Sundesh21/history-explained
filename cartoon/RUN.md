# Oddly Invented: how to make a cartoon episode (follow this for every scheduled run)

Sandesh approved this style and voice on 28 Dec 2026. **Watch the model first:** `cartoon/reference/first-minute-720p.mp4` (take frames from it),
and read `cartoon/episodes/002-internet-worm/` in full. It is the template: copy its structure, never its story, jokes or shots.
CHANNEL.md's accuracy rules apply. Its language, voice, visual style and scene rules are for the OLD format: ignore them here.

## What one run delivers
- `episode.mp4`: 16:9, 5 to 7 minutes (about 780 to 950 words). `short.mp4`: 9:16, **one complete story in about 60 seconds** (Sandesh's choice, 1 Jan 2027; 50 to 70 seconds including the end screen, never over 75; episodes 002 to 006 are longer, don't copy their length), opening on a hook and joined from the key scenes of the same film and ending on the "Full story on YouTube" screen, which the kit adds.
- `thumbnail.jpg`, `cover.jpg`, `captions.srt` and `upload.md` (title, description, chapters, tags and post text for every platform).
GitHub renders all of this and publishes a Release. The session writes the episode, previews it and checks it.

## Steps
1. **Topic.** Take the first unchecked line in `topics.md`. The folder is `cartoon/episodes/NNN-slug` (next number after the highest one).
   **Angle (since 29 Dec 2026):** Sandesh's best-viewed videos promise a disaster or a twist ("Why Europe's New Rocket Blew Itself Up", "Everyone Credits Turing. But Poland Broke Enigma").
   Look for that angle in every topic, lighter ones too: what went wrong, what was nearly lost, or what everyone gets wrong. Open on that moment and put it in the title and thumbnail.
   It must be true: never exaggerate damage, blame or credit. Where people died, be respectful, make no jokes about it, and don't use it as the hook.
   **Format (since 30 Dec 2026, from a study of 3,098 Shorts Sandesh chose):** every episode is the same promise: *the odd true story behind something you use or see every day*. A stranger must get the idea in one second.
   **Story type (Sandesh's choice, 1 Jan 2027, after comparing view data):** *one object, one person, one idea that looked stupid, and then turned out to be right* (or the reverse: everyone trusted it, and it was wrong). Comedy comes from the situation.
   **Curiosity first (Sandesh, 2 Jan 2027):** the viewer must think "wait, why?" within two seconds. His model is "Why did old, scratched golf balls fly further than new ones?": an ordinary thing, a fact that sounds wrong, and no answer yet.
   Put that puzzle in the hook, the Short's title and the thumbnail. Never give the answer away there. Let the viewer hold a wrong guess for a while, then answer fully in the last third. If a topic has no such puzzle, find one in it before writing.
   Computer and tech-industry topics get far fewer views than objects, people, animals and history, so tell even those through a person and a physical thing, never through how the technology works.
   Don't stretch the truth to fit: if nobody really laughed at the idea, don't say they did. Many of these stories are half legend, so find out which half and say so.
   Tell the part most people have never heard, not the version everybody knows. If Sandesh reports a hit (3 times his usual views), the next five topics should be the same kind of story.
2. **Research** with web search. Open at least three good sources. Check every date, name, number and quote. Where sources disagree, say so in the script or leave it out.
   Take extra care with living people: reported facts only, no invented motives or quotes. Avoid politics, religion and tragedies told for laughs.
3. **Script** in `lines.json`: one or two sentences per line, `"voice": "am_michael", "speed": 0.98`, and `gap` = the pause after it (0.35 to 0.6; 0.8 to 1.0 at the end of a scene; 1.5 to 2.6 for a joke that needs a stare).
   - **Write the 60-second version first:** hook, then 100 to 125 words in about 8 to 12 short lines: who and what odd thing they did, why everyone thought it was mad, the moment it worked (or failed), and a last line worth repeating. One idea only.
     It must be complete and satisfying on its own. Then build the long episode around those same lines, adding the world before, the attempts, how it works, the myths and the aftermath between them. `SHORT.lines` picks those lines out again.
   - Lines 0 to about 8 are the opening: a little story that starts with something going wrong and ends on a payoff. Then a gap of about 1.9.
   - **The hook** is the first 3 to 5 seconds of the Short, and decides whether anyone stays. In `meta.json`: `"short": {"hook": {"say": "...", "line": 6, "word": "...", "plus": 0.5, "z": 1.1, "x": 960}, ...}`.
     `say` is one new spoken line, 7 to 15 words, that states the craziest TRUE fact at once: no greeting, no date, no "have you ever wondered". The picture is the film at that `line`/`word` plus `plus` seconds,
     or, better, your own `function hookShot(t)` in `film.js` (see episodes 004 and 005). It must be the most striking picture of the episode: one big face or object in trouble, filling the frame, moving, and clear with the sound off.
     Never start on black, a building, a map, a date or a calm wide shot. The build stops with "NO HOOK" if it is missing.
   - The Short is the hook plus the lines of the 60-second version, and nothing else. Leave out dates, side characters and explanations that the story works without.
     Read those lines on their own: they must make sense without the rest. Write each part's first line so it can follow the part before it.
   - Then the world before, the problem, the attempts, the twist, how it works, what happened next, and one line that ties it to the viewer's own day.
   - Dry, calm and plain. Short sentences. Write years and numbers as words. One question or surprise every 30 seconds.
   - The last line is "Next time. ..." for the next unchecked topic, with `gap` 9.0 (room for YouTube's end screen). For those last 8 seconds show "ODDLY INVENTED" big at the top with "THANKS FOR WATCHING" smaller under it, the episode's character in the middle, and empty space left and right.
   - Add unusual names to `PRON` in `kit/align.py` (CMU phonemes). "no pronunciation for ..." in the output means you missed one.
4. **Draw** `film.js`: 45 to 60 shots, each 2 to 9 seconds, timed with `at0(line, 'word', k)` so pictures land on words. Use what is in `kit/art.js` and `kit/cast.js`
   (`guy`, `closeup`, `head`, `crt`, `hero`, `hall`, `office`, `room`, `house`, `door`, `usmap`, `flame`, `smoke`, `sparks`, `card`, `say`, `rays`, `cam`, `scene`, ...), and add new sets, props and characters for this story.
   - Every shot has an event: something changes between its first and last frame. Eyes move before the head, and a big line gets a silent stare after it.
   - Vary the framing: close-up, two-shot, wide, object, map, full-screen word. Never more than two similar shots in a row.
   - Give each episode one memorable recurring character or object of its own (episode 002 has a polite worm in a top hat).
   - `SHOTS([[start, fn, {z, x}], ...])`: `z` and `x` frame the vertical cut and are needed for every shot in the Short (or set them together with `FRAME({shotName:{z,x}})`). `z` 1.1 to 1.3 for one face, 0.7 to 0.9 for two people, about 0.6 when words fill the width.
   - Set `SHORT = {title: [two short lines], tail: [time, 'words that pop up when the opening pays off'], lines: [[0,8],[23,28],...]}` (the narration lines in the Short; 50 to 70 seconds in total, the build stops above 75), and define `thumbnail()` (1280x720) and `cover()` (1080x1920): one big face, three or four huge words.
   - Do not name anything `INV`, `CTA`, `SEGS` or `STORY`: the kit uses those names.
   - Original characters only. No logos, no real likenesses, nothing copied from another channel. No gore.
5. **Sound** in `audio.py` (helpers are listed at the top of `kit/score.py`): a different mood for each section, a sound on every visible action, silence before a joke lands.
6. **Post text** in `meta.json`: same fields as episode 002. Title under 60 characters, true, and different from the thumbnail words.
   **Titles must be as clickable as the truth allows** (Sandesh, 31 Dec 2026). Two short beats that clash work best: "He Broke the Internet. Then MIT Hired Him." Lead with a person, a disaster or a contradiction, open a question and don't answer it.
   A true "Why did [something that sounds wrong] happen?" is just as good. No "How X works", no names or dates nobody knows, no ALL CAPS, nothing the video doesn't deliver. Write ten, keep the best as `title`, two more in `titles`, and a different one for `short.title`. If people died, stay sober. `check` lists what Sandesh should double-check.
7. **Preview:**
   ```
   export LEMO=$HOME/lemo-opuscar; sh cartoon/kit/setup.sh        # once per session, about 1 GB
   pip install --break-system-packages -q pocketsphinx numpy scipy soundfile
   sh cartoon/kit/build.sh cartoon/episodes/NNN-slug preview
   ```
   It must end with "pack ok" and no "PAGE ERROR" or "SHOT ERROR". The voice must be 10 dB or more over the background.
   Open `st/first_frame.jpg` first: would a stranger stop for it, with no sound? If not, change the hook.
   Tile `st/s_*.jpg` into contact sheets and LOOK at them, plus `st/v_*.jpg`, 32 stills of the Short (check that no words or faces are cut off at the sides) and `out/thumbnail.jpg` and `out/cover.jpg`.
   Fix: text or props covering faces, cut-off words, empty frames, things too small, anything factually wrong in a picture (maps, dates, equipment). Then look again.
8. **Push** to `main` (never commit `out/`, `voice/` or `st/`): tick the topic in `topics.md` with the folder name; commit message `New cartoon episode: <title>`.
   This starts "Build cartoon episodes". Wait for it (up to 60 minutes). If it fails, read the log, fix it and push again.
9. **Check the Release** `cartoon-NNN-slug`: all files present, episode 5 to 7 minutes, Short 50 to 75 seconds and not starting on black. Download both videos and look at frames from them.
10. **Tell Sandesh** in plain English: title, two-line summary, lengths, Release link, what to double-check, and that he should watch once with sound.

If something blocks you, do not invent a workaround. Say what is blocked and what he needs to do.
