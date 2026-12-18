# 12:30 photo posts, week 04 to 10 Jan 2027. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed parts of a bike, Sat say it like a native (work), Sun recap.
# usage (after ./setup.sh): python3 photo/w02.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w52.py")).read()
exec(_src[:_src.index("# ---- Mon 21/12")])
exec(_src[_src.index("# ---- grammar packs ----"):_src.index('t = "PAST SIMPLE"')])
def em(x, y, e, s): return f'<text x="{x}" y="{y}" font-size="{s}" font-family="Noto Color Emoji" text-anchor="middle">{e}</text>'
SW = 'stroke="#04213F" stroke-width="'

# ---- Mon 04/01 garden ----
base = svg(R(0, 190, 1080, 560, "#D6F0FF", 0), R(0, 700, 1080, 650, "#9ADB7A", 0), P("M0 705 q270 -45 540 0 t540 0 v20 h-1080 z", "#7CC95D"),
    # sunflower
    R(104, 440, 14, 330, "#2E8B57"), P("M118 600 q60 -20 70 -70 q-60 5 -70 70", "#3FAE6A", K),
    *[E(111 + dx, 400 + dy, 18, 34, "#FFD23F", K) if False else C(111 + dx, 400 + dy, 24, "#FFD23F", K) for dx, dy in ((0, -48), (0, 48), (48, 0), (-48, 0), (34, 34), (-34, -34), (34, -34), (-34, 34))], C(111, 400, 38, "#7A4E33", K),
    # birdhouse on a pole
    R(335, 450, 16, 320, "#7A4E33"), R(285, 340, 116, 110, "#E8A15B", 10, K), P("M270 345 L343 280 L416 345 z", "#E0384B", K), C(343, 400, 20, "#04213F"), R(325, 440, 36, 10, "#7A4E33"),
    # scarecrow
    R(536, 470, 16, 300, "#7A4E33"), R(450, 520, 190, 16, "#7A4E33", 6), P("M480 520 h130 l-12 110 h-106 z", "#FF9A3C", K), C(544, 470, 38, "#F2C9A0", K), C(531, 466, 5, "#04213F"), C(558, 466, 5, "#04213F"), P("M530 485 q14 10 28 0", "none", K),
    R(500, 425, 90, 12, "#5A3D2E", 4, K), R(515, 385, 60, 45, "#5A3D2E", 8, K), P("M450 530 l-22 40 l12 4 M640 530 l22 40 l-12 4", "none", 'stroke="#F5D58A" stroke-width="8"'),
    # butterfly
    E(735, 365, 34, 26, "#9B7BE0", K), E(785, 365, 34, 26, "#9B7BE0", K), E(742, 398, 22, 18, "#FF9BCF", K), E(778, 398, 22, 18, "#FF9BCF", K), R(755, 350, 10, 56, "#04213F", 5), P("M758 350 q-8 -22 -18 -24 M762 350 q8 -22 18 -24", "none", K),
    # hammock between posts
    R(770, 520, 16, 270, "#7A4E33"), R(1020, 520, 16, 270, "#7A4E33"), P("M786 560 q125 135 234 0 v18 q-110 125 -234 0 z", "#FF9BCF", K))
