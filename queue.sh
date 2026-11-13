# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Examples:
#   (cd /home/claude/fv/pod && ./build.sh ep10)
#   python3 anim/rigshort.py r08_name
#   (cd /home/claude/fv/pod && python3 shorts2.py name)
#   (cd /home/claude/fv/pod && python3 carousel.py)
# Test run 13/11 (3): one rig Short.
python3 anim/rigshort.py r01_bored
