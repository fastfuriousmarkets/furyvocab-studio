import os, sys, time, json, hashlib, subprocess, urllib.parse, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tts_free import fetch
from concurrent.futures import ThreadPoolExecutor
EP = os.environ.get("EP", "ep3")
m = importlib.import_module(EP)
KEY = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ttskey")).read().strip() if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ttskey")) else ""
VOICE = {"Fury": "helena", "Leo": "orion"}
os.makedirs("ah", exist_ok=True)
lines = []
for pk, title, sc, ls in m.PARTS:
    for it in ls:
        lines.append([pk, it[0], it[1], len(it) > 2])

def get(l):
    v = VOICE[l[1]]; t = l[2]
    f = "ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for i in range(5):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        try:
            fetch(v, t, f)
        except RuntimeError:  # edge-tts rate limit: back off and try again
            if i == 4: raise
            time.sleep(20 * (i + 1))
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
    return f, d

with ThreadPoolExecutor(2) as ex:
    res = list(ex.map(get, lines))
json.dump({"lines": lines, "files": [r[0] for r in res], "dur": [r[1] for r in res]}, open(f"{EP}_audio.json", "w"))
print(len(lines), "lines", round(sum(r[1] for r in res) / 60, 1), "min speech")
