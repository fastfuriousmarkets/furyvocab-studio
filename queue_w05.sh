# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 25 Jan to 31 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w05.json && python3 $R/shorts/cover.py $R/shorts/covers_w05b.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 73 74 75 76 77 78 79) || echo "FAIL thumbs"
python3 photo/w05.py || echo "FAIL photo posts"
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan tall_high clothes_cloth holiday_vacation choose_choice arrivein_arriveat breath_breathe soon_early) || echo "FAIL vs cards"
(cd /home/claude/fv/pod && python3 fivewords.py w0125_city w0126_home w0127_school w0128_travel w0129_work w0130_nature w0131_animals) || echo "FAIL fivewords"
for r in r74_my_mistake r75_pharmacy r76_shadowing r77_swap_shift r78_forgot_birthday r79_restroom r80_cinema; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep73 ep74 ep75 ep76 ep77 ep78 ep79; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
