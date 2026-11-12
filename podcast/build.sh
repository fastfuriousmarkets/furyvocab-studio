#!/bin/bash
# usage: ./build.sh ep4   -> FuryVocab_Podcast_Ep4.mp4
set -e
EP=$1; cd "$(dirname "$0")"
EP=$EP python3 ptts.py
rm -rf html fr seg
EP=$EP python3 render.py > /tmp/jobs_$EP.txt
python3 /tmp/shot.py 1920 1080 $(cat /tmp/jobs_$EP.txt)
EP=$EP python3 enc.py | head -1
