# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 11 Jan to 17 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w03.json && python3 $R/shorts/cover.py $R/shorts/covers_w03b.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 59 60 61 62 63 64 65) || echo "FAIL thumbs"
python3 photo/w03.py || echo "FAIL photo posts"
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan other_another although_despite lie_lay economic_economical afford_payfor like_as enough_too) || echo "FAIL vs cards"
(cd /home/claude/fv/pod && python3 fivewords.py w0111_city w0112_home w0113_school w0114_travel w0115_nature w0116_work w0117_animals) || echo "FAIL fivewords"
for r in r60_late_meeting r61_bank_account r62_phone_message r63_ipa_sounds r64_other_size r65_congratulate r66_taxi; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep59 ep60 ep61 ep62 ep63 ep64 ep65; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
