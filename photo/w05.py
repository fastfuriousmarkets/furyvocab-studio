# 12:30 photo posts, week 25 to 31 Jan 2027. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed parts of a car, Sat say it like a native (daily life), Sun recap.
# usage (after ./setup.sh): python3 photo/w05.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w52.py")).read()
exec(_src[:_src.index("# ---- Mon 21/12")])
exec(_src[_src.index("# ---- grammar packs ----"):_src.index('t = "PAST SIMPLE"')])
OUT = os.environ.get("W05_OUT", "/home/claude/fv/carousels")
def em(x, y, e, s): return f'<text x="{x}" y="{y}" font-size="{s}" font-family="Noto Color Emoji" text-anchor="middle">{e}</text>'

# ---- Mon 25/01 bakery ----
base = svg(R(0, 190, 1080, 660, "#FFF1DE", 0), R(0, 850, 1080, 500, "#D9B48C", 0), *[R(i * 120, 850, 3, 500, "#C49A6E", 0) for i in range(1, 9)],
    # awning stripes on the back wall
    *[R(i * 135, 190, 135, 60, "#FF5CB8" if i % 2 == 0 else "#fff", 0, K) for i in range(8)],
    # menu board
    R(60, 290, 300, 220, "#2B3A55", 12, K), P("M95 340 h180 M95 385 h220 M95 430 h150 M95 475 h200", "none", 'stroke="#fff" stroke-width="7" stroke-linecap="round"'),
    # bread shelves with baguettes and loaves
    R(420, 300, 600, 14, "#B98258", 4, K), R(420, 440, 600, 14, "#B98258", 4, K),
    *[P(f"M{450 + i * 110} 296 l70 -70", "none", 'stroke="#C98A3D" stroke-width="26" stroke-linecap="round"') for i in range(5)],
    *[E(470 + i * 120, 410, 50, 32, "#D99A4E", K) for i in range(5)],
    # oven in the back
    R(80, 560, 280, 250, "#9AA5B1", 14, K), R(110, 600, 220, 130, "#FF9A3C", 10, K), R(150, 750, 140, 16, "#04213F", 6),
    # display case (glass counter)
    R(380, 600, 660, 250, "#CDEBFF", 16, K), R(380, 600, 660, 26, "#fff", 10, K), R(400, 720, 620, 10, "#9AA5B1", 3),
    *[C(450 + i * 95, 690, 26, ["#FF9BCF", "#FFD23F", "#8B5E3C", "#FF9BCF", "#FFD23F", "#8B5E3C", "#FF9BCF"][i], K) for i in range(7)],
    *[R(425 + i * 120, 760, 80, 60, "#FFE27A", 10, K) for i in range(5)],
    # counter front
    R(0, 850, 1080, 90, "#8B5E3C", 0, K))
front = svg(
    # cash register
    R(820, 940, 200, 130, "#2F7DE1", 14, K), R(840, 900, 160, 60, "#04213F", 8), R(850, 912, 140, 36, "#7CF0A6", 4),
    # cake stand with cake
    R(470, 1080, 160, 14, "#fff", 6, K), R(540, 1094, 20, 60, "#fff", 4, K), R(490, 1000, 120, 80, "#FF9BCF", 14, K), C(550, 990, 14, "#E0384B", K),
    # bread basket
    P("M90 1060 h220 l-25 110 h-170 z", "#C98A3D", K), E(150, 1050, 45, 24, "#D99A4E", K), E(240, 1050, 45, 24, "#D99A4E", K),
    # rolling pin
    R(660, 1180, 240, 34, "#E8C79A", 16, K), R(630, 1188, 40, 18, "#8B5E3C", 8, K), R(890, 1188, 40, 18, "#8B5E3C", 8, K),
    # tray with cookies
    R(330, 1230, 280, 24, "#9AA5B1", 6, K), *[C(375 + i * 62, 1218, 22, "#C98A3D", K) for i in range(4)],
    # price tag
    R(700, 1000, 90, 56, "#fff", 8, K), T(745, 1038, "$3", 30, "#E0384B"), z=3)
LB = [("menu board", 210, 265, 210, 340), ("baguette", 640, 215, 650, 250), ("loaf", 840, 365, 830, 410), ("oven", 220, 535, 220, 650),
      ("display case", 710, 575, 710, 640), ("cupcakes", 920, 860, 900, 790), ("cash register", 920, 1110, 920, 1000), ("cake stand", 550, 1185, 550, 1090),
      ("bread basket", 200, 1205, 200, 1110), ("rolling pin", 780, 1270, 780, 1197), ("tray", 470, 1300, 470, 1240), ("price tag", 745, 970, 745, 1010)]
