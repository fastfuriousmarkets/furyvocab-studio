# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 07 to 13 Dec 2026, theme FOOD (CURRICULUM week 2). Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w50.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 24 25 26 27 28 29 30) || echo "FAIL thumbs"
python3 photo/w50.py || echo "FAIL photo posts"
(cd /home/claude/fv/pod && python3 fivewords.py f07_kitchen f08_fruit f09_veggies f10_drinks f11_spices f12_bakery f13_taste) || echo "FAIL fivewords"
for r in r25_allergy r26_togo r27_stuffed r28_menu r29_lunch r30_delivery r31_compliment; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep24 ep25 ep26 ep27 ep28 ep29 ep30; do (cd /home/claude/fv/pod && ./build.sh $e) || echo "FAIL $e"; done
