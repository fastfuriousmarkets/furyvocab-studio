# Vertical 9:16 clips from podcast chapters for TikTok / Instagram. usage: python3 clips.py
import subprocess, html, os
CLIPS = [
 ("c12", 3, 258.0, 311.6, "FOR HERE", "OR TO GO?", "Café English ☕", "orange"),
 ("c13", 2, 61.8, 135.1, "15 MINUTES", "A DAY", "Why small steps win 🐢", "yellow"),
 ("c14", 1, 37.3, 111.4, "AIRPORT", "ENGLISH", "Travel English ✈️", "blue"),
 ("c15", 2, 135.1, 195.9, "MORNING", "ENGLISH", "Snooze, overslept, running late ☀️", "yellow"),
 ("c16", 3, 369.3, 442.6, "WRONG", "ORDER?", "Fix it politely 😬", "orange"),
 ("c17", 4, 64.0, 125.0, "HOW'S IT", "GOING?", "Small talk answers 👋", "green"),
 ("c18", 5, 96.0, 163.0, "TELL ME", "ABOUT YOU", "Job interview English 💼", "purple"),
 ("c19", 6, 229.0, 307.0, "RETURN OR", "REFUND?", "Shopping English 🛍️", "pink"),
 ("c20", 7, 135.0, 191.0, "SORRY,", "SAY AGAIN?", "Phone call English 📞", "blue"),
 ("c21", 8, 119.0, 189.0, "TAXI", "ENGLISH", "City Survival game 🚕", "green"),
 ("c22", 9, 52.0, 203.0, "SHADOW", "WITH ME", "Repeat after us 🎧", "orange"),
]
BG = {"blue": ("#7FD4FF", "#BDEBFF"), "yellow": ("#FFD23F", "#FFF0A8"), "orange": ("#FFB36B", "#FFE3C2"), "pink": ("#FF9ED4", "#FFD6EE"), "green": ("#8EE3A8", "#CFF5DA"), "purple": ("#B9A8FF", "#E3DCFF")}
F = "/home/claude/fv/fonts"
for key, ep, s, e, a, b, sub, bg in CLIPS:
    c1, c2 = BG[bg]
    h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file://{F}/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;src:url(file://{F}/nunito-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Nunito,'Noto Color Emoji';background:repeating-conic-gradient(from 0deg at 50% 50%,{c1} 0deg 10deg,{c2} 10deg 20deg);position:relative}}
.badge{{position:absolute;left:50%;transform:translateX(-50%);top:150px;background:#FF5CB8;color:#fff;border:5px solid #fff;font-family:Baloo;font-size:48px;padding:6px 34px 0;border-radius:20px;white-space:nowrap}}
.t{{position:absolute;left:0;right:0;top:250px;text-align:center;font-family:Baloo;font-size:{min(150, int(1000 / (0.6 * max(len(a), len(b)))))}px;line-height:.9;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:22px #fff}}
.t span{{color:#FF5CB8;display:block}}
.hole{{position:absolute;left:0;top:640px;width:1080px;height:608px;background:#04213F}}
.sub{{position:absolute;left:50%;transform:translateX(-50%);top:1290px;background:#04213F;color:#fff;border:5px solid #fff;font-weight:900;font-size:50px;padding:12px 36px;border-radius:60px;white-space:nowrap}}
.cta{{position:absolute;left:60px;right:60px;top:1420px;text-align:center;font-weight:900;font-size:44px;color:#04213F;background:#fff;border:5px solid #04213F;border-radius:36px;padding:18px;box-shadow:8px 8px 0 #FF5CB8}}
</style></head><body><div class="badge">🎧 FuryVocab Podcast</div><div class="t">{html.escape(a)}<span>{html.escape(b)}</span></div>
<div class="hole"></div><div class="sub">{html.escape(sub)}</div><div class="cta">▶️ Full episode on YouTube @FuryVocab</div></body></html>'''
    open(f"{key}.html", "w").write(h)
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1920", f"{os.getcwd()}/{key}.html", f"{os.getcwd()}/{key}_bg.png"], check=True)
    src = f"/home/claude/fv/pod/FuryVocab_Podcast_Ep{ep}.mp4"
    out = f"{key}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", f"{key}_bg.png", "-ss", str(s), "-to", str(e), "-i", src,
                    "-filter_complex", "[1:v]scale=1080:608[v];[0:v][v]overlay=0:640:shortest=1,format=yuv420p[o]", "-map", "[o]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".tmp.mp4"], check=True)
    os.rename(out + ".tmp.mp4", out)
    print(key, round(e - s, 1))
