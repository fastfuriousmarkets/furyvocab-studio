# Weekly batch runbook (runs every Thursday for the NEXT Monday to Sunday)

Schedule (GMT+7): Shorts 06:30 daily (YouTube + TikTok + Instagram), Instagram carousel 12:30 Tue/Thu/Sat, long video 19:30 daily on YouTube (Mon to Fri podcast, Sat/Sun weekend special), plus a 9:16 clip of that day's long video at 19:30 on TikTok + Instagram (podcast/clips.py: pick one chapter of 50 to 150 seconds per day).

1. `FV_TTS_KEY=... ./setup.sh`
2. Pick topics for conversion, value and fun:
   - Source A, Joy's website english.fastfuriousmarkets.com: build each week around real site features so every video ends with a concrete thing to do there (IPA sounds with her own recorded audio, shadowing passages on work, weather, food, family, school, health, travel, negotiation, interviews, finance and e-commerce, the Ngành nghề career English packs, City Survival speaking game, smart review, level test, 30 day challenge). Fetch the site to check what exists; never promise a feature that is not live.
   - Source B, vidIQ: keyword research (max 2 calls) for search volume and competition; outlier search on English learning channels for proven hooks, then remix with Fury (never copy).
   - Pick topics where real search demand meets a site feature. Avoid anything already used (podcast/ep*.py, shorts_spec.py, carousel_spec.py, clips.py).
3. Write podcast/epN.py for 5 weekday podcasts (aim 12 to 15 min: 120 to 150 lines) and 2 weekend specials (aim 15 to 20 min) using ep4.py / ep8.py / ep9.py as the pattern (SCENES, PARTS, VOCAB, "pause" lines).
   Weekend ideas to rotate: City Survival style game, Shadow With Me, English level test, 30 day challenge check in, Career English, Fury's café roleplay.
4. Build: `cd /home/claude/fv/pod && ./build.sh epN` (one at a time). Check 4 frames per episode.
5. Thumbnails: add entries to podcast/thumb_seo.py EPS/BG, run `python3 thumb_seo.py N ...` in /home/claude/fv/pod.
6. Shorts: add 7 entries to SHORTS and COVERS in shorts_spec.py (each Short teases that day's long video), render covers with shorts/cover.py from /home/claude/fv/covers, then `python3 shorts2.py name ...`.
7. Carousels: 3 entries in carousel_spec.py, `python3 carousel.py`.
8. Upload media to R2 bucket furyvocab-media, enable managed r2.dev domain, import to vidIQ (video_upload / upload_image), DISABLE the domain again.
9. vidIQ drafts (0 credits): podcasts YouTube only with thumbnailImageId, chapters, IPA vocab, quiz, site link, tags; Shorts to YouTube (title, cover as thumbnail, own description) + TikTok (PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true) + Instagram; carousels to Instagram AND TikTok photo mode (same images, separate TikTok caption with its own title up to 90 characters, PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, autoAddMusic true (Joy chose yes on 12/11)). Max 5 hashtags. No dashes in any text.
10. Never publish without Joy's approval of the drafts. Send her a summary table + playlist mapping and wait for "duyệt hết".
11. Commit new episode/spec files to this repo.

Content rules: no copyrighted material, nothing illegal, no guarantees or luring claims, no dashes, Fury in every visual, IPA for every key word, global audience.

## No duplicate content (Joy's rule, 12/11)
- Every post must be unique on its platform. Never reuse the same video, the same phrase list or the same hook twice.
- On TikTok and Instagram the same day: the 06:30 Short, the 12:30 carousel and the 19:30 clip must cover three DIFFERENT topics or angles, with no repeated example sentences.
- Carousels use topics that are not in that week's Shorts; clips use chapters whose phrases are not shown in the Shorts.
- Before drafting, list every hook and phrase of the week and remove overlaps.
