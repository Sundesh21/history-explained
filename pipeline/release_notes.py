"""Print the review notes for a GitHub Release: everything needed to post on every platform."""
import json
import os
import sys

from pipeline.captions import captions

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
vdir = os.path.abspath(sys.argv[1])
slug = os.path.basename(vdir)
meta = json.load(open(os.path.join(vdir, "metadata.json")))
info = json.load(open(os.path.join(ROOT, "build", slug, "build.json")))
c = captions(meta, info["description"])
m, s = divmod(int(info["duration"]), 60)
short = f" · **Short:** {info['short_duration']:.0f}s" if info.get("short_duration") else ""
long_note = (" Instagram only recommends Reels up to 3:00 to non-followers; this one is longer, so it will"
             " mostly reach your followers." if info["duration"] > 180 else "")


def block(text):
    return f"```\n{text}\n```"


print(f"""**Full video:** {m}:{s:02d}{short} · **Voice:** {info['voice_engine']}

Files below: `final.mp4` (full episode, 16:9) · `short.mp4` (vertical, 9:16) · `thumbnail.png` · `captions.srt`

Post **both** versions on every platform. Watch both once and double-check the facts first.

---
## YouTube: full video (`final.mp4` + `thumbnail.png`)
Not made for kids · Category: Education · Altered or synthetic content: No

**Title**
{block(c['youtube']['title'])}
**Description**
{block(c['youtube']['description'])}
**Tags**
{block(', '.join(c['youtube']['tags']))}

## YouTube Shorts (`short.mp4`)
**Title**
{block(c['youtube_shorts']['title'])}
**Description**
{block(c['youtube_shorts']['description'])}
Optional: in YouTube Studio set the Short's **Related video** to the full episode.

---
## TikTok
Turn on **AI-generated content** under "More options" for both posts (the voice is AI).

**Short** (`short.mp4`)
{block(c['tiktok_short'])}
**Full video** (`final.mp4`, cover: `thumbnail.png`)
{block(c['tiktok_full'])}

---
## Instagram

**Reel: short** (`short.mp4`)
{block(c['instagram_short'])}
**Reel: full video** (`final.mp4`, cover: `thumbnail.png`).{long_note}
{block(c['instagram_full'])}
""")
