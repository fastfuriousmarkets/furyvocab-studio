# 12:30 photo posts, week 21 to 27 Dec 2026. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed opposites, Sat say it like a native, Sun recap.
# usage (after ./setup.sh): python3 photo/w52.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
H = open(os.path.join(HERE, "head.html")).read()
FOOT = ('<div class="site" style="left:60px;bottom:40px">english.fastfuriousmarkets.com</div>'
        '<div class="brand" style="right:40px;bottom:30px">🦊 FuryVocab</div>')
CSS = '''<style>
.top{position:absolute;left:0;top:0;width:1080px;height:190px;background:#FF5CB8;color:#fff;padding:22px 40px;z-index:6}
.top h1{font:800 70px Baloo;line-height:1.05}.top p{font:900 32px Nunito;margin-top:6px}
.lb{position:absolute;background:#fff;border:3px solid #04213F;border-radius:22px;padding:4px 16px;font:900 29px Nunito;white-space:nowrap;box-shadow:0 5px 0 rgba(4,33,63,.25);transform:translate(-50%,-50%);z-index:5}
.lb i{display:block;font:700 23px Nunito;color:#D93A96;font-style:normal;text-align:center}
.dot{position:absolute;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#FF5CB8;border:4px solid #fff;z-index:5}
.k{position:absolute;left:60px;top:56px;font:900 30px Nunito;color:#D93A96;letter-spacing:2px}
h2{position:absolute;left:60px;top:96px;font:800 74px Baloo;line-height:1}
.f{position:absolute;left:60px;top:196px;font:900 32px Nunito;background:#fff;border:3px solid #04213F;border-radius:20px;padding:8px 20px}
ul{position:absolute;left:60px;top:290px;list-style:none;width:960px}
li{font:700 44px Nunito;margin-bottom:40px;display:flex;align-items:center}li span.e{font-size:44px;width:74px;flex:none}
.S{color:#1E6FD9;font-weight:900}.A{color:#D93A96;font-weight:900}.V{color:#168A47;font-weight:900}.T{color:#D96A00;font-weight:900}
.u li{font-size:37px;margin-bottom:12px}.u .h{font:900 39px Nunito;margin-top:20px}
.key{position:absolute;left:60px;top:1150px;font:900 28px Nunito;background:#fff;border:3px solid #04213F;border-radius:20px;padding:8px 18px;white-space:nowrap}
.gr{position:absolute;left:60px;top:230px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:18px 30px}
.w{background:#fff;border:3px solid #04213F;border-radius:22px;padding:12px 20px;font:900 36px Nunito}
.w i{display:block;font:700 28px Nunito;color:#D93A96;font-style:normal}
.tip{position:absolute;left:60px;width:700px;background:#FFE3F1;border-radius:22px;padding:18px 24px;font:700 30px Nunito}
.cards{position:absolute;left:60px;top:270px;width:960px}
.c{background:#fff;border:4px solid #04213F;border-radius:26px;padding:16px 24px;margin-bottom:20px;box-shadow:6px 6px 0 #04213F;min-height:142px}
.c .e{font-size:56px;float:left;margin:8px 20px 20px 0}.c .good{font:900 38px Nunito}.c .good b{color:#D93A96}
.c .why{font:700 27px Nunito;margin-top:4px;opacity:.85}.c .why i{font-style:normal;color:#D93A96}
.grid{position:absolute;left:60px;top:270px;width:960px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.g{background:#fff;border:4px solid #04213F;border-radius:26px;height:180px;display:flex;align-items:center;justify-content:center;position:relative;font-size:96px}
.g .n{position:absolute;left:14px;top:8px;font:900 30px Nunito;color:#D93A96}
.odd{position:absolute;left:60px;top:300px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:30px}
.o{background:#fff;border:5px solid #04213F;border-radius:30px;height:320px;display:flex;align-items:center;justify-content:center;font-size:180px;position:relative;box-shadow:8px 8px 0 #04213F}
.o .n{position:absolute;left:20px;top:12px;font:900 44px Baloo;color:#D93A96}
</style>'''
def page(bg, body, extra=""):
    return H + CSS + f'<style>body{{background:{bg}}}</style>' + body + extra + FOOT + '</body></html>'
