# Vertical Shorts builder (1080x1920) reusing podcast scenes. usage: python3 shorts2.py [name ...]
import os, sys, json, html, hashlib, subprocess, urllib.parse, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tts_free import fetch
os.environ.setdefault("EP", "ep3")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from scenes import wall, floor, sign
SC = R.SC
for ep in ["ep4", "ep5", "ep6", "ep7", "ep8", "ep9", "scenes_w48"]:
    m = importlib.import_module(ep)
    for k, (bg, items, pose, sg) in getattr(m, "SCENES", {}).items():
        b = {"OFFICE": R.OFFICE, "ROOM": R.ROOM, "CAFE": R.CAFE}.get(bg) if isinstance(bg, str) else wall(bg[0], bg[1]) + floor(bg[2], 100)
        SC[k] = R.mini(b, items, pose, sign(sg, max(330, 860 - len(sg) * 30), 345, 44, "#FF5CB8") if sg else "")
from shorts_spec import SHORTS
KEY = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ttskey")).read().strip() if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ttskey")) else ""
VO = {"F": "helena", "L": "orion"}
FONTS = "/home/claude/fv/fonts"
CSS = f"""@font-face{{font-family:Nunito;src:url(file://{FONTS}/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/baloo-2-latin-800-normal.woff2);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Nunito,'Noto Color Emoji';color:#04213F;background:radial-gradient(circle at 15% 10%,#FFD6EE 0,rgba(255,214,238,0) 40%),radial-gradient(circle at 90% 95%,#FFE2D0 0,rgba(255,226,208,0) 40%),#FFF3E6;position:relative}}
.top{{position:absolute;left:60px;right:60px;top:170px;display:flex;justify-content:space-between;align-items:center}}
.brand{{background:#FF5CB8;color:#fff;font-family:Baloo;font-size:44px;padding:4px 30px 0;border-radius:40px;border:4px solid #04213F;box-shadow:5px 5px 0 #04213F}}
.chip{{background:#04213F;color:#fff;font-weight:900;font-size:34px;padding:10px 28px;border-radius:40px;max-width:640px;white-space:nowrap;overflow:hidden}}
.sw{{position:absolute;left:44px;top:280px;zoom:1.08}}
.card{{width:900px;height:500px;background:#fff;border:5px solid #04213F;border-radius:56px;box-shadow:10px 10px 0 #04213F;position:relative;overflow:hidden}}
.box{{position:absolute;left:50px;right:50px;top:900px;min-height:520px;display:flex;flex-direction:column;justify-content:center;align-items:center;background:#fff;border:6px solid #04213F;border-radius:48px;box-shadow:10px 10px 0 #04213F;padding:44px 40px;text-align:center}}
.lab{{display:inline-block;font-weight:900;font-size:42px;padding:6px 22px;border-radius:30px;margin-bottom:18px}}
.bad{{font-weight:900;font-size:66px;color:#E0384B;text-decoration:line-through;text-decoration-thickness:6px;opacity:.85;margin-bottom:22px}}
.good{{font-family:Baloo;font-size:96px;line-height:1.02;color:#04213F}}
.good .k{{color:#FF5CB8}}
.ipa{{font-size:54px;font-weight:900;color:#D93A96;margin-top:18px}}
.mean{{font-size:46px;font-weight:900;opacity:.75;margin-top:10px}}
.dots{{position:absolute;left:0;right:0;top:1600px;display:flex;justify-content:center;gap:18px}}
.dots i{{width:34px;height:34px;border-radius:50%;background:#04213F22;border:4px solid #04213F}}
.dots i.on{{background:#FF5CB8}}
.big{{position:absolute;left:40px;right:40px;top:890px;text-align:center;font-family:Baloo;font-size:96px;line-height:1;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:18px #fff}}
.cta{{position:absolute;left:60px;right:60px;top:1050px;display:flex;flex-direction:column;gap:30px}}
.cta div{{background:#04213F;color:#fff;font-weight:900;font-size:50px;padding:30px 36px;border-radius:40px;border:5px solid #fff;box-shadow:8px 8px 0 #FF5CB8;text-align:center}}
"""
def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="file:///home/claude/fv/fury.js"></script></head><body>{body}</body></html>'
def top(chip): return f'<div class="top"><div class="brand">🦊 FuryVocab</div><div class="chip">{html.escape(chip)}</div></div>'
def item_frame(s, i, it):
    bad = f'<div class="bad">❌ {html.escape(it["bad"])}</div>' if it.get("bad") else ""
    lab = f'<div class="lab" style="background:{it.get("labc", "#D9F7E3")}">{html.escape(it["label"])}</div>' if it.get("label") else ""
    good = html.escape(it["say"])
    for k in it.get("keys", []):
        good = good.replace(html.escape(k), f'<span class="k">{html.escape(k)}</span>')
    ipa = f'<div class="ipa">{it["ipa"]}</div>' if it.get("ipa") else ""
    mean = f'<div class="mean">{html.escape(it["mean"])}</div>' if it.get("mean") else ""
    dots = '<div class="dots">' + "".join(f'<i class="{"on" if j <= i else ""}"></i>' for j in range(len(s["items"]))) + "</div>"
    st = ' style="font-size:78px"' if len(it["say"]) + len(it.get("bad", "")) > 55 else ""
    good = f'<div class="good"{st}>' + ("✅ " if it.get("bad") else "") + good + "</div>"
    return page(top(s["chip"]) + f'<div class="sw">{SC[it["scene"]]}</div><div class="box">{lab}{bad}{good}{ipa}{mean}</div>' + dots)
