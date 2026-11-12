import sys, json, urllib.parse, urllib.request, subprocess
voice, prefix = sys.argv[1], sys.argv[2]
lines = json.load(open(sys.argv[3]))
for i, t in enumerate(lines, 1):
    u = "https://fastfurious-api.summerbabie2004.workers.dev/api/tts?" + urllib.parse.urlencode({"v": voice, "t": t})
    subprocess.run(["curl","-sS","-m","60","-o",f"{prefix}_{i:02d}.mp3",u],check=True); data=open(f"{prefix}_{i:02d}.mp3","rb").read()
    open(f"{prefix}_{i:02d}.mp3", "wb").write(data)
    d = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{prefix}_{i:02d}.mp3"],capture_output=True,text=True).stdout.strip()
    print(f"{prefix}_{i:02d}", len(data), d)
