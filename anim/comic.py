# Animated Fury comic Shorts (1080x1920, 30fps). Each comic = list of beats with voice lines.
# usage: python3 comic.py name   (specs in comics_spec.py)
import os, sys, json, html, hashlib, subprocess, urllib.parse, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comics_spec import COMICS
KEY = open("/home/claude/fv/pod/.ttskey").read().strip()
F = "/home/claude/fv/fonts"
FPS = 30

def tts(v, t, tempo=1.0):
    f = "/home/claude/fv/pod/ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        subprocess.run(["curl", "-sS", "-m", "90", "-H", "X-Key: " + KEY, "-o", f, "https://fv-tts.summerbabie2004.workers.dev/?" + urllib.parse.urlencode({"v": v, "t": t})])
    if tempo != 1.0:
        g = f.replace(".mp3", f"_x{tempo}.wav")
        if not os.path.exists(g):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", f"atempo={tempo}", g], check=True)
        f = g
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    return f, d

def build(name):
    c = COMICS[name]
    # timeline: each beat starts after previous voice ends + gap
    t = c.get("lead", 0.8); beats = []; audio = []
    for b in c["beats"]:
        start = t; dur = b.get("hold", 0.6)
        if b.get("say"):
            f, d = tts({"F": "helena", "B": "orion", "L": "orion"}[b["who"]], b["say"], b.get("tempo", 1.0))
            audio.append((f, start + 0.15)); dur = max(dur, d + 0.35)
        beats.append(dict(b, start=start, dur=dur)); t = start + dur
    total = t + c.get("tail", 0.5)
    css, els = [], []
    def anim(i, start, end=None, kind="pop"):
        end = total if end is None else end
        css.append(f"#e{i}{{animation:{kind} .35s ease-out {start:.2f}s both{', out .2s ease-in ' + format(end - .2, '.2f') + 's forwards' if end < total else ''}}}")
    n = 0
    for b in beats:
        end = b["start"] + b["dur"] if b.get("until_next", True) and b is not beats[-1] else None
        if b.get("until") == "end": end = None
        if b.get("caption"):
            n += 1; els.append(f'<div class="cap" id="e{n}">{b["caption"]}</div>'); anim(n, b["start"], None if b.get("keep") else end, "fade")
        if b.get("fury"):
            n += 1; x, y, s = b.get("fpos", (300, 980, 520))
            els.append(f'<div class="ch" id="e{n}" style="left:{x}px;top:{y}px"><ff-fury pose="{b["fury"]}" size="{s}"></ff-fury></div>'); anim(n, b["start"], end, "show")
        if b.get("other"):
            n += 1; x, y, s = b.get("opos", (760, 1020, 330))
            els.append(f'<div class="ch emo" id="e{n}" style="left:{x}px;top:{y}px;font-size:{s}px">{b["other"]}</div>'); anim(n, b["start"], end, "show")
        if b.get("bubble"):
            n += 1; x, y = b.get("bpos", (90, 560)); side = b.get("side", "l")
            els.append(f'<div class="bub {side}" id="e{n}" style="left:{x}px;top:{y}px">{html.escape(b["bubble"])}</div>'); anim(n, b["start"] + 0.05, end, "pop")
        for (emo, x, y, s) in b.get("props", []):
            n += 1; els.append(f'<div class="emo" id="e{n}" style="left:{x}px;top:{y}px;font-size:{s}px">{emo}</div>'); anim(n, b["start"] + 0.1, end, "pop")
        if b.get("card"):
            n += 1; els.append(f'<div class="card" id="e{n}">{b["card"]}</div>'); anim(n, b["start"], None, "up")
    page = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file://{F}/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;src:url(file://{F}/nunito-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
body{{font-family:Nunito,'Noto Color Emoji';color:#111;position:relative}}
.cap{{position:absolute;left:70px;right:70px;top:250px;text-align:center;font-family:Baloo;font-size:76px;line-height:1.08}}
.cap b{{color:#FF5CB8}}
.ch,.emo{{position:absolute}}
.emo{{line-height:1}}
.floor{{position:absolute;left:0;right:0;top:1500px;height:6px;background:#111;border-radius:3px}}
.bub{{position:absolute;max-width:640px;background:#fff;border:6px solid #111;border-radius:50px;padding:26px 36px;font-weight:900;font-size:60px;line-height:1.15}}
.bub.l:after,.bub.r:after{{content:"";position:absolute;bottom:-44px;border:22px solid transparent;border-top:28px solid #111}}
.bub.l:after{{left:110px}}.bub.r:after{{right:110px}}
.card{{position:absolute;left:60px;right:60px;top:560px;background:#FFF3E6;border:6px solid #111;border-radius:48px;padding:40px;text-align:center;font-weight:900;font-size:54px;line-height:1.3}}
.card h2{{font-family:Baloo;font-size:84px;color:#FF5CB8;line-height:1}}
.card .ipa{{color:#D93A96}}
.brand{{position:absolute;left:50%;transform:translateX(-50%);bottom:250px;font-family:Baloo;font-size:44px;color:#FF5CB8}}
@keyframes pop{{0%{{opacity:0;transform:scale(.4)}}70%{{opacity:1;transform:scale(1.08)}}100%{{opacity:1;transform:scale(1)}}}}
@keyframes show{{0%{{opacity:0;transform:translateY(30px)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{0%{{opacity:0}}100%{{opacity:1}}}}
@keyframes up{{0%{{opacity:0;transform:translateY(400px)}}100%{{opacity:1;transform:none}}}}
@keyframes out{{to{{opacity:0}}}}
{"".join(css)}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body><div class="floor"></div>{"".join(els)}<div class="brand">🦊 FuryVocab</div></body></html>'''
    w = f"/tmp/comic_{name}"; subprocess.run(["rm", "-rf", w]); os.makedirs(w)
    open(f"{w}/page.html", "w").write(page)
    asyncio.run(capture(f"{w}/page.html", w, total))
    # audio mix
    mix = f"{w}/a.wav"
    if audio:
        inp, flt = [], []
        for i, (f, at) in enumerate(audio):
            inp += ["-i", f]; flt.append(f"[{i}:a]adelay={int(at * 1000)}:all=1,aresample=44100[a{i}]")
        flt.append("".join(f"[a{i}]" for i in range(len(audio))) + f"amix=inputs={len(audio)}:normalize=0,apad,atrim=0:{total:.2f}[m]")
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(flt), "-map", "[m]", "-ac", "2", mix], check=True)
    out = f"/home/claude/fv/anim/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{w}/f%04d.jpg", "-i", mix, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".tmp.mp4"], check=True)
    os.rename(out + ".tmp.mp4", out); print(name, round(total, 1), "s")

async def capture(path, w, total):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + path); await pg.wait_for_timeout(500)
        for k in range(int(total * FPS)):
            ms = k * 1000 / FPS
            await pg.evaluate("""ms=>{const all=[...document.getAnimations()];document.querySelectorAll('ff-fury').forEach(e=>{if(e.shadowRoot)all.push(...e.shadowRoot.getAnimations())});all.forEach(a=>{a.pause();a.currentTime=ms})}""", ms)
            await pg.screenshot(path=f"{w}/f{k:04d}.jpg", type="jpeg", quality=88)
        await b.close()

if __name__ == "__main__":
    for n in sys.argv[1:] or list(COMICS): build(n)
