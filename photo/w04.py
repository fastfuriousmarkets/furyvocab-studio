# 12:30 photo posts, week 18 to 24 Jan 2027. Mon/Thu Spot the words, Tue/Fri grammar pack, Wed what's inside (school bag), Sat say it like a native (WORK), Sun recap.
# usage (after ./setup.sh): python3 photo/w04.py  -> /home/claude/fv/carousels/<name>/NN.jpg
import os, subprocess
from PIL import Image
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w52.py")).read()
exec(_src[:_src.index("# ---- Mon 21/12")])
exec(_src[_src.index("# ---- grammar packs ----"):_src.index('t = "PAST SIMPLE"')])
OUT = os.environ.get("W04_OUT", "/home/claude/fv/carousels")
def em(x, y, e, s): return f'<text x="{x}" y="{y}" font-size="{s}" font-family="Noto Color Emoji" text-anchor="middle">{e}</text>'
ap = chr(39)

# ---- Mon 18/01 office desk ----
base = svg(R(0, 190, 1080, 640, "#EAF4FF", 0), R(0, 830, 1080, 520, "#C9B49A", 0), *[R(0, 900 + i * 90, 1080, 3, "#B49D80", 0) for i in range(5)],
    # whiteboard
    R(60, 250, 360, 230, "#fff", 12, K), P("M100 300 h180 M100 340 h240 M100 380 h140", "none", 'stroke="#2F7DE1" stroke-width="7" stroke-linecap="round"'), R(60, 480, 360, 14, "#9AA5B1", 4, K),
    # wall calendar
    R(500, 250, 170, 200, "#fff", 10, K), R(500, 250, 170, 50, "#E0384B", 10, K), *[R(515 + (i % 4) * 38, 315 + (i // 4) * 38, 26, 26, "#E4F1FF", 4) for i in range(12)], C(620, 391, 16, "none", 'stroke="#E0384B" stroke-width="5"'),
    # clock
    C(800, 330, 70, "#fff", K), P("M800 330 v-45 M800 330 h35", "none", 'stroke="#04213F" stroke-width="7" stroke-linecap="round"'),
    # shelf with folders
    R(720, 480, 300, 14, "#B98258", 4, K), R(740, 400, 40, 80, "#2F7DE1", 4, K), R(785, 410, 40, 70, "#FFD23F", 4, K), R(830, 395, 40, 85, "#22A559", 4, K), R(875, 405, 40, 75, "#FF5CB8", 4, K),
    # desk
    R(40, 760, 1000, 40, "#8B5E3C", 10, K), R(70, 800, 40, 330, "#6E4A2F", 4, K), R(970, 800, 40, 330, "#6E4A2F", 4, K),
    # filing cabinet under the desk
    R(700, 800, 240, 330, "#9AA5B1", 10, K), R(720, 820, 200, 90, "#C7CDD6", 6, K), R(720, 925, 200, 90, "#C7CDD6", 6, K), R(720, 1030, 200, 90, "#C7CDD6", 6, K), *[R(790, 855 + i * 105, 60, 14, "#04213F", 6) for i in range(3)],
    # monitor
    R(360, 520, 340, 210, "#2B3A55", 14, K), R(375, 535, 310, 180, "#7AB6FF", 8), R(510, 730, 40, 30, "#6B7A90", 4, K),
    # desk lamp
    P("M120 760 h90 M165 760 l-30 -120 l80 -60", "none", 'stroke="#04213F" stroke-width="10" stroke-linecap="round"'), P("M195 560 l70 20 l-25 60 z", "#FFD23F", K),
    # mug
    R(250, 690, 60, 70, "#FF9A3C", 10, K), P("M310 705 q30 0 25 25 q-5 20 -25 15", "none", 'stroke="#04213F" stroke-width="7"'))
front = svg(
    # stapler
    R(760, 718, 130, 26, "#E0384B", 10, K), R(760, 744, 130, 14, "#04213F", 4),
    # sticky notes
    R(620, 640, 60, 60, "#FFE27A", 4, K), R(640, 600, 60, 60, "#FF9BCF", 4, K),
    # paper clips and scissors in a cup
    P("M930 680 h60 l-8 80 h-44 z", "#22A559", K), P("M945 680 l-10 -60 M975 680 l12 -55", "none", 'stroke="#9AA5B1" stroke-width="8" stroke-linecap="round"'),
    # mouse
    E(620, 745, 30, 18, "#C7CDD6", K), z=3)
LB = [("whiteboard", 240, 225, 240, 300), ("calendar", 585, 225, 585, 320), ("clock", 800, 225, 800, 300), ("folders", 880, 525, 850, 440),
      ("desk lamp", 160, 530, 220, 590), ("mug", 280, 650, 280, 715), ("monitor", 455, 650, 455, 600), ("sticky notes", 600, 570, 650, 640),
      ("mouse", 620, 800, 620, 745), ("stapler", 830, 690, 825, 728), ("pen holder", 1000, 590, 960, 700), ("filing cabinet", 820, 1170, 820, 1060)]
p18 = [page("#EAF4FF", top("SPOT THE WORDS 💼", "Office desk · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:300px;top:930px;z-index:2") + front + labels(LB)),
       wordslide("Office desk words", [("whiteboard", "/ˈwaɪtbɔːrd/"), ("calendar", "/ˈkælɪndər/"), ("clock", "/klɑːk/"), ("folders", "/ˈfoʊldərz/"), ("desk lamp", "/desk læmp/"), ("mug", "/mʌɡ/"),
                 ("monitor", "/ˈmɑːnɪtər/"), ("sticky notes", "/ˈstɪki noʊts/"), ("mouse", "/maʊs/"), ("stapler", "/ˈsteɪplər/"), ("pen holder", "/pen ˈhoʊldər/"), ("filing cabinet", "/ˈfaɪlɪŋ ˈkæbɪnət/")],
                 "💡 <b>calendar</b> stress is on CAL: KAL · in · der.<br>Fury was under the desk! 🦊")]

# ---- Tue 19/01 prepositions of place ----
t = "PREPOSITIONS OF PLACE"
p19 = [gpage("#FFF7E6", "📦 FURY AND THE BOX", t, "in · on · under · behind · next to", [
        ("📦", f"{S('Fury')} {V('is')} {A('in')} the box."), ("🔝", f"{S('The cat')} {V('is')} {A('on')} the box."), ("⬇️", f"{S('The ball')} {V('is')} {A('under')} the table."),
        ("🙈", f"{S('Leo')} {V('is')} {A('behind')} the door."), ("👫", f"{S('She')} {V('sits')} {A('next to')} me."), ("🔑", f"{S('My keys')} {V('are')} {A('on')} the shelf."), ("👟", f"{S('Your shoes')} {V('are')} {A('under')} the bed.")], "yay"),
       gpage("#EEF6FF", "🧭 MORE PLACES", t, "between · in front of · opposite · above", [
        ("🍞", f"{S('The bank')} {V('is')} {A('between')} the cafe and the bakery."), ("🚗", f"{S('The car')} {V('is')} {A('in front of')} the house."), ("🏫", f"{S('The school')} {V('is')} {A('opposite')} the park."),
        ("🖼️", f"{S('The picture')} {V('is')} {A('above')} the sofa."), ("🧸", f"{S('The toy')} {V('is')} {A('below')} the window."), ("🌳", f"{S('We')} {V('met')} {A('near')} the tree {Tm('yesterday')}."), ("🪑", f"{S('He')} {V('sat')} {A('between')} us {Tm('at lunch')}.")], "point"),
       gpage("#F0FFF4", "❓ QUESTIONS (?)", t, "Where is / Where are ... ?", [
        ("🔑", f"{A('Where')} {V('are')} {S('my keys')}?"), ("👉", f"{S('They')} {V('are')} {A('on')} the table."), ("🐱", f"{A('Is')} {S('the cat')} {A('under')} the bed?"),
        ("🚌", f"{A('Where')} {V('is')} {S('the bus stop')}?"), ("👉", f"{S('It')} {V('is')} {A('opposite')} the bank."), ("📚", f"{A('Are')} {S('the books')} {A('in')} the bag?"), ("☕", f"{A('Is')} {S('the cafe')} {A('next to')} the station?")], "think"),
       upage(t, "in /ɪn/ · on /ɑːn/ · under /ˈʌndər/ · between /bɪˈtwiːn/", [("1. in = inside something", f"The milk is {A('in')} the fridge."), ("2. on = touching the top", f"The phone is {A('on')} the desk."),
             ("3. between = in the middle of two things", f"I sit {A('between')} Fury and Leo."), ("4. in front of and behind are opposites", f"Fury is {A('in front of')} Leo. Leo is {A('behind')} Fury."), ("⚠️ next to, not near to", f"The shop is {A('next to')} my home. (not \"next my home\")")])]

# ---- Wed 20/01 what's inside the school bag ----
ITEMS = [("📓", "notebook", "/ˈnoʊtbʊk/"), ("✏️", "pencil", "/ˈpensl/"), ("🖊️", "pen", "/pen/"), ("📏", "ruler", "/ˈruːlər/"), ("🖌️", "paintbrush", "/ˈpeɪntbrʌʃ/"), ("✂️", "scissors", "/ˈsɪzərz/"),
         ("🖍️", "crayons", "/ˈkreɪɑːnz/"), ("📐", "set square", "/set skwer/"), ("📚", "textbook", "/ˈtekstbʊk/"), ("📎", "paper clip", "/ˈpeɪpər klɪp/"), ("🥪", "sandwich", "/ˈsænwɪtʃ/"), ("🧃", "juice box", "/dʒuːs bɑːks/")]
parts = [R(90, 240, 900, 1000, "#FF9BCF", 60, K), R(130, 300, 820, 900, "#FFF6FB", 36, K), P("M380 240 q160 -110 320 0", "none", 'stroke="#04213F" stroke-width="16" stroke-linecap="round"')]
for i, (e, w, ip) in enumerate(ITEMS):
    x, y = 270 + (i % 3) * 270, 400 + (i // 3) * 215
    parts += [em(x, y, e, 96), T(x, y + 66, w, 36), f'<text x="{x}" y="{y + 100}" font-size="27" font-family="Nunito" font-weight="700" text-anchor="middle" fill="#D93A96">{ip}</text>']
p20 = [page("#FFF4D6", top("WHAT'S INSIDE? 🎒", "Fury opens a school bag · 12 words") + svg(*parts) + fury("yay", 170, "right:10px;top:20px;z-index:8")),
       wordslide("School bag words", [(w, ip) for e, w, ip in ITEMS], "💡 <b>scissors</b>: the C is silent, SIZ · erz.<br>Which 3 are in your bag? ✍️")]

# ---- Thu 21/01 train station ----
base = svg(R(0, 190, 1080, 700, "#E4F1FF", 0), R(0, 890, 1080, 460, "#C9CFD8", 0), *[R(0, 960 + i * 80, 1080, 3, "#B7BEC9", 0) for i in range(5)],
    # roof beams
    P("M0 260 L540 200 L1080 260", "none", 'stroke="#6B7A90" stroke-width="14"'),
    # departure board
    R(330, 280, 420, 170, "#04213F", 12, K), *[R(350, 300 + i * 46, 380, 34, "#16305A", 6) for i in range(3)], *[R(360, 308 + i * 46, 120, 18, "#FFD23F", 3) for i in range(3)], *[R(600, 308 + i * 46, 110, 18, "#7CF0A6", 3) for i in range(3)],
    # station clock
    C(170, 340, 70, "#fff", K), P("M170 340 v-45 M170 340 h30", "none", 'stroke="#04213F" stroke-width="7" stroke-linecap="round"'),
    # map on the wall
    R(830, 290, 190, 160, "#fff", 10, K), P("M850 420 q40 -80 80 -30 t70 -60", "none", 'stroke="#E0384B" stroke-width="7"'), P("M850 330 h150", "none", 'stroke="#2F7DE1" stroke-width="7"'),
    # train
    R(0, 560, 760, 250, "#FF5CB8", 30, K), *[R(40 + i * 150, 600, 110, 90, "#BFE3F7", 10, K) for i in range(5)], R(0, 780, 760, 30, "#04213F", 6), C(120, 820, 26, "#04213F"), C(620, 820, 26, "#04213F"),
    # rail track
    R(0, 840, 1080, 16, "#6B7A90", 2), *[R(30 + i * 90, 832, 30, 30, "#7A4E33", 2) for i in range(12)],
    # platform edge
    R(0, 880, 1080, 22, "#FFD23F", 0, K),
    # ticket machine
    R(860, 560, 160, 320, "#2F7DE1", 14, K), R(880, 590, 120, 90, "#CDEBFF", 8, K), *[R(885 + (i % 3) * 40, 700 + (i // 3) * 36, 30, 26, "#fff", 4) for i in range(6)], R(900, 800, 80, 14, "#04213F", 6))
front = svg(
    # bench
    R(90, 1020, 340, 30, "#B98258", 8, K), R(90, 960, 340, 26, "#B98258", 8, K), R(110, 1050, 20, 90, "#6B7A90", 4), R(390, 1050, 20, 90, "#6B7A90", 4),
    # suitcase
    R(560, 990, 130, 170, "#22A559", 18, K), P("M595 990 v-40 h60 v40", "none", 'stroke="#04213F" stroke-width="8"'), C(580, 1170, 12, "#04213F"), C(670, 1170, 12, "#04213F"),
    # vending machine
    R(780, 960, 190, 300, "#E0384B", 14, K), R(800, 985, 120, 200, "#FFF3E0", 8, K), *[C(825 + (i % 3) * 35, 1020 + (i // 3) * 50, 12, ["#FFD23F", "#2F7DE1", "#22A559"][i % 3]) for i in range(9)], R(935, 1060, 20, 60, "#04213F", 6),
    # rubbish bin
    P("M470 1120 h70 l-8 110 h-54 z", "#6B7A90", K), z=3)
LB = [("station clock", 170, 245, 170, 310), ("departure board", 540, 255, 540, 330), ("map", 925, 265, 925, 330), ("train", 380, 520, 380, 600),
      ("window", 245, 720, 245, 650), ("rail track", 400, 905, 450, 848), ("platform", 980, 930, 1000, 890), ("ticket machine", 940, 525, 940, 630),
      ("bench", 260, 1180, 260, 1035), ("suitcase", 625, 1215, 625, 1080), ("vending machine", 875, 1300, 875, 1200), ("bin", 505, 1265, 505, 1175)]
p21 = [page("#E4F1FF", top("SPOT THE WORDS 🚉", "Train station · 12 words · Can you find Fury? 🦊") + base + fury("wave", 110, "left:250px;top:890px;z-index:2") + front + labels(LB)),
       wordslide("Train station words", [("station clock", "/ˈsteɪʃn klɑːk/"), ("departure board", "/dɪˈpɑːrtʃər bɔːrd/"), ("map", "/mæp/"), ("train", "/treɪn/"), ("window", "/ˈwɪndoʊ/"), ("rail track", "/reɪl træk/"),
                 ("platform", "/ˈplætfɔːrm/"), ("ticket machine", "/ˈtɪkɪt məˈʃiːn/"), ("bench", "/bentʃ/"), ("suitcase", "/ˈsuːtkeɪs/"), ("vending machine", "/ˈvendɪŋ məˈʃiːn/"), ("bin", "/bɪn/")],
                 "💡 <b>suitcase</b>: SOOT · kayss, not SWEET case.<br>Fury was behind the bench! 🦊")]

# ---- Fri 22/01 question words ----
t = "QUESTION WORDS"
p22 = [gpage("#FFF7E6", "❓ WH QUESTIONS", t, "Wh word + helper verb + subject + main verb", [
        ("🙋", f"{A('Who')} {V('is')} {S('your teacher')}?"), ("📦", f"{A('What')} {A('do')} {S('you')} {V('need')}?"), ("📍", f"{A('Where')} {A('does')} {S('she')} {V('live')}?"),
        ("🕗", f"{A('When')} {A('does')} {S('the class')} {V('start')}?"), ("🤔", f"{A('Why')} {A('are')} {S('you')} {V('laughing')} {Tm('now')}?"), ("🚌", f"{A('How')} {A('do')} {S('you')} {V('get')} to work?"), ("👕", f"{A('Which')} shirt {A('do')} {S('you')} {V('like')}?")], "think"),
       gpage("#EEF6FF", "🔢 HOW + ONE MORE WORD", t, "how much · how many · how long · how often · how old", [
        ("💵", f"{A('How much')} {A('is')} {S('this')}?"), ("🍎", f"{A('How many')} apples {A('do')} {S('you')} {V('want')}?"), ("⏳", f"{A('How long')} {A('does')} {S('it')} {V('take')}?"),
        ("📅", f"{A('How often')} {A('do')} {S('you')} {V('study')}?"), ("🎂", f"{A('How old')} {A('is')} {S('your sister')}?"), ("📏", f"{A('How far')} {A('is')} {S('the station')}?"), ("🕐", f"{A('What time')} {A('did')} {S('you')} {V('wake up')} {Tm('today')}?")], "point"),
       gpage("#F0FFF4", "✅ ASK AND ANSWER", t, "Answer the question word, not yes or no", [
        ("📍", f"{A('Where')} {A('do')} {S('you')} {V('work')}? · In a bank."), ("🕗", f"{A('When')} {A('is')} {S('the meeting')}? · {Tm('At ten')}."), ("🙋", f"{A('Who')} {V('called')}? · {S('Anna')} did."),
        ("🤔", f"{A('Why')} {A('are')} {S('you')} {V('late')}? · Because of traffic."), ("🚲", f"{A('How')} {A('do')} {S('you')} {V('get')} there? · By bike."), ("🍕", f"{A('What')} {A('did')} {S('you')} {V('eat')}? · Pizza."), ("⏳", f"{A('How long')} {A('did')} {S('it')} {V('take')}? · {Tm('Two hours')}.")], "yay"),
       upage(t, "who /huː/ · what /wʌt/ · where /wer/ · when /wen/ · why /waɪ/ · how /haʊ/", [("1. Who = person, What = thing", f"{A('Who')} is she? {A('What')} is that?"), ("2. Where = place, When = time", f"{A('Where')} is it? {A('When')} is it?"),
             ("3. Why = reason, answer with because", f"{A('Why')}? {A('Because')} I was tired."), ("4. How = the way", f"{A('How')} do you say this in English?"), ("⚠️ Keep the helper verb", f"Where {A('do')} you live? (not \"Where you live?\")")])]

# ---- Sat 23/01 say it like a native: on a video call (WORK) ----
N = [("🔇", "I think you're <b>on mute</b>.", "mute /mjuːt/ · your sound is off"), ("🖥️", "Can everyone <b>see my screen</b>?", "screen /skriːn/ · what is on your monitor"),
     ("🔗", "Could you <b>share the link</b> in the chat?", "link /lɪŋk/ · a web address you can click"), ("🤚", "Can I <b>jump in</b> here?", "jump in /dʒʌmp ɪn/ · speak in the middle, politely"),
     ("📝", "I'll <b>send a summary</b> after the call.", "summary /ˈsʌməri/ · a short list of the main points")]
p23 = [page("#EEF6FF", '<div class="k">🗣️ SAY IT LIKE A NATIVE</div><h2>On a video call</h2><div class="f">5 natural phrases for work</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">{g}</div><div class="why"><i>{w}</i></div></div>' for e, g, w in N)
            + '</div><div class="tip" style="top:1170px;width:650px">✍️ Which one do you use most at work? 👇</div>', fury("speak", 170, "right:30px;bottom:80px"))]

# ---- Sun 24/01 weekly recap ----
TEN = [("📅", "calendar", "/ˈkælɪndər/"), ("🖥️", "monitor", "/ˈmɑːnɪtər/"), ("📓", "notebook", "/ˈnoʊtbʊk/"), ("📏", "ruler", "/ˈruːlər/"), ("📚", "textbook", "/ˈtekstbʊk/"),
       ("🧳", "suitcase", "/ˈsuːtkeɪs/"), ("🚆", "train", "/treɪn/"), ("🪑", "bench", "/bentʃ/"), ("🎫", "ticket machine", "/ˈtɪkɪt məˈʃiːn/"), ("🔇", "on mute", "/ɑːn mjuːt/")]
p24 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h2>Name 10 words</h2><div class="f">All from this week. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span>{e}</div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px;width:960px">✍️ <b>Grammar</b><br>A. The cat is ______ the box. (in or between)<br>B. ______ do you live? (Where or When)</div>', fury("think", 170, "right:40px;bottom:80px")),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h2>Find the odd one</h2><div class="f">Which one is not in a school bag?</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in [("A", "📏"), ("B", "✏️"), ("C", "🧳"), ("D", "📓")]) + '</div>', fury("point", 190, "right:40px;bottom:90px")),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h2>Recap answers</h2><div class="gr" style="gap:12px 26px">'
            + "".join(f'<div class="w" style="padding:8px 18px">{i}. {w}<i>{p}</i></div>' for i, (e, w, p) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:900px">Grammar: <b>A. in · B. Where</b><br>Odd one out: <b>C, suitcase</b> /ˈsuːtkeɪs/ 🧳<br>You take it on a trip, not to school.</div>', fury("yay", 190, "right:30px;bottom:90px"))]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for name, pages in (("p18_office", p18), ("p19_prepplace", p19), ("p20_schoolbag", p20), ("p21_station", p21), ("p22_questions", p22), ("p23_videocall", p23), ("p24_recap", p24)):
        if only and name not in only: continue
        out = f"{OUT}/{name}"; os.makedirs(out, exist_ok=True)
        args = []
        for k, h in enumerate(pages, 1):
            open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
        subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
        for k in range(1, len(pages) + 1):
            Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
        print(name, len(pages), "slides")
