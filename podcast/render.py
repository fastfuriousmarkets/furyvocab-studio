import json, os, re, html, sys
sys.path.insert(0, "/home/claude/fv")
from scenes import S as S1, scene, emo, fz, sign, label, at, wall, floor, counter, ROOM, OFFICE
from scenes2 import S2, mini
import importlib
EP = os.environ.get('EP', 'ep1')
_m = importlib.import_module(EP); PARTS, VOCAB = _m.PARTS, _m.VOCAB

SC = {**S1, **S2}
SC["hotel"] = mini(wall("#FFF0E0", "#FFF9F2") + floor("#D9C2A5", 100), [("🛎️", 600, 220, 110), ("🔑", 760, 230, 90), ("🏨", 470, 40, 150)], "wave", counter(420, 320, 440, 90, "#B9875E", "RECEPTION"))
SC["m_challenge"] = mini(wall("#F1E8FF", "#FBF7FF") + floor("#E2C9A8", 100), [("🔥", 760, 210, 90), ("🐢", 520, 280, 80)], "yay", sign("30 DAYS ✅", 470, 70, 56, "#FF5CB8"))
SC["m_morning"] = mini(wall("#FFF4D6", "#FFFBEF") + floor("#E8D3BE", 100), [("⏰", 450, 90, 130), ("☀️", 720, 40, 110), ("🪥", 640, 230, 90), ("🛏️", 480, 280, 110)], "oops")
SC["m_commute"] = mini(wall("#E2F3FF", "#F5FBFF") + floor("#CFD8E3", 90), [("🚇", 470, 100, 160), ("🎧", 700, 90, 100), ("📝", 720, 240, 80)], "listen")
SC["m_excuse"] = mini(OFFICE, [("🙅", 480, 90, 140), ("⏳", 700, 100, 110), ("💪", 640, 250, 100)], "warn")
SC["m_night"] = mini(wall("#2B3A67", "#45578F") + floor("#3A4570", 90), [("🌙", 720, 40, 110), ("📓", 480, 180, 130), ("✍️", 650, 220, 90), ("⭐", 560, 50, 60)], "think")
SC["directions"] = mini(wall("#E2F3FF", "#F5FBFF") + floor("#CFD8E3", 90), [("🗺️", 460, 90, 150), ("🚉", 700, 120, 130)], "point", label("⬆️ ⬅️ ➡️", 520, 300, 60, "#D93A96"))

