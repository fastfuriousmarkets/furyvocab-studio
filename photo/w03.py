# 12:30 photo posts, week 11 to 17 Jan 2027. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed picture grid (sports), Sat say it like a native (daily life), Sun recap.
# usage (after ./setup.sh): python3 photo/w03.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w52.py")).read()
exec(_src[:_src.index("# ---- Mon 21/12")])
exec(_src[_src.index("# ---- grammar packs ----"):_src.index('t = "PAST SIMPLE"')])
SW = 'stroke="#04213F" stroke-width="'
OUT = os.environ.get("W03_OUT", "/home/claude/fv/carousels")

# ---- Mon 11/01 kitchen ----
base = svg(R(0, 190, 1080, 540, "#FFF1CC", 0), R(0, 730, 1080, 620, "#E8D3B0", 0),
    *[R(0, 960 + i * 60, 1080, 3, "#D4BC92", 0) for i in range(6)],
    # window
    R(60, 260, 230, 200, "#BFE3F7", 10, K), P("M175 260 v200 M60 360 h230", "none", K), C(225, 320, 26, "#FFE27A"),
    # rail with hooks
    R(330, 285, 480, 10, "#6B7A90", 4),
    # whisk
    R(374, 295, 12, 70, "#6B7A90", 4), *[E(380, 410, 8 + i * 6, 46, "none", 'stroke="#9AA5B1" stroke-width="4"') for i in range(1, 4)],
    # apron
    P("M470 295 h90 v40 q30 10 30 50 v95 h-150 v-95 q0 -40 30 -50 z", "#FF8FC7", K), R(490, 395, 70, 50, "#fff", 8, K),
    # oven mitt
    P("M640 295 v20 q-30 10 -24 70 q4 50 30 55 q40 6 44 -40 q-4 -20 -20 -20 v-65 z", "#FFD23F", K),
    # frying pan
    P("M760 295 v70", "none", 'stroke="#04213F" stroke-width="12" stroke-linecap="round"'), C(760, 430, 58, "#4A5568", K), C(760, 430, 38, "#2D3748"),
    # counter + cabinets
    R(0, 720, 1080, 34, "#B98258", 0, K), R(0, 754, 1080, 200, "#8FB8E8", 0, K), *[R(20 + i * 260, 774, 240, 160, "#A9CBF2", 14, K) for i in range(4)], *[C(240 + i * 260, 800, 8, "#FFD23F", K) for i in range(4)],
    # kettle
    R(95, 630, 110, 90, "#C7CDD6", 24, K), P("M205 660 l50 -30 l8 14 l-50 40 z", "#C7CDD6", K), P("M100 650 q-40 0 -30 40 q10 20 30 12", "none", 'stroke="#04213F" stroke-width="10"'), R(115, 612, 70, 22, "#E0384B", 10, K), C(150, 603, 9, "#04213F"),
    # toaster
    R(290, 660, 140, 60, "#FF9A3C", 18, K), R(310, 646, 44, 14, "#04213F", 4), R(366, 646, 44, 14, "#04213F", 4), R(404, 680, 18, 8, "#fff", 3), P("M326 646 v-22 h22 v22 M382 646 v-22 h22 v22", "#F2C98E", K),
    # blender
    R(480, 690, 80, 30, "#6B7A90", 8, K), P("M486 690 l-10 -110 h108 l-10 110 z", "#CDEBFF", K), R(472, 566, 124, 18, "#E0384B", 8, K), C(534, 650, 8, "#04213F"),
    # microwave
    R(640, 590, 210, 130, "#E8ECF2", 14, K), R(656, 606, 120, 98, "#2B3A55", 8, K), R(790, 610, 44, 20, "#BFF0D0", 4, K), *[C(805 + (i % 2) * 20, 650 + (i // 2) * 24, 8, "#9AA5B1", K) for i in range(4)],
    # cutting board leaning on the wall
    R(900, 590, 110, 130, "#D9A066", 14, K), C(955, 616, 10, "#fff", K))
front = svg(
    # table with cloth
    R(230, 1010, 690, 34, "#B98258", 10, K), R(260, 1044, 630, 230, "#FF9BCF", 6, K), *[R(280 + i * 90, 1060, 40, 200, "#FFC4E1", 8) for i in range(7)],
    # teapot
    R(290, 940, 110, 70, "#7AB6FF", 30, K), P("M400 965 l45 -22 l6 14 l-40 30 z", "#7AB6FF", K), P("M292 960 q-40 0 -30 34 q8 14 28 8", "none", 'stroke="#04213F" stroke-width="10"'), R(322, 920, 50, 22, "#E0384B", 10, K),
    # rolling pin
    R(500, 970, 190, 36, "#D9A066", 18, K), R(470, 984, 40, 10, "#7A4E33", 5, K), R(680, 984, 40, 10, "#7A4E33", 5, K),
    # dish rack with plates
    R(740, 975, 170, 34, "#9AA5B1", 6, K), *[E(770 + i * 36, 955, 12, 40, "#fff", K) for i in range(4)], P("M740 1009 v-20 M910 1009 v-20", "none", K), z=3)
LB = [("kettle", 150, 540, 150, 640), ("toaster", 360, 585, 360, 668), ("whisk", 360, 490, 380, 420), ("apron", 540, 235, 530, 330), ("oven mitt", 700, 235, 665, 400),
      ("frying pan", 880, 335, 790, 405), ("blender", 530, 515, 534, 600), ("microwave", 745, 540, 745, 600), ("cutting board", 940, 530, 955, 640),
      ("teapot", 205, 1010, 340, 975), ("rolling pin", 600, 1100, 600, 1000), ("dish rack", 830, 1100, 830, 985)]
p11 = [page("#FFF1CC", top("SPOT THE WORDS 🍳", "Kitchen · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:930px;top:850px;z-index:2") + front + labels(LB)),
       wordslide("Kitchen words", [("kettle", "/ˈketl/"), ("toaster", "/ˈtoʊstər/"), ("whisk", "/wɪsk/"), ("apron", "/ˈeɪprən/"), ("oven mitt", "/ˈʌvn mɪt/"), ("frying pan", "/ˈfraɪɪŋ pæn/"),
                 ("blender", "/ˈblendər/"), ("microwave", "/ˈmaɪkroʊweɪv/"), ("cutting board", "/ˈkʌtɪŋ bɔːrd/"), ("teapot", "/ˈtiːpɑːt/"), ("rolling pin", "/ˈroʊlɪŋ pɪn/"), ("dish rack", "/ˈdɪʃ ræk/")],
                 "💡 <b>whisk</b> starts with a W sound: WISK.<br>Fury was next to the dish rack! 🦊")]

# ---- Tue 12/01 some and any ----
t = "SOME AND ANY"
ap = chr(39)
p12 = [gpage("#FFF7E6", "✅ AFFIRMATIVE (+)", t, "some /sʌm/ + plural or uncountable", [
        ("🍎", f"{S('I')} {V('have')} {A('some')} apples."), ("🥛", f"{S('She')} {V('bought')} {A('some')} milk {Tm('today')}."), ("🍪", f"{S('We')} {V('need')} {A('some')} cookies."),
        ("☕", f"{S('He')} {V('wants')} {A('some')} coffee {Tm('now')}."), ("🪑", f"{S('There')} {V('are')} {A('some')} chairs."), ("🧃", f"{S('They')} {V('drank')} {A('some')} juice {Tm('at lunch')}."), ("🎁", f"{S('You')} {V('got')} {A('some')} gifts.")], "yay"),
       gpage("#EEF6FF", "❌ NEGATIVE (−)", t, "not + any /ˈeni/ + plural or uncountable", [
        ("💵", f"{S('I')} {A('don' + ap + 't')} {V('have')} {A('any')} money."), ("🥛", f"{S('She')} {A('didn' + ap + 't')} {V('buy')} {A('any')} milk."), ("🆘", f"{S('We')} {A('don' + ap + 't')} {V('need')} {A('any')} help."),
        ("🍬", f"{S('He')} {A('doesn' + ap + 't')} {V('want')} {A('any')} sugar."), ("🪑", f"{S('There')} {A('aren' + ap + 't')} {A('any')} chairs."), ("🎂", f"{S('They')} {A('didn' + ap + 't')} {V('eat')} {A('any')} cake."), ("🗓️", f"{S('You')} {A('don' + ap + 't')} {V('have')} {A('any')} plans {Tm('tonight')}.")], "oops"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Do / Is / Are there + any ... ?", [
        ("🥛", f"{A('Do')} {S('you')} {V('have')} {A('any')} milk?"), ("🍞", f"{A('Is')} {S('there')} {A('any')} bread?"), ("🥚", f"{A('Did')} {S('she')} {V('buy')} {A('any')} eggs {Tm('today')}?"),
        ("🪑", f"{A('Are')} {S('there')} {A('any')} chairs?"), ("🆘", f"{A('Do')} {S('they')} {V('need')} {A('any')} help?"), ("🍚", f"{A('Have')} {S('we')} {V('got')} {A('any')} rice?"), ("🍵", f"{A('Would')} {S('you')} {V('like')} {A('some')} tea?")], "think"),
       upage(t, "some /sʌm/ · any /ˈeni/", [("1. Use some in + sentences", f"I have {A('some')} water."), ("2. Use any in − and ? sentences", f"I do not have {A('any')} time. Do you have {A('any')} ideas?"),
             ("3. Offers and requests use some", f"Would you like {A('some')} tea? Can I have {A('some')} rice?"), ("4. Any can also mean it does not matter which", f"Take {A('any')} seat you like."), ("⚠️ No a or an with some and any", f"{A('some')} apples, {A('any')} milk (not \"some an apple\")")])]

# ---- Wed 13/01 picture grid: sports ----
GRID_CSS = '''<style>
.g3{position:absolute;left:60px;top:225px;width:960px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.cell{background:#fff;border:4px solid #04213F;border-radius:28px;height:332px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;box-shadow:6px 6px 0 #04213F}
.cell .em{font-size:128px;line-height:1.1}.cell .wd{font:900 40px Nunito;margin-top:8px}.cell .ip{font:700 28px Nunito;color:#D93A96}
.cell .n{position:absolute;left:16px;top:10px;font:900 30px Nunito;color:#D93A96}
</style>'''
SP = [("⚽", "football", "/ˈfʊtbɔːl/"), ("🏀", "basketball", "/ˈbæskɪtbɔːl/"), ("🎾", "tennis", "/ˈtenɪs/"), ("🏊", "swimming", "/ˈswɪmɪŋ/"), ("🚴", "cycling", "/ˈsaɪklɪŋ/"),
      ("🏐", "volleyball", "/ˈvɑːlibɔːl/"), ("⛳", "golf", "/ɡɑːlf/"), ("🥊", "boxing", "/ˈbɑːksɪŋ/"), ("⛷️", "skiing", "/ˈskiːɪŋ/")]
p13 = [page("#E6FFF4", top("PICTURE GRID ⚽", "9 sports · Which one do you play? 🦊") + GRID_CSS + '<div class="g3">'
            + "".join(f'<div class="cell"><span class="n">{i}</span><span class="em">{e}</span><span class="wd">{w}</span><span class="ip">{p}</span></div>' for i, (e, w, p) in enumerate(SP, 1)) + '</div>',
            fury("yay", 150, "right:30px;top:20px;z-index:8")),
       page("#FFF0F7", '<div class="k">💡 PLAY, GO OR DO?</div><h2>Sports verbs</h2><div class="f">play /pleɪ/ · go /ɡoʊ/ · do /duː/</div><ul class="u">'
            f'<li class="h">1. play + a ball game</li><li><span class="e">⚽</span><div>{A("play")} football · {A("play")} tennis · {A("play")} golf</div></li>'
            f'<li class="h">2. go + a word with ing</li><li><span class="e">🏊</span><div>{A("go")} swimming · {A("go")} cycling · {A("go")} skiing</div></li>'
            f'<li class="h">3. do + a style or practice</li><li><span class="e">🧘</span><div>{A("do")} yoga /ˈjoʊɡə/ · {A("do")} karate /kəˈrɑːti/</div></li>'
            f'<li class="h">✍️ Your turn</li><li><span class="e">👉</span><div>I {A("play")} ______ and I {A("go")} ______.</div></li></ul>', fury("point", 190, "right:36px;bottom:100px"))]

# ---- Thu 14/01 laundry room ----
base = svg(R(0, 190, 1080, 560, "#E4F1FF", 0), R(0, 750, 1080, 600, "#D5D9E0", 0), *[R(i * 135, 750, 3, 600, "#C4C9D2", 0) for i in range(9)],
    # wall cabinet
    R(70, 290, 550, 190, "#C9A87C", 12, K), R(75, 295, 270, 180, "#D9BC92", 8, K), R(345, 295, 270, 180, "#D9BC92", 8, K), C(330, 385, 9, "#FFD23F", K), C(360, 385, 9, "#FFD23F", K),
    # washing machine
    R(70, 560, 260, 340, "#fff", 18, K), R(90, 580, 220, 50, "#E4F1FF", 8, K), C(120, 605, 12, "#FF5CB8", K), C(160, 605, 12, "#2F7DE1", K), C(200, 700, 80, "#CDEBFF", K), C(200, 700, 56, "#8FC7E8", K), P("M155 700 q22 -22 45 0 t45 0", "none", 'stroke="#fff" stroke-width="6"'),
    # dryer
    R(360, 560, 260, 340, "#E8ECF2", 18, K), R(380, 580, 220, 50, "#FFE3C2", 8, K), C(410, 605, 12, "#E0384B", K), C(450, 605, 12, "#22A559", K), C(490, 700, 80, "#CDEBFF", K), C(490, 700, 56, "#9AA5B1", K),
    # detergent and fabric softener on the washer
    R(95, 470, 60, 90, "#FF9A3C", 10, K), R(105, 450, 40, 24, "#E0384B", 6, K), R(112, 495, 26, 34, "#fff", 4), R(185, 480, 56, 80, "#9B7BE0", 10, K), R(195, 462, 36, 22, "#fff", 6, K), C(213, 520, 12, "#fff"),
    # clothesline
    R(660, 330, 380, 6, "#6B7A90", 3), C(660, 333, 9, "#04213F"), C(1040, 333, 9, "#04213F"),
    # bed sheet
    P("M700 336 h170 v220 q-85 12 -170 0 z", "#BFE3F7", K), P("M720 400 h130 M720 440 h130", "none", 'stroke="#fff" stroke-width="6"'),
    # clothespins
    R(706, 326, 12, 34, "#FFD23F", 3, K), R(852, 326, 12, 34, "#FFD23F", 3, K),
    # hanger with shirt
    P("M965 336 v-18 q14 -6 12 -18", "none", 'stroke="#04213F" stroke-width="6" stroke-linecap="round"'), P("M910 360 L965 336 L1020 360", "none", 'stroke="#04213F" stroke-width="6"'),
    P("M915 362 h100 l32 40 l-26 22 l-14 -16 v110 h-84 v-110 l-14 16 l-26 -22 z", "#FF9BCF", K))
front = svg(
    # drying rack
    P("M650 1180 L760 830 M900 1180 L790 830 M760 830 h30", "none", 'stroke="#6B7A90" stroke-width="12" stroke-linecap="round"'), *[P(f"M{700 + (i - 1) * 6} {900 + i * 60} h{200 - i * 14}", "none", 'stroke="#9AA5B1" stroke-width="8" stroke-linecap="round"') for i in range(4)],
    R(715, 872, 90, 70, "#7AB6FF", 6, K), R(790, 935, 80, 60, "#FFD23F", 6, K),
    # bucket
    P("M440 1030 h150 l-18 150 h-114 z", "#2F7DE1", K), R(430, 1015, 170, 24, "#1E5FB4", 10, K), P("M450 1020 q65 -75 130 0", "none", 'stroke="#04213F" stroke-width="7"'), C(515, 1100, 20, "#BFE3F7"),
    # laundry basket with clothes
    P("M60 1010 h240 l-20 200 h-200 z", "#D9A066", K), *[P(f"M{70 + i * 4} {1050 + i * 40} h{225 - i * 8}", "none", 'stroke="#B98258" stroke-width="5"') for i in range(4)],
    P("M100 1010 q30 -50 70 -20 q40 -40 80 10 z", "#FFD23F", K), P("M130 1000 q20 -30 50 -10", "#7AB6FF", K), z=3)
LB = [("cabinet", 345, 245, 345, 330), ("detergent", 140, 415, 125, 480), ("fabric softener", 395, 520, 213, 490), ("washing machine", 205, 850, 205, 780), ("dryer", 490, 850, 490, 780),
      ("clothesline", 860, 245, 860, 332), ("bed sheet", 780, 640, 785, 520), ("clothespin", 640, 395, 712, 345), ("hanger", 1000, 300, 965, 330),
      ("drying rack", 800, 1235, 770, 1090), ("bucket", 520, 1235, 520, 1130), ("laundry basket", 170, 1260, 170, 1160)]
p14 = [page("#E4F1FF", top("SPOT THE WORDS 🧺", "Laundry room · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:105px;top:925px;z-index:2") + front + labels(LB)),
       wordslide("Laundry room words", [("washing machine", "/ˈwɑːʃɪŋ məˈʃiːn/"), ("dryer", "/ˈdraɪər/"), ("laundry basket", "/ˈlɔːndri ˈbæskɪt/"), ("detergent", "/dɪˈtɜːrdʒənt/"), ("fabric softener", "/ˈfæbrɪk ˈsɔːfnər/"), ("clothespin", "/ˈkloʊzpɪn/"),
                 ("hanger", "/ˈhæŋər/"), ("clothesline", "/ˈkloʊzlaɪn/"), ("drying rack", "/ˈdraɪɪŋ ræk/"), ("bucket", "/ˈbʌkɪt/"), ("bed sheet", "/ˈbed ʃiːt/"), ("cabinet", "/ˈkæbɪnət/")],
                 "💡 <b>clothes</b> sounds like CLOZE. The th is gone!<br>Fury was in the laundry basket! 🦊")]

# ---- Fri 15/01 a, an, the ----
t = "A, AN AND THE"
p15 = [gpage("#FFF7E6", "✅ A or AN (one, any)", t, "a + consonant sound · an + vowel sound", [
        ("🍎", f"{S('I')} {V('ate')} {A('an')} apple."), ("🚗", f"{S('She')} {V('has')} {A('a')} new car."), ("☂️", f"{S('He')} {V('lost')} {A('an')} umbrella {Tm('today')}."),
        ("🕒", f"{S('We')} {V('waited')} {Tm('for')} {A('an')} hour."), ("🦄", f"{S('They')} {V('saw')} {A('a')} unicorn."), ("🏠", f"{S('You')} {V('need')} {A('a')} house."), ("🥚", f"{S('I')} {V('want')} {A('an')} egg.")], "yay"),
       gpage("#EEF6FF", "🎯 THE (this one, we know it)", t, "the /ðə/ or /ði/ + a known thing", [
        ("🌙", f"{S('Look')} at {A('the')} moon."), ("📚", f"{S('I')} {V('read')} {A('the')} book you gave me."), ("🚪", f"{S('Please')} {V('close')} {A('the')} door."),
        ("🥇", f"{S('She')} {V('is')} {A('the')} best player."), ("☀️", f"{S('The')} sun {V('rises')} {Tm('in the east')}."), ("🍕", f"{S('We')} {V('ate')} {A('the')} pizza {Tm('last night')}."), ("🏔️", f"{S('He')} {V('climbed')} {A('the')} highest mountain.")], "point"),
       gpage("#F0FFF4", "❌ NO ARTICLE · ❓ QUESTIONS", t, "plural or general things: no article", [
        ("🍎", f"{S('I')} {V('love')} apples. {A('(no article)')}"), ("🗣️", f"{S('She')} {V('speaks')} English."), ("⚽", f"{S('They')} {V('play')} football {Tm('on Sunday')}."),
        ("🥛", f"{A('Is')} {S('there')} {A('a')} shop near here?"), ("📞", f"{A('Do')} {S('you')} {V('have')} {A('an')} email?"), ("🚌", f"{A('Where')} is {A('the')} bus stop?"), ("🎬", f"{A('Did')} {S('you')} {V('see')} {A('the')} film?")], "think"),
       upage(t, "a /ə/ · an /æn/ · the /ðə/", [("1. First time, one of many: a / an", f"I saw {A('a')} dog. It was {A('a')} big dog."), ("2. Second time, we know which: the", f"I saw a dog. {A('The')} dog was brown."),
             ("3. Only one in the world: the", f"{A('The')} sun, {A('the')} moon, {A('the')} internet"), ("4. Vowel SOUND, not vowel letter", f"{A('an')} hour · {A('a')} university"), ("⚠️ No article for general plurals", f"I like cats. (not \"I like the cats\")")])]

# ---- Sat 16/01 say it like a native: at the post office ----
N = [("📦", "I'd like to <b>send this parcel</b> to Canada.", "parcel /ˈpɑːrsl/ · a package"), ("⚖️", "Could you <b>weigh it</b> for me?", "weigh /weɪ/ · check how heavy it is"),
     ("🚚", "How long will it <b>take to arrive</b>?", "arrive /əˈraɪv/ · reach the place"), ("🔎", "Can I get a <b>tracking number</b>?", "tracking /ˈtrækɪŋ/ · follow where it is"),
     ("✉️", "I need a <b>stamp</b> for this letter.", "stamp /stæmp/ · a small paper for postage")]
p16 = [page("#EEF6FF", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>At the post office</h2><div class="f">5 natural phrases for daily life</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ Write one sentence for the clerk 👇</div>', fury("speak", 170, "right:30px;bottom:80px"))]

# ---- Sun 17/01 weekly recap ----
TEN = [("🍳", "frying pan", "/ˈfraɪɪŋ pæn/"), ("🫖", "teapot", "/ˈtiːpɑːt/"), ("🧺", "laundry basket", "/ˈlɔːndri ˈbæskɪt/"), ("🪣", "bucket", "/ˈbʌkɪt/"), ("🧴", "detergent", "/dɪˈtɜːrdʒənt/"),
       ("🎾", "tennis", "/ˈtenɪs/"), ("🏊", "swimming", "/ˈswɪmɪŋ/"), ("🥊", "boxing", "/ˈbɑːksɪŋ/"), ("⛳", "golf", "/ɡɑːlf/"), ("🏐", "volleyball", "/ˈvɑːlibɔːl/")]
p17 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. I do not have ______ milk. (some or any)<br>B. She has ______ umbrella. (a or an)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one is not for the kitchen?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "🍳"), ("B", "🫖"), ("C", "🧺"), ("D", "🥄")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. any · B. an</b><br>Odd one out: <b>C, laundry basket</b> /ˈlɔːndri ˈbæskɪt/ 🧺<br>It belongs in the laundry room, not the kitchen.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for name, pages in (("p11_kitchen", p11), ("p12_someany", p12), ("p13_sportsgrid", p13), ("p14_laundry", p14), ("p15_articles", p15), ("p16_postoffice", p16), ("p17_recap", p17)):
        if only and name not in only: continue
        out = f"{OUT}/{name}"; os.makedirs(out, exist_ok=True)
        args = []
        for k, h in enumerate(pages, 1):
            open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
        subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
        for k in range(1, len(pages) + 1):
            Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
        print(name, len(pages), "slides")
