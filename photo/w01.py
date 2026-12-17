# 12:30 photo posts, week 28 Dec 2026 to 03 Jan 2027. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed what's inside, Sat say it like a native, Sun recap.
# usage (after ./setup.sh): python3 photo/w01.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w52.py")).read()
exec(_src[:_src.index("# ---- Mon 21/12")])
exec(_src[_src.index("# ---- grammar packs ----"):_src.index('t = "PAST SIMPLE"')])
def em(x, y, e, s): return f'<text x="{x}" y="{y}" font-size="{s}" font-family="Noto Color Emoji" text-anchor="middle">{e}</text>'

# ---- Mon 28/12 classroom ----
base = svg(R(0, 190, 1080, 760, "#FFF1D6", 0), R(0, 950, 1080, 400, "#D9C3A5", 0),
    # whiteboard
    R(250, 360, 520, 310, "#fff", 14, K), T(510, 450, "Today: English", 46, "#2F7DE1"), P("M300 500 h300 M300 545 h240", "none", 'stroke="#9AA5B1" stroke-width="6"'),
    R(270, 660, 480, 20, "#8C9AAE", 4), R(330, 640, 110, 24, "#E0384B", 8, K), R(440, 644, 18, 16, "#04213F", 3),
    # clock
    C(130, 400, 70, "#fff", K), P("M130 400 v-45 M130 400 h32", "none", 'stroke="#04213F" stroke-width="8" stroke-linecap="round"'),
    # bookshelf
    R(850, 420, 190, 380, "#B98258", 8, K), *[R(868 + i * 32, y, 26, 95, c, 4, K) for y in (440, 560, 680) for i, c in enumerate(("#E0384B", "#2F7DE1", "#22A559", "#FFD23F", "#9B7BE0"))])
front = svg(
    # desk
    R(230, 860, 640, 40, "#C98B5A", 10, K), R(260, 900, 30, 260, "#7A4E33"), R(810, 900, 30, 260, "#7A4E33"),
    # globe on desk
    C(330, 770, 62, "#4FA3E8", K), P("M300 740 q35 -10 40 25 q-30 30 -45 5 z M345 790 q30 -5 20 30 q-25 5 -20 -30", "#22A559"), R(322, 832, 16, 24, "#04213F"), R(290, 852, 80, 12, "#04213F", 4),
    # notebook
    R(430, 815, 110, 48, "#FF9BCF", 6, K), P("M452 815 v48", "none", K),
    # ruler
    R(580, 836, 170, 26, "#FFD23F", 4, K), *[P(f"M{598 + i * 22} 836 v12", "none", 'stroke="#04213F" stroke-width="3"') for i in range(7)],
    # eraser
    R(770, 826, 70, 36, "#9B7BE0", 10, K),
    # chair
    R(890, 1010, 130, 26, "#2F7DE1", 6, K), R(995, 890, 26, 146, "#2F7DE1", 6, K), P("M905 1036 v120 M1005 1036 v120", "none", 'stroke="#04213F" stroke-width="12"'),
    # backpack
    P("M70 1140 v-130 q0 -70 70 -70 q70 0 70 70 v130 z", "#22A559", K), R(95, 1060, 90, 60, "#8EE3A8", 16, K), P("M115 945 q25 -45 50 0", "none", 'stroke="#04213F" stroke-width="10"'), z=3)
tch = svg(C(165, 590, 50, "#F2C9A0", K), P("M112 585 q5 -75 100 -55 q25 25 8 70 q-30 -55 -108 -15", "#5A3D2E"), C(148, 595, 5, "#04213F"), C(184, 595, 5, "#04213F"), P("M148 618 q18 14 36 0", "none", K),
          P("M95 860 q0 -215 70 -215 q70 0 70 215 z", "#9B7BE0", K), z=2)
LB = [("clock", 130, 265, 130, 340), ("whiteboard", 510, 290, 510, 360), ("bookshelf", 920, 340, 935, 420), ("teacher", 110, 505, 140, 720),
      ("marker", 390, 600, 385, 652), ("globe", 285, 685, 320, 750), ("notebook", 485, 750, 485, 825), ("ruler", 640, 760, 660, 845),
      ("eraser", 790, 730, 805, 835), ("desk", 540, 975, 540, 885), ("chair", 940, 1200, 955, 1022), ("backpack", 260, 1190, 165, 1100)]