def end_frame(s):
    return page(top(s["chip"]) + f'<div class="sw">{SC[s["end_scene"]]}</div><div class="big">{html.escape(s["end_big"])}</div><div class="cta">' + "".join(f"<div>{html.escape(c)}</div>" for c in s["cta"]) + "</div>")
def tts(v, t):
    f = "/home/claude/fv/pod/ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        fetch(v, t, f)
    return f
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
def run(a): subprocess.run(a, check=True)
def build(name, s):
    w = f"/tmp/sh_{name}"; run(["rm", "-rf", w]); os.makedirs(w)
    frames = [("cover", None, s["hook_voice"], s["hook"])]
    for i, it in enumerate(s["items"]): frames.append((f"i{i}", item_frame(s, i, it), it.get("voice", "F"), it["speak"]))
    frames.append(("end", end_frame(s), "F", s["end_speak"]))
    segs = []
    for k, (fid, h, v, text) in enumerate(frames):
        png = f"{w}/{k:02d}.png"
        if h is None: run(["cp", f"/home/claude/fv/covers/{name}_cover.jpg", png])
        else:
            open(f"{w}/{k:02d}.html", "w").write(h); run(["python3", "/tmp/shot.py", "1080", "1920", f"{w}/{k:02d}.html", png])
        a = tts(VO[v], text); d = round(dur(a) + 0.45, 3)
        run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", "adelay=150:all=1,apad", "-t", str(d), "-ar", "44100", "-ac", "2", f"{w}/{k:02d}.wav"])
        run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", png, "-vf", f"format=yuv420p,loop=-1:1,trim=duration={d}", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", f"{w}/{k:02d}.tmp.mp4"])
        os.rename(f"{w}/{k:02d}.tmp.mp4", f"{w}/{k:02d}.mp4"); segs.append(k)
    open(f"{w}/v.txt", "w").write("".join(f"file '{w}/{k:02d}.mp4'\n" for k in segs))
    open(f"{w}/a.txt", "w").write("".join(f"file '{w}/{k:02d}.wav'\n" for k in segs))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{w}/v.txt", "-c", "copy", f"{w}/v.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{w}/a.txt", "-c", "copy", f"{w}/a.wav"])
    os.makedirs("/home/claude/fv/videos3", exist_ok=True)
    out = f"/home/claude/fv/videos3/{name}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{w}/v.mp4", "-i", f"{w}/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".tmp.mp4"]); os.rename(out + ".tmp.mp4", out)
    print(name, round(dur(out), 1), "s")
if __name__ == "__main__":
    for n in (sys.argv[1:] or list(SHORTS)):
        build(n, SHORTS[n])
