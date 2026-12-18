# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 18 Jan to 24 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w04.json && python3 $R/shorts/cover.py $R/shorts/covers_w04b.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 66 67 68 69 70 71 72) || echo "FAIL thumbs"
python3 photo/w04.py || echo "FAIL photo posts"
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan fewer_less bored_boring loose_lose worse_worst almost_most each_every until_by) || echo "FAIL vs cards"
(cd /home/claude/fv/pod && python3 fivewords.py w0118_food w0119_shopping w0120_health w0121_tech w0122_feelings w0123_freetime w0124_weather) || echo "FAIL fivewords"
for r in r67_extension r68_new_colleague r69_read_articles r70_library_book r71_noisy_neighbor r72_vet r73_parking; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep66 ep67 ep68 ep69 ep70 ep71 ep72; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
