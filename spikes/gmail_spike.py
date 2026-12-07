"""Gmail spike: will Berkeley's Google Workspace let my own OAuth app read my inbox?

Pass: the consent screen completes on your @berkeley.edu account and you list 5 inbox threads.
Run:  python -m spikes.gmail_spike

One-time GCP setup (console.cloud.google.com):
  1. New project -> APIs & Services -> enable "Gmail API"
  2. OAuth consent screen -> External -> add your Berkeley address as a test user
  3. Credentials -> Create OAuth client ID -> "Desktop app" -> download JSON as ./credentials.json
  Later (real app, not this spike): publish the app to "In production" so refresh tokens
  stop expiring after ~7 days. You'll click through an "unverified app" warning; that's fine for personal use.
"""

from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from spikes.common import ROOT, save_fixture

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
CREDS_FILE = ROOT / "credentials.json"
TOKEN_FILE = ROOT / "token.json"


def get_creds() -> Credentials:
    # TODO 1: standard installed-app flow:
    #   - if TOKEN_FILE exists: Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    #   - if expired with a refresh_token: creds.refresh(Request())
    #   - otherwise: InstalledAppFlow.from_client_secrets_file(CREDS_FILE, SCOPES).run_local_server(port=0)
    #   - write creds.to_json() to TOKEN_FILE
    # Sign in with your BERKELEY account in the browser window.
    # "Access blocked: ... admin has restricted" = Berkeley blocks it -> fallback is forwarding to personal Gmail.
    raise NotImplementedError


def main():
    if not CREDS_FILE.exists():
        raise SystemExit("Download the Desktop OAuth client JSON to ./credentials.json first (see docstring).")
    creds = get_creds()
    service = build("gmail", "v1", credentials=creds)

    # TODO 2: service.users().getProfile(userId="me").execute() -> confirm which address you're authed as

    # TODO 3: service.users().threads().list(userId="me", labelIds=["INBOX"], maxResults=5).execute()

    # TODO 4: for each thread, threads().get(userId="me", id=..., format="metadata",
    #         metadataHeaders=["From", "To", "Cc", "Subject", "Date"]).execute()
    #         Print From/Subject per message, and who sent the LAST message in the thread.
    #         That's the core signal for your "needs reply" rules.

    # TODO 5: save_fixture("gmail_threads_metadata", ...)
    #         Scrub hard before anything goes into fixtures/scrubbed/: these are real people's emails.


if __name__ == "__main__":
    main()
