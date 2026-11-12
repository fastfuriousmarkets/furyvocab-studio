import os, sys, json, hashlib, subprocess, urllib.parse, importlib
from concurrent.futures import ThreadPoolExecutor
EP = os.environ.get("EP", "ep3")
m = importlib.import_module(EP)
KEY = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ttskey")).read().strip()
VOICE = {"Fury": "helena", "Leo": "orion"}
os.makedirs("ah", exist_ok=True)
lines = []
for pk, title, sc, ls in m.PARTS:
    for it in ls:
        lines.append([pk, it[0], it[1], len(it) > 2])

def get(l):
    v = VOICE[l[1]]; t = l[2]
    f = "ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        u = "https://fv-tts.summerbabie2004.workers.dev/?" + urllib.parse.urlencode({"v": v, "t": t})
        subprocess.run(["curl", "-sS", "-m", "90", "-H", "X-Key: " + KEY, "-o", f, u])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
    return f, d

with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(get, lines))
json.dump({"lines": lines, "files": [r[0] for r in res], "dur": [r[1] for r in res]}, open(f"{EP}_audio.json", "w"))
print(len(lines), "lines", round(sum(r[1] for r in res) / 60, 1), "min speech")
