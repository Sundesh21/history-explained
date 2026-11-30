"""Platform captions + hashtags, built from channel.json and an episode's metadata.json."""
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


def captions(meta, description):
    ch = json.load(open(os.path.join(ROOT, "channel.json")))
    brand, niche, topic = ch["brand_hashtag"], ch["niche_hashtags"], meta.get("hashtags", [])
    plat = ch.get("platform_hashtags", {})
    short = meta.get("short", {})
    hook = short.get("caption") or short.get("title") or meta["title"]

    yt_tags = _uniq([brand, niche[0]] + topic[:1])
    yt_desc = description.rstrip() + "\n\n" + " ".join(yt_tags)

    shorts_tags = _uniq([brand, niche[0]] + topic[:1] + plat.get("youtube_shorts", []))
    shorts_title = (short.get("title") or meta["title"])[:90]
    shorts_desc = f"{hook}\n\nFull story: {meta['title']} (on the channel)\n\n" + " ".join(shorts_tags)

    tt_tags = _uniq([brand] + niche[:2] + plat.get("tiktok", []) + topic[:1])[:5]
    tiktok = f"{hook} Full story on YouTube: {ch['handle']} " + " ".join(tt_tags)

    ig_tags = _uniq([brand] + niche + topic[:2] + plat.get("instagram", []))[:5]
    instagram = f"{hook}\n\nThe full story is on YouTube (link in bio).\n\n" + " ".join(ig_tags)

    return {
        "youtube": {"title": meta["title"], "description": yt_desc, "tags": meta.get("tags", [])},
        "youtube_shorts": {"title": shorts_title, "description": shorts_desc},
        "tiktok": tiktok,
        "instagram": instagram,
    }