front = svg(
    # wheelbarrow
    P("M70 935 h270 l-45 95 h-175 z", "#E0384B", K), P("M340 940 l100 -25 M300 1030 l140 -75", "none", 'stroke="#7A4E33" stroke-width="12" stroke-linecap="round"'), C(195, 1060, 36, "#04213F"), C(195, 1060, 14, "#C7CDD6"), P("M115 935 q40 -50 80 -20 q40 -40 80 20 z", "#7A4E33", K),
    # watering can
    R(520, 960, 150, 110, "#2F7DE1", 14, K), P("M670 985 l95 -60 l12 18 l-80 85 z", "#2F7DE1", K), P("M520 985 q-70 0 -40 62 q20 12 40 4", "none", 'stroke="#04213F" stroke-width="12"'), R(535, 950, 70, 14, "#1E5FB4", 6, K),
    P("M772 925 l-24 -10 M778 940 l-26 4 M772 952 l-22 14", "none", 'stroke="#4FA3E8" stroke-width="6" stroke-linecap="round"'),
    # lawn mower
    R(800, 1110, 190, 70, "#FF8A3C", 14, K), R(840, 1080, 80, 36, "#6B7A90", 8, K), P("M985 1115 L1040 960 h-45", "none", 'stroke="#04213F" stroke-width="12" stroke-linecap="round"'), C(835, 1195, 28, "#04213F"), C(955, 1195, 28, "#04213F"), C(835, 1195, 10, "#C7CDD6"), C(955, 1195, 10, "#C7CDD6"),
    # rake lying on the grass
    P("M90 1238 L320 1238", "none", 'stroke="#7A4E33" stroke-width="12" stroke-linecap="round"'), P("M320 1208 v60 M320 1214 h55 M320 1238 h55 M320 1262 h55", "none", 'stroke="#6B7A90" stroke-width="8" stroke-linecap="round"'),
    # shovel in the ground
    P("M1020 840 L1020 1000", "none", 'stroke="#7A4E33" stroke-width="12" stroke-linecap="round"'), R(1000, 830, 40, 14, "#7A4E33", 6, K), P("M996 1000 h48 q8 70 -24 90 q-32 -20 -24 -90 z", "#8C9AAE", K),
    # flower pot
    P("M470 1160 h110 l-14 85 h-82 z", "#D9683B", K), R(458, 1140, 134, 28, "#E8804F", 8, K), P("M525 1140 v-70", "none", 'stroke="#2E8B57" stroke-width="8"'), C(525, 1060, 24, "#FF5CB8", K), C(525, 1060, 9, "#FFD23F"),
    # hose coiled
    *[C(700, 1180, r, "none", 'stroke="#22A559" stroke-width="12"') for r in (56, 36)], P("M744 1150 q60 -40 100 -100", "none", 'stroke="#22A559" stroke-width="12" stroke-linecap="round"'), z=3)
LB = [("sunflower", 120, 290, 111, 350), ("birdhouse", 345, 255, 343, 335), ("scarecrow", 560, 290, 548, 380), ("butterfly", 760, 285, 760, 335), ("hammock", 910, 470, 905, 650),
      ("rake", 190, 1180, 190, 1236), ("shovel", 970, 780, 1020, 880), ("wheelbarrow", 205, 1120, 205, 1070), ("watering can", 595, 905, 595, 970), ("flower pot", 530, 1290, 525, 1215),
      ("lawn mower", 880, 1050, 900, 1115), ("hose", 780, 1285, 712, 1230)]
p04 = [page("#D6F0FF", top("SPOT THE WORDS 🌻", "Garden · 12 words · Can you find Fury? 🦊") + base + fury("wave", 120, "left:615px;top:625px;z-index:2") + front + labels(LB)),
       wordslide("Garden words", [("sunflower", "/ˈsʌnflaʊər/"), ("birdhouse", "/ˈbɜːrdhaʊs/"), ("scarecrow", "/ˈskerkroʊ/"), ("butterfly", "/ˈbʌtərflaɪ/"), ("hammock", "/ˈhæmək/"), ("rake", "/reɪk/"),
                 ("shovel", "/ˈʃʌvəl/"), ("wheelbarrow", "/ˈwiːlberoʊ/"), ("watering can", "/ˈwɔːtərɪŋ kæn/"), ("flower pot", "/ˈflaʊər pɑːt/"), ("lawn mower", "/ˈlɔːn moʊər/"), ("hose", "/hoʊz/")],
                 "💡 <b>butterfly</b> has a silent T sound in fast speech: BUH-ter-fly.<br>Fury was behind the scarecrow! 🦊")]

