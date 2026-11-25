# Rigged-character animated Short (1080x1920, 30fps), lip-synced from TTS.
# usage: python3 rigshort.py r01_bored [--preview t1,t2,...]
import os, sys, json, hashlib, subprocess, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'podcast'))
from tts_free import fetch
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_spec import SHORTS
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
KEY = open("/home/claude/fv/pod/.ttskey").read().strip() if os.path.exists("/home/claude/fv/pod/.ttskey") else ""
FPS = 30
VOICE = {"F": "helena", "L": "orion"}
NAME = {"F": ("Fury", "#FF5CB8"), "L": ("Leo", "#2F7DE1")}

def tts(v, t):
    f = "/home/claude/fv/pod/ah/" + hashlib.md5(f"{v}|{t}".encode()).hexdigest()[:12] + ".mp3"
    for _ in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 2000: break
        fetch(v, t, f)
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

STREET = """<svg width="1080" height="1060" viewBox="0 0 1080 1060" style="position:absolute;left:0;top:380">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC6A8"/><stop offset="1" stop-color="#FFE7D6"/></linearGradient></defs>
<rect width="1080" height="1060" fill="url(#sky)"/><circle cx="820" cy="170" r="70" fill="#FFF1B8" opacity=".9"/>
<g stroke="#04213F" stroke-width="6"><rect x="-10" y="120" width="300" height="660" fill="#F7A8C8"/><rect x="290" y="250" width="240" height="530" fill="#B9D7F2"/><rect x="530" y="160" width="270" height="620" fill="#FFD9A0"/><rect x="800" y="290" width="300" height="490" fill="#C9B6F2"/></g>
<g fill="#FFF6D6" stroke="#04213F" stroke-width="4">""" + "".join(f'<rect x="{x}" y="{y}" width="48" height="58" rx="6"/>' for x in (30, 110, 190, 330, 420, 570, 650, 730, 840, 930, 1010) for y in (330, 430, 530) if not (x < 300 and y == 530)) + """</g>
<g font-family="Baloo" font-weight="800"><rect x="40" y="170" width="200" height="110" rx="14" fill="#E0384B" stroke="#04213F" stroke-width="5"/><text x="140" y="245" font-size="64" text-anchor="middle" fill="#fff">ラーメン</text>
<rect x="560" y="200" width="210" height="90" rx="14" fill="#fff" stroke="#04213F" stroke-width="5"/><text x="665" y="262" font-size="46" text-anchor="middle" fill="#04213F">CAFÉ</text></g>
<g>""" + "".join(f'<path d="M{x},120 q30,20 60,0" stroke="#04213F" stroke-width="3" fill="none"/><ellipse cx="{x + 30}" cy="150" rx="18" ry="24" fill="#FF6B5B" stroke="#04213F" stroke-width="3"/>' for x in (300, 420, 840, 960)) + """</g>
<rect x="0" y="780" width="1080" height="280" fill="#C9CFD8"/><rect x="0" y="772" width="1080" height="16" fill="#04213F" opacity=".85"/>
<g fill="#fff" opacity=".8">""" + "".join(f'<rect x="{x}" y="900" width="90" height="16" rx="8"/>' for x in range(20, 1080, 170)) + """</g>
</svg>"""
BGS = {"room": ROOM, "street": STREET}

