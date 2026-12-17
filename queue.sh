# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 28 Dec 2026 to 03 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w01.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 45 46 47 48 49 50 51) || echo "FAIL thumbs"
python3 photo/w01.py || echo "FAIL photo posts"
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan) || echo "FAIL vs cards"
(cd /home/claude/fv/pod && python3 fivewords.py w1228_health w1229_city w1230_school w1231_freetime w0101_home w0102_travel w0103_work) || echo "FAIL fivewords"
for r in r46_wrong_email r47_leave_early r48_appointment r49_toast r50_level_test r51_reschedule r52_lost_bag; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep45 ep46 ep47 ep48 ep49 ep50 ep51; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
