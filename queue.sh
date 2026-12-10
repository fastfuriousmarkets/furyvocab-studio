# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 21 to 27 Dec 2026, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w52.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 38 39 40 41 42 43 44) || echo "FAIL thumbs"
python3 photo/w52.py || echo "FAIL photo posts"
(cd /home/claude/fv/pod && python3 fivewords.py w1221_work w1222_nature w1223_tech w1224_home w1225_food w1226_money w1227_party) || echo "FAIL fivewords"
for r in r39_gift_return r40_sick r41_present r42_workparty r43_slip r44_photo r45_running; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep38 ep39 ep40 ep41 ep42 ep43 ep44; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
