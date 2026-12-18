# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 04 Jan to 10 Jan 2027, themes rotate day by day. Free voices only (edge-tts), paid worker fallback forbidden.
export FV_TTS_PAID_FALLBACK=0
R=$(pwd)
(mkdir -p /home/claude/fv/vs && cp shorts/vs.py shorts/jan_spec.py /home/claude/fv/vs/ && cd /home/claude/fv/vs && python3 vs.py jan during_while wait_expect ago_before so_such everyday_every_day stay_live usedto_getusedto) || echo "FAIL vs cards"