FONTS = "/home/claude/fv/fonts"
CSS = f"""
@font-face{{font-family:Nunito;src:url(file://{FONTS}/nunito-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:Nunito;src:url(file://{FONTS}/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Baloo;src:url(file://{FONTS}/baloo-2-latin-800-normal.woff2);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden}}
body{{font-family:Nunito,'Noto Color Emoji';color:#04213F;background:radial-gradient(circle at 10% 20%,#FFD6EE 0,rgba(255,214,238,0) 35%),radial-gradient(circle at 90% 90%,#FFE2D0 0,rgba(255,226,208,0) 35%),#FFF3E6;position:relative}}
.top{{position:absolute;left:50px;right:50px;top:30px;display:flex;justify-content:space-between;align-items:center}}
.brand{{background:#FF5CB8;color:#fff;font-family:Baloo;font-size:34px;padding:4px 26px 0;border-radius:40px;border:4px solid #04213F;box-shadow:5px 5px 0 #04213F}}
.chap{{background:#04213F;color:#fff;font-weight:900;font-size:30px;padding:10px 28px;border-radius:40px}}
.pod{{font-weight:900;font-size:28px;background:#fff;border:3px solid #04213F;border-radius:30px;padding:8px 22px}}
.scene-wrap{{position:absolute;left:50px;top:120px;zoom:1.22}}
.card{{width:900px;height:500px;background:#fff;border:5px solid #04213F;border-radius:56px;box-shadow:10px 10px 0 #04213F;position:relative;overflow:hidden}}
.hosts{{position:absolute;left:1210px;top:125px;width:660px;display:flex;flex-direction:column;gap:22px}}
.host{{display:flex;align-items:center;gap:20px;background:#fff;border:5px solid #04213F;border-radius:40px;padding:14px 24px;height:280px;box-shadow:8px 8px 0 #04213F;opacity:.55}}
.host.on{{opacity:1;border-color:#FF5CB8;box-shadow:8px 8px 0 #FF5CB8}}
.host b{{font-family:Baloo;font-size:54px;display:block}}
.host i{{font-style:normal;font-weight:900;font-size:26px;color:#D93A96}}
.av{{width:220px;height:220px;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:170px;border-radius:50%;background:#E2F3FF}}
.sub{{position:absolute;left:50px;right:50px;bottom:40px;height:210px;background:#fff;border:5px solid #04213F;border-radius:40px;box-shadow:8px 8px 0 #04213F;padding:22px 40px;display:flex;align-items:center;gap:26px}}
.who{{flex-shrink:0;font-family:Baloo;font-size:34px;color:#fff;background:#FF5CB8;border-radius:30px;padding:6px 22px 2px}}
.who.leo{{background:#2F7DE1}}
.txt{{font-weight:900;font-size:44px;line-height:1.25}}
.k{{color:#FF5CB8}}
.voc{{position:absolute;left:80px;top:690px;background:#FFFBEA;border:5px solid #04213F;border-radius:28px;padding:12px 26px;box-shadow:6px 6px 0 #04213F;transform:rotate(-2deg)}}
.voc b{{font-family:Baloo;font-size:46px;color:#D93A96;margin-right:16px}}
.voc span{{font-size:30px;font-weight:800}}
.voc em{{display:block;font-style:normal;font-size:26px;font-weight:800;opacity:.75}}
.turn{{position:absolute;left:50px;right:50px;bottom:40px;height:210px;background:#04213F;color:#fff;border-radius:40px;display:flex;align-items:center;justify-content:center;gap:30px;font-family:Baloo;font-size:70px}}
.bar{{position:absolute;left:0;bottom:0;height:10px;background:#FF5CB8}}
"""

def hl(t, keys):
    s = html.escape(t)
    for k in sorted(keys, key=len, reverse=True):
        s = re.sub("(?i)\\b(" + re.escape(html.escape(k)) + ")\\b", r'<span class="k">\1</span>', s)
    return s