p28 = [page("#FFF1D6", top("SPOT THE WORDS ✏️", "Classroom · 12 words · Can you find Fury? 🦊") + base + tch + front + fury("think", 150, "left:560px;top:955px;z-index:2") + labels(LB)),
       wordslide("Classroom words", [("clock", "/klɑːk/"), ("whiteboard", "/ˈwaɪtbɔːrd/"), ("bookshelf", "/ˈbʊkʃelf/"), ("teacher", "/ˈtiːtʃər/"), ("marker", "/ˈmɑːrkər/"), ("globe", "/ɡloʊb/"),
                 ("notebook", "/ˈnoʊtbʊk/"), ("ruler", "/ˈruːlər/"), ("eraser", "/ɪˈreɪsər/"), ("desk", "/desk/"), ("chair", "/tʃer/"), ("backpack", "/ˈbækpæk/")],
                 "💡 <b>bookshelf</b> becomes <b>bookshelves</b> /ˈbʊkʃelvz/.<br>Fury was under the desk! 🦊")]

# ---- Tue 29/12 will vs going to ----
t = "WILL VS GOING TO"
p29 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "will + base verb · am / is / are going to + base verb", [
        ("📞", f"{S('I')} {A('will')} {V('call')} you {Tm('later')}."), ("🥤", f"{S('I')} {A('will')} {V('get')} you some water."), ("🌧️", f"{S('It')} {A('is going to')} {V('rain')} {Tm('soon')}."),
        ("🎓", f"{S('She')} {A('is going to')} {V('study')} art {Tm('next year')}."), ("🏠", f"{S('We')} {A('are going to')} {V('move')} {Tm('in May')}."), ("🎁", f"{S('You')} {A('will')} {V('love')} it."), ("🏃", f"{S('They')} {A('are going to')} {V('run')} {Tm('on Sunday')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "won't + base verb · not going to + base verb", [
        ("🤫", f"{S('I')} {A('won' + chr(39) + 't')} {V('tell')} anyone."), ("🍰", f"{S('I' + chr(39) + 'm')} {A('not going to')} {V('eat')} more cake."), ("⏰", f"{S('You')} {A('won' + chr(39) + 't')} {V('be')} late."),
        ("📺", f"{S('He')} {A('isn' + chr(39) + 't going to')} {V('watch')} it."), ("💻", f"{S('It')} {A('won' + chr(39) + 't')} {V('start')}."), ("✈️", f"{S('We')} {A('aren' + chr(39) + 't going to')} {V('fly')}."), ("🙅", f"{S('They')} {A('won' + chr(39) + 't')} {V('agree')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Will + subject + verb ? · Are you going to + verb ?", [
        ("🚪", f"{A('Will')} {S('you')} {V('open')} the door?"), ("🧳", f"{A('Are')} {S('you')} {A('going to')} {V('travel')}?"), ("📧", f"{A('Will')} {S('she')} {V('reply')} {Tm('today')}?"),
        ("🎸", f"{A('Is')} {S('he')} {A('going to')} {V('play')}?"), ("❄️", f"{A('Will')} {S('it')} {V('snow')} {Tm('tonight')}?"), ("🍽️", f"{A('Are')} {S('we')} {A('going to')} {V('cook')}?"), ("🎉", f"{A('Will')} {S('they')} {V('come')}?")], "think"),
       upage(t, "will /wɪl/ · won't /woʊnt/ · going to /ˈɡoʊɪŋ tuː/", [("1. Decide right now: will", f"The phone is ringing. I {A('will')} {V('answer')} it."), ("2. A plan you made before: going to", f"I {A('am going to')} {V('visit')} Hue {Tm('in June')}."),
             ("3. You can see it coming: going to", f"Look at that cup! It {A('is going to')} {V('fall')}."), ("4. A promise or offer: will", f"I {A('will')} {V('help')} you."), ("⚠️ No to after will", f"I {A('will')} {V('go')}. (not \"will to go\")")])]

# ---- Wed 30/12 what's inside the fridge ----
ITEMS = [("🥚", "eggs", "/eɡz/"), ("🥛", "milk", "/mɪlk/"), ("🧀", "cheese", "/tʃiːz/"), ("🧈", "butter", "/ˈbʌtər/"), ("🍦", "yogurt", "/ˈjoʊɡərt/"), ("🍓", "strawberries", "/ˈstrɔːbəriz/"),
         ("🥕", "carrot", "/ˈkærət/"), ("🥒", "cucumber", "/ˈkjuːkʌmbər/"), ("🌭", "sausages", "/ˈsɔːsɪdʒɪz/"), ("🍯", "jam", "/dʒæm/"), ("🍲", "leftovers", "/ˈleftoʊvərz/"), ("🧊", "ice cubes", "/ˈaɪs kjuːbz/")]
parts = [R(90, 220, 900, 1020, "#CFE9FF", 40, K), R(120, 250, 840, 960, "#F7FBFF", 24, K)]
for i, (e, w, ip) in enumerate(ITEMS):
    x, y = 260 + (i % 3) * 280, 370 + (i // 3) * 235
    parts += [em(x, y, e, 100), T(x, y + 70, w, 38), f'<text x="{x}" y="{y + 105}" font-size="28" font-family="Nunito" font-weight="700" text-anchor="middle" fill="#D93A96">{ip}</text>']
    if i % 3 == 2: parts.append(R(130, y + 120, 820, 10, "#9CC9EA", 4))
p30 = [page("#FFF4D6", top("WHAT'S INSIDE? 🧊", "Fury opens the fridge · 12 words") + svg(*parts) + fury("yay", 170, "right:10px;top:20px;z-index:8"))]

# ---- Thu 31/12 airport ----
base = svg(R(0, 190, 1080, 800, "#E4F1FF", 0), R(0, 990, 1080, 360, "#C9CFD8", 0),
    # window with airplane
    R(60, 330, 560, 300, "#BFE3F7", 16, K), P("M160 490 q0 -35 60 -35 h250 q60 0 70 35 q-10 30 -70 30 h-250 q-60 0 -60 -30 z", "#fff", K), P("M300 500 l-60 95 h55 l110 -95 z", "#FF5CB8", K), P("M175 460 l-25 -75 h45 l50 70 z", "#2F7DE1", K),
    *[C(260 + i * 45, 480, 10, "#2F7DE1") for i in range(5)],
    # departure board
    R(680, 340, 340, 210, "#04213F", 14, K), T(850, 385, "DEPARTURES", 34, "#FFD23F"), *[T(850, 430 + i * 36, s, 28, "#8EE3A8") for i, s in enumerate(("HANOI  09:15", "TOKYO  10:40", "PARIS  11:05"))],
    # gate sign
    R(760, 600, 190, 80, "#FFD23F", 12, K), T(855, 655, "B12", 50))
front = svg(
    # security arch
    R(70, 700, 40, 300, "#6B7A90", 8, K), R(250, 700, 40, 300, "#6B7A90", 8, K), R(60, 660, 240, 50, "#6B7A90", 12, K), C(180, 685, 12, "#22A559"),
    # check in desk
    R(520, 860, 320, 210, "#2F7DE1", 14, K), R(505, 840, 350, 34, "#fff", 8, K), T(680, 965, "CHECK IN", 44, "#fff"),
    # scale
    R(855, 1040, 180, 40, "#8C9AAE", 8, K), R(905, 1048, 80, 22, "#8EE3A8", 4),
    # passport
    R(540, 772, 66, 80, "#8E2C48", 6, K), C(573, 802, 15, "none", 'stroke="#FFD23F" stroke-width="4"'), P("M556 832 h34", "none", 'stroke="#FFD23F" stroke-width="4"'),
    # boarding pass
    '<g transform="rotate(-8 700 805)">' + R(640, 775, 130, 66, "#fff", 6, K) + P("M735 775 v66", "none", 'stroke="#04213F" stroke-width="3" stroke-dasharray="7 6"') + T(688, 815, "✈ A7", 28, "#2F7DE1") + '</g>',
    # suitcase
    R(880, 900, 130, 140, "#E0384B", 18, K), P("M915 900 v-35 h60 v35", "none", 'stroke="#04213F" stroke-width="10"'), P("M915 915 v110 M975 915 v110", "none", K),
    # trolley with bags
    R(90, 1110, 250, 18, "#6B7A90", 6, K), P("M90 1120 v-130 h-35", "none", 'stroke="#04213F" stroke-width="12"'), R(130, 1040, 110, 70, "#FFD23F", 12, K), R(245, 1060, 80, 50, "#9B7BE0", 12, K), C(125, 1155, 24, "#04213F"), C(305, 1155, 24, "#04213F"),
    # neck pillow
    P("M430 1170 q-55 -100 45 -115 q100 -5 75 100 q-25 35 -40 5 q20 -55 -30 -55 q-45 5 -15 55 q-15 35 -35 10 z", "#FF9BCF", K), z=3)
pil = svg(C(400, 700, 50, "#F2C9A0", K), R(345, 640, 110, 35, "#04213F", 12), R(360, 620, 80, 35, "#04213F", 16), C(400, 645, 9, "#FFD23F"), C(382, 705, 5, "#04213F"), C(418, 705, 5, "#04213F"), P("M382 728 q18 14 36 0", "none", K),
          P("M330 970 q0 -215 70 -215 q70 0 70 215 z", "#1E3A6E", K), P("M400 765 l-10 30 10 40 10 -40 z", "#E0384B"), z=2)
LB = [("airplane", 330, 385, 330, 460), ("departure board", 850, 290, 850, 350), ("gate sign", 990, 720, 920, 660), ("security gate", 185, 615, 180, 665), ("pilot", 400, 560, 400, 640),
      ("passport", 500, 725, 560, 790), ("boarding pass", 730, 725, 705, 790), ("check in desk", 690, 1110, 690, 1060), ("suitcase", 950, 800, 945, 900),
      ("scale", 945, 1140, 945, 1065), ("trolley", 190, 1225, 190, 1130), ("neck pillow", 600, 1190, 510, 1140)]
p31 = [page("#E4F1FF", top("SPOT THE WORDS ✈️", "Airport · 12 words · Can you find Fury? 🦊") + base + pil + fury("wave", 140, "left:118px;top:790px;z-index:2") + front + labels(LB)),
       wordslide("Airport words", [("airplane", "/ˈerpleɪn/"), ("departure board", "/dɪˈpɑːrtʃər bɔːrd/"), ("gate sign", "/ˈɡeɪt saɪn/"), ("security gate", "/sɪˈkjʊrəti ɡeɪt/"), ("pilot", "/ˈpaɪlət/"), ("passport", "/ˈpæspɔːrt/"),
                 ("boarding pass", "/ˈbɔːrdɪŋ pæs/"), ("check in desk", "/ˈtʃek ɪn desk/"), ("suitcase", "/ˈsuːtkeɪs/"), ("scale", "/skeɪl/"), ("trolley", "/ˈtrɑːli/"), ("neck pillow", "/ˈnek pɪloʊ/")],
                 "💡 Americans often say <b>cart</b> /kɑːrt/ for <b>trolley</b>.<br>Fury was in the security gate! 🦊")]

# ---- Fri 01/01 can / could ----
t = "CAN AND COULD"
p01 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "can / could + base verb", [
        ("🏊", f"{S('I')} {A('can')} {V('swim')}."), ("🗣️", f"{S('You')} {A('can')} {V('speak')} slowly."), ("🎹", f"{S('He')} {A('could')} {V('play')} {Tm('at five')}."),
        ("🧮", f"{S('She')} {A('can')} {V('count')} fast."), ("🌧️", f"{S('It')} {A('could')} {V('rain')} {Tm('later')}."), ("🅿️", f"{S('We')} {A('can')} {V('park')} here."), ("🚲", f"{S('They')} {A('could')} {V('ride')} {Tm('at four')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "can't / couldn't + base verb", [
        ("😴", f"{S('I')} {A('can' + chr(39) + 't')} {V('sleep')}."), ("📵", f"{S('You')} {A('can' + chr(39) + 't')} {V('use')} phones here."), ("🔑", f"{S('He')} {A('couldn' + chr(39) + 't')} {V('find')} his key."),
        ("👂", f"{S('She')} {A('couldn' + chr(39) + 't')} {V('hear')} me."), ("🚗", f"{S('It')} {A('couldn' + chr(39) + 't')} {V('start')}."), ("🎟️", f"{S('We')} {A('couldn' + chr(39) + 't')} {V('get')} tickets."), ("🍜", f"{S('They')} {A('can' + chr(39) + 't')} {V('eat')} spicy food.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Can / Could + subject + base verb ?", [
        ("🪑", f"{A('Can')} {S('I')} {V('sit')} here?"), ("🧂", f"{A('Could')} {S('you')} {V('pass')} the salt?"), ("🚙", f"{A('Can')} {S('he')} {V('drive')}?"),
        ("📝", f"{A('Could')} {S('she')} {V('spell')} it?"), ("❓", f"{A('Could')} {S('it')} {V('be')} true?"), ("📸", f"{A('Can')} {S('we')} {V('take')} photos?"), ("🎤", f"{A('Could')} {S('they')} {V('sing')} {Tm('then')}?")], "think"),
       upage(t, "can /kæn/ · can't /kænt/ · could /kʊd/", [("1. Ability now: can", f"I {A('can')} {V('cook')} rice."), ("2. Ability in the past: could", f"I {A('could')} {V('read')} {Tm('at four')}."),
             ("3. A polite request: could", f"{A('Could')} you {V('help')} me, please?"), ("4. Something possible: could", f"It {A('could')} {V('be')} fun."), ("⚠️ No to and no s", f"She {A('can')} {V('swim')}. (not \"cans to swim\")")])]

# ---- Sat 02/01 say it like a native: visiting a friend's home ----
N = [("🚪", "Come on in, <b>make yourself at home</b>.", "make yourself at home /meɪk jərˈself æt hoʊm/ · relax here"), ("👟", "Should I <b>take my shoes off</b>?", "take off /teɪk ɔːf/ · remove"),
     ("🍵", "Can I <b>get you anything</b>?", "anything /ˈeniθɪŋ/ · a polite offer of a drink or snack"), ("🏡", "You have a <b>lovely place</b>.", "lovely /ˈlʌvli/ · very nice"),
     ("👋", "Thanks for <b>having me</b>.", "having me /ˈhævɪŋ miː/ · inviting me")]
p02 = [page("#EEF6FF", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>At a friend\'s home</h2><div class="f">5 natural phrases</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ What do you say to a guest? 👇</div>', fury("wave", 170, "right:30px;bottom:80px"))]

# ---- Sun 03/01 weekly recap ----
TEN = [("🌐", "globe", "/ɡloʊb/"), ("📏", "ruler", "/ˈruːlər/"), ("🎒", "backpack", "/ˈbækpæk/"), ("🧀", "cheese", "/tʃiːz/"), ("🥒", "cucumber", "/ˈkjuːkʌmbər/"),
       ("✈️", "airplane", "/ˈerpleɪn/"), ("🧳", "suitcase", "/ˈsuːtkeɪs/"), ("🛂", "passport", "/ˈpæspɔːrt/"), ("🥚", "eggs", "/eɡz/"), ("🕒", "clock", "/klɑːk/")]
p03 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. The phone is ringing. I ______ answer it.<br>B. ______ you help me, please?</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one does not go in the fridge?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🥛"), ("B", "🧈"), ("C", "🕯️"), ("D", "🥕")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. will · B. Could</b><br>Odd one out: <b>C, candle</b> /ˈkændəl/ 🕯️<br>It likes warm rooms.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

for name, pages in (("p28_classroom", p28), ("p29_willgoingto", p29), ("p30_fridge", p30), ("p31_airport", p31), ("p01_cancould", p01), ("p02_athome", p02), ("p03_recap", p03)):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
