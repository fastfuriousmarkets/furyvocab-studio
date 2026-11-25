# Animated Fury comic Shorts (1080x1920, 30fps). Each comic = list of beats with voice lines.
# usage: python3 comic.py name   (specs in comics_spec.py)
import os, sys, json, html, hashlib, subprocess, urllib.parse, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'podcast'))
from tts_free import fetch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comics_spec import COMICS
KEY = open("/home/claude/fv/pod/.ttskey").read().strip() if os.path.exists("/home/claude/fv/pod/.ttskey") else ""
F = "/home/claude/fv/fonts"
FPS = 30

def tts(v, t, tempo=1.0):
    f = "/home/claude/fv/pod/ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        fetch(v, t, f)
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
    FX = {"walkin": ("walkin", 1.0, 1, "ease-out"), "bob": ("bob", .25, 4, "ease-in-out"), "jump": ("jump", .45, 2, "ease-out"), "spin": ("spin", .6, 1, "ease-in-out"),
          "shake": ("shake", .08, 8, "linear"), "squash": ("squash", .5, 1, "ease-out"), "tilt": ("tilt", .4, 2, "ease-in-out"), "exit": ("exitr", .7, 1, "ease-in"),
          "pulse": ("pulse", .6, 6, "ease-in-out"), "float": ("floaty", 1.2, 4, "ease-in-out"), "dropin": ("dropin", .6, 1, "cubic-bezier(.3,1.6,.6,1)")}
    def anim(i, start, end=None, kind="pop", fx=()):
        end = total if end is None else end
        parts = [f"{kind} .35s ease-out {start:.2f}s both"]
        if end < total: parts.append(f"out .2s ease-in {end - .2:.2f}s forwards")
        for f in fx:
            nm, at = (f, 0.0) if isinstance(f, str) else f
            k, d, it, ez = FX[nm]
            parts.append(f"{k} {d}s {ez} {start + at:.2f}s {it}" + (" both" if nm in ("walkin", "dropin") else (" forwards" if nm == "exit" else "")))
        css.append(f"#e{i}{{animation:{', '.join(parts)}}}")
    n = 0
    for b in beats:
        end = b["start"] + b["dur"] if b.get("until_next", True) and b is not beats[-1] else None
        if b.get("until") == "end": end = None
        if b.get("caption"):
            n += 1; els.append(f'<div class="cap" id="e{n}">{b["caption"]}</div>'); anim(n, b["start"], None if b.get("keep") else end, "fade")
        if b.get("fury"):
            n += 1; x, y, s = b.get("fpos", (300, 980, 520))
            els.append(f'<div class="ch" id="e{n}" style="left:{x}px;top:{y}px"><ff-fury pose="{b["fury"]}" size="{s}"></ff-fury></div>'); anim(n, b["start"], end, "appear", b.get("ffx", ()))
        if b.get("other"):
            n += 1; x, y, s = b.get("opos", (760, 1020, 330))
            els.append(f'<div class="ch emo" id="e{n}" style="left:{x}px;top:{y}px;font-size:{s}px">{b["other"]}</div>'); anim(n, b["start"], end, "appear", b.get("ofx", ()))
        if b.get("bubble"):
            n += 1; x, y = b.get("bpos", (90, 560)); side = b.get("side", "l")
            els.append(f'<div class="bub {side}" id="e{n}" style="left:{x}px;top:{y}px">{html.escape(b["bubble"])}</div>'); anim(n, b["start"] + 0.05, end, "pop")
        for (emo, x, y, s) in b.get("props", []):
            n += 1; els.append(f'<div class="emo" id="e{n}" style="left:{x}px;top:{y}px;font-size:{s}px">{emo}</div>'); anim(n, b["start"] + 0.1, end, "pop")
        if b.get("quiz"):
            q = b["quiz"]; n += 1
            els.append(f'<div class="quiz" id="e{n}"><div class="qq">{q["q"]}</div></div>'); anim(n, b["start"], end, "pop")
            for j, (lab, txt) in enumerate(q["opts"]):
                n += 1; ok = lab == q["correct"]
                els.append(f'<div class="opt" id="e{n}" style="top:{820 + j * 190}px"><i>{lab}</i>{txt}</div>'); anim(n, b["start"] + .3 + j * .25, end, "pop")
                if ok:
                    n += 1; els.append(f'<div class="opt good" id="e{n}" style="top:{820 + j * 190}px"><i>✓</i>{txt}</div>'); anim(n, b["start"] + q.get("reveal", 2.2), end, "pop")
                    n += 1; els.append(f'<div class="emo" id="e{n}" style="left:760px;top:{870 + j * 190}px;font-size:110px">👆</div>'); anim(n, b["start"] + q.get("reveal", 2.2) - .6, end, "tap")
            n += 1; els.append(f'<div class="emo" id="e{n}" style="left:0;top:1230px;width:1080px;text-align:center;font-size:120px;padding-left:300px">🎉✨🎉</div>'); anim(n, b["start"] + q.get("reveal", 2.2) + .1, end, "pop")
        if b.get("yourturn"):
            n += 1; els.append(f'<div class="yt" id="e{n}"><div class="mic">🎤</div><div class="ytl">YOUR TURN</div><div class="ytx">{b["yourturn"]}</div><div class="wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>'); anim(n, b["start"], end, "pop")
        if b.get("chips"):
            for j, ch in enumerate(b["chips"]):
                n += 1; els.append(f'<div class="chip" id="e{n}" style="left:{b.get("chipx", 140) + j * 270}px">{ch}</div>'); anim(n, b["start"] + .2 + j * .35, end, "pop", ("jump",))
        if b.get("punch"):
            css.append(f"#stage{{animation:punch .5s ease-out {b['start']:.2f}s 1}}")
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
@keyframes appear{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes walkin{{from{{transform:translateX(-750px)}}to{{transform:none}}}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-35px)}}}}
@keyframes jump{{0%,100%{{transform:translateY(0) scale(1)}}15%{{transform:translateY(0) scale(1.1,.88)}}50%{{transform:translateY(-160px) scale(.95,1.08)}}85%{{transform:translateY(0) scale(1.08,.92)}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes shake{{0%,100%{{transform:translateX(0)}}25%{{transform:translateX(-22px) rotate(-3deg)}}75%{{transform:translateX(22px) rotate(3deg)}}}}
@keyframes squash{{0%{{transform:scale(1)}}30%{{transform:scale(1.25,.75)}}60%{{transform:scale(.88,1.15)}}100%{{transform:scale(1)}}}}
@keyframes tilt{{0%,100%{{transform:rotate(0)}}50%{{transform:rotate(-14deg)}}}}
@keyframes exitr{{to{{transform:translateX(1100px) rotate(20deg)}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.12)}}}}
@keyframes floaty{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-25px)}}}}
@keyframes dropin{{from{{transform:translateY(-1400px)}}to{{transform:none}}}}
@keyframes tap{{0%{{opacity:0;transform:translate(160px,160px)}}60%{{opacity:1;transform:none}}80%{{transform:scale(.85)}}100%{{opacity:1;transform:none}}}}
@keyframes punch{{0%{{transform:scale(1)}}30%{{transform:scale(1.12) rotate(-1deg)}}100%{{transform:scale(1)}}}}
@keyframes wv{{0%,100%{{height:30px}}50%{{height:130px}}}}
.quiz{{position:absolute;left:60px;right:60px;top:520px;text-align:center}}
.qq{{font-family:Baloo;font-size:70px;line-height:1.05}}
.opt{{position:absolute;left:90px;right:90px;height:150px;background:#fff;border:6px solid #111;border-radius:40px;display:flex;align-items:center;gap:28px;padding:0 36px;font-weight:900;font-size:58px;box-shadow:8px 8px 0 #111}}
.opt i{{font-style:normal;width:90px;height:90px;border-radius:50%;background:#FFD23F;display:flex;align-items:center;justify-content:center;font-family:Baloo;font-size:56px;border:5px solid #111}}
.opt.good{{background:#D9F7E3;border-color:#1E9E5A;box-shadow:8px 8px 0 #1E9E5A}}
.opt.good i{{background:#1E9E5A;color:#fff}}
.yt{{position:absolute;left:60px;right:60px;top:520px;background:#111;color:#fff;border-radius:48px;padding:40px;text-align:center}}
.mic{{font-size:130px;animation:pulse .6s ease-in-out infinite}}
.ytl{{display:inline-block;background:#FFD23F;color:#111;font-family:Baloo;font-size:54px;padding:4px 30px 0;border-radius:30px;margin:10px 0}}
.ytx{{font-family:Baloo;font-size:76px;line-height:1.05}}
.wave{{display:flex;justify-content:center;align-items:center;gap:16px;height:140px;margin-top:20px}}
.wave i{{width:22px;height:40px;background:#FF5CB8;border-radius:12px;animation:wv .6s ease-in-out infinite}}
.wave i:nth-child(2){{animation-delay:.1s}}.wave i:nth-child(3){{animation-delay:.2s}}.wave i:nth-child(4){{animation-delay:.3s}}.wave i:nth-child(5){{animation-delay:.2s}}.wave i:nth-child(6){{animation-delay:.1s}}
.chip{{position:absolute;top:1000px;width:240px;height:150px;background:#FF5CB8;color:#fff;border:6px solid #111;border-radius:36px;display:flex;align-items:center;justify-content:center;font-family:Baloo;font-size:70px}}
{"".join(css)}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body><div id="stage" style="position:absolute;inset:0;transform-origin:50% 60%"><div class="floor"></div>{"".join(els)}</div><div class="brand">🦊 FuryVocab</div></body></html>'''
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