def frame(chap, scene_key, speaker, text, vocab, prog, turn=False):
    keys = [v[0] for v in vocab]
    fy_on = speaker == "Fury"
    hosts = (f'<div class="hosts"><div class="host {"on" if fy_on else ""}"><div class="av" style="background:#FFE3F2"><ff-fury pose="{"speak" if fy_on and not turn else "listen" if not turn else "think"}" size="230"></ff-fury></div><div><b>Fury</b><i>{"🎙️ speaking" if fy_on and not turn else "🎧 listening"}</i></div></div>'
             f'<div class="host {"on" if not fy_on else ""}"><div class="av">🧑🏻‍💼</div><div><b>Leo</b><i>{"🎙️ speaking" if not fy_on and not turn else "🎧 listening"}</i></div></div></div>')
    voc = ""
    if vocab and not turn:
        if len(vocab) >= 3:
            voc = '<div class="voc" style="max-width:1050px">' + " ".join(f'<b style="font-size:34px">{html.escape(v[0])}</b>' for v in vocab) + "</div>"
        else:
            w, sk, ipa, mean = vocab[0]
            voc = f'<div class="voc"><b>{html.escape(w)}</b><span>{ipa}</span><em>{html.escape(mean)}</em></div>'
    disp = text.replace("english dot fast furious markets dot com", "english.fastfuriousmarkets.com")
    bottom = (f'<div class="sub" style="background:#04213F;color:#fff"><div class="who" style="background:#FFD84D;color:#04213F">🗣️ YOUR TURN</div><div class="txt">{hl(disp, keys)}</div></div>' if turn else
              f'<div class="sub"><div class="who {"leo" if not fy_on else ""}">{speaker}</div><div class="txt">{hl(disp, keys)}</div></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="top"><div class="brand">FuryVocab</div><div class="chap">{html.escape(chap)}</div><div class="pod">🎙️ FuryVocab Podcast</div></div>
<div class="scene-wrap">{SC[scene_key]}</div>{hosts}{voc}{bottom}<div class="bar" style="width:{prog*1920:.0f}px"></div></body></html>"""

CAFE = wall("#FDEBDD", "#FFF7F0") + floor("#C9A27E", 100)
SC["c_door"] = mini(CAFE, [("☕", 470, 60, 140), ("👋", 720, 90, 100)], "wave", sign("OPEN", 600, 40, 50, "#FF5CB8"))
SC["c_order"] = mini(CAFE, [("☕", 500, 210, 100), ("🥛", 640, 220, 90), ("🍯", 760, 230, 80)], "speak", counter(420, 320, 440, 90, "#8B5E3C", "ORDER HERE"))
SC["c_pay"] = mini(CAFE, [("💳", 520, 200, 110), ("📱", 660, 210, 90), ("🧾", 780, 220, 80)], "point", counter(420, 320, 440, 90, "#8B5E3C", "PAY HERE"))
SC["c_wrong"] = mini(CAFE, [("☕", 520, 200, 110), ("🤔", 700, 90, 100), ("🍬", 680, 240, 70)], "oops")
SC["c_table"] = mini(CAFE, [("🪑", 480, 220, 120), ("💻", 650, 230, 90), ("🔁", 760, 100, 80)], "think")

for _k, (_bg, _items, _pose, _sign) in getattr(_m, "SCENES", {}).items():
    _b = {"OFFICE": OFFICE, "ROOM": ROOM, "CAFE": CAFE}.get(_bg) if isinstance(_bg, str) else wall(_bg[0], _bg[1]) + floor(_bg[2], 100)
    SC[_k] = mini(_b, _items, _pose, sign(_sign, max(330, 860 - len(_sign) * 30), 345, 44, "#FF5CB8") if _sign else "")

def fury_inline():
    return ""

def plan():
    A = json.load(open(f"{EP}_audio.json"))
    items = []; i = 0
    for pk, title, sc0, ls in PARTS:
        cur = sc0
        for item in ls:
            sp, t = item[0], item[1]; pause = len(item) > 2
            low = t.lower()
            found = [v for v in VOCAB if re.search(r"\b" + re.escape(v[0]) + r"\b", low)]
            if found and pk not in ("recap", "shadow") and found[0][1] != "-": cur = found[0][1]
            items.append(dict(chap=title, scene=cur, sp=sp, t=t, vocab=(found[:1] if pk == "shadow" else (found if (pk != "recap" or len(found) >= 3) else [])), dur=A["dur"][i], file=A["files"][i], pause=pause, part=pk))
            i += 1
    return items

if __name__ == "__main__":
    items = plan()
    os.makedirs("html", exist_ok=True); os.makedirs("fr", exist_ok=True)
    total = sum(it["dur"] + 0.45 + (4.0 if it["pause"] else 0) for it in items)
    jobs = []; t = 0; n = 0
    for it in items:
        n += 1; p = f"html/{n:03d}.html"
        open(p, "w").write(frame(it["chap"], it["scene"], it["sp"], it["t"], it["vocab"], t / total)); jobs += [os.path.abspath(p), os.path.abspath(f"fr/{n:03d}.png")]
        t += it["dur"] + 0.45
        if it["pause"]:
            n += 1; p = f"html/{n:03d}.html"
            open(p, "w").write(frame(it["chap"], it["scene"], it["sp"], it["t"], it["vocab"], t / total, turn=True)); jobs += [os.path.abspath(p), os.path.abspath(f"fr/{n:03d}.png")]
            t += 4.0
    json.dump(items, open("plan.json", "w"))
    print(" ".join(jobs))