def build(name, preview=None):
    sp = SHORTS[name]
    t = 0.25; beats = []; audio = []
    nxt = sp.get("next")
    outro = dict(who="F", say=("Follow FuryVocab. Next: " + nxt) if nxt else "Follow FuryVocab for a new one every day!", hold=1.4, outro=True,
                 cap="Follow <b>@FuryVocab</b> 💗" + (f"<br>Next: {nxt}" if nxt else ""),
                 card=dict(html="<div class='w'>Follow @FuryVocab</div><div class='m'>🦊 " + ("Next: " + nxt if nxt else "one new English trap every day") + "</div>"),
                 acts=[("F", "wave", 0, "end"), ("L", "wave", 0, "end"), ("F", "expr", 0, "end", dict(eyes="happy")), ("L", "expr", 0, "end", dict(eyes="happy", mouth="grin"))])
    for b in sp["beats"] + [outro]:
        st = t; dur = b.get("hold", .25)
        if b.get("who") and b.get("say"):
            f, d, env = tts(VOICE[b["who"]], b["say"])
            audio.append((f, st, b["who"], env)); dur = d + b.get("hold", .25)
        beats.append(dict(b, st=st, dur=dur)); t = st + dur
    total = round(t + .3, 2); nf = int(total * FPS)
    envs = {k: [0.0] * nf for k in sp["chars"]}
    for f, st, who, env in audio:
        o = int(st * FPS)
        for i, v in enumerate(env):
            if o + i < nf: envs[who][o + i] = round(float(v), 2)
    def tend(b, i, r1):
        if r1 == "end": return b["st"] + b["dur"]
        if r1 == "total": return total
        if isinstance(r1, str) and r1.startswith("+"): return b["st"] + float(r1[1:])
        if isinstance(r1, str) and r1.startswith("b"): j = min(len(beats) - 1, i + int(r1[1:])); return beats[j]["st"] + beats[j]["dur"]
        return b["st"] + r1
    acts = []
    for i, b in enumerate(beats):
        for a in b.get("acts", []):
            c, kind, r0, r1 = a[:4]; p = a[4] if len(a) > 4 and a[4] else {}
            t0 = b["st"] + r0
            t1 = t0 + float(r1[1:]) if isinstance(r1, str) and r1.startswith("+") else tend(b, i, r1)
            acts.append(dict(c=c, a=kind, t0=round(t0, 3), t1=round(t1, 3), p=p))
    # walking chars: hold position after walk ends
    chars = {k: dict(v) for k, v in sp["chars"].items()}
    mv = sorted([a for a in acts if a["a"] in ("walk", "run", "move")], key=lambda a: a["t0"])
    for j, a in enumerate(mv):
        nxt = next((b["t0"] for b in mv[j + 1:] if b["c"] == a["c"]), total + 1)
        acts.insert(0, dict(c=a["c"], a="move", t0=a["t1"], t1=nxt, p=dict(x0=a["p"]["x1"], x1=a["p"]["x1"]), blend=0))
    caps = [dict(t0=b["st"], t1=b["st"] + b["dur"], who=b.get("who"), html=b.get("cap", "")) for b in beats if b.get("cap")]
    cards = []
    for i, b in enumerate(beats):
        if b.get("card"):
            t1 = b["st"] + b["dur"] + 2.2
            for b2 in beats[i + 1:]:
                if b2.get("phone") or b2.get("gallery") or b2.get("card"): t1 = min(t1, b2["st"]); break
            cards.append(dict(t0=b["st"], t1=t1, html=b["card"]["html"]))
    phones, gals, props = [], [], []
    for i, b in enumerate(beats):
        if b.get("phone"):
            ph = dict(b["phone"]); ph["t0"] = b["st"] + ph.get("at", 0); ph["t1"] = tend(b, i, ph.get("until", "end"))
            ph["scroll"] = [(ph["t0"] + a, y) for a, y in ph.get("scroll", [(0, 0)])]
            ph["taps"] = [(ph["t0"] + a, x, y) for a, x, y in ph.get("taps", [])]
            ph["zoom"] = [(ph["t0"] + a, z) for a, z in ph.get("zoom", [])]
            ph["img"] = "file://" + ph["img"]
            if ph.get("frames"): ph["frames"] = ["file://" + f for f in ph["frames"]]
            phones.append(ph)
        if b.get("gallery"):
            g = dict(b["gallery"]); g["t0"] = b["st"] + g.get("at", 0); g["t1"] = tend(b, i, g.get("until", "end"))
            g["items"] = [f"file://{HERE}/av/{n}.svg" for n in g["items"]]; gals.append(g)
        for pr in b.get("props", []):
            props.append(dict(html=pr["html"], x=pr["x"], y=pr["y"], t0=b["st"] + pr.get("at", 0), t1=tend(b, i, pr.get("until", "total"))))
    for k, c in chars.items():
        c["hide"] = [(b["st"], tend(b, i, b["hide"][1])) for i, b in enumerate(beats) if b.get("hide") and k in b["hide"][0]]
    cta_t = next((b["st"] for b in beats if b.get("cta")), total - 3)
    data = dict(phones=phones, gals=gals, props=props, chars=chars, acts=acts, envs=envs, caps=caps, cards=cards, cta=cta_t, names=NAME, total=total)
    allf = sorted({f for ph in phones for f in ph.get("frames", [])})
    frs = "".join(f'<img class="fr" src="{f}" style="display:none">' for f in allf)
    import re as _re
    mx = max(len(_re.sub(r"<[^>]+>", "", l)) for l in sp["title"].split("<br>"))
    tsize = min(104, int(1010 / (0.56 * mx)))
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
#phone{{position:absolute;left:440px;top:400px;width:610px;height:1020px;border:14px solid #04213F;border-radius:64px;background:#fff;overflow:hidden;box-shadow:0 20px 0 rgba(4,33,63,.25);display:none}}
#phone img,#phone .fr{{position:absolute;left:0;top:0;width:582px;transform-origin:0 0}} #phone .notch{{position:absolute;left:211px;top:8px;width:160px;height:30px;background:#04213F;border-radius:20px;z-index:3}}
.tap{{position:absolute;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;border:8px solid #FF5CB8;background:rgba(255,92,184,.25);z-index:4}}
#gal{{position:absolute;left:290px;top:440px;width:500px;height:640px;background:#fff;border:8px solid #04213F;border-radius:48px;box-shadow:0 14px 0 #04213F;display:none;overflow:hidden}}
#gal img{{display:block;margin:12px auto 0;height:540px}} #gal .lbl{{position:absolute;left:0;bottom:16px;width:100%;text-align:center;font:900 44px Nunito;color:#D93A96}}
.prop{{position:absolute;transform-origin:50% 100%}}
#cta{{position:absolute;left:0;top:1736px;width:1080px;text-align:center;font:900 40px Nunito;white-space:nowrap}}
#cta .path{{display:table;margin:0 auto 12px;background:#04213F;color:#fff;padding:8px 26px;border-radius:30px;font:900 32px Nunito}} #cta span{{background:#FF5CB8;color:#fff;padding:14px 34px;border-radius:40px;border:5px solid #04213F}}
</style></head><body>
<div id="head"><div class="brand">FURYVOCAB</div><div class="t" style="font-size:{tsize}px">{sp['title']}</div></div>
{BGS[sp.get('bg','room')]}
<svg id="rigsvg" width="1080" height="1920"><g id="rig"></g></svg>
<div id="props"></div><div id="phone"><div class="notch"></div><img id="phimg"><div id="frs">{frs}</div><div id="taps"></div></div><div id="gal"><img id="galimg"><div class="lbl" id="gallbl"></div></div><div id="card"></div><div id="cap"></div><div id="who"></div><div id="cta">{("<div class=path>" + sp["cta_path"] + "</div>") if sp.get("cta_path") else ""}<span>🦊 english.fastfuriousmarkets.com</span></div>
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

 const ph=D.phones.find(p=>t>=p.t0&&t<p.t1),pe=document.getElementById('phone');
 if(ph){{pe.style.display='block';const im=document.getElementById('phimg');if(im.dataset.k!=ph.img){{im.src=ph.img;im.dataset.k=ph.img}}
   const sc=582/860;const ki=Math.min((t-ph.t0)/.45,(ph.t1-t)/.3,1);const e=1-Math.pow(1-Math.max(0,ki),3);pe.style.transform=`translateY(${{(1-e)*900}}px) rotate(${{(1-e)*8}}deg)`;
   let y=ph.scroll[0][1];for(let i=0;i<ph.scroll.length;i++){{const [a,v]=ph.scroll[i];const nx=ph.scroll[i+1];if(t>=a){{y=v;if(nx&&t<nx[0]){{const u=Math.min(1,(t-a)/Math.min(.9,nx[0]-a));y=v;}}}}
     if(nx&&t>=nx[0]-Math.min(.9,nx[0]-a)&&t<nx[0]){{const d=Math.min(.9,nx[0]-a);const u=(t-(nx[0]-d))/d;const w=u*u*(3-2*u);y=v+(nx[1]-v)*w}}}}
   let z=1;const Z=ph.zoom||[];for(let i=0;i<Z.length;i++){{const [a,v,cx]=Z[i];const d=.5;if(t>=a){{const pv=i?Z[i-1][1]:1;const u=Math.min(1,(t-a)/d);const w=u*u*(3-2*u);z=pv+(v-pv)*w}}}}
   const zx=ph.zx||430;const ox=-(zx*sc)*(z-1);
   let tgt=im;
   if(ph.frames){{const fi=Math.floor((t-ph.t0)*(ph.fps||12))%ph.frames.length;const src=ph.frames[fi];im.style.display='none';
     document.querySelectorAll('#frs .fr').forEach(e=>{{const on=e.getAttribute('src')===src;e.style.display=on?'block':'none';if(on)tgt=e}})}}
   else {{im.style.display='block';document.querySelectorAll('#frs .fr').forEach(e=>e.style.display='none')}}
   tgt.style.transform=`translate(${{ox}}px,${{-y*sc*z}}px) scale(${{z}})`;
   let th='';ph.taps.forEach(([a,x,yy])=>{{const u=(t-a)/.7;if(u>=0&&u<1)th+=`<div class="tap" style="left:${{x*sc*z+ox}}px;top:${{(yy-y)*sc*z}}px;transform:scale(${{.6+.7*u}});opacity:${{1-u}}"></div>`}});document.getElementById('taps').innerHTML=th;
 }} else pe.style.display='none';
 const g=D.gals.find(p=>t>=p.t0&&t<p.t1),ge=document.getElementById('gal');
 if(g){{ge.style.display='block';const n=Math.min(g.items.length-1,Math.floor((t-g.t0)/g.every));const gi=document.getElementById('galimg');if(gi.dataset.k!=n){{gi.src=g.items[n];gi.dataset.k=n;document.getElementById('gallbl').textContent=(g.labels||[])[n]||''}}
   const u=((t-g.t0)%g.every)/.22;pop(gi,u);pop(ge,Math.min((t-g.t0)/.3,(g.t1-t)/.2))}} else ge.style.display='none';
 let pr='';D.props.forEach(p=>{{if(t>=p.t0&&t<p.t1){{const u=Math.min(1,(t-p.t0)/.3);const s=u<1?(1-Math.pow(1-u,3))*(1+.15*Math.sin(u*Math.PI)):1;pr+=`<div class="prop" style="left:${{p.x}}px;top:${{p.y}}px;transform:scale(${{s}})">${{p.html}}</div>`}}}});document.getElementById('props').innerHTML=pr;
 const cta=document.getElementById('cta');cta.style.opacity=t>=D.cta?1:.0;cta.style.transform=`scale(${{t>=D.cta?1+.04*Math.sin(t*6):1}})`;
}};
</script></body></html>"""
    hp = f"/tmp/rig_{name}.html"; open(hp, "w").write(page)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport=dict(width=1080, height=1920))
        pg.goto("file://" + hp); pg.wait_for_function("[...document.images].every(i=>i.complete)", timeout=60000); pg.wait_for_timeout(300)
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
