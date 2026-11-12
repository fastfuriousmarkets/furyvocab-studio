# FuryVocab Studio

Toolkit that makes FuryVocab shorts, carousels and weekend podcasts for
TikTok, Instagram and YouTube (@FuryVocab), promoting english.fastfuriousmarkets.com.

No secrets are stored in this repo. Put them in environment variables:

| Variable | What it is |
|---|---|
| `FV_TTS_KEY` | key for the `fv-tts` Cloudflare worker (X-Key header) |
| `CF_API_TOKEN` | narrow Cloudflare token: Workers Scripts + R2 edit only |
| `CF_ACCOUNT_ID` | Cloudflare account id |

## Folders

- `shorts/` daily vocab content
  - `fury.js` the Fury character web component (poses: wave, point, think, warn, yay, oops, listen, speak)
  - `gen.py` slide templates + week 1 carousels and 9:16 videos (outputs `out/`, `videos/`)
  - `scenes.py`, `scenes2.py` illustrated scenes, one per word, Fury always in it
  - `w2.py` week 2 builder (outputs `out2/`)
  - `fonts/` Baloo 2 + Nunito (OFL)
- `podcast/` weekend long videos (16:9)
  - `ep1.py`, `ep2.py` scripts: `PARTS` (chapter, scene, lines) and `VOCAB` (word, scene, IPA, meaning)
  - `render.py` TTS + 1920x1080 frames (`EP=ep2 python3 render.py`)
  - `enc.py` per-scene encode, concat, chapters json (`EP=ep2 python3 enc.py`)
  - `thumb*.html` 1280x720 thumbnails
  - `tts_worker.js` the `fv-tts` worker (Workers AI, Deepgram Aura 2, voices helena / orion)
- `web/` website YouTube box
  - `yt_worker.js` + `yt_meta.json` worker `fastfurious-english-yt` on route `english.fastfuriousmarkets.com/*`, injects `patch_fv.js` on the home page only
  - To remove the YouTube box: delete that route. The main site worker is never touched.
- `scripts/` helpers: `shot.py` (Playwright screenshots), `mkvid.sh`, `tts.py`, `mkaudio.py`

## Requirements

Python 3.11+, `pip install playwright`, Chrome (`/usr/bin/google-chrome`), ffmpeg.

## Weekly runbook

1. Write the week: 5 weekday words/themes + 1 podcast script (`podcast/epN.py`), target 20 to 30 minutes.
2. Build shorts: `python3 shorts/gen.py` (or a copy of `w2.py` for the new week).
3. Build podcast: `EP=epN python3 podcast/render.py && EP=epN python3 podcast/enc.py`, then screenshot the thumbnail.
4. Check frames and listen to the start, middle and end.
5. Upload media to R2 bucket `furyvocab-media`, turn the r2.dev domain on, import into vidIQ (`video_upload`, `upload_image`), turn the domain off again.
6. Create vidIQ drafts: title scored 80+, SEO description with chapters, IPA vocab, quiz, site link, tags; time 19:30 GMT+7.
7. Joy approves each draft, then publish. Nothing is published without approval.
8. Add videos to playlists by hand in YouTube Studio (vidIQ has no playlist support).

## Content rules

No copyrighted material, nothing illegal, no guarantees or luring claims, no dashes in on-screen or caption text.
