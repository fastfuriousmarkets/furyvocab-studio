import sys, subprocess
from PIL import Image
BG={"1":("#7FD4FF","#BDEBFF"),"2":("#FFD23F","#FFF0A8"),"3":("#FFB36B","#FFE3C2")}
EPS = {
 "1": ("TRAVEL", "ENGLISH", "✈️", "Airport to hotel 🧳", "Where is gate 12?", "point"),
 "2": ("15 MIN", "A DAY", "⏱️", "The habit that works 🔥", "Just 15 minutes!", "yay"),
 "3": ("ORDER", "COFFEE", "☕", "Like a local ☕", "Can I get a latte?", "speak"),
}
for n,(a,b,prop,sub,bub,pose) in EPS.items():
    h=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file:///home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;src:url(file:///home/claude/fv/fonts/nunito-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1280px;height:720px;overflow:hidden}}
body{{background:radial-gradient(circle at 78% 60%,#fff 0,rgba(255,255,255,.85) 18%,rgba(255,255,255,0) 42%),repeating-conic-gradient(from 0deg at 78% 60%,{BG[n][0]} 0deg 10deg,{BG[n][1]} 10deg 20deg);font-family:Nunito,'Noto Color Emoji';position:relative}}
.badge{{position:absolute;left:44px;top:36px;background:#FF5CB8;color:#fff;border:4px solid #fff;font-family:Baloo;font-size:40px;padding:4px 26px 0;border-radius:16px;transform:rotate(-2deg)}}
.t1{{position:absolute;left:40px;top:120px;font-family:Baloo;font-size:178px;line-height:.86;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:22px #fff;filter:drop-shadow(0 8px 0 #04213F55)}}
.t1 span{{color:#FF5CB8;display:block}}
.sub{{position:absolute;left:48px;top:500px;color:#fff;font-weight:900;font-size:48px;background:#04213F;border:4px solid #fff;padding:8px 26px;border-radius:50px}}
ff-fury{{position:absolute;right:20px;bottom:-20px}}
.prop{{position:absolute;right:540px;top:400px;font-size:140px;filter:drop-shadow(0 10px 10px #0008);transform:rotate(-8deg)}}
.bub{{position:absolute;right:40px;top:40px;background:#fff;color:#04213F;font-weight:900;font-size:44px;padding:16px 28px;border-radius:30px;border:5px solid #04213F;max-width:520px}}
.bub:after{{content:"";position:absolute;left:120px;bottom:-30px;border:16px solid transparent;border-top:20px solid #fff}}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="badge">🎧 ENGLISH PODCAST</div>
<div class="t1">{a}<span>{b}</span></div>
<div class="sub">{sub}</div>
<div class="prop" style="{'top:250px;right:480px' if n=='2' else ''}">{prop}</div><div class="bub">{bub}</div>
<ff-fury pose="{pose}" size="560"></ff-fury>
</body></html>'''
    open(f"thumbv2_{n}.html","w").write(h)
    subprocess.run(["python3","/tmp/shot.py","1280","720",f"/home/claude/fv/pod/thumbv2_{n}.html",f"/tmp/tv{n}.png"],check=True)
    Image.open(f"/tmp/tv{n}.png").convert("RGB").save(f"FuryVocab_Podcast_Ep{n}_thumbSEO.jpg",quality=92)
ims=[Image.open(f"FuryVocab_Podcast_Ep{n}_thumbSEO.jpg").resize((640,360)) for n in "123"]
c=Image.new("RGB",(640,1080));[c.paste(im,(0,i*360)) for i,im in enumerate(ims)];c.save("/tmp/tv_all.jpg")
