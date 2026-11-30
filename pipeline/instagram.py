"""Post an episode's short.mp4 to Instagram as a Reel (Instagram API with Instagram Login).

    python -m pipeline.instagram videos/001-internet-origin [...]

Env: IG_USER_ID, IG_ACCESS_TOKEN (long-lived), GITHUB_REPOSITORY, optional IG_API_VERSION.
The video is fetched by Instagram from the episode's GitHub Release (short.mp4).
Writes videos/<slug>/instagram.json so the same episode is never posted twice.
Refreshes the access token and writes it to $IG_NEW_TOKEN_FILE (the workflow stores it).
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

from pipeline.captions import captions

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = f"https://graph.instagram.com/{os.environ.get('IG_API_VERSION', 'v23.0')}"


def check(r):
    if r.status_code >= 400:
        sys.exit(f"Instagram API error {r.status_code}: {r.text[:500]}")
    return r.json()


def release_asset_url(slug, name="short.mp4"):
    """Resolve the Release download link to its final (signed) URL so Instagram can fetch it directly."""
    url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/{slug}/{name}"
    for _ in range(5):
        r = requests.head(url, allow_redirects=False, timeout=30)
        if r.status_code in (301, 302, 303, 307, 308):
            url = r.headers["Location"]
        elif r.status_code == 200:
            return url
        else:
            sys.exit(f"Release asset not reachable ({r.status_code}): {url}")
    return url


def post(video_dir, user, token):
    video_dir = os.path.abspath(video_dir)
    slug = os.path.basename(video_dir)
    record = os.path.join(video_dir, "instagram.json")
    if os.path.exists(record):
        print(f"[{slug}] already on Instagram, skipping")
        return
    meta = json.load(open(os.path.join(video_dir, "metadata.json")))
    if not meta.get("short"):
        print(f"[{slug}] no short defined, skipping")
        return
    caption = captions(meta, meta["description"])["instagram"]
    url = release_asset_url(slug)
    c = check(requests.post(f"{API}/{user}/media", data={
        "media_type": "REELS", "video_url": url, "caption": caption,
        "share_to_feed": "true", "access_token": token}, timeout=60))
    cid = c["id"]
    print(f"[{slug}] container {cid} created, waiting for Instagram to process the video")
    for _ in range(60):  # up to ~10 minutes
        st = check(requests.get(f"{API}/{cid}", params={"fields": "status_code,status", "access_token": token},
                                timeout=30))
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"[{slug}] Instagram could not process the video: {st}")
        time.sleep(10)
    else:
        sys.exit(f"[{slug}] Instagram processing timed out")
    pub = check(requests.post(f"{API}/{user}/media_publish", data={"creation_id": cid, "access_token": token},
                              timeout=60))
    link = check(requests.get(f"{API}/{pub['id']}", params={"fields": "permalink", "access_token": token},
                              timeout=30)).get("permalink")
    print(f"[{slug}] posted to Instagram: {link}")
    with open(record, "w") as f:
        json.dump({"id": pub["id"], "url": link, "posted_at": datetime.now(timezone.utc).isoformat()}, f, indent=2)


def refresh(token):
    r = requests.get("https://graph.instagram.com/refresh_access_token",
                     params={"grant_type": "ig_refresh_token", "access_token": token}, timeout=30)
    if r.ok and os.environ.get("IG_NEW_TOKEN_FILE"):
        with open(os.environ["IG_NEW_TOKEN_FILE"], "w") as f:
            f.write(r.json()["access_token"])
        print("access token refreshed (valid ~60 more days)")
    elif not r.ok:
        print(f"::warning::could not refresh Instagram token: {r.text[:200]}")


if __name__ == "__main__":
    user, token = os.environ.get("IG_USER_ID"), os.environ.get("IG_ACCESS_TOKEN")
    if not user or not token:
        sys.exit("IG_USER_ID / IG_ACCESS_TOKEN secrets are not set")
    for d in sys.argv[1:]:
        post(d, user, token)
    refresh(token)
