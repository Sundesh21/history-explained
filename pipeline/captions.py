"""Platform captions + hashtags, built from channel.json and an episode's metadata.json.

The vertical video (same on TikTok, Instagram, YouTube Shorts) and the long YouTube episode.
No caption sends viewers to another platform; each post stands on its own.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _uniq(tags):
    seen, out = set(), []
    for t in tags:
        t = t if t.startswith("#") else "#" + t
        if t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out


def _summary(description):
    """First paragraph of the YouTube description (the story in two sentences)."""
    return description.strip().split("\n\n")[0].strip()


def captions(meta, description):
    ch = json.load(open(os.path.join(ROOT, "channel.json")))
    brand, niche, topic = ch["brand_hashtag"], ch["niche_hashtags"], meta.get("hashtags", [])
    plat = ch.get("platform_hashtags", {})
    short = meta.get("short", {})
    hook = short.get("caption") or short.get("title") or meta["title"]
    summary = _summary(description)

    yt_tags = _uniq([brand, niche[0]] + topic[:1])
    shorts_tags = _uniq([brand, niche[0]] + topic[:1] + plat.get("youtube_shorts", []))
    tt_tags = _uniq([brand] + niche[:2] + plat.get("tiktok", []) + topic[:1])[:5]
    ig_tags = _uniq([brand] + niche + topic[:2] + plat.get("instagram", []))[:5]

    vertical_title = short.get("title") or meta["title"]
    return {
        "youtube": {"title": meta["title"],
                    "description": description.rstrip() + "\n\n" + " ".join(yt_tags),
                    "tags": meta.get("tags", [])},
        "youtube_shorts": {"title": vertical_title[:90],
                           "description": f"{summary}\n\n" + " ".join(shorts_tags)},
        "tiktok": f"{vertical_title}. {summary} " + " ".join(tt_tags),
        "instagram": f"{vertical_title}\n\n{summary}\n\n" + " ".join(ig_tags),
    }
