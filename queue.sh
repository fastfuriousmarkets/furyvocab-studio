# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 23 to 29 Nov 2026 (batch of 19/11).
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w48.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 10 11 12 13 14 15 16) || echo "FAIL thumbs"
(cd /home/claude/fv/pod && python3 carousel.py c24_sorry c26_texting c28_makedo) || echo "FAIL carousels"
(cd /home/claude/fv/pod && python3 fivewords.py f23_food f24_work f25_travel f26_health f27_money f28_home f29_feelings) || echo "FAIL fivewords"
for r in r11_mute r12_hotel r13_order r14_invite r15_repeat r16_bag r17_favor; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep10 ep11 ep12 ep13 ep14 ep15 ep16; do (cd /home/claude/fv/pod && ./build.sh $e) || echo "FAIL $e"; done
