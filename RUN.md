# How Claude makes a new episode (scheduled run)

Read `CHANNEL.md` first, then follow these steps exactly.

1. **Pick the topic.** Take the first unchecked item in `topics.md`.
   Skip it (and note why in the commit message) if it can't be told accurately.
2. **Research.** Use web search. Confirm every date, name and number from at least one
   reliable source. Keep the source list for the description.
3. **Create the folder** `videos/NNN-short-slug/` (next number after the highest existing one) with:
   - `script.json`: 18–26 scenes (6–8 minutes total); mark the scenes that form the
     complete short story with `"core": true` (core narration about 430–450 words, see CHANNEL.md); top-level `"voice": "en-US-AndrewNeural"`, `"rate": "+4%"`, `"language": "en"`, `{"id": "PascalCaseSceneName", "narration": "..."}`.
   - `scenes.py`: `from pipeline.style import *`, one `TimedScene` subclass per scene id.
     Use `self.cue("words from that scene's narration")` to sync visuals, end every scene with
     `self.finish()`. Reuse helpers from `pipeline/style.py` (title, label, mono, node, terminal,
     packet, mesh, shortest_path, polyline). Look at `videos/001-internet-origin/scenes.py` for patterns.
   - A `Thumbnail(Scene)` class at the end of scenes.py (see CHANNEL.md "Title + thumbnail";
     copy the structure from episode 001). Check it with
     `python -c "from pipeline.build import render_still; render_still('videos/NNN-slug','/tmp/t','/tmp/t.png')"`
     and look at the PNG.
   - `metadata.json`: title, description with `{chapters}` (no hashtags in it; they are added
     automatically), chapters (scene id → chapter name), tags, hashtags (1–2 topic tags),
     category_id "27", language "en", and `short` (see CHANNEL.md "Vertical short").
4. **Test before pushing.** Run `python -m pipeline.build videos/NNN-slug --quality preview`.
   It must finish with no errors and no `WARNING: cue` lines. Extract a contact sheet
   (`ffmpeg -i build/NNN-slug/final.mp4 -vf "fps=1/6,scale=427:240,tile=4x4" sheet_%02d.png`)
   and look at it: fix overlapping text, empty frames, anything cut off or too small.
   Also check `build/NNN-slug/short.mp4`: read the core narration in order and make sure it is a
   complete story, count its words (about 430–450), and look at a few frames:
   `ffmpeg -ss 5 -i build/NNN-slug/short.mp4 -frames:v 1 -vf scale=360:640 s.png`.
   (The espeak preview voice is SLOWER than the real English voice: a preview short of up to ~3:10 is fine; check the GitHub length.)
   (The preview uses a robotic offline voice; GitHub Actions uses the real voice.)
5. **Tick the topic** in `topics.md` with the folder name.
6. **Commit and push to `main`**: `New episode: <title>`. Do not commit `build/`.
   The push starts GitHub Actions, which renders in 1080p with the real voice and uploads
   the video to YouTube as **private** for Sandesh to review.
7. **Report** the title, a 3-line summary, the sources, and anything you were unsure about
   (so Sandesh knows what to double-check before publishing).
