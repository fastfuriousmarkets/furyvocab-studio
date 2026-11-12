import sys, subprocess, json
prefix, pads = sys.argv[1], json.loads(sys.argv[2])
times=[0.0]; files=[]
for i,p in enumerate(pads,1):
    f=f"{prefix}_{i:02d}.mp3"
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    dur=round(0.2+d+p,3)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-af","adelay=200:all=1,apad","-t",str(dur),"-ar","44100","-ac","2",f"{prefix}_{i:02d}.wav"],check=True)
    files.append(f"{prefix}_{i:02d}.wav"); times.append(round(times[-1]+dur,3))
open(f"{prefix}_list.txt","w").write("".join(f"file '{x}'\n" for x in files))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{prefix}_list.txt","-c","copy",f"{prefix}_full.wav"],check=True)
print(" ".join(map(str,times)))
