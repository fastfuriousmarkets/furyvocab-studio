# 9:16 cover for Shorts (1080x1920). Usage: python3 cover.py  (edit COVERS)
import subprocess, sys, json
from PIL import Image
COVERS = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
BG = {"blue": ("#7FD4FF", "#BDEBFF"), "yellow": ("#FFD23F", "#FFF0A8"), "orange": ("#FFB36B", "#FFE3C2"), "pink": ("#FF9ED4", "#FFD6EE"), "green": ("#8EE3A8", "#CFF5DA")}
for key, c in COVERS.items():
    c1, c2 = BG[c["bg"]]
    props = "".join(f'<div class="p" style="left:{x}px;top:{y}px;font-size:{s}px">{e}</div>' for e, x, y, s in c["props"])
    h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file:///home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;src:url(file:///home/claude/fv/fonts/nunito-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:radial-gradient(circle at 50% 66%,#fff 0,rgba(255,255,255,.85) 16%,rgba(255,255,255,0) 40%),repeating-conic-gradient(from 0deg at 50% 66%,{c1} 0deg 10deg,{c2} 10deg 20deg);font-family:Nunito,'Noto Color Emoji';position:relative}}
.badge{{position:absolute;left:50%;transform:translateX(-50%);top:150px;background:#FF5CB8;color:#fff;border:5px solid #fff;font-family:Baloo;font-size:52px;padding:6px 36px 0;border-radius:20px;white-space:nowrap}}
.t{{position:absolute;left:0;right:0;top:270px;text-align:center;font-family:Baloo;font-size:{c.get("size",150)}px;line-height:.9;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:24px #fff}}
.t span{{color:#FF5CB8;display:block}}
.sub{{position:absolute;left:50%;transform:translateX(-50%);top:{c.get("subtop",700)}px;background:#04213F;color:#fff;border:5px solid #fff;font-weight:900;font-size:56px;padding:12px 40px;border-radius:60px;white-space:nowrap}}
ff-fury{{position:absolute;left:50%;transform:translateX(-50%);bottom:230px}}
.p{{position:absolute;filter:drop-shadow(0 10px 10px #0006)}}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="badge">🦊 FuryVocab</div>
<div class="t">{c["a"]}<span>{c["b"]}</span></div><div class="sub">{c["sub"]}</div>
{props}<ff-fury pose="{c["pose"]}" size="760"></ff-fury></body></html>'''
    open(f"{key}.html", "w").write(h)
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1920", f"{__import__('os').getcwd()}/{key}.html", f"/tmp/{key}.png"], check=True)
    Image.open(f"/tmp/{key}.png").convert("RGB").save(f"{key}_cover.jpg", quality=90)
