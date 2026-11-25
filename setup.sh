#!/bin/bash
# Recreate the working layout the scripts expect. Run from the repo root.
set -e
R=$(pwd)
mkdir -p /home/claude/fv/pod /home/claude/fv/covers /home/claude/fv/videos3 /home/claude/fv/carousels
cp -r shorts/fonts /home/claude/fv/
cp shorts/fury.js shorts/scenes.py shorts/scenes2.py /home/claude/fv/
cp podcast/*.py podcast/*.html podcast/build.sh /home/claude/fv/pod/
cp shorts/carousel.py shorts/carousel_spec.py /home/claude/fv/pod/
cp scripts/shot.py /tmp/shot.py
chmod +x /home/claude/fv/pod/build.sh
[ -n "$FV_TTS_KEY" ] && printf %s "$FV_TTS_KEY" > /home/claude/fv/pod/.ttskey
python3 -c "import playwright" 2>/dev/null || pip install --break-system-packages playwright pillow >/dev/null
python3 -c "import edge_tts" 2>/dev/null || pip install -q --break-system-packages edge-tts >/dev/null || pip install -q edge-tts >/dev/null
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg >/dev/null)
ls /usr/bin/google-chrome >/dev/null 2>&1 || python3 -m playwright install --with-deps chromium >/dev/null
echo "layout ready in /home/claude/fv"
