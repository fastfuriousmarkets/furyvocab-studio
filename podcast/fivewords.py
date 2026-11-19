# 06:30 "5 new words" Short builder (1080x1920). First frame = sunburst cover (same big hook text).
# usage: python3 fivewords.py [name ...]   needs /home/claude/fv/covers/<name>_cover.jpg (shorts/cover.py)
import os, sys, html, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shorts2 as S
from scenes import wall, floor
from fivewords_spec import FIVE
R = S.R
CSS = S.CSS + """
.main{position:absolute;left:40px;right:40px;top:290px;bottom:330px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center}
.wn{background:#04213F;color:#fff;font-weight:900;font-size:40px;padding:10px 30px;border-radius:40px}
.wr{display:flex;align-items:center;gap:16px;margin-top:26px;font-weight:900;font-size:50px;color:#8a8f99;text-decoration:line-through;text-decoration-color:#E53935;text-decoration-thickness:6px}
.rt{font-family:Baloo;font-size:150px;line-height:1;margin-top:6px}
.ip{font-size:62px;font-weight:900;color:#D93A96}
.pt{font-size:46px;font-weight:900;color:#04213F;background:#FFE3F2;border:4px solid #04213F;border-radius:30px;padding:6px 26px;margin-top:10px}
.mn{font-size:42px;font-weight:900;opacity:.75;margin-top:12px}
.scw{margin-top:22px;zoom:.96}
.ex{font-size:56px;font-weight:900;line-height:1.2;margin-top:18px;max-width:980px}
.ex .k{color:#FF5CB8}
.end{position:absolute;left:40px;right:40px;top:300px;display:flex;flex-direction:column;align-items:center;text-align:center}
.end .h{font-family:Baloo;font-size:112px;line-height:1.02;margin-top:20px}.end .h span{color:#FF5CB8}
.end .s{font-size:52px;font-weight:900;margin-top:20px;opacity:.85}
.end .b{background:#FF5CB8;color:#fff;border:5px solid #04213F;box-shadow:8px 8px 0 #04213F;border-radius:44px;font-weight:900;font-size:46px;padding:18px 40px;margin-top:30px}
"""
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="file:///home/claude/fv/fury.js"></script></head><body>{body}</body></html>'
def hl(s): return re.sub(r"\*(.+?)\*", r'<span class="k">\1</span>', html.escape(s))
def word_frame(sp, n, w):
    wrong, word, ipa, parts, mean, ex, bg, items, pose, _ = w
    sc = R.mini(wall(bg[0], bg[1]) + floor(bg[2], 100), items, pose)
    return page(S.top(sp["chip"]) + f'<div class="main"><div class="wn">WORD {n}/5</div>'
                f'<div class="wr"><span style="text-decoration:none">❌</span>{html.escape(wrong)}</div>'
                f'<div class="rt">✅ {html.escape(word)}</div><div class="ip">{ipa}</div><div class="pt">{html.escape(parts)}</div>'
                f'<div class="mn">{html.escape(mean)}</div><div class="scw">{sc}</div><div class="ex">{hl(ex)}</div></div>')
def end_frame(sp):
    return page(S.top(sp["chip"]) + '<div class="end"><ff-fury pose="speak" size="520"></ff-fury>'
                '<div class="h">How many did you get <span>right</span>? 👇</div>'
                '<div class="s">Practice every English sound<br>with IPA and real audio</div>'
                '<div class="b">english.fastfuriousmarkets.com</div><div class="s">👆 link in bio</div></div>')
def build(name, sp):
    w = f"/tmp/fw_{name}"; S.run(["rm", "-rf", w]); os.makedirs(w)
    frames = [(None, sp["hook"])] + [(word_frame(sp, i + 1, x), x[9]) for i, x in enumerate(sp["words"])] + [(end_frame(sp), sp["end"])]
    for k, (h, text) in enumerate(frames):
        png = f"{w}/{k:02d}.png"
        if h is None: S.run(["cp", f"/home/claude/fv/covers/{name}_cover.jpg", png])
        else:
            open(f"{w}/{k:02d}.html", "w").write(h); S.run(["python3", "/tmp/shot.py", "1080", "1920", f"{w}/{k:02d}.html", png])
        if "--frames" in sys.argv: continue
        a = S.tts("helena", text); d = round(S.dur(a) + (1.1 if 0 < k < len(frames) - 1 else .5), 3)
        S.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", "adelay=150:all=1,apad", "-t", str(d), "-ar", "44100", "-ac", "2", f"{w}/{k:02d}.wav"])
        S.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", png, "-vf", f"scale=1080:1920,format=yuv420p,loop=-1:1,trim=duration={d}", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", f"{w}/{k:02d}.tmp.mp4"])
        os.rename(f"{w}/{k:02d}.tmp.mp4", f"{w}/{k:02d}.mp4")
    if "--frames" in sys.argv: print(w); return
    n = len(frames)
    open(f"{w}/v.txt", "w").write("".join(f"file '{w}/{k:02d}.mp4'\n" for k in range(n)))
    open(f"{w}/a.txt", "w").write("".join(f"file '{w}/{k:02d}.wav'\n" for k in range(n)))
    S.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{w}/v.txt", "-c", "copy", f"{w}/v.mp4"])
    S.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{w}/a.txt", "-c", "copy", f"{w}/a.wav"])
    os.makedirs("/home/claude/fv/videos3", exist_ok=True)
    out = f"/home/claude/fv/videos3/{name}.mp4"
    S.run(["ffmpeg", "-v", "error", "-y", "-i", f"{w}/v.mp4", "-i", f"{w}/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".tmp.mp4"]); os.rename(out + ".tmp.mp4", out)
    print(name, round(S.dur(out), 1), "s")
if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or list(FIVE)
    for n in names: build(n, FIVE[n])
