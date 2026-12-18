# Weekly batch runbook (runs every Thursday for the NEXT Monday to Sunday)

Schedule (GMT+7, Joy 19/11, replaces earlier slots):
- 06:30 daily, YouTube Shorts + TikTok + Instagram: "5 new words" Short in the format of the first Short that hit 1K views ("5 words almost everyone says wrong"): hook card with a challenge title, then WORD 1/5 to 5/5 (wrong vs right, IPA, syllables, meaning, picture scene with Fury, example sentence), end card "How many did you get right? 👇" + site link. Build with shorts/gen.py (s_hook, v_word, end card pattern of T4 / CN) and set a sunburst cover from shorts/cover.py as the YouTube thumbnail. 5 words on one useful theme each day, never repeated.
- 19:30 daily: topic video. YouTube Shorts + TikTok + Instagram get the topic Short (rigged animation skits from anim/rig_spec.py: everyday mistakes, real situations, and the website feature episodes); YouTube also keeps the long podcast at 19:30 (Mon to Fri podcast, Sat/Sun weekend special) so the podcast playlists keep growing.
- Podcast chapter clips (podcast/clips.py) are paused; the evening TikTok/Instagram slot now carries the topic Short.
- 12:30 Tue/Thu/Sat carousels on Instagram and TikTok photo mode stay until 02/12. From 03/12 the 12:30 slot is DAILY and follows CURRICULUM.md (Mon/Thu Spot the words scene, Tue/Fri grammar pack, Wed picture grid, Sat situation card, Sun weekly recap quiz). Every week has ONE theme from the 12 week cycle in CURRICULUM.md and all slots follow it without repeating words.
- The 11:30 "Leo's trip" series already scheduled 23/11 to 02/12 runs as is; after that, website feature episodes go into the 19:30 topic rotation (no 11:30 slot).

1. `FV_TTS_KEY=... ./setup.sh`
2. Pick topics for conversion, value and fun:
   - Source A, Joy's website english.fastfuriousmarkets.com: build each week around real site features so every video ends with a concrete thing to do there (IPA sounds with her own recorded audio, shadowing passages on work, weather, food, family, school, health, travel, negotiation, interviews, finance and e-commerce, the Ngành nghề career English packs, City Survival speaking game, smart review, level test, 30 day challenge). Fetch the site to check what exists; never promise a feature that is not live.
   - Source B, vidIQ: keyword research (max 2 calls) for search volume and competition; outlier search on English learning channels for proven hooks, then remix with Fury (never copy).
   - Pick topics where real search demand meets a site feature. Avoid anything already used (podcast/ep*.py, shorts_spec.py, carousel_spec.py, clips.py).
3. Write podcast/epN.py for 5 weekday podcasts (aim 12 to 15 min: 120 to 150 lines) and 2 weekend specials (aim 15 to 20 min) using ep4.py / ep8.py / ep9.py as the pattern (SCENES, PARTS, VOCAB, "pause" lines).
   Weekend ideas to rotate: City Survival style game, Shadow With Me, English level test, 30 day challenge check in, Career English, Fury's café roleplay.
4. Build on GitHub for free: write every build command of the week into queue.sh (podcasts, rig Shorts, shorts2, clips, covers, thumbnails, carousels), commit and push. The "Build week" workflow renders, masters audio to -14 LUFS and uploads to R2 week/<date>/ with MANIFEST.txt. Only preview a few frames locally (rigshort.py --preview) before pushing. Voiceover is FREE on GitHub (podcast/tts_free.py, edge-tts). Never render audio in the Claude session and never call the fv-tts worker directly: it bills Workers AI usage (cost about 15 USD in November 2026).
5. Thumbnails: add entries to podcast/thumb_seo.py EPS/BG, run `python3 thumb_seo.py N ...` in /home/claude/fv/pod.
6. Morning Shorts: 7 "5 new words" Shorts with shorts/gen.py (one theme each, challenge title, sunburst cover via shorts/cover.py). Evening topic Shorts: 7 rig skits in anim/rig_spec.py (mix everyday mistakes, real situations and website feature episodes), each with a sunburst cover too.
7. Carousels: 3 entries in carousel_spec.py, `python3 carousel.py`.
8. Media is already in R2 (week/<date>/ from the workflow): enable managed r2.dev domain, import to vidIQ (video_upload / upload_image), DISABLE the domain again.
9. vidIQ drafts (0 credits): podcasts YouTube only with thumbnailImageId, chapters, IPA vocab, quiz, site link, tags; Shorts to YouTube (title, cover as thumbnail, own description) + TikTok (PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true) + Instagram; carousels to Instagram AND TikTok photo mode (same images, separate TikTok caption with its own title up to 90 characters, PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, autoAddMusic true (Joy chose yes on 12/11)). Max 5 hashtags. No dashes in any text.
10. Joy pre-approved every week (18/12/2026): no drafts waiting for review. After the frame check, publish TikTok and Instagram at once in vidIQ and queue YouTube in yt_queue.json (api jobs). Tell Joy only the summary, or stop if a build failed or a frame looks wrong.
11. Commit new episode/spec files to this repo.
12. Playlists are sorted automatically by the "Playlists (auto)" workflow using playlists.json. When creating drafts, add every new YouTube title to "map" in playlists.json with its playlist (exact title), so sorting never depends on guessing; add a rule only when a new series starts. Fury Markets channels use playlists-fm.json and playlists-fmg.json the same way (their weekly batch adds titles to those maps).

