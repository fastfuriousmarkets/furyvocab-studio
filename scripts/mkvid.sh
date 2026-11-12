name=$1; audio=$2; shift 2; T=("$@")
d=/home/claude/fv/frames/$name; w=/tmp/v_$name; rm -rf $w; mkdir -p $w; : > $w/list.txt
for ((i=0;i<${#T[@]}-1;i++)); do
  n=$(printf %02d $((i+1))); dur=$(python3 -c "print(round(${T[i+1]}-${T[i]},3))")
  ffmpeg -v error -y -framerate 30 -i $d/$n.png -vf "format=yuv420p,loop=-1:1,trim=duration=$dur" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30 $w/tmp_$n.mp4 && mv $w/tmp_$n.mp4 $w/$n.mp4
  echo "file '$w/$n.mp4'" >> $w/list.txt
done
ffmpeg -v error -y -f concat -safe 0 -i $w/list.txt -c copy $w/v.mp4
ffmpeg -v error -y -i $w/v.mp4 -i $audio -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af apad -shortest /home/claude/fv/videos/tmp_$name.mp4 && mv /home/claude/fv/videos/tmp_$name.mp4 /home/claude/fv/videos/$name.mp4
