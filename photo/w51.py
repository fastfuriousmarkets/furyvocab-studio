# 12:30 photo posts, week 14 to 20 Dec 2026. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed parts of a thing, Sat say it like a native, Sun recap.
# usage (after ./setup.sh): python3 photo/w51.py  -> /home/claude/fv/carousels/<name>/NN.jpg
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

# ---- Mon 14/12 supermarket ----
base = svg(R(0, 190, 1080, 800, "#EAF6FF", 0), R(0, 990, 1080, 360, "#D9D2C5", 0),
    # freezer
    R(40, 330, 250, 520, "#BFE3F7", 16, K), R(60, 350, 210, 470, "#E8F7FF", 10), P("M165 350 V820", "none", 'stroke="#7FB6D8" stroke-width="8"'),
    *[R(75 + i % 2 * 105, 380 + i // 2 * 110, 75, 75, ["#FF9BCF", "#7BC4A0", "#FFD23F", "#9B7BE0"][i % 4]) for i in range(8)],
    # shelf with cans and boxes
    R(340, 330, 440, 420, "#B98258", 10, K), *[R(355, y, 410, 14, "#7A4E33", 3) for y in (450, 590, 730)],
    *[R(370 + i * 66, 370, 46, 80, "#E0384B", 8) for i in range(6)], *[R(368 + i * 80, 490, 60, 100, "#FFD23F", 6) for i in range(5)], *[R(372 + i * 56, 650, 40, 80, "#4FA3E8", 14) for i in range(7)],
    # price tag
    P("M690 750 h90 v52 h-90 l-24 -26 z", "#fff", K), T(735, 787, "$2", 32),
    # checkout counter with conveyor belt, scanner, scale
    R(620, 960, 420, 200, "#8C9AAE", 14, K), R(640, 940, 300, 36, "#333F52", 18), *[R(660 + i * 45, 946, 6, 24, "#6B7A90", 3) for i in range(6)],
    R(955, 860, 66, 96, "#222B3A", 10), R(966, 874, 44, 30, "#FF5C5C", 4), *[R(968 + i * 8, 912, 4, 30, "#fff", 1) for i in range(5)],
    R(815, 790, 14, 150, "#6B7A90"), R(760, 770, 124, 34, "#E7ECF3", 10, K), E(822, 750, 44, 22, "#FF8A5C"),
    # shopping bag
    P("M470 1090 h130 l14 170 h-158 z", "#C9985F", K), P("M500 1096 q35 -66 70 0", "none", K))
front = svg(
    # cart
    P("M70 960 h40 l30 40 h200 l-30 130 h-160 z", "#cfd8e3", K), *[P(f"M{170 + i * 34} 1000 l-6 130", "none", K) for i in range(5)], P("M140 1040 h190", "none", K), P("M150 1130 l-14 40 h180", "none", K), C(160, 1196, 18, "#04213F"), C(300, 1196, 18, "#04213F"),
    # basket
    P("M360 880 h150 l-18 90 h-114 z", "#E0384B", K), P("M380 880 q55 -80 110 0", "none", K), z=3)
LB = [("freezer", 165, 295, 165, 345), ("shelf", 560, 295, 560, 340), ("price tag", 600, 855, 690, 785), ("scale", 890, 720, 850, 765),
      ("barcode scanner", 910, 1030, 985, 920), ("conveyor belt", 720, 905, 730, 952), ("checkout counter", 800, 1210, 800, 1130),
      ("shopping cart", 190, 920, 200, 1000), ("basket", 440, 815, 435, 862), ("shopping bag", 520, 1295, 535, 1230)]
p14 = [page("#EAF6FF", top("SPOT THE WORDS 🛒", "Supermarket · 10 words · Can you find Fury? 🦊") + base + fury("wave", 130, "left:272px;top:665px;z-index:2") + front + labels(LB)),
       wordslide("Supermarket words", [("freezer", "/ˈfriːzɚ/"), ("shelf", "/ʃelf/"), ("price tag", "/ˈpraɪs tæɡ/"), ("scale", "/skeɪl/"), ("barcode scanner", "/ˈbɑːrkoʊd ˈskænɚ/"),
                 ("conveyor belt", "/kənˈveɪɚ belt/"), ("checkout counter", "/ˈtʃekaʊt ˈkaʊntɚ/"), ("shopping cart", "/ˈʃɑːpɪŋ kɑːrt/"), ("basket", "/ˈbæskɪt/"), ("shopping bag", "/ˈʃɑːpɪŋ bæɡ/")],
                 "💡 <b>shelf</b> becomes <b>shelves</b> /ʃelvz/.<br>Fury was beside the freezer! 🦊")]

# ---- Thu 17/12 bathroom ----
base = svg(R(0, 190, 1080, 800, "#DDF3EE", 0), *[P(f"M{x} 190 V990", "none", 'stroke="#BFE3DB" stroke-width="3"') for x in range(90, 1080, 90)], *[P(f"M0 {y} H1080", "none", 'stroke="#BFE3DB" stroke-width="3"') for y in range(280, 990, 90)], R(0, 990, 1080, 360, "#BFC8D6", 0),
    # mirror, sink
    R(90, 340, 250, 300, "#CDEBFF", 120, 'stroke="#7A4E33" stroke-width="14"'), R(80, 760, 280, 80, "#fff", 36, K), R(185, 840, 70, 170, "#fff", 8, K), P("M215 760 v-50 h40", "none", 'stroke="#6B7A90" stroke-width="14"'),
    # cup with toothbrush, toothpaste, soap
    R(100, 700, 44, 62, "#FF9BCF", 8, K), R(112, 640, 10, 66, "#4FA3E8", 4), R(108, 630, 22, 18, "#fff", 4, K), R(272, 736, 74, 26, "#FF8A5C", 10, K), R(150, 735, 24, 28, "#7BC4A0", 6, K),
    # shower head
    P("M960 260 H820 V340", "none", 'stroke="#6B7A90" stroke-width="16"'), P("M770 340 h100 l24 40 h-148 z", "#8C9AAE", K), *[P(f"M{765 + i * 30} 395 l-6 44", "none", 'stroke="#4FA3E8" stroke-width="7"') for i in range(5)],
    # shelf with shampoo and razor
    R(450, 580, 220, 16, "#7A4E33"), R(475, 480, 60, 100, "#9B7BE0", 16, K), R(490, 454, 30, 28, "#04213F", 4), R(585, 548, 20, 32, "#4FA3E8", 4), R(565, 530, 62, 20, "#8C9AAE", 6, K),
    # towel on rail
    P("M420 760 h190", "none", 'stroke="#6B7A90" stroke-width="12"'), R(450, 762, 130, 190, "#FFD23F", 10, K), P("M450 900 h130 M450 924 h130", "none", 'stroke="#fff" stroke-width="10"'),
    # toilet paper
    R(660, 770, 70, 90, "#fff", 14, K), E(695, 770, 35, 12, "#E7ECF3", K))
front = svg(P("M620 900 h430 v80 q-10 110 -120 110 h-190 q-110 0 -120 -110 z", "#fff", K), R(604, 880, 462, 34, "#fff", 16, K), R(680, 1090, 26, 40, "#8C9AAE"), R(960, 1090, 26, 40, "#8C9AAE"),
    R(250, 1100, 330, 120, "#FF9BCF", 30, K), *[P(f"M{285 + i * 45} 1112 v96", "none", 'stroke="#fff" stroke-width="10"') for i in range(7)], z=3)
LB = [("mirror", 215, 290, 215, 345), ("sink", 150, 900, 150, 820), ("toothbrush", 100, 585, 118, 635), ("soap", 345, 690, 310, 740), ("shower head", 880, 235, 840, 355),
      ("shampoo", 505, 410, 505, 470), ("razor", 635, 470, 598, 535), ("towel", 515, 710, 515, 780), ("toilet paper", 750, 710, 695, 790), ("bathtub", 850, 1170, 850, 1040), ("bath mat", 415, 1265, 415, 1190)]
p17 = [page("#DDF3EE", top("SPOT THE WORDS 🛁", "Bathroom · 11 words · Can you find Fury? 🦊") + base + fury("listen", 140, "left:765px;top:790px;z-index:2") + front + labels(LB)),
       wordslide("Bathroom words", [("mirror", "/ˈmɪrɚ/"), ("sink", "/sɪŋk/"), ("toothbrush", "/ˈtuːθbrʌʃ/"), ("soap", "/soʊp/"), ("shower head", "/ˈʃaʊɚ hed/"), ("shampoo", "/ʃæmˈpuː/"),
                 ("razor", "/ˈreɪzɚ/"), ("towel", "/ˈtaʊəl/"), ("toilet paper", "/ˈtɔɪlət ˈpeɪpɚ/"), ("bathtub", "/ˈbæθtʌb/"), ("bath mat", "/ˈbæθ mæt/")],
                 "💡 Stress the end of <b>shampoo</b>: sham POO.<br>Fury was in the bathtub! 🦊")]

# ---- Wed 16/12 parts of a laptop ----
lap = svg(R(190, 330, 700, 450, "#2B3850", 26, K), R(215, 360, 650, 395, "#BFE8FF", 8), P("M215 755 L420 560 L540 660 L650 530 L865 755 Z", "#7BC4A0"), C(740, 450, 40, "#FFD23F"), C(540, 345, 8, "#7FD4FF"),
    R(290, 778, 70, 24, "#6B7A90", 6, K), R(720, 778, 70, 24, "#6B7A90", 6, K),
    P("M170 800 H910 L1010 1090 H70 Z", "#D5DCE8", K), R(70, 1088, 940, 46, "#AEB8C8", 16, K),
    *[R(250 - r * 14 + i * (52 + r * 2.5), 850 + r * 44, 40 + r * 2, 30, "#2B3850", 6) for r in range(3) for i in range(11)],
    R(430, 990, 220, 76, "#EEF2F8", 12, K), C(840, 825, 14, "#FF5CB8", K),
    *[C(160 + i * 16, 960 + j * 16, 4, "#6B7A90") for i in range(3) for j in range(5)], R(110, 1100, 60, 18, "#04213F", 4), R(210, 1100, 36, 18, "#04213F", 9))
L = [("webcam<i>/ˈwebkæm/</i>", 540, 262, 540, 345), ("screen<i>/skriːn/</i>", 120, 460, 300, 470), ("hinge<i>/hɪndʒ/</i>", 120, 710, 320, 790),
     ("power button<i>/ˈpaʊɚ ˈbʌtən/</i>", 930, 710, 840, 825), ("keyboard<i>/ˈkiːbɔːrd/</i>", 920, 920, 760, 900), ("speaker<i>/ˈspiːkɚ/</i>", 105, 860, 175, 985),
     ("trackpad<i>/ˈtrækpæd/</i>", 650, 1200, 560, 1035), ("USB port<i>/ˌjuː es ˈbiː pɔːrt/</i>", 150, 1200, 140, 1108), ("charging port<i>/ˈtʃɑːrdʒɪŋ pɔːrt/</i>", 390, 1200, 228, 1108)]
p16 = [page("#F1E8FF", top("PARTS OF A LAPTOP 💻", "9 words · Which one do you use the most?") + lap + labels(L), fury("point", 190, "right:20px;top:190px;z-index:4"))]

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
t = "PRESENT SIMPLE"
p15 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "subject + verb (he, she, it + s)", [
        ("🕘", f"{S('I')} {V('start')} work {Tm('at nine')}."), ("🌍", f"{S('You')} {V('speak')} three languages."), ("🔧", f"{S('He')} {V('fixes')} computers."),
        ("🎨", f"{S('She')} {V('teaches')} art."), ("🏦", f"{S('It')} {V('closes')} {Tm('on Sundays')}."), ("🥪", f"{S('We')} {V('have')} lunch together {Tm('every day')}."), ("🏡", f"{S('They')} {V('work')} from home {Tm('on Fridays')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "don't / doesn't + base verb", [
        ("☕", f"{S('I')} {A('don' + chr(39) + 't')} {V('drink')} coffee {Tm('at night')}."), ("👔", f"{S('You')} {A('don' + chr(39) + 't')} {V('need')} a tie."), ("📧", f"{S('He')} {A('doesn' + chr(39) + 't')} {V('check')} email {Tm('at weekends')}."),
        ("🚗", f"{S('She')} {A('doesn' + chr(39) + 't')} {V('drive')} to the office."), ("🚪", f"{S('It')} {A('doesn' + chr(39) + 't')} {V('open')} {Tm('before ten')}."), ("🦺", f"{S('We')} {A('don' + chr(39) + 't')} {V('wear')} uniforms."), ("📍", f"{S('They')} {A('don' + chr(39) + 't')} {V('live')} near here.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Do / Does + subject + base verb ?", [
        ("🙋", f"{A('Do')} {S('I')} {V('sit')} here?"), ("🏢", f"{A('Do')} {S('you')} {V('work')} here?"), ("👔", f"{A('Does')} {S('he')} {V('know')} the boss?"),
        ("⏰", f"{A('Does')} {S('she')} {Tm('usually')} {V('arrive')} early?"), ("🖨️", f"{A('Does')} {S('it')} {V('print')} in color?"), ("📅", f"{A('Do')} {S('we')} {V('meet')} {Tm('on Mondays')}?"), ("🎓", f"{A('Do')} {S('they')} {V('study')} {Tm('at night')}?")], "think"),
       upage(t, "do /duː/ · does /dʌz/", [("1. Habits and routines", f"I {V('walk')} to work {Tm('every morning')}."), ("2. Facts that are always true", f"Water {V('boils')} at 100 degrees Celsius."),
             ("3. Timetables", f"The class {V('begins')} {Tm('at six')}."), ("4. Feelings and opinions", f"I {V('like')} my team."), ("⚠️ After does, no extra s", f"{A('Does')} he {V('like')} it? (not \"likes\")")])]
t = "PRESENT CONTINUOUS"
p18 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "am / is / are + verb ing", [
        ("🪴", f"{S('I')}{A(chr(39) + 'm')} {V('watering')} the plants {Tm('now')}."), ("🧥", f"{S('You')}{A(chr(39) + 're')} {V('wearing')} my coat!"), ("🍳", f"{S('He')}{A(chr(39) + 's')} {V('cooking')} dinner."),
        ("🖌️", f"{S('She')}{A(chr(39) + 's')} {V('painting')} the fence {Tm('today')}."), ("❄️", f"{S('It')}{A(chr(39) + 's')} {V('snowing')} outside."), ("🎬", f"{S('We')}{A(chr(39) + 're')} {V('watching')} a film."), ("⛄", f"{S('They')}{A(chr(39) + 're')} {V('building')} a snowman.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "am / is / are + not + verb ing", [
        ("📺", f"{S('I')}{A(chr(39) + 'm not')} {V('watching')} TV."), ("👂", f"{S('You')} {A('aren' + chr(39) + 't')} {V('listening')}!"), ("😴", f"{S('He')} {A('isn' + chr(39) + 't')} {V('sleeping')}."),
        ("🍽️", f"{S('She')} {A('isn' + chr(39) + 't')} {V('eating')} {Tm('right now')}."), ("☔", f"{S('It')} {A('isn' + chr(39) + 't')} {V('raining')} {Tm('anymore')}."), ("🎮", f"{S('We')} {A('aren' + chr(39) + 't')} {V('playing')} games."), ("📦", f"{S('They')} {A('aren' + chr(39) + 't')} {V('moving')} {Tm('this month')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Am / Is / Are + subject + verb ing ?", [
        ("🗣️", f"{A('Am')} {S('I')} {V('talking')} too fast?"), ("😄", f"{A('Are')} {S('you')} {V('joking')}?"), ("🚿", f"{A('Is')} {S('he')} {V('taking')} a shower?"),
        ("📞", f"{A('Is')} {S('she')} {V('calling')} her mom?"), ("🔔", f"{A('Is')} {S('it')} {V('ringing')}?"), ("⏳", f"{A('Are')} {S('we')} {V('waiting')} for someone?"), ("🎶", f"{A('Are')} {S('they')} {V('singing')} {Tm('again')}?")], "think"),
       upage(t, "am /æm/ · is /ɪz/ · are /ɑːr/", [("1. Happening right now", f"Shh, the baby {A('is')} {V('sleeping')}."), ("2. Temporary, these days", f"I{A(chr(39) + 'm')} {V('reading')} a great book {Tm('this week')}."),
             ("3. A fixed plan", f"We{A(chr(39) + 're')} {V('having')} guests {Tm('tonight')}."), ("4. Something that is changing", f"The days {A('are')} {V('getting')} longer."), ("⚠️ State verbs stay simple", f"I {V('know')} the answer. (not \"am knowing\")")])]

# ---- Sat 19/12 say it like a native: new neighbor ----
N = [("👋", "I don't think we've <b>met</b>.", "met /met/ · a friendly way to start"), ("📦", "I just <b>moved in</b> next door.", "moved in /muːvd ɪn/ · started living here"),
     ("🔑", "Could you <b>keep an eye on</b> my place?", "keep an eye on /kiːp ən aɪ ɑːn/ · watch it for me"), ("🧰", "Just <b>knock</b> if you need anything.", "knock /nɑːk/ · the K is silent"),
     ("☕", "We should <b>grab a coffee</b> sometime.", "grab /ɡræb/ · have one together, casually")]
p19 = [page("#FFF4D6", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>Meeting a neighbor</h2><div class="f">5 natural phrases</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1130px;width:650px">✍️ Which one will you use first? 👇</div>', fury("wave", 180, "right:30px;bottom:100px"))]

# ---- Sun 20/12 weekly recap ----
TEN = [("🛒", "shopping cart", "/ˈʃɑːpɪŋ kɑːrt/"), ("⚖️", "scale", "/skeɪl/"), ("🧺", "basket", "/ˈbæskɪt/"), ("⌨️", "keyboard", "/ˈkiːbɔːrd/"), ("🔊", "speaker", "/ˈspiːkɚ/"),
       ("🛁", "bathtub", "/ˈbæθtʌb/"), ("🪒", "razor", "/ˈreɪzɚ/"), ("🪞", "mirror", "/ˈmɪrɚ/"), ("✂️", "scissors", "/ˈsɪzərz/"), ("🧳", "luggage", "/ˈlʌɡɪdʒ/")]
p20 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 things</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. She ______ art every week. (teach)<br>B. Shh! The baby ______ . (sleep)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one does not belong in a bathroom?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🧼"), ("B", "🪥"), ("C", "🪒"), ("D", "🛒")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. teaches · B. is sleeping</b><br>Odd one out: <b>D, shopping cart</b> 🛒<br>soap /soʊp/, toothbrush, razor stay in the bathroom</div>', fury("yay", 190, "right:30px;bottom:90px"))]

for name, pages in (("p14_supermarket", p14), ("p15_presentsimple", p15), ("p16_laptop", p16), ("p17_bathroom", p17), ("p18_presentcont", p18), ("p19_neighbor", p19), ("p20_recap", p20)):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
