"""Run ONCE on your own computer to let the pipeline upload to your channel.

    pip install google-auth-oauthlib
    python scripts/get_refresh_token.py path/to/client_secret.json

A browser opens; sign in with the Google account that owns the YouTube channel
and pick the channel. Copy the three printed values into GitHub -> Settings ->
Secrets and variables -> Actions. Never commit client_secret.json.
"""
import json
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube"]

path = sys.argv[1] if len(sys.argv) > 1 else "client_secret.json"
flow = InstalledAppFlow.from_client_secrets_file(path, SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
cfg = json.load(open(path))
cfg = cfg.get("installed") or cfg.get("web")
print("\nAdd these as GitHub Actions secrets:\n")
print(f"YT_CLIENT_ID      = {cfg['client_id']}")
print(f"YT_CLIENT_SECRET  = {cfg['client_secret']}")
print(f"YT_REFRESH_TOKEN  = {creds.refresh_token}")