# ---- Tue 05/01 must / have to / should ----
t = "MUST, HAVE TO, SHOULD"
p05 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "must / have to / should + base verb", [
        ("🛂", f"{S('You')} {A('must')} {V('show')} your passport."), ("😷", f"{S('I')} {A('have to')} {V('wear')} a mask {Tm('today')}."), ("💤", f"{S('She')} {A('should')} {V('sleep')} more."),
        ("🚌", f"{S('He')} {A('has to')} {V('catch')} the bus {Tm('at six')}."), ("🚦", f"{S('We')} {A('must')} {V('stop')} at red lights."), ("💧", f"{S('You')} {A('should')} {V('drink')} water."), ("📝", f"{S('They')} {A('have to')} {V('finish')} {Tm('by Friday')}.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "mustn't / don't have to / shouldn't + base verb", [
        ("🚭", f"{S('You')} {A('mustn' + chr(39) + 't')} {V('smoke')} here."), ("🎉", f"{S('I')} {A('don' + chr(39) + 't have to')} {V('work')} {Tm('on Sunday')}."), ("🍬", f"{S('He')} {A('shouldn' + chr(39) + 't')} {V('eat')} so much sugar."),
        ("📵", f"{S('We')} {A('mustn' + chr(39) + 't')} {V('use')} phones in class."), ("🛌", f"{S('She')} {A('doesn' + chr(39) + 't have to')} {V('wake')} up early."), ("🍳", f"{S('You')} {A('shouldn' + chr(39) + 't')} {V('skip')} breakfast."), ("🚫", f"{S('They')} {A('mustn' + chr(39) + 't')} {V('enter')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Do I have to ... ? · Should I ... ? · Must we ... ?", [
        ("🧾", f"{A('Do')} {S('I')} {A('have to')} {V('pay')} {Tm('now')}?"), ("🧥", f"{A('Should')} {S('I')} {V('bring')} a coat?"), ("🚪", f"{A('Must')} {S('we')} {V('leave')} {Tm('now')}?"),
        ("🕘", f"{A('Does')} {S('she')} {A('have to')} {V('start')} {Tm('at nine')}?"), ("💊", f"{A('Should')} {S('he')} {V('take')} medicine?"), ("🪪", f"{A('Do')} {S('you')} {A('have to')} {V('show')} ID?"), ("🎁", f"{A('Should')} {S('they')} {V('bring')} a gift?")], "think"),
       upage(t, "must /mʌst/ · have to /ˈhæv tuː/ · should /ʃʊd/", [("1. A strong rule: must", f"You {A('must')} {V('stop')} at a red light."), ("2. A duty from outside: have to", f"I {A('have to')} {V('wear')} a uniform."),
             ("3. Friendly advice: should", f"You {A('should')} {V('rest')} today."), ("4. mustn't is not allowed, don't have to is not needed", f"You {A('mustn' + chr(39) + 't')} {V('run')} here. I {A('don' + chr(39) + 't have to')} {V('run')}."), ("⚠️ No to after must or should", f"I {A('must')} {V('go')}. (not \"must to go\")")])]

# ---- Wed 06/01 parts of a bike ----
bk = [R(0, 190, 1080, 780, "#E3F4FF", 0), R(0, 970, 1080, 380, "#C9CFD8", 0), R(0, 965, 1080, 14, "#8C9AAE", 0),
      C(300, 820, 150, "none", 'stroke="#04213F" stroke-width="22"'), C(780, 820, 150, "none", 'stroke="#04213F" stroke-width="22"'),
      *[P(f"M{cx} 820 L{cx + int(138 * __import__('math').cos(a))} {820 + int(138 * __import__('math').sin(a))}", "none", 'stroke="#9AA5B1" stroke-width="3"') for cx in (300, 780) for a in [i * 0.52 for i in range(12)]],
      P("M300 820 L560 835 M300 820 L470 565 M470 565 L560 835 M470 565 L700 565 M560 835 L700 565 M700 565 L780 820", "none", 'stroke="#E0384B" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"'),
      P("M300 790 L560 805 M300 850 L560 865", "none", 'stroke="#04213F" stroke-width="5" stroke-dasharray="10 6"'), C(300, 820, 34, "#FFD23F", K), C(300, 820, 16, "#C7CDD6"), C(560, 835, 40, "#FFD23F", K), C(560, 835, 14, "#C7CDD6"),
      R(425, 520, 120, 30, "#04213F", 14), P("M470 550 v20", "none", 'stroke="#04213F" stroke-width="12"'),
      P("M700 565 L720 475 M720 475 q50 -25 95 5", "none", 'stroke="#04213F" stroke-width="14" stroke-linecap="round"'), R(790, 468, 52, 22, "#6B7A90", 8, K), P("M800 492 q-10 40 14 52", "none", 'stroke="#04213F" stroke-width="8"'),
      P("M850 560 q40 -30 62 8 q-20 30 -62 -8 z", "#FFE27A", K), P("M722 560 l-22 0", "none", K), R(850, 520, 12, 18, "#04213F"),
      C(190, 745, 18, "#E0384B", K), P("M335 840 L372 968", "none", 'stroke="#04213F" stroke-width="10" stroke-linecap="round"'), R(350, 950, 50, 14, "#04213F", 6),
      C(585, 905, 16, "#04213F"), R(555, 898, 60, 16, "#04213F", 8)]
LBB = [("saddle", 400, 360, 470, 520), ("frame", 600, 440, 585, 565), ("handlebars", 770, 320, 770, 472), ("brake lever", 940, 400, 820, 480), ("headlight", 990, 600, 880, 565),
       ("front wheel", 940, 1090, 880, 920), ("pedal", 640, 1130, 590, 905), ("gears", 190, 1060, 300, 880), ("chain", 430, 1090, 430, 825), ("reflector", 115, 640, 190, 745), ("kickstand", 330, 1190, 350, 960)]
IP = {"saddle": "/ˈsædl/", "frame": "/freɪm/", "handlebars": "/ˈhændlbɑːrz/", "brake lever": "/breɪk ˈlevər/", "headlight": "/ˈhedlaɪt/", "front wheel": "/frʌnt wiːl/", "pedal": "/ˈpedl/", "gears": "/ɡɪrz/", "chain": "/tʃeɪn/", "reflector": "/rɪˈflektər/", "kickstand": "/ˈkɪkstænd/"}
LBB = [(f"{n}<i>{IP[n]}</i>", x, y, dx, dy) for n, x, y, dx, dy in LBB]
p06 = [page("#E3F4FF", top("PARTS OF A BIKE 🚲", "11 words with IPA · Which part is new for you?") + svg(*bk) + fury("yay", 150, "right:30px;top:215px;z-index:4") + labels(LBB)
)]

# ---- Thu 07/01 bus stop ----
base = svg(R(0, 190, 1080, 520, "#E4F1FF", 0), R(560, 300, 440, 330, "#F2D6C0", 10, K), *[R(590 + (i % 3) * 130, 330 + (i // 3) * 120, 90, 80, "#BFE3F7", 8, K) for i in range(6)],
    R(0, 700, 1080, 90, "#B8C0CC", 0), R(0, 780, 1080, 570, "#6B7280", 0), R(0, 775, 1080, 14, "#9AA5B1", 0),
    *[R(40 + i * 140, 1210, 90, 100, "#fff", 6) for i in range(7)],
    # bus
    R(260, 590, 640, 260, "#FFD23F", 28, K), R(280, 620, 120, 100, "#BFE3F7", 10, K), R(420, 620, 120, 100, "#BFE3F7", 10, K), R(560, 620, 120, 100, "#BFE3F7", 10, K), R(700, 620, 170, 130, "#BFE3F7", 10, K),
    R(260, 770, 640, 20, "#E0384B", 0), R(480, 560, 160, 34, "#04213F", 10), T(560, 586, "42", 28, "#FFD23F"),
    C(850, 860, 48, "#04213F"), C(850, 860, 20, "#C7CDD6"), C(340, 860, 48, "#04213F"), C(340, 860, 20, "#C7CDD6"), C(895, 780, 12, "#FFF3A0", K))
dr = svg(C(790, 660, 34, "#F2C9A0", K), P("M757 655 q8 -50 70 -30 q8 12 0 30 q-30 -25 -70 0", "#5A3D2E"), C(778, 664, 4, "#04213F"), C(806, 664, 4, "#04213F"), P("M778 678 q12 9 26 0", "none", K), R(755, 585, 74, 22, "#2F7DE1", 8, K), z=2)
front = svg(
    # shelter on the left
    R(30, 480, 20, 330, "#6B7A90", 6), R(260, 480, 20, 330, "#6B7A90", 6), R(10, 450, 290, 36, "#2F7DE1", 12, K), R(50, 490, 210, 300, "#CDEBFF", 6, 'opacity=".55"'), R(70, 560, 90, 70, "#fff", 6, K), P("M82 612 q20 -35 35 -10 q15 -25 30 10", "none", 'stroke="#E0384B" stroke-width="5"'),
    # bus stop sign on a pole
    R(960, 360, 14, 440, "#6B7A90", 6), C(967, 340, 54, "#2F7DE1", K), T(967, 365, "BUS", 36, "#fff"),
    # ticket machine
    R(320, 880, 110, 190, "#22A559", 12, K), R(338, 900, 74, 54, "#BFF0D0", 6, K), R(345, 975, 60, 14, "#04213F", 4), R(345, 1005, 60, 14, "#FFD23F", 4),
    # traffic light
    R(880, 860, 18, 250, "#333F52", 6), R(850, 800, 78, 150, "#04213F", 14, K), C(889, 835, 17, "#E0384B"), C(889, 877, 17, "#FFD23F"), C(889, 919, 17, "#22A559"),
    # rubbish bin
    P("M120 960 h100 l-12 130 h-76 z", "#8C9AAE", K), R(110, 935, 120, 30, "#6B7A90", 10, K), P("M140 990 v75 M170 990 v75 M200 990 v75", "none", 'stroke="#04213F" stroke-width="4"'),
    # stroller
    P("M500 1010 q0 -90 100 -90 v90 z", "#FF9BCF", K), P("M600 940 l60 -40 M500 1010 h140", "none", 'stroke="#04213F" stroke-width="10" stroke-linecap="round"'), C(525, 1062, 24, "#04213F"), C(630, 1062, 24, "#04213F"), C(590, 950, 20, "#F2C9A0", K),
    # pigeon
    E(740, 1100, 42, 28, "#9AA5B1", K), C(782, 1070, 18, "#9AA5B1", K), P("M798 1068 l22 6 l-22 6 z", "#FFA23C", K), C(786, 1066, 4, "#04213F"), P("M730 1125 v28 M752 1125 v28", "none", 'stroke="#FF8A3C" stroke-width="6"'), z=3)
mp = svg(R(70, 420, 0, 0, "none"))
LB = [("bus", 540, 520, 540, 605), ("bus driver", 790, 480, 790, 590), ("shelter", 160, 400, 150, 462), ("route map", 175, 700, 115, 595), ("bus stop sign", 830, 245, 930, 322),
      ("ticket machine", 385, 1115, 375, 1050), ("traffic light", 880, 1030, 889, 880), ("curb", 1010, 700, 935, 783), ("rubbish bin", 150, 1150, 170, 1080),
      ("stroller", 590, 1160, 565, 1062), ("pigeon", 730, 1195, 740, 1110), ("zebra crossing", 460, 1260, 460, 1215)]
p07 = [page("#E4F1FF", top("SPOT THE WORDS 🚌", "Bus stop · 12 words · Can you find Fury? 🦊") + base + dr + fury("point", 130, "left:470px;top:710px;z-index:2") + front + labels(LB)),
       wordslide("Bus stop words", [("bus", "/bʌs/"), ("bus driver", "/ˈbʌs ˈdraɪvər/"), ("shelter", "/ˈʃeltər/"), ("route map", "/ˈruːt mæp/"), ("bus stop sign", "/ˈbʌs stɑːp saɪn/"), ("ticket machine", "/ˈtɪkɪt məˈʃiːn/"),
                 ("traffic light", "/ˈtræfɪk laɪt/"), ("curb", "/kɜːrb/"), ("rubbish bin", "/ˈrʌbɪʃ bɪn/"), ("stroller", "/ˈstroʊlər/"), ("pigeon", "/ˈpɪdʒɪn/"), ("zebra crossing", "/ˈziːbrə ˈkrɔːsɪŋ/")],
                 "💡 In the US people say <b>trash can</b> /ˈtræʃ kæn/ for <b>rubbish bin</b>.<br>Fury was by the zebra crossing! 🦊")]

# ---- Fri 08/01 comparatives and superlatives ----
t = "COMPARING THINGS"
p08 = [gpage("#FFF7E6", "✅ COMPARATIVE (2 things)", t, "adjective + er than · more + long adjective + than", [
        ("🚲", f"{S('A bike')} is {V('slow')}{A('er than')} a car."), ("🐘", f"{S('An elephant')} is {V('big')}{A('ger than')} a horse."), ("🪑", f"{S('This chair')} is {A('more')} {V('comfortable')} {A('than')} that one."),
        ("🌞", f"{S('Summer')} is {V('hot')}{A('ter than')} spring."), ("✈️", f"{S('A plane')} is {V('fast')}{A('er than')} a train."), ("💎", f"{S('A diamond')} is {A('more')} {V('expensive')} {A('than')} glass."), ("👍", f"{S('Today')} is {A('better than')} {Tm('yesterday')}.")], "yay"),
       gpage("#EEF6FF", "🏆 SUPERLATIVE (3 or more)", t, "the + adjective + est · the most + long adjective", [
        ("🏔️", f"{S('Everest')} is {A('the')} {V('high')}{A('est')} mountain."), ("🐆", f"{S('A cheetah')} is {A('the')} {V('fast')}{A('est')} runner."), ("🍜", f"{S('This soup')} is {A('the best')} one."),
        ("🥶", f"{S('Winter')} is {A('the')} {V('cold')}{A('est')} season."), ("🚗", f"{S('She')} is {A('the most')} {V('careful')} driver."), ("📚", f"{S('That')} was {A('the most')} {V('boring')} book."), ("🐋", f"{S('A whale')} is {A('the')} {V('big')}{A('gest')} animal.")], "point"),
       gpage("#F0FFF4", "❌ NOT AS ... AS · ❓ QUESTIONS", t, "not as + adjective + as · Which is + comparative ?", [
        ("🚌", f"{S('A bus')} is {A('not as')} {V('fast')} {A('as')} a plane."), ("🧊", f"{S('Today')} is {A('not as')} {V('cold')} {A('as')} {Tm('yesterday')}."), ("🍋", f"{A('Is')} {S('a lemon')} {V('sweet')}{A('er than')} an orange?"),
        ("📱", f"{A('Which')} {S('phone')} is {V('cheap')}{A('er')}?"), ("🧸", f"{A('Who')} is {A('the')} {V('tall')}{A('est')} in your family?"), ("🌧️", f"{A('Is')} {S('it')} {A('as')} {V('hot')} {A('as')} {Tm('last week')}?"), ("🥇", f"{A('Which')} one is {A('the best')}?")], "think"),
       upage(t, "than /ðæn/ · better /ˈbetər/ · best /best/", [("1. Compare two things", f"A cat is {V('small')}{A('er than')} a dog."), ("2. Compare three or more", f"A mouse is {A('the')} {V('small')}{A('est')}."),
             ("3. Short word: er / est, long word: more / most", f"{V('big')}, {V('big')}{A('ger')}, {V('big')}{A('gest')} · {A('more')} {V('useful')}"), ("4. Irregular words", f"good, {A('better')}, {A('best')} · bad, {A('worse')}, {A('worst')}"),
             ("⚠️ Use than, not then", f"It is {A('better than')} before. (not \"better then\")")])]

# ---- Sat 09/01 say it like a native: giving an update in a meeting ----
N = [("📢", "Let me <b>give you a quick update</b>.", "update /ˈʌpdeɪt/ · new information about work"), ("✅", "We are <b>on track</b> to finish on Friday.", "on track /ɑːn træk/ · going as planned"),
     ("⚠️", "We <b>ran into a problem</b> with the supplier.", "ran into /ræn ˈɪntuː/ · found a problem"), ("📞", "I will <b>keep you posted</b>.", "keep you posted /kiːp juː ˈpoʊstɪd/ · tell you any news"),
     ("✉️", "I will <b>follow up</b> by email.", "follow up /ˈfɑːloʊ ʌp/ · write again later")]
p09 = [page("#EEF6FF", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>An update in a meeting</h2><div class="f">5 natural phrases for work</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ Write your own update in one sentence 👇</div>', fury("speak", 170, "right:30px;bottom:80px"))]

# ---- Sun 10/01 weekly recap ----
TEN = [("🌻", "sunflower", "/ˈsʌnflaʊər/"), ("🦋", "butterfly", "/ˈbʌtərflaɪ/"), ("🪴", "flower pot", "/ˈflaʊər pɑːt/"), ("🚦", "traffic light", "/ˈtræfɪk laɪt/"), ("🕊️", "pigeon", "/ˈpɪdʒɪn/"),
       ("🚌", "bus", "/bʌs/"), ("🛞", "wheel", "/wiːl/"), ("🔗", "chain", "/tʃeɪn/"), ("🎫", "ticket machine", "/ˈtɪkɪt məˈʃiːn/"), ("🚿", "hose", "/hoʊz/")]
p10 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. You ______ stop at a red light. (must)<br>B. An elephant is ______ than a dog. (big)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one is not in a garden?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🌻"), ("B", "🪴"), ("C", "🚦"), ("D", "🦋")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. must · B. bigger</b><br>Odd one out: <b>C, traffic light</b> /ˈtræfɪk laɪt/ 🚦<br>It belongs on a street, not in a garden.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

for name, pages in (("p04_garden", p04), ("p05_musthave", p05), ("p06_bikeparts", p06), ("p07_busstop", p07), ("p08_comparatives", p08), ("p09_meeting_update", p09), ("p10_recap", p10)):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