p25 = [page("#FFF1DE", top("SPOT THE WORDS 🥐", "Bakery · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:330px;top:880px;z-index:2") + front + labels(LB)),
       wordslide("Bakery words", [("menu board", "/ˈmenjuː bɔːrd/"), ("baguette", "/bæˈɡet/"), ("loaf", "/loʊf/"), ("oven", "/ˈʌvn/"), ("display case", "/dɪˈspleɪ keɪs/"), ("cupcakes", "/ˈkʌpkeɪks/"),
                 ("cash register", "/kæʃ ˈredʒɪstər/"), ("cake stand", "/keɪk stænd/"), ("bread basket", "/bred ˈbæskɪt/"), ("rolling pin", "/ˈroʊlɪŋ pɪn/"), ("tray", "/treɪ/"), ("price tag", "/praɪs tæɡ/")],
                 "💡 <b>oven</b> sounds like UV · un, not OH · ven.<br>Fury was behind the counter! 🦊")]

# ---- Tue 26/01 there is / there are ----
t = "THERE IS / THERE ARE"
p26 = [gpage("#FFF7E6", "➕ POSITIVE (+)", t, "there is + one thing · there are + many things", [
        ("🛋️", f"{A('There is')} a sofa in {S('the living room')}."), ("🪟", f"{A('There are')} two windows in {S('my room')}."), ("🍎", f"{A('There is')} an apple on {S('the table')}."),
        ("🐱", f"{A('There are')} three cats in {S('the garden')}."), ("🥛", f"{A('There is')} some milk in {S('the fridge')}."), ("🚌", f"{A('There was')} a bus here {Tm('yesterday')}."), ("🎉", f"{A('There were')} ten people here {Tm('last night')}.")], "yay"),
       gpage("#EEF6FF", "➖ NEGATIVE (−)", t, "there isn't · there aren't · there's no", [
        ("🧂", f"{A('There isn' + chr(39) + 't')} any salt."), ("🪑", f"{A('There aren' + chr(39) + 't')} enough chairs."), ("☕", f"{A('There' + chr(39) + 's no')} coffee left."),
        ("🏪", f"{A('There isn' + chr(39) + 't')} a shop near {S('my home')}."), ("🚗", f"{A('There aren' + chr(39) + 't')} any cars {Tm('today')}."), ("📶", f"{A('There' + chr(39) + 's no')} wifi in {S('this cafe')}."), ("🍪", f"{A('There weren' + chr(39) + 't')} any eggs {Tm('today')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Is there ... ? · Are there ... ? · How many ... are there?", [
        ("🏧", f"{A('Is there')} an ATM near {S('here')}?"), ("👉", f"Yes, {A('there is')}. / No, {A('there isn' + chr(39) + 't')}."), ("🛏️", f"{A('Are there')} towels in {S('the room')}?"),
        ("👉", f"Yes, {A('there are')}. / No, {A('there aren' + chr(39) + 't')}."), ("👥", f"{A('How many')} rooms {A('are there')}?"), ("🚻", f"{A('Is there')} a restroom on {S('this floor')}?"), ("🍕", f"{A('Was there')} any pizza {Tm('last night')}?")], "think"),
       upage(t, "there is /ðer ɪz/ · there are /ðer ɑːr/ · there's /ðerz/", [("1. Use it to say something exists in a place", f"{A('There is')} a park near my house."), ("2. One thing or uncountable: there is", f"{A('There is')} a cat. {A('There is')} some water."),
             ("3. Two or more: there are", f"{A('There are')} five rooms."), ("4. Past: there was / there were", f"{A('There were')} ten people {Tm('yesterday')}."), ("⚠️ Not \"it has\" for places", f"{A('There is')} a pool in the hotel. (not \"It has\")")])]

# ---- Wed 27/01 parts of a car ----
car = [R(0, 190, 1080, 760, "#E4F1FF", 0), R(0, 950, 1080, 400, "#B7BEC9", 0), R(0, 1100, 1080, 14, "#fff", 0),
       # body
       P("M90 820 L140 640 Q170 600 230 600 L330 600 L420 470 Q440 445 480 445 L720 445 Q760 445 790 475 L900 600 L990 620 Q1020 630 1020 670 L1020 820 Z", "#FF5CB8", K),
       # windows and windshield
       P("M440 485 L360 600 L530 600 L530 485 Z", "#BFE3F7", K), P("M560 485 L560 600 L790 600 L710 485 Z", "#BFE3F7", K),
       # door line and handle
       P("M545 470 L545 820", "none", 'stroke="#04213F" stroke-width="5"'), R(590, 640, 60, 14, "#04213F", 6),
       # side mirror
       P("M345 560 l-50 -10 l-5 35 l50 5 z", "#04213F"),
       # headlight and tail light
       E(990, 680, 26, 20, "#FFE27A", K), R(92, 650, 34, 50, "#E0384B", 8, K),
       # bumpers
       R(60, 790, 90, 36, "#6B7A90", 10, K), R(960, 790, 80, 36, "#6B7A90", 10, K),
       # license plate
       R(965, 735, 60, 34, "#fff", 4, K),
       # wheels
       C(260, 830, 95, "#04213F"), C(260, 830, 45, "#C7CDD6", K), C(830, 830, 95, "#04213F"), C(830, 830, 45, "#C7CDD6", K),
       # steering wheel seen through the windshield
       C(480, 560, 30, "none", 'stroke="#04213F" stroke-width="8"'),
       # trunk line
       P("M140 640 L230 640", "none", 'stroke="#04213F" stroke-width="5"'), P("M900 600 L1015 640", "none", 'stroke="#04213F" stroke-width="5"')]
LB = [("windshield", 640, 400, 640, 520), ("steering wheel", 330, 420, 470, 545), ("side mirror", 230, 505, 320, 560), ("door", 690, 700, 690, 720),
      ("hood", 960, 560, 930, 615), ("trunk", 160, 580, 180, 640), ("headlight", 1000, 600, 990, 672), ("tail light", 110, 885, 108, 690),
      ("bumper", 990, 885, 1000, 815), ("license plate", 990, 990, 995, 760), ("wheel", 260, 1000, 260, 900), ("tire", 830, 1000, 830, 915)]
p27 = [page("#E4F1FF", top("PARTS OF A CAR 🚗", "12 parts · Point and say them out loud") + svg(*car) + fury("point", 150, "left:430px;top:1110px;z-index:4") + labels(LB)),
       wordslide("Car parts", [("windshield", "/ˈwɪndʃiːld/"), ("steering wheel", "/ˈstɪrɪŋ wiːl/"), ("side mirror", "/saɪd ˈmɪrər/"), ("door", "/dɔːr/"), ("hood", "/hʊd/"), ("trunk", "/trʌŋk/"),
                 ("headlight", "/ˈhedlaɪt/"), ("tail light", "/teɪl laɪt/"), ("bumper", "/ˈbʌmpər/"), ("license plate", "/ˈlaɪsns pleɪt/"), ("wheel", "/wiːl/"), ("tire", "/ˈtaɪər/")],
                 "💡 US: <b>hood</b> and <b>trunk</b>. UK: bonnet and boot.<br>Which part do you clean most? ✍️")]

# ---- Thu 28/01 doctor's office ----
base = svg(R(0, 190, 1080, 680, "#E6FFF4", 0), R(0, 870, 1080, 480, "#CFE7DC", 0), *[R(0, 940 + i * 90, 1080, 3, "#B5D6C7", 0) for i in range(5)],
    # eye chart
    R(70, 260, 200, 280, "#fff", 10, K), T(170, 330, "E", 70), T(170, 400, "F P", 46), T(170, 450, "T O Z", 32), T(170, 490, "L P E D", 22),
    # window with blinds
    R(330, 250, 300, 230, "#BFE3F7", 10, K), *[R(330, 265 + i * 30, 300, 6, "#fff", 2) for i in range(7)],
    # cabinet with medicine
    R(700, 250, 300, 260, "#fff", 12, K), R(850, 250, 4, 260, "#04213F", 0), *[R(725 + (i % 4) * 66, 290 + (i // 4) * 100, 40, 60, ["#FF9BCF", "#7AB6FF", "#FFD23F", "#7CF0A6"][i % 4], 8, K) for i in range(8)],
    # sink
    R(720, 620, 260, 30, "#C7CDD6", 10, K), P("M790 620 v-40 h40", "none", 'stroke="#6B7A90" stroke-width="10" stroke-linecap="round"'), R(740, 650, 220, 220, "#E4F1FF", 10, K),
    # exam table
    R(60, 650, 460, 70, "#7AB6FF", 16, K), R(60, 620, 120, 40, "#fff", 14, K), R(90, 720, 30, 150, "#6B7A90", 4, K), R(460, 720, 30, 150, "#6B7A90", 4, K),
    # height scale
    R(570, 520, 24, 350, "#9AA5B1", 6, K), R(530, 850, 110, 24, "#04213F", 6), R(560, 560, 80, 12, "#04213F", 4))
front = svg(
    # doctor's desk with computer
    R(380, 980, 520, 30, "#8B5E3C", 8, K), R(410, 1010, 30, 230, "#6E4A2F", 4, K), R(840, 1010, 30, 230, "#6E4A2F", 4, K),
    R(560, 860, 180, 110, "#2B3A55", 10, K), R(572, 872, 156, 86, "#7CF0A6", 6),
    # stethoscope on the desk
    P("M430 975 q40 -60 80 0", "none", 'stroke="#04213F" stroke-width="8"'), C(470, 950, 16, "#9AA5B1", K),
    # prescription pad
    R(770, 935, 90, 45, "#fff", 4, K), P("M780 950 h60 M780 965 h40", "none", 'stroke="#2F7DE1" stroke-width="4"'),
    # thermometer
    R(130, 1060, 140, 22, "#fff", 10, K), C(130, 1071, 14, "#E0384B", K),
    # waste bin
    P("M940 1150 h80 l-10 120 h-60 z", "#22A559", K), z=3)
LB = [("eye chart", 170, 235, 170, 300), ("blinds", 480, 225, 480, 300), ("cabinet", 850, 225, 850, 300), ("sink", 850, 595, 850, 632),
      ("exam table", 290, 610, 300, 680), ("scale", 640, 495, 590, 600), ("computer", 650, 1060, 650, 920), ("stethoscope", 470, 900, 470, 950),
      ("prescription", 815, 1050, 815, 960), ("desk", 640, 1120, 640, 995), ("thermometer", 200, 1130, 200, 1071), ("bin", 980, 1300, 980, 1200)]
p28 = [page("#E6FFF4", top("SPOT THE WORDS 🩺", "Doctor's office · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:120px;top:880px;z-index:2") + front + labels(LB)),
       wordslide("Doctor's office words", [("eye chart", "/aɪ tʃɑːrt/"), ("blinds", "/blaɪndz/"), ("cabinet", "/ˈkæbɪnət/"), ("sink", "/sɪŋk/"), ("exam table", "/ɪɡˈzæm ˈteɪbl/"), ("scale", "/skeɪl/"),
                 ("computer", "/kəmˈpjuːtər/"), ("stethoscope", "/ˈsteθəskoʊp/"), ("prescription", "/prɪˈskrɪpʃn/"), ("desk", "/desk/"), ("thermometer", "/θərˈmɑːmɪtər/"), ("bin", "/bɪn/")],
                 "💡 <b>stethoscope</b>: STETH · uh · skohp, 3 parts.<br>Fury was under the exam table! 🦊")]

# ---- Fri 29/01 first conditional ----
t = "FIRST CONDITIONAL"
p29 = [gpage("#FFF7E6", "➕ IF + PRESENT, WILL + VERB", t, "a real chance in the future", [
        ("🌧️", f"If {S('it')} {V('rains')}, {S('we')} {A('will')} {V('stay')} home."), ("📚", f"If {S('you')} {V('study')}, {S('you')} {A('will')} {V('pass')}."), ("⏰", f"If {S('I')} {V('wake up')} {Tm('early')}, {S('I')} {A('will')} {V('run')}."),
        ("🚌", f"If {S('we')} {V('miss')} the bus, {S('we')} {A('will')} {V('walk')}."), ("🍕", f"If {S('she')} {V('is')} hungry, {S('she')} {A('will')} {V('eat')}."), ("💵", f"If {S('he')} {V('saves')}, {S('he')} {A('will')} {V('buy')} a bike."), ("📞", f"If {S('you')} {V('call')} {Tm('tonight')}, {S('I')} {A('will')} {V('answer')}.")], "yay"),
       gpage("#EEF6FF", "➖ NEGATIVE (−)", t, "won't = will not · if ... don't / doesn't", [
        ("🧥", f"If {S('you')} {A('don' + chr(39) + 't')} {V('hurry')}, {S('you')} {A('will')} {V('be')} late."), ("😴", f"If {S('I')} {V('sleep')} {Tm('late')}, {S('I')} {A('won' + chr(39) + 't')} {V('feel')} good."), ("🌞", f"If {S('it')} {A('doesn' + chr(39) + 't')} {V('rain')}, {S('we')} {A('will')} {V('go')} out."),
        ("🔑", f"If {S('he')} {V('loses')} it, {S('he')} {A('won' + chr(39) + 't')} {V('get')} in."), ("🐶", f"If {S('you')} {A('don' + chr(39) + 't')} {V('feed')} it, {S('it')} {A('will')} {V('bark')}."), ("📧", f"If {S('they')} {A('don' + chr(39) + 't')} {V('reply')}, {S('I')} {A('will')} {V('call')}."), ("☕", f"If {S('she')} {V('drinks')} coffee, {S('she')} {A('won' + chr(39) + 't')} {V('sleep')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "What will you do if ... ?", [
        ("🤔", f"What {A('will')} {S('you')} {V('do')} if {S('it')} {V('snows')}?"), ("👉", f"If {S('it')} {V('snows')}, {S('I')} {A('will')} {V('build')} a snowman."), ("🎁", f"{A('Will')} {S('you')} {V('come')} if {S('I')} {V('invite')} you?"),
        ("👉", f"Yes, {S('I')} {A('will')}. / No, {S('I')} {A('won' + chr(39) + 't')}."), ("🚗", f"What {A('will')} {S('he')} {V('do')} if the car {V('breaks')}?"), ("🏖️", f"Where {A('will')} {S('we')} {V('go')} if {S('it')} {V('is')} sunny?"), ("📱", f"{A('Will')} {S('she')} {V('call')} if {S('she')} {V('is')} late?")], "think"),
       upage(t, "if /ɪf/ · will /wɪl/ · won't /woʊnt/", [("1. Real and possible in the future", f"If it {V('rains')}, I {A('will')} stay home."), ("2. If part: present simple", f"If you {V('study')} (not \"will study\")"),
             ("3. Result part: will + verb", f"... you {A('will')} pass."), ("4. You can swap the two parts", f"I {A('will')} stay home if it rains."), ("⚠️ Use a comma after the if part", f"If it rains{A(',')} we will stay home.")])]

# ---- Sat 30/01 say it like a native: at a coffee shop (daily life) ----
N = [("☕", "Can I <b>get</b> a medium latte, please?", "get /ɡet/ · natural for ordering, softer than give me"),
     ("🥛", "Could I have it with <b>oat milk</b>?", "oat milk /oʊt mɪlk/ · milk made from oats"),
     ("🧊", "Can I get it <b>iced</b>?", "iced /aɪst/ · cold, with ice"),
     ("🏠", "<b>For here</b>, please. / <b>To go</b>, please.", "for here /fər hɪr/ · you drink it in the cafe"),
     ("📶", "Is there <b>wifi</b> here?", "wifi /ˈwaɪfaɪ/ · internet without a cable")]
p30 = [page("#FFF4D6", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>At a coffee shop</h2><div class="f">5 natural phrases for daily life</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ What do you order at a cafe? 👇</div>', fury("speak", 170, "right:30px;bottom:80px"))]

# ---- Sun 31/01 weekly recap ----
TEN = [("🥖", "baguette", "/bæˈɡet/"), ("🧁", "cupcakes", "/ˈkʌpkeɪks/"), ("🍞", "loaf", "/loʊf/"), ("🚗", "windshield", "/ˈwɪndʃiːld/"), ("🛞", "tire", "/ˈtaɪər/"),
       ("💡", "headlight", "/ˈhedlaɪt/"), ("🩺", "stethoscope", "/ˈsteθəskoʊp/"), ("🌡️", "thermometer", "/θərˈmɑːmɪtər/"), ("📝", "prescription", "/prɪˈskrɪpʃn/"), ("☕", "iced latte", "/aɪst ˈlɑːteɪ/")]
p31 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. ______ two cafes near my home. (There is or There are)<br>B. If it rains, we ______ stay home. (will or would)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one is not a part of a car?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🛞"), ("B", "🥖"), ("C", "💡"), ("D", "🪞")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. There are · B. will</b><br>Odd one out: <b>B, baguette</b> /bæˈɡet/ 🥖<br>You buy it at a bakery, not at a garage.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for name, pages in (("p25_bakery", p25), ("p26_thereis", p26), ("p27_carparts", p27), ("p28_doctor", p28), ("p29_firstcond", p29), ("p30_coffeeshop", p30), ("p31_recap", p31)):
        if only and name not in only: continue
        out = f"{OUT}/{name}"; os.makedirs(out, exist_ok=True)
        args = []
        for k, h in enumerate(pages, 1):
            open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
        subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
        for k in range(1, len(pages) + 1):
            Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
        print(name, len(pages), "slides")
