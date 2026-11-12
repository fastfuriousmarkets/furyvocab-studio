# Instagram carousel builder (1080x1350) with Fury scenes. usage: python3 carousel.py [name ...]
import os, sys, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shorts2 as S
SC = S.SC
FONTS = "/home/claude/fv/fonts"
BG = {"blue": ("#7FD4FF", "#BDEBFF"), "yellow": ("#FFD23F", "#FFF0A8"), "orange": ("#FFB36B", "#FFE3C2"), "pink": ("#FF9ED4", "#FFD6EE"), "green": ("#8EE3A8", "#CFF5DA"), "purple": ("#B9A8FF", "#E3DCFF")}
CSS = f"""@font-face{{font-family:Nunito;src:url(file://{FONTS}/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/baloo-2-latin-800-normal.woff2);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Nunito,'Noto Color Emoji';color:#04213F;position:relative;background:#FFF3E6}}
.sun{{position:absolute;inset:0}}
.brand{{position:absolute;left:50px;top:44px;background:#FF5CB8;color:#fff;font-family:Baloo;font-size:38px;padding:4px 26px 0;border-radius:40px;border:4px solid #04213F;box-shadow:5px 5px 0 #04213F}}
.num{{position:absolute;right:50px;top:50px;background:#04213F;color:#fff;font-weight:900;font-size:32px;padding:8px 22px;border-radius:30px}}
.h{{position:absolute;left:40px;right:40px;top:150px;text-align:center;font-family:Baloo;line-height:.92;color:#04213F;paint-order:stroke fill;-webkit-text-stroke:20px #fff}}
.h span{{color:#FF5CB8;display:block}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);background:#04213F;color:#fff;border:5px solid #fff;font-weight:900;font-size:44px;padding:12px 36px;border-radius:60px;white-space:nowrap}}
body>ff-fury{{position:absolute;left:50%;transform:translateX(-50%);bottom:40px}}
.sw{{position:absolute;left:90px;top:140px}}
.card{{width:900px;height:500px;background:#fff;border:5px solid #04213F;border-radius:56px;box-shadow:10px 10px 0 #04213F;position:relative;overflow:hidden}}
.box{{position:absolute;left:50px;right:50px;top:700px;bottom:80px;background:#fff;border:6px solid #04213F;border-radius:48px;box-shadow:10px 10px 0 #04213F;padding:34px 40px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.lab{{display:inline-block;font-weight:900;font-size:38px;padding:6px 22px;border-radius:30px;margin-bottom:14px;background:#D9F7E3}}
.bad{{font-weight:900;font-size:50px;color:#E0384B;text-decoration:line-through;text-decoration-thickness:5px;margin-bottom:10px}}
.good{{font-family:Baloo;font-size:76px;line-height:1.02}}
.good .k{{color:#FF5CB8}}
.ipa{{font-size:44px;font-weight:900;color:#D93A96;margin-top:12px}}
.mean{{font-size:38px;font-weight:900;opacity:.75;margin-top:6px}}
.ex{{font-size:36px;font-weight:900;margin-top:16px;background:#FFFBEA;border:4px dashed #04213F55;border-radius:24px;padding:12px 20px}}
.cta{{position:absolute;left:70px;right:70px;top:560px;display:flex;flex-direction:column;gap:26px}}
.cta div{{background:#04213F;color:#fff;font-weight:900;font-size:46px;padding:26px 30px;border-radius:40px;border:5px solid #fff;box-shadow:8px 8px 0 #FF5CB8;text-align:center}}
"""
def page(body, bg=None):
    sun = ""
    if bg:
        c1, c2 = BG[bg]
        sun = f'<div class="sun" style="background:radial-gradient(circle at 50% 75%,#fff 0,rgba(255,255,255,.85) 16%,rgba(255,255,255,0) 40%),repeating-conic-gradient(from 0deg at 50% 75%,{c1} 0deg 10deg,{c2} 10deg 20deg)"></div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="file:///home/claude/fv/fury.js"></script></head><body>{sun}{body}</body></html>'
def cover(c):
    size = min(160, int(1000 / (0.58 * max(len(c["a"]), len(c["b"])))))
    return page(f'<div class="brand">🦊 FuryVocab</div><div class="h" style="font-size:{size}px">{html.escape(c["a"])}<span>{html.escape(c["b"])}</span></div>'
                f'<div class="pill" style="top:{170 + size * 2}px">{html.escape(c["sub"])}</div><ff-fury pose="{c["pose"]}" size="620"></ff-fury>', c["bg"])
def slide(c, i, it):
    n = len(c["items"])
    good = html.escape(it["say"])
    for k in it.get("keys", []): good = good.replace(html.escape(k), f'<span class="k">{html.escape(k)}</span>')
    fs = ' style="font-size:62px"' if len(it["say"]) > 34 else ""
    parts = [f'<div class="lab" style="background:{it.get("labc", "#D9F7E3")}">{html.escape(it["label"])}</div>' if it.get("label") else "",
             f'<div class="bad">❌ {html.escape(it["bad"])}</div>' if it.get("bad") else "",
             f'<div class="good"{fs}>{"✅ " if it.get("bad") else ""}{good}</div>',
             f'<div class="ipa">{it["ipa"]}</div>' if it.get("ipa") else "",
             f'<div class="mean">{html.escape(it["mean"])}</div>' if it.get("mean") else "",
             f'<div class="ex">💬 {html.escape(it["ex"])}</div>' if it.get("ex") else ""]
    return page(f'<div class="brand">🦊 FuryVocab</div><div class="num">{i + 1}/{n}</div><div class="sw" style="top:150px">{SC[it["scene"]]}</div><div class="box">{"".join(parts)}</div>')
def end(c):
    return page(f'<div class="brand">🦊 FuryVocab</div><div class="h" style="font-size:110px;top:200px">{html.escape(c["end_a"])}<span>{html.escape(c["end_b"])}</span></div>'
                '<div class="cta">' + "".join(f"<div>{html.escape(x)}</div>" for x in c["cta"]) + '</div><ff-fury pose="yay" size="330"></ff-fury>', c["bg"])
def build(name, c):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    pages = [cover(c)] + [slide(c, i, it) for i, it in enumerate(c["items"])] + [end(c)]
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    from PIL import Image
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
if __name__ == "__main__":
    from carousel_spec import CAROUSELS
    for n in (sys.argv[1:] or list(CAROUSELS)): build(n, CAROUSELS[n])
