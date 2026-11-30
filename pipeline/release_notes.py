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
def block(text):
    return f"```\n{text}\n```"


print(f"""**YouTube episode:** {m}:{s:02d}{short} · **Voice:** {info['voice_engine']}

Files below: `final.mp4` (YouTube episode, 16:9, 4K) · `short.mp4` (vertical video for TikTok, Instagram
and YouTube Shorts) · `thumbnail.png` · `captions.srt`

Watch both once and double-check the facts before posting.

---
## YouTube: full episode (`final.mp4` + `thumbnail.png`)
Not made for kids · Category: Education · Altered or synthetic content: No

**Title**
{block(c['youtube']['title'])}
**Description**
{block(c['youtube']['description'])}
**Tags**
{block(', '.join(c['youtube']['tags']))}

---
## Vertical video (`short.mp4`): same file on all three

**YouTube Shorts** title
{block(c['youtube_shorts']['title'])}
description
{block(c['youtube_shorts']['description'])}

**TikTok** (turn on **AI-generated content** under "More options")
{block(c['tiktok'])}

**Instagram Reel** (cover: `thumbnail.png`, Share to feed on)
{block(c['instagram'])}
""")
