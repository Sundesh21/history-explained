# History Explained — automated video pipeline

Animated history explainers, written by Claude and rendered for free on GitHub Actions.

```
Claude (scheduled)  ->  videos/NNN-slug/ (script, animation code, metadata)  ->  git push
GitHub Actions      ->  real voice (edge-tts) -> Manim animation -> captions -> 1080p MP4
                    ->  GitHub Release with MP4 + thumbnail + copy-paste metadata
                    ->  (optional, after Google audit) direct upload to YouTube as private
You                 ->  watch, check facts, upload/publish in YouTube Studio
```

## Repo layout
| Path | What it is |
|---|---|
| `CHANNEL.md` | Style guide every episode follows |
| `RUN.md` | Exact steps Claude follows to make a new episode |
| `topics.md` | Topic queue (top unchecked = next episode) |
| `videos/NNN-slug/` | One episode: `script.json`, `scenes.py`, `metadata.json` |
| `pipeline/` | Voice, rendering, captions, thumbnail, upload code |
| `assets/fonts`, `assets/music` | Fonts (OFL) and optional background music |

## One-time setup

### 1. GitHub
- Create an **empty public repo** `history-explained` (public = unlimited free Actions minutes).
- Settings → Actions → General → Workflow permissions → **Read and write**.

### 2. YouTube channel
- Create the channel, then verify it with your phone at youtube.com/verify
  (needed for custom thumbnails and videos over 15 minutes).

### 3. Background music (optional)
- YouTube Studio → Audio Library → filter **"Attribution not required"**, download 3–5 calm
  instrumental tracks, put the `.mp3` files in `assets/music/`. The build picks one per video
  at low volume. No files = no music.

### 4. Direct upload to YouTube (optional, later)
Until a Google Cloud project passes YouTube's API audit, every video it uploads is **locked
private permanently**. So upload by hand from the GitHub Release at first. To automate later:
1. console.cloud.google.com → new project → enable **YouTube Data API v3**.
2. OAuth consent screen: External, add yourself, then **Publish app** ("In production"),
   otherwise the sign-in expires every 7 days.
3. Credentials → OAuth client ID → **Desktop app** → download `client_secret.json`.
4. On your laptop: `pip install google-auth-oauthlib` then
   `python scripts/get_refresh_token.py client_secret.json`.
5. Add secrets `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` in
   Settings → Secrets and variables → Actions.
6. Apply for the audit: "YouTube API Services – Audit and Quota Extension Form".
7. After approval, add the repo **variable** `YT_UPLOAD_ENABLED=true`
   (and optionally `YT_PRIVACY=unlisted`).

## Run locally
```bash
sudo apt install ffmpeg libpango1.0-dev libcairo2-dev pkg-config espeak-ng
mkdir -p ~/.fonts && cp assets/fonts/*.ttf ~/.fonts && fc-cache -f
pip install -r requirements.txt
python -m pipeline.build videos/001-internet-origin --quality preview   # fast 480p check
python -m pipeline.build videos/001-internet-origin --quality final     # 1080p
```
Output: `build/<slug>/final.mp4`, `thumbnail.png`, `captions.srt`.

## Rebuild an episode on GitHub
Actions → *Build & upload videos* → Run workflow → enter `videos/001-internet-origin`.
