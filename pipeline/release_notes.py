"""Print the review notes for a GitHub Release: everything needed to upload by hand in YouTube Studio."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
vdir = os.path.abspath(sys.argv[1])
slug = os.path.basename(vdir)
meta = json.load(open(os.path.join(vdir, "metadata.json")))
info = json.load(open(os.path.join(ROOT, "build", slug, "build.json")))
m, s = divmod(int(info["duration"]), 60)
print(f"""**Length:** {m}:{s:02d} · **Voice:** {info['voice_engine']}

### Upload checklist
1. Download `{slug}.mp4` and `thumbnail.png` below.
2. YouTube Studio → Create → Upload video.
3. Paste the title and description, add the tags, set the thumbnail.
4. Audience: not made for kids. Category: Education.
5. Watch it once, check facts, then publish or schedule.

### Title
```
{meta['title']}
```

### Description
```
{info['description']}
```

### Tags
```
{', '.join(meta.get('tags', []))}
```
""")
