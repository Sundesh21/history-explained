"""Print `videos=<space separated dirs>` for the GitHub Actions workflow.

A video is pending when it has script.json, no youtube.json, and metadata.json has no "draft": true.
If CHANGED_FILES points to a list of changed paths (from git diff), only those folders count.
Pass a folder to force just that one.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

forced = sys.argv[1].strip().rstrip("/") if len(sys.argv) > 1 else ""
if forced:
    dirs = [forced]
else:
    changed = None
    if os.environ.get("CHANGED_FILES"):
        changed = {"/".join(line.split("/")[:2]) for line in open(os.environ["CHANGED_FILES"]) if line.strip()}
    dirs = []
    for d in sorted(glob.glob(os.path.join(ROOT, "videos", "*"))):
        if not os.path.exists(os.path.join(d, "script.json")) or os.path.exists(os.path.join(d, "youtube.json")):
            continue
        meta = json.load(open(os.path.join(d, "metadata.json")))
        if meta.get("draft"):
            continue
        if changed is not None and os.path.relpath(d, ROOT) not in changed:
            continue
        dirs.append(os.path.relpath(d, ROOT))
print("videos=" + " ".join(dirs))
