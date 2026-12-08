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
