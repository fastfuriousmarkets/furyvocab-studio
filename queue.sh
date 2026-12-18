# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 04 Jan to 10 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w02.json && python3 $R/shorts/cover.py $R/shorts/covers_w02b.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 52 53 54 55 56 57 58) || echo "FAIL thumbs"
python3 photo/w02.py || echo "FAIL photo posts"
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan during_while wait_expect ago_before so_such everyday_every_day stay_live usedto_getusedto) || echo "FAIL vs cards"
(cd /home/claude/fv/pod && python3 fivewords.py w0104_food w0105_shopping w0106_weather w0107_tech w0108_feelings w0109_hobbies w0110_health) || echo "FAIL fivewords"
for r in r53_feedback r54_leaking_sink r55_charger r56_say_no r57_weather_chat r58_meet_parents r59_career_packs; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep52 ep53 ep54 ep55 ep56 ep57 ep58; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
