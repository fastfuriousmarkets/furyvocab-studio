# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 14 to 20 Dec 2026, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w51.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 31 32 33 34 35 36 37) || echo "FAIL thumbs"
python3 photo/w51.py || echo "FAIL photo posts"
(cd /home/claude/fv/pod && python3 fivewords.py f14_school f15_shopping f16_transport f17_freetime f18_travel f19_health f20_people) || echo "FAIL fivewords"
for r in r32_raise r33_bus r34_deadline r35_wifi r36_gym r37_dog r38_heater; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep31 ep32 ep33 ep34 ep35 ep36 ep37; do (cd /home/claude/fv/pod && ./build.sh $e) || echo "FAIL $e"; done
