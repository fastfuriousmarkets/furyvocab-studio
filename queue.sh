# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Rebuild for week 14 to 20 Dec 2026: Ep35 to Ep37 failed on edge-tts rate limits. Free voices only.
export FV_TTS_PAID_FALLBACK=0
for e in ep35 ep36 ep37; do ok=0; for n in 1 2 3 4; do (cd /home/claude/fv/pod && ./build.sh $e) && ok=1 && break; sleep 90; done; [ $ok = 1 ] || echo "FAIL $e"; sleep 30; done
