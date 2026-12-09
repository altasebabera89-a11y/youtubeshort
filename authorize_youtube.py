#!/usr/bin/env python3
"""Create a YouTube upload OAuth token for GitHub Actions."""

from __future__ import annotations

import argparse
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Authorize this project to upload YouTube Shorts."
    )
    parser.add_argument(
        "client_secrets",
        type=Path,
        help="OAuth 2.0 desktop-client JSON downloaded from Google Cloud.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("youtube_token.json"),
        help="Where to save the authorized-user JSON (default: youtube_token.json).",
    )
    args = parser.parse_args()

    if not args.client_secrets.is_file():
        parser.error(f"Client-secrets file not found: {args.client_secrets}")

    flow = InstalledAppFlow.from_client_secrets_file(
        str(args.client_secrets),
        scopes=SCOPES,
    )
    credentials = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    if not credentials.refresh_token:
        raise RuntimeError(
            "Google did not return a refresh token. Revoke this app's access from "
            "your Google Account security settings, then run this script again."
        )

    args.output.write_text(credentials.to_json(), encoding="utf-8")
    print(f"Authorized YouTube upload credentials saved to {args.output}")
    print(
        "Replace the YOUTUBE_TOKEN_JSON GitHub secret with the complete contents "
        "of this file."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
