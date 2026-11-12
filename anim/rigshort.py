# Rigged-character animated Short (1080x1920, 30fps), lip-synced from TTS.
# usage: python3 rigshort.py r01_bored [--preview t1,t2,...]
import os, sys, json, hashlib, subprocess, urllib.parse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_spec import SHORTS
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
KEY = open("/home/claude/fv/pod/.ttskey").read().strip()
FPS = 30
VOICE = {"F": "helena", "L": "orion"}
NAME = {"F": ("Fury", "#FF5CB8"), "L": ("Leo", "#2F7DE1")}

def tts(v, t):
    f = "/home/claude/fv/pod/ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        subprocess.run(["curl", "-sS", "-m", "90", "-H", "X-Key: " + KEY, "-o", f, "https://fv-tts.summerbabie2004.workers.dev/?" + urllib.parse.urlencode({"v": v, "t": t})])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop + 1, hop)] or [0])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
    env = np.where(env < .12, 0, env)
    return f, len(a) / 16000, env

ROOM = """<svg width="1080" height="1060" viewBox="0 0 1080 1060" style="position:absolute;left:0;top:380">
<defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9F4"/><stop offset="1" stop-color="#FFD6EA"/></linearGradient></defs>
<rect width="1080" height="1060" fill="url(#wall)"/>
<g opacity=".35" fill="#fff">""" + "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x in range(40, 1080, 90) for y in range(40, 760, 90)) + """</g>
<rect x="640" y="90" width="300" height="250" rx="18" fill="#BFE8FF" stroke="#04213F" stroke-width="8"/><path d="M790,90 V340 M640,215 H940" stroke="#04213F" stroke-width="6"/>
<circle cx="880" cy="150" r="30" fill="#FFE27A"/><path d="M660,320 q60,-50 120,0 q60,-50 140,0" fill="#9BE07A" stroke="#04213F" stroke-width="4"/>
<rect x="120" y="150" width="300" height="190" rx="14" fill="#24324A" stroke="#04213F" stroke-width="8"/><rect x="140" y="170" width="260" height="150" rx="6" fill="#3E5679"/>
<text x="270" y="262" text-anchor="middle" font-family="Baloo" font-size="54" fill="#8FA3C2">zzz</text><rect x="250" y="340" width="40" height="30" fill="#04213F"/>
<rect x="0" y="760" width="1080" height="300" fill="#F7B9D6"/><rect x="0" y="752" width="1080" height="16" fill="#04213F" opacity=".85"/>
<g opacity=".25" stroke="#04213F" stroke-width="3">""" + "".join(f'<path d="M{x},768 L{x - 120},1060"/>' for x in range(60, 1300, 140)) + """</g>
<g transform="translate(990,600)"><rect x="-38" y="80" width="76" height="80" rx="10" fill="#E07A5F" stroke="#04213F" stroke-width="6"/><path d="M0,80 C-60,10 -50,-40 -10,-60 M0,80 C40,0 70,-20 50,-70 M0,80 C0,20 10,-30 0,-90" fill="none" stroke="#3FA02A" stroke-width="16" stroke-linecap="round"/></g>
</svg>"""

def build(name, preview=None):
    sp = SHORTS[name]
    t = 0.25; beats = []; audio = []
    for b in sp["beats"]:
        st = t; dur = b.get("hold", .25)
        if b.get("who") and b.get("say"):
            f, d, env = tts(VOICE[b["who"]], b["say"])
            audio.append((f, st, b["who"], env)); dur = d + b.get("hold", .25)
        beats.append(dict(b, st=st, dur=dur)); t = st + dur
    total = round(t + .6, 2); nf = int(total * FPS)
    envs = {k: [0.0] * nf for k in sp["chars"]}
    for f, st, who, env in audio:
        o = int(st * FPS)
        for i, v in enumerate(env):
            if o + i < nf: envs[who][o + i] = round(float(v), 2)
    acts = []
    for b in beats:
        for a in b.get("acts", []):
            c, kind, r0, r1 = a[:4]; p = a[4] if len(a) > 4 and a[4] else {}
            t0 = b["st"] + r0
            t1 = b["st"] + b["dur"] if r1 == "end" else (t0 + float(r1[1:]) if isinstance(r1, str) else b["st"] + r1)
            acts.append(dict(c=c, a=kind, t0=round(t0, 3), t1=round(t1, 3), p=p))
    # walking chars: hold position after walk ends
    chars = {k: dict(v) for k, v in sp["chars"].items()}
    for a in acts:
        if a["a"] == "walk":
            acts.append(dict(c=a["c"], a="move", t0=a["t1"], t1=total + 1, p=dict(x0=a["p"]["x1"], x1=a["p"]["x1"]), blend=0))
    caps = [dict(t0=b["st"], t1=b["st"] + b["dur"], who=b.get("who"), html=b.get("cap", "")) for b in beats if b.get("cap")]
    cards = [dict(t0=b["st"], t1=b["st"] + b["dur"] + 2.2, html=b["card"]["html"]) for b in beats if b.get("card")]
    cta_t = next((b["st"] for b in beats if b.get("cta")), total - 3)
    data = dict(chars=chars, acts=acts, envs=envs, caps=caps, cards=cards, cta=cta_t, names=NAME, total=total)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(/home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:900;src:url(/home/claude/fv/fonts/nunito-latin-900-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:700;src:url(/home/claude/fv/fonts/nunito-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;background:#FFF3E6;font-family:Nunito;color:#04213F;position:relative}}
#head{{position:absolute;left:0;top:0;width:1080px;height:380px;background:#04213F;color:#fff;text-align:center;padding-top:70px}}
#head .t{{font-family:Baloo;font-size:104px;line-height:1.02}} #head b{{color:#FF5CB8}}
#head .brand{{position:absolute;left:40px;top:22px;font:900 30px Nunito;color:#FFB3DD;letter-spacing:1px}}
#rigsvg{{position:absolute;left:0;top:0}}
#cap{{position:absolute;left:40px;top:1460px;width:1000px;min-height:250px;background:#fff;border:7px solid #04213F;border-radius:40px;box-shadow:0 12px 0 #04213F;padding:44px 40px 30px;text-align:center;font-weight:900;font-size:68px;line-height:1.15}}
#cap b{{color:#D93A96}} #cap s{{text-decoration-thickness:8px;text-decoration-color:#E0384B}}
#who{{position:absolute;left:70px;top:1420px;padding:6px 30px;border-radius:30px;color:#fff;font:900 40px Nunito;border:5px solid #04213F}}
#card{{position:absolute;left:150px;top:420px;width:780px;background:#fff;border:7px solid #04213F;border-radius:36px;box-shadow:0 12px 0 #04213F;padding:30px 40px;text-align:center}}
#card .w,#card .w2{{font-family:Baloo;font-size:76px;line-height:1.1}} #card .w{{color:#D93A96}} #card .w2{{color:#2F7DE1;margin-top:14px}} #card i{{font:700 44px Nunito;color:#04213F;font-style:normal}}
#card .m{{font-size:44px;font-weight:900}}
#cta{{position:absolute;left:0;top:1790px;width:1080px;text-align:center;font:900 40px Nunito;white-space:nowrap}}
#cta span{{background:#FF5CB8;color:#fff;padding:14px 34px;border-radius:40px;border:5px solid #04213F}}
</style></head><body>
<div id="head"><div class="brand">FURYVOCAB</div><div class="t">{sp['title']}</div></div>
{ROOM}
<svg id="rigsvg" width="1080" height="1920"><g id="rig"></g></svg>
<div id="card"></div><div id="cap"></div><div id="who"></div><div id="cta"><span>🦊 english.fastfuriousmarkets.com</span></div>
<script src="file://{HERE}/rig.js"></script>
<script>
const D={json.dumps(data, ensure_ascii=False)};
setupRig(D.chars,D.acts,D.envs,{FPS});
const pop=(el,k)=>{{const e=k<0?0:k>1?1:k;const s=e<1?(1-Math.pow(1-e,3))*(1+.12*Math.sin(e*Math.PI)):1;el.style.transform=`scale(${{s}})`;el.style.opacity=Math.min(1,e*2)}};
window.frame=t=>{{render(t);
 const c=D.caps.find(c=>t>=c.t0&&t<c.t1)||D.caps.filter(c=>t>=c.t0).pop();
 const cap=document.getElementById('cap'),who=document.getElementById('who');
 if(c){{if(cap.dataset.k!=c.t0){{cap.innerHTML=c.html;cap.dataset.k=c.t0;cap.style.fontSize=(c.html.replace(/<[^>]+>/g,'').length>40?54:68)+'px';}} pop(cap,(t-c.t0)/.18);
   if(c.who){{who.style.display='block';who.textContent=D.names[c.who][0];who.style.background=D.names[c.who][1]}} else who.style.display='none';}}
 else {{cap.style.opacity=0;who.style.display='none'}}
 const k=D.cards.find(c=>t>=c.t0&&t<c.t1),card=document.getElementById('card');
 if(k){{if(card.dataset.k!=k.t0){{card.innerHTML=k.html;card.dataset.k=k.t0}} card.style.display='block';pop(card,Math.min((t-k.t0)/.3,(k.t1-t)/.2))}} else card.style.display='none';
 const cta=document.getElementById('cta');cta.style.opacity=t>=D.cta?1:.0;cta.style.transform=`scale(${{t>=D.cta?1+.04*Math.sin(t*6):1}})`;
}};
</script></body></html>"""
    hp = f"/tmp/rig_{name}.html"; open(hp, "w").write(page)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport=dict(width=1080, height=1920))
        pg.goto("file://" + hp); pg.wait_for_timeout(500)
        if preview:
            for tt in preview:
                pg.evaluate(f"frame({tt})"); pg.screenshot(path=f"/tmp/prev_{name}_{tt}.jpg", type="jpeg", quality=80)
            br.close(); return
        tmp = f"{HERE}/{name}.v.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(nf):
            pg.evaluate(f"frame({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait(); br.close()
    ins = []; flt = []
    for j, (f, st, *_ ) in enumerate(audio):
        ins += ["-i", f]; ms = int(st * 1000); flt.append(f"[{j + 1}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo[a{j}]")
    flt.append("".join(f"[a{j}]" for j in range(len(audio))) + f"amix=inputs={len(audio)}:normalize=0,apad,atrim=0:{total}[a]")
    out = f"{HERE}/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + ins + ["-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); os.remove(tmp)
    print(out, total)

if __name__ == "__main__":
    pv = None
    if "--preview" in sys.argv: pv = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
    build(sys.argv[1], pv)