def fury(pose, size, style): return f'<ff-fury pose="{pose}" size="{size}" style="{style}"></ff-fury>'
def R(x, y, w, h, f, r=8, s=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {s}/>'
def C(x, y, r, f, s=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {s}/>'
def E(x, y, rx, ry, f, s=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {s}/>'
def P(d, f="none", s=""): return f'<path d="{d}" fill="{f}" {s}/>'
def T(x, y, t, sz, f="#04213F"): return f'<text x="{x}" y="{y}" font-size="{sz}" font-family="Nunito" font-weight="900" text-anchor="middle" fill="{f}">{t}</text>'
def svg(*parts, z=1): return f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0;z-index:{z}">' + "".join(parts) + '</svg>'
K = 'stroke="#04213F" stroke-width="4"'
def labels(L): return "".join(f'<div class="dot" style="left:{dx}px;top:{dy}px"></div><div class="lb" style="left:{x}px;top:{y}px">{n}</div>' for n, x, y, dx, dy in L)
def top(t, s): return f'<div class="top"><h1>{t}</h1><p>{s}</p></div>'
def wordslide(title, words, tip, pose="yay"):
    ty = 1060 if len(words) > 10 else 1010
    return page("#FFF4FA", f'<h2 style="top:70px">{title}</h2><div class="f" style="top:160px;font-size:28px;padding:4px 18px">Say them out loud 🔊</div><div class="gr">'
                + "".join(f'<div class="w">{w}<i>{i}</i></div>' for w, i in words) + f'</div><div class="tip" style="top:{ty}px">{tip}</div>',
                fury(pose, 220, "right:40px;bottom:110px"))


# ---- Mon 21/12 pharmacy ----
base = svg(R(0, 190, 1080, 800, "#E6F7EF", 0), R(0, 990, 1080, 360, "#D8D2C4", 0),
    # green cross sign
    R(80, 330, 130, 130, "#fff", 20, K), R(128, 345, 34, 100, "#22A559", 4), R(95, 378, 100, 34, "#22A559", 4),
    # wall racks: pill bottle, eye drops, bandages, sanitizer
    R(330, 440, 460, 18, "#7A4E33"), R(330, 640, 460, 18, "#7A4E33"),
    R(360, 340, 70, 100, "#FF9A3C", 10, K), R(355, 320, 80, 28, "#fff", 6, K), R(368, 370, 54, 40, "#fff", 4),
    P("M520 440 v-55 q0 -18 15 -22 v-20 h20 v20 q15 4 15 22 v55 z", "#BFE3F7", K), P("M545 400 q12 18 0 26 q-12 -8 0 -26", "#2F7DE1"),
    R(660, 370, 110, 70, "#F5CBA7", 10, K), R(698, 385, 34, 40, "#fff", 4), *[C(668 + i * 12, 405, 3, "#B98258") for i in range(2)],
    R(360, 540, 90, 100, "#BFE8FF", 14, K), R(388, 508, 32, 34, "#2F7DE1", 4, K), P("M405 508 v-18 h-30", "none", 'stroke="#04213F" stroke-width="7"'), T(405, 600, "GEL", 26),
    # tissues
    R(520, 580, 140, 60, "#C9B6F2", 10, K), P("M560 580 q10 -50 30 -20 q20 -30 30 20 z", "#fff", K),
    # face mask on hook
    P("M700 520 q50 -20 100 0 v55 q-50 35 -100 0 z", "#8FD3F4", K), P("M700 530 q-30 15 0 40 M800 530 q30 15 0 40", "none", K), P("M715 545 h70 M715 565 h70", "none", 'stroke="#fff" stroke-width="5"'))
front = svg(
    # counter
    R(430, 880, 600, 260, "#8FC7A8", 16, K), R(415, 860, 630, 34, "#fff", 10, K),
    # prescription paper
    '<g transform="rotate(-8 520 810)">' + R(470, 760, 100, 100, "#fff", 6, K) + T(520, 797, "Rx", 34, "#2F7DE1") + P("M486 815 h68 M486 835 h68", "none", 'stroke="#9AA5B1" stroke-width="5"') + '</g>',
    # thermometer
    '<g transform="rotate(35 660 815)">' + R(648, 750, 24, 100, "#fff", 12, K) + R(655, 790, 10, 56, "#E0384B", 4) + C(660, 852, 18, "#E0384B", K) + '</g>',
    # cash register
    R(850, 760, 160, 100, "#333F52", 12, K), R(875, 715, 110, 45, "#BFF0D0", 8, K), *[R(868 + i * 34, 785 + j * 30, 24, 18, "#fff", 4) for i in range(4) for j in range(2)],
    # crutches
    *[P(f"M{x} 830 L{x + 30} 1180 M{x - 28} 820 h56 M{x - 6} 960 l40 -6", "none", 'stroke="#6B7A90" stroke-width="16" stroke-linecap="round"') for x in (90, 190)], z=3)
# pharmacist behind the counter
ph = svg(C(790, 640, 52, "#F2C9A0", K), P("M738 630 q10 -75 105 -45 q8 18 -2 45 q-45 -38 -103 0", "#5A3D2E"), C(772, 645, 5, "#04213F"), C(808, 645, 5, "#04213F"), P("M772 668 q18 14 36 0", "none", K),
         P("M720 860 q0 -165 70 -165 q70 0 70 165 z", "#fff", K), P("M790 700 v160", "none", K), R(815, 760, 30, 22, "#22A559", 4), z=2)
LB = [("sign", 145, 285, 145, 340), ("pill bottle", 395, 262, 395, 325), ("eye drops", 560, 280, 548, 345), ("bandage", 720, 300, 715, 370),
      ("hand sanitizer", 250, 590, 365, 590), ("tissues", 590, 710, 590, 630), ("face mask", 955, 480, 800, 540), ("pharmacist", 945, 610, 840, 640),
      ("prescription", 330, 810, 480, 810), ("thermometer", 660, 925, 660, 840), ("cash register", 930, 965, 930, 845), ("crutches", 190, 1230, 160, 1150)]
p21 = [page("#E6F7EF", top("SPOT THE WORDS 💊", "Pharmacy · 12 words · Can you find Fury? 🦊") + base + ph + front + fury("think", 150, "left:300px;top:940px;z-index:4") + labels(LB)),
       wordslide("Pharmacy words", [("sign", "/saɪn/"), ("pill bottle", "/ˈpɪl ˈbɑːtəl/"), ("eye drops", "/ˈaɪ drɑːps/"), ("bandage", "/ˈbændɪdʒ/"), ("hand sanitizer", "/ˈhænd ˈsænɪtaɪzɚ/"), ("tissues", "/ˈtɪʃuːz/"),
                 ("face mask", "/ˈfeɪs mæsk/"), ("pharmacist", "/ˈfɑːrməsɪst/"), ("prescription", "/prɪˈskrɪpʃən/"), ("thermometer", "/θɚˈmɑːmɪtɚ/"), ("cash register", "/ˈkæʃ ˈredʒɪstɚ/"), ("crutches", "/ˈkrʌtʃɪz/")],
                 "💡 <b>sign</b> has a silent G: SINE.<br>Fury was next to the counter! 🦊")]

# ---- Thu 24/12 winter park ----
base = svg(R(0, 190, 1080, 810, "#CFE9FF", 0), R(0, 940, 1080, 410, "#F7FBFF", 0), P("M0 950 q270 -70 540 0 t540 0", "#F7FBFF"),
    # pine tree
    *[P(f"M{170 - w} {y} L170 {y - 150} L{170 + w} {y} Z", "#2E8B57", K) for y, w in ((760, 140), (660, 115), (560, 90))], R(148, 760, 44, 80, "#7A4E33", 6, K),
    # lamp post
    R(960, 420, 20, 560, "#333F52", 6), R(935, 360, 70, 70, "#FFE27A", 12, K), P("M925 360 h90 l-45 -40 z", "#333F52"),
    # snowflake
    *[P(f"M540 300 l{dx} {dy}", "none", 'stroke="#4FA3E8" stroke-width="12" stroke-linecap="round"') for dx, dy in ((0, 70), (0, -70), (60, 35), (-60, -35), (60, -35), (-60, 35))],
    # bench
    R(690, 760, 240, 30, "#B98258", 8, K), R(690, 810, 240, 36, "#B98258", 8, K), R(705, 846, 20, 90, "#5A3D2E"), R(895, 846, 20, 90, "#5A3D2E"),
    # ice rink
    E(760, 1140, 280, 130, "#BDE6FA", K), P("M600 1100 q90 -40 200 -10 M700 1200 q90 20 190 -30", "none", 'stroke="#fff" stroke-width="8"'),
    # snowman
    C(420, 900, 110, "#fff", K), C(420, 750, 78, "#fff", K), C(420, 640, 56, "#fff", K), C(400, 628, 7, "#04213F"), C(440, 628, 7, "#04213F"), P("M420 645 l55 14 l-55 8 z", "#FF8A3C", K),
    R(376, 540, 88, 54, "#04213F", 6), R(356, 588, 128, 14, "#04213F", 4),
    # scarf on snowman
    R(364, 684, 112, 28, "#E0384B", 12, K), R(442, 700, 30, 100, "#E0384B", 10, K))
front = svg(
    # sled
    P("M70 1030 h220 q40 0 30 -40", "none", 'stroke="#7A4E33" stroke-width="16"'), R(80, 975, 210, 24, "#E0384B", 6, K), P("M110 999 v30 M260 999 v30", "none", K),
    # mittens on the bench
    *[P(f"M{x} 760 v-45 q0 -28 24 -28 q24 0 24 28 v45 z M{x + 48} 735 q22 -22 22 4 l-22 16", "#9B7BE0", K) for x in (720, 800)],
    # beanie
    P("M560 950 q0 -90 70 -90 q70 0 70 90 z", "#FFD23F", K), R(555, 945, 150, 30, "#FF9BCF", 10, K), C(630, 850, 20, "#FF9BCF", K),
    # skates
    *[P(f"M{x} 1080 h45 v50 h40 q20 4 18 30 h-103 z M{x - 5} 1178 h115 M{x + 15} 1160 v18 M{x + 85} 1160 v18", "#fff", 'stroke="#04213F" stroke-width="6"') for x in (660, 800)],
    # snowballs
    C(150, 1160, 34, "#fff", K), C(215, 1170, 34, "#fff", K), C(182, 1120, 34, "#fff", K), z=3)
LB = [("pine tree", 170, 350, 170, 430), ("snowflake", 690, 262, 585, 300), ("lamp post", 880, 540, 965, 560), ("top hat", 565, 520, 450, 560), ("scarf", 260, 720, 368, 700),
      ("snowman", 560, 790, 480, 780), ("mittens", 760, 630, 750, 700), ("bench", 930, 905, 890, 825), ("beanie", 540, 1040, 610, 960), ("sled", 180, 920, 180, 985),
      ("snowball", 170, 1235, 175, 1175), ("ice skates", 750, 1235, 750, 1170)]
p24 = [page("#CFE9FF", top("SPOT THE WORDS ⛄", "Winter park · 12 words · Can you find Fury? 🦊") + base + fury("wave", 120, "left:45px;top:790px;z-index:2") + front + labels(LB)),
       wordslide("Winter words", [("pine tree", "/ˈpaɪn triː/"), ("snowflake", "/ˈsnoʊfleɪk/"), ("lamp post", "/ˈlæmp poʊst/"), ("top hat", "/ˌtɑːp ˈhæt/"), ("scarf", "/skɑːrf/"), ("snowman", "/ˈsnoʊmæn/"),
                 ("mittens", "/ˈmɪtənz/"), ("bench", "/bentʃ/"), ("beanie", "/ˈbiːni/"), ("sled", "/sled/"), ("snowball", "/ˈsnoʊbɔːl/"), ("ice skates", "/ˈaɪs skeɪts/")],
                 "💡 <b>scarf</b> becomes <b>scarves</b> /skɑːrvz/.<br>Fury was under the pine tree! 🦊")]

# ---- Wed 23/12 opposites in pictures ----
def glass(x, y, full): return (R(x - 36, y - 30, 72, 80, "#4FA3E8", 4) if full else "") + P(f"M{x - 45} {y - 60} h90 l-9 120 h-72 z", "none", K)
def door(x, y, op): return R(x - 45, y - 65, 90, 130, "#04213F" if op else "#C98B5A", 4, K) + (P(f"M{x - 45} {y - 65} l55 18 v110 l-55 2 z", "#C98B5A", K) if op else C(x + 24, y + 5, 8, "#FFD23F", K))
def shirt(x, y, wet):
    s = P(f"M{x - 25} {y - 50} l-35 22 16 30 14 -8 v55 h60 v-55 l14 8 16 -30 -35 -22 q-25 18 -50 0 z", "#FF9BCF", K)
    return s + ("".join(P(f"M{x + dx} {y + 55} q10 16 0 22 q-10 -6 0 -22", "#2F7DE1") for dx in (-24, 4, 30)) if wet else C(x + 55, y - 50, 18, "#FFD23F", K))
def weight(x, y, heavy):
    if heavy: return P(f"M{x - 55} {y + 50} l18 -80 h74 l18 80 z", "#6B7A90", K) + C(x, y - 42, 15, "none", 'stroke="#04213F" stroke-width="8"') + T(x, y + 28, "50 kg", 26, "#fff")
    return P(f"M{x - 40} {y + 50} q10 -90 80 -105 q0 70 -60 90 z", "#BFE3F7", K) + P(f"M{x - 48} {y + 62} L{x + 20} {y - 30}", "none", K)
def rope(x, y, lng): return R(x - (75 if lng else 28), y - 14, 150 if lng else 56, 28, "#22A559", 14, K)
def bulb(x, y, on):
    rays = "".join(P(f"M{x + dx} {y + dy} l{dx * .4} {dy * .4}", "none", 'stroke="#FF9A3C" stroke-width="7" stroke-linecap="round"') for dx, dy in ((0, -62), (46, -42), (-46, -42), (58, -4), (-58, -4))) if on else ""
    return rays + C(x, y - 8, 40, "#FFE27A" if on else "#C7CDD6", K) + R(x - 20, y + 30, 40, 32, "#8C9AAE", 6, K)
PAIRS = [(glass, "full", "/fʊl/", "empty", "/ˈempti/"), (door, "open", "/ˈoʊpən/", "closed", "/kloʊzd/"), (shirt, "wet", "/wet/", "dry", "/draɪ/"),
         (weight, "heavy", "/ˈhevi/", "light", "/laɪt/"), (rope, "long", "/lɔːŋ/", "short", "/ʃɔːrt/"), (bulb, "on", "/ɑːn/", "off", "/ɔːf/")]
parts = []; lbl = []
for i, (fn, a, ai, b, bi) in enumerate(PAIRS):
    cx, cy = 40 + (i % 2) * 510, 230 + (i // 2) * 320
    parts += [R(cx, cy, 490, 295, "#fff", 30, K), fn(cx + 130, cy + 110, True), fn(cx + 360, cy + 110, False), T(cx + 245, cy + 125, "≠", 56, "#D93A96")]
    for wx, w, ip in ((cx + 130, a, ai), (cx + 360, b, bi)):
        parts += [T(wx, cy + 238, w, 42), f'<text x="{wx}" y="{cy + 275}" font-size="28" font-family="Nunito" font-weight="700" text-anchor="middle" fill="#D93A96">{ip}</text>']
p23 = [page("#FFF4D6", top("OPPOSITES ↔️", "12 words in 6 pairs · Which pair is new for you?") + svg(*parts) + fury("point", 150, "right:30px;top:20px;z-index:8"))]
# ---- grammar packs ----
def S(t): return f'<span class="S">{t}</span>'
def A(t): return f'<span class="A">{t}</span>'
def V(t): return f'<span class="V">{t}</span>'
def Tm(t): return f'<span class="T">{t}</span>'
KEY = f'<div class="key">{S("subject")} · {A("helper")} · {V("main verb")} · {Tm("time word")}</div>'
def gpage(bg, kicker, title, formula, rows, pose):
    return page(bg, f'<div class="k">{kicker}</div><h2>{title}</h2><div class="f">{formula}</div><ul>' + "".join(f'<li><span class="e">{e}</span><div>{t}</div></li>' for e, t in rows) + '</ul>' + KEY,
                fury(pose, 200, "right:24px;bottom:96px"))
def upage(title, formula, blocks, pose="point"):
    body = "".join(f'<li class="h">{h}</li><li><span class="e">👉</span><div>{ex}</div></li>' for h, ex in blocks)
    return page("#FFF0F7", f'<div class="k">💡 WHEN TO USE IT</div><h2>{title}</h2><div class="f">{formula}</div><ul class="u">{body}</ul>', fury(pose, 190, "right:36px;bottom:100px"))

t = "PAST SIMPLE"
p22 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "subject + past verb", [
        ("🎬", f"{S('I')} {V('watched')} a film {Tm('last night')}."), ("🚲", f"{S('You')} {V('rode')} to the beach {Tm('yesterday')}."), ("🏊", f"{S('He')} {V('swam')} {Tm('on Saturday')}."),
        ("🖼️", f"{S('She')} {V('visited')} a gallery."), ("🚆", f"{S('It')} {V('left')} {Tm('at eight')}."), ("⛺", f"{S('We')} {V('camped')} {Tm('two weeks ago')}."), ("🎲", f"{S('They')} {V('played')} cards {Tm('all evening')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "didn't + base verb", [
        ("😴", f"{S('I')} {A('didn' + chr(39) + 't')} {V('sleep')} on the plane."), ("📞", f"{S('You')} {A('didn' + chr(39) + 't')} {V('call')} me {Tm('yesterday')}."), ("🎒", f"{S('He')} {A('didn' + chr(39) + 't')} {V('pack')} a coat."),
        ("🎤", f"{S('She')} {A('didn' + chr(39) + 't')} {V('sing')} at the party."), ("⚽", f"{S('It')} {A('didn' + chr(39) + 't')} {V('start')} {Tm('on time')}."), ("🗺️", f"{S('We')} {A('didn' + chr(39) + 't')} {V('take')} a map."), ("🏨", f"{S('They')} {A('didn' + chr(39) + 't')} {V('stay')} {Tm('last weekend')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Did + subject + base verb ?", [
        ("🏆", f"{A('Did')} {S('I')} {V('win')}?"), ("✈️", f"{A('Did')} {S('you')} {V('fly')} there?"), ("🎸", f"{A('Did')} {S('he')} {V('practice')} {Tm('today')}?"),
        ("📮", f"{A('Did')} {S('she')} {V('send')} the card?"), ("🔔", f"{A('Did')} {S('it')} {V('ring')}?"), ("🕰️", f"{A('Did')} {S('we')} {V('arrive')} {Tm('too early')}?"), ("🎄", f"{A('Did')} {S('they')} {V('decorate')} {Tm('this morning')}?")], "think"),
       upage(t, "did /dɪd/ · didn't /ˈdɪdənt/", [("1. A finished action", f"I {V('finished')} the book {Tm('last night')}."), ("2. A story, step by step", f"He {V('stood')} up, {V('waved')} and {V('left')}."),
             ("3. A habit in the past", f"We {V('walked')} to school {Tm('every day')}."), ("4. Irregular verbs", f"go, {V('went')} · see, {V('saw')} · buy, {V('bought')}"), ("⚠️ After did, use the base verb", f"{A('Did')} you {V('go')}? (not \"did you went\")")])]
t = "PAST CONTINUOUS"
timeline = svg(R(80, 1010, 780, 10, "#04213F", 4), P("M860 995 l30 20 l-30 20 z", "#04213F"), R(190, 990, 360, 50, "#168A47", 20, 'opacity=".35"'), C(480, 1015, 20, "#D96A00", K),
               T(300, 965, "was reading", 30, "#168A47"), T(560, 965, "the bell rang", 30, "#D96A00"), T(820, 1075, "now", 30))
p25 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "was / were + verb ing", [
        ("📖", f"{S('I')} {A('was')} {V('reading')} {Tm('at nine')}."), ("🚿", f"{S('You')} {A('were')} {V('showering')}."), ("🎨", f"{S('He')} {A('was')} {V('drawing')} a map."),
        ("🎻", f"{S('She')} {A('was')} {V('practicing')} {Tm('all morning')}."), ("🌧️", f"{S('It')} {A('was')} {V('raining')} {Tm('at noon')}."), ("🚗", f"{S('We')} {A('were')} {V('driving')} home."), ("💃", f"{S('They')} {A('were')} {V('dancing')} {Tm('at midnight')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "wasn't / weren't + verb ing", [
        ("📱", f"{S('I')} {A('wasn' + chr(39) + 't')} {V('looking')} at my phone."), ("👂", f"{S('You')} {A('weren' + chr(39) + 't')} {V('listening')}."), ("😴", f"{S('He')} {A('wasn' + chr(39) + 't')} {V('sleeping')}."),
        ("🏃", f"{S('She')} {A('wasn' + chr(39) + 't')} {V('running')}."), ("🖨️", f"{S('It')} {A('wasn' + chr(39) + 't')} {V('working')} {Tm('this morning')}."), ("🎮", f"{S('We')} {A('weren' + chr(39) + 't')} {V('gaming')}."), ("🧳", f"{S('They')} {A('weren' + chr(39) + 't')} {V('traveling')} {Tm('then')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Was / Were + subject + verb ing ?", [
        ("🗣️", f"{A('Was')} {S('I')} {V('talking')} too loudly?"), ("😪", f"{A('Were')} {S('you')} {V('sleeping')}?"), ("🚪", f"{A('Was')} {S('he')} {V('leaving')}?"),
        ("🎧", f"{A('Was')} {S('she')} {V('listening')}?"), ("❄️", f"{A('Was')} {S('it')} {V('snowing')} {Tm('then')}?"), ("🪧", f"{A('Were')} {S('we')} {V('parking')} here?"), ("🎶", f"{A('Were')} {S('they')} {V('singing')} {Tm('at ten')}?")], "think"),
       page("#FFF0F7", '<div class="k">💡 WHEN TO USE IT</div><h2>PAST CONTINUOUS</h2><div class="f">was /wʌz/ · were /wɜːr/</div><ul class="u">'
            f'<li class="h">1. In progress at a past time</li><li><span class="e">👉</span><div>At seven I {A("was")} {V("jogging")}.</div></li>'
            f'<li class="h">2. Interrupted by a short action</li><li><span class="e">👉</span><div>I {A("was")} {V("reading")} when the bell {V("rang")}.</div></li>'
            f'<li class="h">3. Two actions at the same time</li><li><span class="e">👉</span><div>She {A("was")} {V("painting")} while he {A("was")} {V("singing")}.</div></li></ul>', timeline + fury("point", 170, "right:36px;bottom:80px"))]

# ---- Sat 26/12 say it like a native: asking a coworker for help ----
N = [("⏱️", "Have you <b>got a minute</b>?", "got a minute /ɡɑːt ə ˈmɪnɪt/ · are you free now"), ("🧩", "I'm a bit <b>stuck</b> on this.", "stuck /stʌk/ · I cannot move forward"),
     ("✋", "Could you <b>give me a hand</b>?", "give me a hand /ɡɪv miː ə hænd/ · help me"), ("🧭", "Can you <b>point me in the right direction</b>?", "point /pɔɪnt/ · tell me where to start"),
     ("🙏", "Thanks, I <b>owe you one</b>.", "owe /oʊ/ · I will help you back")]
p26 = [page("#EEF6FF", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>Asking for help at work</h2><div class="f">5 natural phrases</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ Which one will you use at work? 👇</div>', fury("speak", 170, "right:30px;bottom:80px"))]

# ---- Sun 27/12 weekly recap ----
TEN = [("🌡️", "thermometer", "/θɚˈmɑːmɪtɚ/"), ("🩹", "bandage", "/ˈbændɪdʒ/"), ("😷", "face mask", "/ˈfeɪs mæsk/"), ("⛄", "snowman", "/ˈsnoʊmæn/"), ("🧣", "scarf", "/skɑːrf/"),
       ("🛷", "sled", "/sled/"), ("⛸️", "ice skate", "/ˈaɪs skeɪt/"), ("🚪", "open", "/ˈoʊpən/"), ("🪶", "light", "/laɪt/"), ("💡", "on", "/ɑːn/")]
p27 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. We ______ two weeks ago. (camp)<br>B. I ______ when the bell rang. (read)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one is not for cold weather?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🧣"), ("B", "🧤"), ("C", "🩴"), ("D", "🧥")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. camped · B. was reading</b><br>Odd one out: <b>C, flip flops</b> /ˈflɪp flɑːps/ 🩴<br>They are for the beach, not for snow.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

for name, pages in (("p21_pharmacy", p21), ("p22_pastsimple", p22), ("p23_opposites", p23), ("p24_winterpark", p24), ("p25_pastcont", p25), ("p26_askhelp", p26), ("p27_recap", p27)):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
