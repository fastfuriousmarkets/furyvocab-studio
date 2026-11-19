# Build queue for the GitHub "Build week" workflow. Pushing a change here starts a render.
# One command per line, run from the repo root after ./setup.sh. Each line keeps going on failure (see FAIL in the log).
# Week 30 Nov to 06 Dec 2026 (Joy asked 19/11 to fill this week too).
R=$(pwd)
(cd /home/claude/fv/covers && python3 $R/shorts/cover.py $R/shorts/covers_w49.json) || echo "FAIL covers"
(cd /home/claude/fv/pod && python3 thumb_seo.py 17 18 19 20 21 22 23) || echo "FAIL thumbs"
(cd /home/claude/fv/pod && python3 carousel.py c01_idioms c03_email c05_inonat) || echo "FAIL carousels"
(cd /home/claude/fv/pod && python3 fivewords.py f30_clothes f01_time f02_nature f03_tech f04_body f05_city f06_hardest) || echo "FAIL fivewords"
for r in r18_ride r19_weakness r20_dayoff r21_noise r22_atm r23_haircut r24_bill; do python3 anim/rigshort.py $r || echo "FAIL $r"; done
for e in ep17 ep18 ep19 ep20 ep21 ep22 ep23; do (cd /home/claude/fv/pod && ./build.sh $e) || echo "FAIL $e"; done
