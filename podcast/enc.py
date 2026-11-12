import json, subprocess, os
EP=os.environ.get("EP","ep1"); NUM=EP[2:]
items=json.load(open("plan.json")); os.makedirs("seg",exist_ok=True)
segs=[]; n=0; t=0.0; chapters=[]; lastchap=None
def run(a): subprocess.run(a,check=True)
for it in items:
    if it["chap"]!=lastchap: chapters.append((t,it["chap"])); lastchap=it["chap"]
    n+=1; d=round(it["dur"]+0.45,3)
    run(["ffmpeg","-v","error","-y","-i",it["file"],"-af","apad","-t",str(d),"-ar","44100","-ac","2",f"seg/{n:03d}.wav"])
    segs.append((f"fr/{n:03d}.png",f"seg/{n:03d}.wav",d)); t+=d
    if it["pause"]:
        n+=1; run(["ffmpeg","-v","error","-y","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-t","4.0",f"seg/{n:03d}.wav"])
        segs.append((f"fr/{n:03d}.png",f"seg/{n:03d}.wav",4.0)); t+=4.0
vl=open("vlist.txt","w"); al=open("alist.txt","w")
for i,(png,wav,d) in enumerate(segs,1):
    out=f"seg/v{i:03d}.mp4"
    if not os.path.exists(out):
        run(["ffmpeg","-v","error","-y","-framerate","30","-i",png,"-vf",f"format=yuv420p,loop=-1:1,trim=duration={d}","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-r","30","-tune","stillimage",out+".tmp.mp4"]); os.rename(out+".tmp.mp4",out)
    vl.write(f"file '{os.path.abspath(out)}'\n"); al.write(f"file '{os.path.abspath(wav)}'\n")
vl.close(); al.close()
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","vlist.txt","-c","copy","v.mp4"])
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","alist.txt","-c","copy","a.wav"])
run(["ffmpeg","-v","error","-y","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest",f"FuryVocab_Podcast_Ep{NUM}_tmp.mp4"]); os.rename(f"FuryVocab_Podcast_Ep{NUM}_tmp.mp4",f"FuryVocab_Podcast_Ep{NUM}.mp4")
json.dump([(round(a,1),c) for a,c in chapters],open(f"chapters_{EP}.json","w"),ensure_ascii=False)
print("total",round(t,1)); print(chapters)
