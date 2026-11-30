"""Upload build/<slug>/final.mp4 to YouTube and record the result in videos/<slug>/youtube.json.

Needs env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN  (see README).
YT_PRIVACY: private (default) | unlisted | public
"""
import json
import os
import sys
from datetime import datetime, timezone

from pipeline.captions import captions

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube"]


def client():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YT_CLIENT_ID"],
                        client_secret=os.environ["YT_CLIENT_SECRET"], scopes=SCOPES)
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def upload(video_dir):
    from googleapiclient.http import MediaFileUpload
    video_dir = os.path.abspath(video_dir)
    slug = os.path.basename(video_dir)
    record = os.path.join(video_dir, "youtube.json")
    if os.path.exists(record):
        print(f"[{slug}] already uploaded, skipping")
        return
    out = os.path.join(ROOT, "build", slug)
    info = json.load(open(os.path.join(out, "build.json")))
    if info["voice_engine"] != "edge" or info["quality"] != "final":
        sys.exit(f"[{slug}] refusing to upload a preview build ({info})")
    meta = json.load(open(os.path.join(video_dir, "metadata.json")))
    privacy = os.environ.get("YT_PRIVACY", "private")
    body = {
        "snippet": {
            "title": meta["title"][:100],
            "description": captions(meta, info.get("description", meta["description"]))["youtube"]["description"][:4900],
            "tags": meta.get("tags", [])[:30],
            "categoryId": meta.get("category_id", "27"),  # 27 = Education
            "defaultLanguage": meta.get("language", "en"),
            "defaultAudioLanguage": meta.get("language", "en"),
        },
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False},
    }
    yt = client()
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(os.path.join(out, "final.mp4"),
                                                        chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        status, resp = req.next_chunk()
        if status:
            print(f"[{slug}] uploading {int(status.progress() * 100)}%")
    vid = resp["id"]
    print(f"[{slug}] uploaded: https://youtu.be/{vid} ({privacy})")
    try:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(os.path.join(out, "thumbnail.png"))).execute()
        print(f"[{slug}] thumbnail set")
    except Exception as e:  # custom thumbnails need a phone-verified channel
        print(f"[{slug}] WARNING: thumbnail not set ({e})")
    with open(record, "w") as f:
        json.dump({"id": vid, "url": f"https://youtu.be/{vid}", "privacy": privacy,
                   "uploaded_at": datetime.now(timezone.utc).isoformat()}, f, indent=2)


if __name__ == "__main__":
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
    if missing:
        print(f"::warning::YouTube secrets not set ({', '.join(missing)}); skipping upload")
        sys.exit(0)
    for d in sys.argv[1:]:
        upload(d)