Content rules: no copyrighted material, nothing illegal, no guarantees or luring claims, no dashes, Fury in every visual, IPA for every key word, global audience.

## No duplicate content (Joy's rule, 12/11)
- Every post must be unique on its platform. Never reuse the same video, the same phrase list or the same hook twice.
- On TikTok and Instagram the same day: the 06:30 five words Short, the 12:30 carousel and the 19:30 topic Short must cover DIFFERENT topics or angles, with no repeated words or example sentences.
- Carousels use topics that are not in that week's Shorts; clips use chapters whose phrases are not shown in the Shorts.
- Before drafting, list every hook and phrase of the week and remove overlaps.

## Two streams (Joy, 13/11)
1. (Superseded 19/11 by the schedule at the top.) Regular stream: 06:30 five words Shorts, 19:30 topic Shorts plus podcasts, 12:30 carousels. Each video goes in its existing playlist. From now on the 06:30 Shorts use the rigged animation (anim/rigshort.py, specs in anim/rig_spec.py): dialogue in the first second, a relatable wrong line, one correction with an IPA card, a funny payoff, comment question.
2. Website PR episodes (from 03/12 inside the 19:30 topic rotation; 11:30 only for the series already scheduled) (YouTube Shorts + TikTok + Instagram Reels): series "Leo's trip" style episodes that show one real site feature each on a phone mockup (screens captured from the live site in EN mode with anim/site/*.py, tap rings and gentle zoom, no jitter). Use site characters and outfits (anim/av, SETS from the site incl. Costumes of the world), Action Stage frames, the phone widget, map, travel, scan, read, shadowing. Each episode teases the next one (`next=` in the spec) so viewers binge the series. Put them in the playlist "Fury shows the website".

Every rig Short ends with the automatic outro (Follow @FuryVocab + Next teaser, both characters wave), so no video ends abruptly.
Before capturing site screens, check EN mode for leftover Vietnamese; small text fixes go into web/fixes_en.py and are deployed through the fastfurious-english-yt edge worker (web/yt_worker.js).

## Performance learnings (Joy's stats, 19/11) — apply every week
- YouTube Shorts winners all use a CHALLENGE or MISTAKE hook with a big bold title on the sunburst cover and Fury large: "You say it wrong" (1K views), "Silent letters" (293), "B2 listening, no subtitles" (218). Shorts built from podcast scenes with a small caption box flop on YouTube (4 to 45 views).
  -> Every YouTube Short: title framed as a test or a mistake ("You say it wrong", "Can you…", "Stop saying…", "90% get this wrong"), and set a sunburst cover made with shorts/cover.py (big 2 line title, Fury large, one prop) as thumbnailImageId in the YouTube draft (free). The first second of the video must show the same big hook text.
  -> Do not post podcast scene cutdowns as YouTube Shorts; those cutdowns go to TikTok and Instagram only.
- TikTok: most posts sit at 100 to 150 plays; the ones that broke 300 are practical speaking situations people face (job interview "Tell me about yourself", small talk "How's it going?"). Prioritize real situation topics (interview, work chat, travel problems, complaints, phone calls) for clips and PR episodes.
- Long podcasts get 0 to 18 views so far (new channel, search driven). Keep the daily schedule, but make titles search phrases people type ("English listening practice", "job interview English conversation"), pin a comment on every Short linking its full episode, and end each Short with "Full episode on the channel".

## Thumbnails for Shorts (updated 18/12/2026, free)
YouTube thumbnails are now set by the GitHub uploader (scripts/yt_upload.py calls thumbnails.set with the item's "cover_key" or "cover_url"), so vidIQ thumbnail calls (5 credits each) are no longer used for any item that has an "api" job.
- Every "api" job in yt_queue.json MUST carry "cover_key" (week/<run date>/<item>_cover.jpg) so the cover is applied at upload.
- Never call vidiq_update_video_thumbnail for api items. Use it only for legacy items without "api", and only if vidiq_balance shows enough credits.
- The uploader prints "thumbnail: set" or "thumbnail: not set" in its log; check the "YouTube queue (API, free)" run if a cover looks missing.

## Fury VS cards (Joy 20/11, learned from @learntrainenglish / Vocab app, remixed, never copied)
Format that works for them: one confusing pair, split screen in two soft colours, 5 short collocations per side, each with an icon, a fill in the blank question in the caption, a one line rule.
Our version: shorts/vs.py (1080x1350): pair + IPA, 5 items per side with emoji icons, "= rule" line, Fury thinking in the middle, FuryVocab badge.
Use (Joy 20/11): one VS card EVERY DAY at 17:30 GMT+7 as an Instagram + TikTok photo post (TikTok: PUBLIC_TO_EVERYONE, allowComment, musicUsageConfirmed, autoAddMusic true, isAiGenerated false). Already scheduled through 31/12/2026 (20/11 say/tell posted; 21 to 26/11 in vs.py CARDS; 27/11 to 31/12 in shorts/dec_spec.py). From January, the weekly batch adds 7 new pairs per week (never reuse any pair in vs.py or dec_spec.py). Give Joy the Instagram caption to reuse on Threads.
Caption pattern: "A or B? Fill in the blanks: ___ x, ___ y, ___ z." + one line rule + "Answers in the comments 👇" + site link, max 5 hashtags.
Pairs queue (never repeat, never copy their exact pair lists): say/tell, borrow/lend, bring/take, look/see/watch, listen/hear, rob/steal, remember/remind, fun/funny, lose/miss, make/do (our own items), raise/rise, affect/effect, job/work, travel/trip/journey, already/yet.

## Pacing and no overlap (Joy 20/11: "không trùng, tuân thủ nền tảng, tránh đăng dồn dập")
- Max 4 posts per day per account (TikTok @FuryVocab, Instagram @furyvocab), at least 2 hours apart. Fixed slots GMT+7: 06:30 Short, 12:30 photo post (11:30 PR episode instead until 02/12), 17:30 VS card, 19:30 topic Short. YouTube: 06:30 Short + 19:30 Short + podcast.
- Never add a 5th post to a day. If vidIQ returns pacing "too_close", move the post to another day's free slot, not one hour later.
- Before drafting, run vidiq_social_post_list for the week (both FuryVocab accounts) and check: no same topic, phrase list or word on the same day; no pair/topic repeated within 30 days across Shorts, carousels and VS cards.
- 20/11 fixes: carousels that sat 1 hour after the 11:30 PR episode moved into the 12:30 photo slot: 06/12 Email English, 07/12 Stop saying sorry, 08/12 Texting, 09/12 Travel 6 phrases (IG, was same day as the travel Short on 21/11), 10/12 Make or do, 11/12 Food idioms. Spot the words living room back to 03/12 12:30. 31/12 VS make/do replaced by END vs FINISH (draft, waiting for Joy) because make/do carousel runs 10/12.
- So the 12:30 slot is full 03/12 to 11/12; CURRICULUM.md photo formats start 12/12. Already used, do not repeat: in/on/at time (05/12), present perfect (04/12), living room scene (03/12), make/do, much/many, since/for.

## YouTube uploads go through GitHub (from 17/12/2026)
Tested 17/12: uploads with Joy's own Google Cloud project stay public (f10_drinks, youtu.be/RxnQFE4dXhE). So YouTube no longer goes through vidIQ and has no daily cap of 3.
- When Joy says "duyệt hết": publish only the TikTok and Instagram destinations in vidIQ. Do NOT publish YouTube destinations in vidIQ.
- Append every YouTube item to yt_queue.json with an "api" job (all fields filled, English only, no dashes):
  {"item", "air": "YYYY-MM-DD HH:MM" (GMT+7), "channel": "FuryVocab" | "Fury Markets" | "Fury Markets Global", "status": "pending", "prio",
   "api": {"r2_key": "week/<run date>/<item>.mp4" (or "url": public https link), "cover_key": "week/<run date>/<item>_cover.jpg" (or "cover_url"), "title" (max 100, Shorts end with #shorts),
           "description", "tags": [...], "categoryId": "27"}}
- The GitHub workflow "YouTube queue (API, free)" runs daily at 16:00 GMT+7 and uploads the next 48 hours, scheduled for each air time. Playlists (auto) then sorts them. No Claude run is needed.
- Items without "api" (added before 17/12) are still sent by the scheduled task "YouTube queue 3 kênh" through vidIQ until they run out.
