# Google  Sheet tutorial 
my firt tutorial github

## Shorts video generation

The pipeline uses Gemini image models for scene artwork. Image generation can be
rate-limited; if all configured models fail, the run stops instead of publishing
text-card fallback frames. Retry after the Gemini quota resets.

FFmpeg applies alternating zoom and pan motion to each image. Each scene's
caption and clip duration follow that scene's generated voiceover, so the video
does not add silence to reach a fixed minimum length. An original ambient music
bed is synthesized locally and mixed quietly under the narration.

If image generation fails with HTTP 429, inspect the Gemini error details in
the Actions log and check the API key's project/model quota and billing in
Google AI Studio. Switching fallback models cannot bypass a project-wide quota.
When an image request is exhausted on the Free Tier, the Google Sheet status
is set to `Quota Exceeded`. Restore the status to `Scripting` after enabling
billing or replacing the API key with one from a project that has image quota.

## GitHub Actions setup

Add these repository secrets under **Settings > Secrets and variables > Actions**:

| Secret | Required | Purpose |
| --- | --- | --- |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | Yes | Complete Google service-account JSON key. It is also used to open the configured Google Sheet. |
| `GEMINI_API_KEY` | Yes | Google AI Studio API key used for script and image generation. |
| `YOUTUBE_TOKEN_JSON` | No | Authorized YouTube OAuth JSON. Leave unset when testing video generation without publishing. |

The workflow writes the JSON secrets to temporary local files, validates them,
then removes them after the run. Do not commit `service_account.json`,
`youtube_token.json`, or generated credential files.

The scheduled workflow runs every six hours. It can also be started manually
from **Actions > Altershorts Continuous Pipeline > Run workflow**.

## Create a YouTube upload token

The downloaded `type: "service_account"` JSON is for Google Sheets and is not a
YouTube user-upload token. Uploading to YouTube requires OAuth 2.0 authorization
from the channel owner.

1. In Google Cloud Console, enable **YouTube Data API v3** for the project.
2. Open **APIs & Services > OAuth consent screen** and create an External app
   if the project does not have one. Add your Google account as a test user.
3. Open **APIs & Services > Credentials > Create credentials > OAuth client ID**
   and choose **Desktop app**.
4. Download the OAuth desktop-client JSON.
5. Install the authorization dependency and run:
   ```powershell
   python -m pip install google-auth-oauthlib google-api-python-client
   python authorize_youtube.py C:\path\to\downloaded-oauth-client.json
   ```
6. Sign in with the YouTube channel owner's Google account and approve upload
   access.
7. Open the generated `youtube_token.json`, copy its complete JSON contents,
   and replace the `YOUTUBE_TOKEN_JSON` repository secret with that complete
   content. Do not paste the downloaded OAuth client JSON into this secret.

The service-account JSON must remain separate from the YouTube OAuth token.
