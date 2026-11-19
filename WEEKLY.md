# Weekly batch runbook (runs every Thursday for the NEXT Monday to Sunday)

Schedule (GMT+7): Shorts 06:30 daily (regular stream, keeps the existing playlists fed) (YouTube + TikTok + Instagram), Instagram carousel 12:30 Tue/Thu/Sat, long video 19:30 daily on YouTube (Mon to Fri podcast, Sat/Sun weekend special), plus a 9:16 clip of that day's long video at 19:30 on TikTok + Instagram (podcast/clips.py: pick one chapter of 50 to 150 seconds per day).

1. `FV_TTS_KEY=... ./setup.sh`
2. Pick topics for conversion, value and fun:
   - Source A, Joy's website english.fastfuriousmarkets.com: build each week around real site features so every video ends with a concrete thing to do there (IPA sounds with her own recorded audio, shadowing passages on work, weather, food, family, school, health, travel, negotiation, interviews, finance and e-commerce, the Ngành nghề career English packs, City Survival speaking game, smart review, level test, 30 day challenge). Fetch the site to check what exists; never promise a feature that is not live.
   - Source B, vidIQ: keyword research (max 2 calls) for search volume and competition; outlier search on English learning channels for proven hooks, then remix with Fury (never copy).
   - Pick topics where real search demand meets a site feature. Avoid anything already used (podcast/ep*.py, shorts_spec.py, carousel_spec.py, clips.py).
3. Write podcast/epN.py for 5 weekday podcasts (aim 12 to 15 min: 120 to 150 lines) and 2 weekend specials (aim 15 to 20 min) using ep4.py / ep8.py / ep9.py as the pattern (SCENES, PARTS, VOCAB, "pause" lines).
   Weekend ideas to rotate: City Survival style game, Shadow With Me, English level test, 30 day challenge check in, Career English, Fury's café roleplay.
4. Build on GitHub for free: write every build command of the week into queue.sh (podcasts, rig Shorts, shorts2, clips, covers, thumbnails, carousels), commit and push. The "Build week" workflow renders, masters audio to -14 LUFS and uploads to R2 week/<date>/ with MANIFEST.txt. Only preview a few frames locally (rigshort.py --preview) before pushing.
5. Thumbnails: add entries to podcast/thumb_seo.py EPS/BG, run `python3 thumb_seo.py N ...` in /home/claude/fv/pod.
6. Shorts: add 7 entries to SHORTS and COVERS in shorts_spec.py (each Short teases that day's long video), render covers with shorts/cover.py from /home/claude/fv/covers, then `python3 shorts2.py name ...`.
7. Carousels: 3 entries in carousel_spec.py, `python3 carousel.py`.
8. Media is already in R2 (week/<date>/ from the workflow): enable managed r2.dev domain, import to vidIQ (video_upload / upload_image), DISABLE the domain again.
9. vidIQ drafts (0 credits): podcasts YouTube only with thumbnailImageId, chapters, IPA vocab, quiz, site link, tags; Shorts to YouTube (title, cover as thumbnail, own description) + TikTok (PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true) + Instagram; carousels to Instagram AND TikTok photo mode (same images, separate TikTok caption with its own title up to 90 characters, PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, autoAddMusic true (Joy chose yes on 12/11)). Max 5 hashtags. No dashes in any text.
10. Never publish without Joy's approval of the drafts. Send her a summary table + playlist mapping and wait for "duyệt hết".
11. Commit new episode/spec files to this repo.
12. Playlists are sorted automatically by the "Playlists (auto)" workflow using playlists.json. When creating drafts, add every new YouTube title to "map" in playlists.json with its playlist (exact title), so sorting never depends on guessing; add a rule only when a new series starts. Fury Markets channels use playlists-fm.json and playlists-fmg.json the same way (their weekly batch adds titles to those maps).

Content rules: no copyrighted material, nothing illegal, no guarantees or luring claims, no dashes, Fury in every visual, IPA for every key word, global audience.

## No duplicate content (Joy's rule, 12/11)
- Every post must be unique on its platform. Never reuse the same video, the same phrase list or the same hook twice.
- On TikTok and Instagram the same day: the 06:30 Short, the 12:30 carousel and the 19:30 clip must cover three DIFFERENT topics or angles, with no repeated example sentences.
- Carousels use topics that are not in that week's Shorts; clips use chapters whose phrases are not shown in the Shorts.
- Before drafting, list every hook and phrase of the week and remove overlaps.

## Two streams (Joy, 13/11)
1. Regular stream, never paused: 06:30 Shorts that tease the day's podcast, 19:30 podcasts and weekend specials, 19:30 clips, 12:30 carousels. Each video goes in its existing playlist. From now on the 06:30 Shorts use the rigged animation (anim/rigshort.py, specs in anim/rig_spec.py): dialogue in the first second, a relatable wrong line, one correction with an IPA card, a funny payoff, comment question.
2. Website PR stream, 11:30 daily (YouTube Shorts + TikTok + Instagram Reels): series "Leo's trip" style episodes that show one real site feature each on a phone mockup (screens captured from the live site in EN mode with anim/site/*.py, tap rings and gentle zoom, no jitter). Use site characters and outfits (anim/av, SETS from the site incl. Costumes of the world), Action Stage frames, the phone widget, map, travel, scan, read, shadowing. Each episode teases the next one (`next=` in the spec) so viewers binge the series. Put them in the playlist "Fury shows the website".

Every rig Short ends with the automatic outro (Follow @FuryVocab + Next teaser, both characters wave), so no video ends abruptly.
Before capturing site screens, check EN mode for leftover Vietnamese; small text fixes go into web/fixes_en.py and are deployed through the fastfurious-english-yt edge worker (web/yt_worker.js).

## Performance learnings (Joy's stats, 19/11) — apply every week
- YouTube Shorts winners all use a CHALLENGE or MISTAKE hook with a big bold title on the sunburst cover and Fury large: "You say it wrong" (1K views), "Silent letters" (293), "B2 listening, no subtitles" (218). Shorts built from podcast scenes with a small caption box flop on YouTube (4 to 45 views).
  -> Every YouTube Short: title framed as a test or a mistake ("You say it wrong", "Can you…", "Stop saying…", "90% get this wrong"), and set a sunburst cover made with shorts/cover.py (big 2 line title, Fury large, one prop) as thumbnailImageId in the YouTube draft (free). The first second of the video must show the same big hook text.
  -> Do not post podcast scene cutdowns as YouTube Shorts; those cutdowns go to TikTok and Instagram only.
- TikTok: most posts sit at 100 to 150 plays; the ones that broke 300 are practical speaking situations people face (job interview "Tell me about yourself", small talk "How's it going?"). Prioritize real situation topics (interview, work chat, travel problems, complaints, phone calls) for clips and PR episodes.
- Long podcasts get 0 to 18 views so far (new channel, search driven). Keep the daily schedule, but make titles search phrases people type ("English listening practice", "job interview English conversation"), pin a comment on every Short linking its full episode, and end each Short with "Full episode on the channel".
