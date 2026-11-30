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


print(f"""**Full video:** {m}:{s:02d}{short} · **Voice:** {info['voice_engine']}

Files below: `final.mp4` (YouTube, 16:9) · `short.mp4` (TikTok / Reels / Shorts, 9:16) · `thumbnail.png` · `captions.srt`

Before posting: watch both videos once and double-check the facts.

---
## 1. YouTube: full video (`final.mp4` + `thumbnail.png`)
Audience: not made for kids · Category: Education · Altered or synthetic content: No (animation + AI voice narrating real history)

**Title**
{block(c['youtube']['title'])}
**Description**
{block(c['youtube']['description'])}
**Tags**
{block(', '.join(c['youtube']['tags']))}

## 2. YouTube Shorts (`short.mp4`)
**Title**
{block(c['youtube_shorts']['title'])}
**Description**
{block(c['youtube_shorts']['description'])}
After publishing the full video, link it to the Short (Shorts editor → Related video).

## 3. TikTok (`short.mp4`)
Turn on **AI-generated content** in "More options" (the voice is AI).
{block(c['tiktok'])}

## 4. Instagram Reels (`short.mp4`)
{block(c['instagram'])}
""")
