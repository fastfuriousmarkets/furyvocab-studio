import os, re, html, json
from scenes import S as SC

ROOT = "/home/claude/fv"
FONTS = ROOT + "/fonts"
P, C, N, D = "#FF5CB8", "#FFF3E6", "#04213F", "#D93A96"

def hl(s):
    s = html.escape(s)
    return re.sub(r"\*(.+?)\*", r'<span class="k">\1</span>', s)

CSS = """
@font-face{font-family:Nunito;src:url(FONTS/nunito-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Nunito;src:url(FONTS/nunito-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Nunito;src:url(FONTS/nunito-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Nunito;src:url(FONTS/nunito-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:Baloo;src:url(FONTS/baloo-2-latin-800-normal.woff2);font-weight:800}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:Wpx;height:Hpx;overflow:hidden}
body{background:radial-gradient(circle at 85% 8%,#FFD6EE 0,rgba(255,214,238,0) 38%),radial-gradient(circle at 5% 95%,#FFE2F2 0,rgba(255,226,242,0) 35%),#FFF3E6;
 font-family:Nunito,'Noto Color Emoji',sans-serif;color:#04213F;position:relative}
.top{position:absolute;top:TOPpx;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}
.brand{background:#FF5CB8;color:#fff;font-family:Baloo;font-size:36px;padding:6px 30px 2px;border-radius:40px;border:4px solid #04213F;box-shadow:5px 5px 0 #04213F}
.chip{background:#fff;border:3px solid #04213F;border-radius:30px;font-weight:800;font-size:28px;padding:8px 24px}
.foot{position:absolute;bottom:BOTpx;left:60px;right:60px;display:flex;justify-content:space-between;font-weight:800;font-size:28px;color:#04213F;opacity:.75}
.main{position:absolute;top:MTOPpx;bottom:MBOTpx;left:60px;right:60px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.k{color:#FF5CB8}
ff-fury{flex-shrink:0}
.bf .k{background:#fff;color:#D93A96;border-radius:14px;padding:0 10px}
.word{font-family:Baloo;font-size:128px;line-height:1;letter-spacing:-1px}
.ipa{font-size:50px;font-weight:700;color:#D93A96;margin-top:14px}
.def{font-size:38px;font-style:italic;font-weight:700;opacity:.72;margin-top:12px;max-width:900px}
.card{margin:34px 0;width:900px;height:500px;background:#fff;border:5px solid #04213F;border-radius:56px;box-shadow:10px 10px 0 #04213F;display:flex;align-items:center;justify-content:center;gap:10px;position:relative;overflow:hidden}
.card:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 30% 60%,#FFE6F4 0,#fff 60%)}
.prop{font-size:260px;line-height:1;position:relative;z-index:1}
.card ff-fury{position:relative;z-index:1}
.scene{display:block;width:900px;height:500px;flex-shrink:0}
.scene:before{display:none}
.ex{font-size:54px;font-weight:900;line-height:1.25;max-width:940px}
.hook{font-family:Baloo;font-size:112px;line-height:1.02}
.sub{font-size:46px;font-weight:800;margin-top:24px;opacity:.85}
.btn{display:inline-block;background:#FF5CB8;color:#fff;border:4px solid #04213F;box-shadow:6px 6px 0 #04213F;border-radius:40px;font-weight:900;font-size:40px;padding:16px 40px;margin-top:26px}
.row{display:flex;align-items:center;gap:22px;background:#fff;border:4px solid #04213F;border-radius:32px;padding:18px 26px;margin:10px 0;width:960px;text-align:left;box-shadow:6px 6px 0 #04213F}
.bad{font-size:42px;font-weight:800;color:#8a8f99;text-decoration:line-through;text-decoration-color:#E53935;text-decoration-thickness:6px}
.good{font-family:Baloo;font-size:120px;line-height:1;color:#04213F}
.bub{max-width:760px;font-size:46px;font-weight:800;line-height:1.25;padding:26px 34px;border:4px solid #04213F;border-radius:40px;box-shadow:6px 6px 0 #04213F;text-align:left}
.bf{background:#FF5CB8;color:#fff;border-bottom-left-radius:8px}
.bc{background:#fff;border-bottom-right-radius:8px}
.line{display:flex;align-items:flex-end;gap:16px;width:960px;margin:16px 0}
.av{font-size:96px;line-height:1}
.who{font-size:26px;font-weight:900;opacity:.6;margin-bottom:6px}
.opt{display:flex;gap:30px;margin-top:40px}
.o{width:460px;padding:30px 10px;white-space:nowrap;border:5px solid #04213F;border-radius:40px;box-shadow:8px 8px 0 #04213F;font-family:Baloo;font-size:58px}
.oa{background:#04213F;color:#fff}.ob{background:#FF5CB8;color:#fff}
.q{font-size:76px;font-weight:900;line-height:1.2;max-width:960px}
.blank{display:inline-block;width:200px;border-bottom:8px solid #FF5CB8}
"""

def page(body, w=1080, h=1440, chip="", num="", video=False):
    top = 120 if video else 54
    bot = 380 if video else 50
    css = (CSS.replace("FONTS", "file://" + FONTS).replace("Wpx", f"{w}px").replace("Hpx", f"{h}px")
           .replace("MTOPpx", f"{top+110}px").replace("MBOTpx", f"{bot+60}px")
           .replace("TOPpx", f"{top}px").replace("BOTpx", f"{bot}px"))
    foot = "" if video else f'<div class="foot"><span>@furyvocab</span><span>{num}</span></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style>
<script src="file://{ROOT}/fury.js"></script></head><body>
<div class="top"><div class="brand">FuryVocab</div>{f'<div class="chip">{chip}</div>' if chip else ''}</div>
<div class="main">{body}</div>{foot}</body></html>"""

def fury(pose, size, say=""):
    return f'<ff-fury pose="{pose}" size="{size}"{f" say={json.dumps(say)}" if say else ""}></ff-fury>'

# ---------- slide builders ----------
def s_hook(title, sub, pose, props="", size=420):
    return f'<div class="hook">{hl(title)}</div><div class="sub">{hl(sub)}</div><div style="margin-top:40px;display:flex;align-items:flex-end;gap:10px"><span class="prop" style="font-size:200px">{props}</span>{fury(pose,size)}</div>'

def s_word(word, ipa, d, prop, pose, ex):
    return (f'<div class="word">{html.escape(word)}</div><div class="ipa">{ipa}</div><div class="def">{html.escape(d)}</div>'
            + (SC.get(word) or f'<div class="card"><span class="prop">{prop}</span>{fury(pose,360)}</div>') + f'<div class="ex">{hl(ex)}</div>')

def s_swap(bad, good, ipa, d, prop, pose, ex):
    return (f'<div style="display:flex;align-items:center;gap:20px"><span style="font-size:60px">❌</span><span class="bad">{html.escape(bad)}</span></div>'
            f'<div style="display:flex;align-items:center;gap:20px;margin-top:14px"><span style="font-size:70px">✅</span><span class="good">{html.escape(good)}</span></div>'
            f'<div class="ipa">{ipa}</div><div class="def">{html.escape(d)}</div>'
            f'<div style="zoom:.88;margin:30px 0">{SC[good]}</div><div class="ex">{hl(ex)}</div>')

def s_dialog(lines, title="", compact=False):
    fs, fz, av = (38, 120, 76) if compact else (54, 230, 120)
    out = f'<div class="hook" style="font-size:70px;margin-bottom:24px">{hl(title)}</div>' if title else ""
    for who, txt in lines:
        if who == "Fury":
            out += f'<div class="line" style="margin:{8 if compact else 22}px 0">{fury("speak",fz)}<div><div class="who" style="text-align:left">FURY</div><div class="bub bf" style="font-size:{fs}px;padding:{16 if compact else 28}px 30px">{hl(txt)}</div></div></div>'
        else:
            out += f'<div class="line" style="justify-content:flex-end;margin:{8 if compact else 22}px 0"><div><div class="who" style="text-align:right">{who.upper()}</div><div class="bub bc" style="font-size:{fs}px;padding:{16 if compact else 28}px 30px">{hl(txt)}</div></div><span class="av" style="font-size:{av}px">🧑🏻</span></div>'
    if "Caf" in title:
        out += '<div style="font-size:150px;margin-top:40px;letter-spacing:30px">☕🥐🧁</div>'
    return out

def s_rows(title, rows, pose="point"):
    out = f'<div class="hook" style="font-size:80px;margin-bottom:26px">{hl(title)}</div>'
    for a, b, c in rows:
        out += (f'<div class="row"><div style="flex:1"><div style="font-family:Baloo;font-size:54px;line-height:1.05">{hl(a)}</div>'
                f'<div style="font-size:32px;font-weight:700;color:#D93A96">{b}</div></div><div style="width:360px;font-size:32px;font-weight:800;opacity:.8">{hl(c)}</div></div>')
    return out

def s_text(title, lines, pose, size=360):
    body = "".join(f'<div class="ex" style="font-size:52px;margin:14px 0">{hl(l)}</div>' for l in lines)
    return f'<div class="hook" style="font-size:88px;margin-bottom:30px">{hl(title)}</div>{body}<div style="margin-top:30px">{fury(pose,size)}</div>'

def s_quiz(n, q, a, b):
    q = hl(q).replace("___", '<span class="blank"></span>')
    return (f'<div class="chip" style="font-size:34px;margin-bottom:40px">QUESTION {n}/4</div><div class="q">{q}</div>'
            f'<div class="opt"><div class="o oa">A. {a}</div><div class="o ob">B. {b}</div></div>'
            f'<div style="margin-top:60px">{fury("think",300)}</div>')

def s_cta(line1="Save this 📌", pose="wave"):
    return (f'{fury(pose,420)}<div class="hook" style="margin-top:20px">{hl(line1)}</div>'
            f'<div class="sub">Hear every word with real American audio<br>and practice free</div>'
            f'<div class="btn">english.fastfuriousmarkets.com</div><div class="sub" style="font-size:38px">👆 link in bio</div>')

# ---------- day data ----------
DAYS = {}

DAYS["d1_mon_airport"] = ("At the Airport ✈️", [
    s_hook("At the *airport*", "How many can you name? ✈️", "wave", "🧳"),
    s_word("passport", "/ˈpæspɔːrt/", "an official document for travel abroad", "🛂", "point", "Can I see your *passport*, please?"),
    s_word("boarding pass", "/ˈbɔːrdɪŋ pæs/", "the ticket that lets you get on the plane", "🎫", "yay", "Here is my *boarding pass*."),
    s_word("gate", "/ɡeɪt/", "the place where you get on your plane", "🚪", "point", "Our flight leaves from *gate* 12."),
    s_word("suitcase", "/ˈsuːtkeɪs/", "a big travel bag with a handle", "🧳", "oops", "My *suitcase* is too heavy!"),
    s_word("security check", "/sɪˈkjʊrəti tʃek/", "where they scan you and your bags", "🛃", "warn", "We need to go through the *security check*."),
    s_word("delayed", "/dɪˈleɪd/", "later than planned", "⏰", "oops", "Our flight is *delayed* by two hours."),
    s_word("departure", "/dɪˈpɑːrtʃər/", "the time a flight leaves", "🛫", "point", "Check the *departure* board."),
    s_word("baggage claim", "/ˈbæɡɪdʒ kleɪm/", "where you pick up your bags after a flight", "🛄", "wave", "Let's meet at *baggage claim*."),
    None,
    s_cta(),
])
# slide 10 mini quiz
DAYS["d1_mon_airport"][1][9] = (f'<div class="chip" style="font-size:34px;margin-bottom:40px">QUICK QUIZ</div>'
    f'<div class="q">Your flight is <span class="blank"></span><br>by two hours.</div>'
    f'<div class="sub" style="margin-top:40px">🤔 Answer in the comments!</div><div style="margin-top:40px">{fury("think",340)}</div>')

DAYS["d2_tue_native"] = ("Speak Like a Native", [
    s_hook("Stop saying *VERY*", "❌ very tired   ✅ exhausted", "warn", ""),
    s_swap("very tired", "exhausted", "/ɪɡˈzɔːstɪd/", "extremely tired", "😮‍💨", "oops", "I'm *exhausted* after that meeting."),
    s_swap("very hungry", "starving", "/ˈstɑːrvɪŋ/", "extremely hungry", "🍔", "oops", "I'm *starving*. Let's eat!"),
    s_swap("very happy", "thrilled", "/θrɪld/", "extremely happy and excited", "🎉", "yay", "I'm *thrilled* with the result."),
    s_swap("very good", "excellent", "/ˈeksələnt/", "extremely good", "🏆", "yay", "*Excellent* work, team!"),
    s_swap("very big", "huge", "/hjuːdʒ/", "extremely big", "🐘", "point", "That's a *huge* opportunity."),
    s_swap("very important", "crucial", "/ˈkruːʃəl/", "extremely important", "🔑", "warn", "Timing is *crucial* in a negotiation."),
    s_swap("very busy", "swamped", "/swɑːmpt/", "having too much work", "📚", "oops", "Sorry, I'm *swamped* today."),
    s_text("Your turn ✍️", ["The test was *VERY HARD*.", "Say it better in the comments! 👇"], "think"),
    s_cta(),
])

DAYS["d4_thu_cafe"] = ("Fury's Café ☕", [
    s_hook("Ordering *coffee* in English", "6 lines that sound natural ☕", "speak", "☕"),
    s_dialog([("Fury", "Hi! What can I get for you?"), ("Customer", "Can I get a *medium* latte, please?")], "Fury's Café ☕"),
    s_dialog([("Fury", "Sure. *For here* or *to go*?"), ("Customer", "To go, please.")], "Fury's Café ☕"),
    s_dialog([("Fury", "Anything else?"), ("Customer", "No, *that's all*. Thanks!")], "Fury's Café ☕"),
    s_rows("Key *phrases* 🔑", [
        ("Can I get...?", "/kən aɪ ɡet/", "a polite way to ask for something"),
        ("medium", "/ˈmiːdiəm/", "middle size"),
        ("for here", "/fɚ hɪr/", "you eat or drink in the café"),
        ("to go", "/tə ɡoʊ/", "you take it with you"),
        ("that's all", "/ðæts ɔːl/", "nothing more, thank you"),
    ]),
    s_text("Sound more *polite* 💡", ["❌ I want a coffee.", "✅ Can I get a *coffee*, please?", "Same meaning, much more polite."], "think", 300),
    s_text("Your turn ☕", ["The barista asks:", "*For here or to go?*", "What do YOU say? 👇"], "speak", 320),
    s_cta(),
])

DAYS["d5_fri_quiz"] = ("Fury Quiz 🧠", [
    s_hook("4 word pairs that *confuse* everyone 🤯", "Can you get 4/4?", "think", ""),
    s_quiz(1, "Can I ___ your pen?", "borrow", "lend"),
    s_quiz(2, "The news will ___ the price.", "affect", "effect"),
    s_quiz(3, "Please ___ me the truth.", "say", "tell"),
    s_quiz(4, "I'm ___ in your offer.", "interesting", "interested"),
    s_rows("Answers: *A A B B* ✅", [
        ("borrow · lend", "/ˈbɑːroʊ/ · /lend/", "You borrow FROM someone. You lend TO someone."),
        ("affect · effect", "/əˈfekt/ · /ɪˈfekt/", "Affect is the action. Effect is the result."),
        ("say · tell", "/seɪ/ · /tel/", "Tell a person. Say something."),
        ("interesting · interested", "/ˈɪntrəstɪŋ/ · /ˈɪntrəstɪd/", "The offer is interesting. I am interested."),
    ]),
    (f'{fury("yay",420)}<div class="hook" style="margin-top:20px">{hl("Got *4/4*? 🎉")}</div>'
     f'<div class="sub">Level up with daily quizzes<br>and real American audio</div>'
     f'<div class="btn">english.fastfuriousmarkets.com</div><div class="sub" style="font-size:38px">👆 link in bio</div>'),
])

def s_phrase(tag, sent, key, ipa, d, prop, pose):
    return (f'<div class="chip" style="font-size:34px;background:#04213F;color:#fff">{tag}</div>'
            f'<div class="ex" style="font-size:78px;margin-top:40px">{hl(sent)}</div>'
            f'<div class="ipa" style="margin-top:26px">{key} {ipa}</div><div class="def">{html.escape(d)}</div>'
            f'<div style="zoom:.92;margin-top:30px">{SC[re.search(r"[*](.+?)[*]", sent).group(1)]}</div>')

DAYS["d6_sat_work"] = ("Work English 💼", [
    s_hook("Sound *confident* in your next meeting", "7 phrases 💼", "point", "💼"),
    s_phrase("FINDING A DEAL", "Can we *meet halfway*?", "halfway", "/ˌhæfˈweɪ/", "both sides give a little", "🤝", "point"),
    s_phrase("BUYING TIME", "Let me *get back to you*.", "get back", "/ɡet bæk/", "I will answer you later", "⏳", "think"),
    s_phrase("AGREEING", "That *works* for me.", "works", "/wɝːks/", "that is OK for me", "👍", "yay"),
    s_phrase("ASKING FOR DATES", "What's your *timeline*?", "timeline", "/ˈtaɪmlaɪn/", "the plan of dates for a project", "📅", "think"),
    s_phrase("PROTECTING YOURSELF", "Let's put that *in writing*.", "writing", "/ˈraɪɾɪŋ/", "write it down in a document", "📝", "warn"),
    s_phrase("DISAGREEING POLITELY", "I see your *point*, but...", "point", "/pɔɪnt/", "your idea or opinion", "💭", "listen"),
    s_phrase("TALKING PRICE", "Is there any *flexibility* on the price?", "flexibility", "/ˌfleksəˈbɪləti/", "room to change", "🏷️", "point"),
    s_dialog([("Partner", "Our price is $5,000."), ("Fury", "I see your point, but is there any *flexibility*?"),
              ("Partner", "We could do $4,500."), ("Fury", "Can we *meet halfway* at $4,750?"),
              ("Partner", "*That works* for me."), ("Fury", "Great. Let's put that *in writing*.")], "Let's *practice* 🤝", compact=True),
    (f'{fury("wave",400)}<div class="hook" style="margin-top:20px">{hl("Save this for your next *meeting* 📌")}</div>'
     f'<div class="sub">More work English packs: interviews,<br>meetings, marketing and data</div>'
     f'<div class="btn">english.fastfuriousmarkets.com</div><div class="sub" style="font-size:38px">👆 link in bio</div>'),
])

def build_carousels():
    jobs = []
    for day, (chip, slides) in DAYS.items():
        d = f"{ROOT}/out/{day}"; os.makedirs(d, exist_ok=True); os.makedirs(f"{ROOT}/html/{day}", exist_ok=True)
        n = len(slides)
        for i, body in enumerate(slides, 1):
            hp = f"{ROOT}/html/{day}/{i:02d}.html"
            # dialogue slides with 6 lines need smaller bubbles
            open(hp, "w").write(page(body, chip=chip, num=f"{i}/{n}"))
            jobs += [hp, f"{d}/{day}_{i:02d}.png"]
    return jobs




# ---------- video scenes ----------
def v_word(n, wrong, word, ipa, parts, meaning, ex):
    return (f'<div class="chip" style="font-size:38px;background:#04213F;color:#fff">WORD {n}/5</div>'
            f'<div style="display:flex;align-items:center;gap:18px;margin-top:50px"><span style="font-size:64px">❌</span><span class="bad" style="font-size:60px">{wrong}</span></div>'
            f'<div style="display:flex;align-items:center;gap:18px;margin-top:20px"><span style="font-size:80px">✅</span><span class="good" style="font-size:140px">{word}</span></div>'
            f'<div class="ipa" style="font-size:64px">{ipa}</div><div class="sub" style="font-size:52px;color:#D93A96">{parts}</div>'
            f'<div class="def" style="font-size:44px">{meaning}</div>'
            f'<div style="margin-top:20px">{SC[word]}</div><div class="ex" style="font-size:58px;margin-top:10px">{hl(ex)}</div>')

T4 = [
  s_hook("5 words almost everyone says *wrong* 😳", "Can you say them right?", "oops", "", 520),
  v_word(1, "com · for · ta · ble", "comfortable", "/ˈkʌmftərbəl/", "3 parts: COMF · ter · bul", "relaxed, with no pain", "Are you *comfortable* with this price?"),
  v_word(2, "ve · ge · ta · ble", "vegetable", "/ˈvedʒtəbəl/", "3 parts: VEJ · tuh · bul", "a plant you eat, like a carrot", "I eat a *vegetable* with every meal."),
  v_word(3, "Wed · nes · day", "Wednesday", "/ˈwenzdeɪ/", "the first D is silent: WENZ · day", "the day after Tuesday", "Let's meet on *Wednesday*."),
  v_word(4, "cho · co · late", "chocolate", "/ˈtʃɔːklət/", "2 parts: CHOK · lit", "a sweet brown food", "Dark *chocolate*, please."),
  v_word(5, "in · ter · es · ting", "interesting", "/ˈɪntrəstɪŋ/", "3 parts: IN · trus · ting", "makes you want to know more", "That's an *interesting* offer."),
  (f'{fury("speak",520)}<div class="hook" style="margin-top:30px">How many did you get <span class="k">right</span>? 👇</div>'
   f'<div class="sub" style="font-size:52px">Practice every English sound<br>with IPA and real audio</div>'
   f'<div class="btn" style="font-size:44px">english.fastfuriousmarkets.com</div><div class="sub">👆 link in bio</div>'),
]

def v_clue(n, clue, word=None, ipa="", emoji="", key=None):
    if word:
        mid = f'<div class="good" style="font-size:170px;color:#FF5CB8;margin-top:30px">{word}</div><div class="ipa" style="font-size:64px">{ipa}</div>'
        pose = "yay"
    else:
        mid = '<div class="good" style="font-size:170px;margin-top:30px;line-height:1">?</div><div class="ipa" style="font-size:64px">&nbsp;</div>'
        pose = "think"
    return (f'<div class="chip" style="font-size:38px;background:#04213F;color:#fff">WORD {n}/6</div>'
            f'<div class="q" style="font-size:66px;margin-top:30px">{hl(clue)}</div>{mid}' + (f'<div style="margin-top:20px">{SC[key]}</div>' if word else
            f'<div style="margin-top:20px;position:relative"><div style="filter:blur(16px);opacity:.8">{SC[key]}</div>'
            f'<div style="position:absolute;left:300px;top:40px">{fury("think",380)}</div></div>'))

CNI = [
  ("When your flight leaves later than planned", "delayed", "/dɪˈleɪd/", "✈️"),
  ("very, very tired", "exhausted", "/ɪɡˈzɔːstɪd/", "😮‍💨"),
  ("a day where the D is silent", "Wednesday", "/ˈwenzdeɪ/", "📅"),
  ("not for here, but...", "to go", "/tə ɡoʊ/", "☕"),
  ("I give you my pen for a while", "lend", "/lend/", "🖊️"),
  ("both sides give a little", "meet halfway", "/miːt ˌhæfˈweɪ/", "🤝"),
]
CN = [s_hook("6 words in *1 minute* ⏱️", "Can you beat Fury?", "wave", "", 520)]
for i,(c,w,ipa,e) in enumerate(CNI,1):
    CN += [v_clue(i,c,emoji=e,key=w), v_clue(i,c,w,ipa,e,key=w)]
CN.append(f'{fury("yay",520)}<div class="hook" style="margin-top:30px">Score <span class="k">/6</span> in the comments 👇</div>'
   f'<div class="sub" style="font-size:52px">New words every day.<br>Follow FuryVocab!</div>'
   f'<div class="btn" style="font-size:44px">english.fastfuriousmarkets.com</div><div class="sub">👆 link in bio</div>')

def build_videos():
    jobs=[]
    for name, scenes, chip in (("d3_wed_pronunciation", T4, "Pronunciation 🎧"), ("d7_sun_recap", CN, "Weekly Recap ⏱️")):
        os.makedirs(f"{ROOT}/html/{name}", exist_ok=True); os.makedirs(f"{ROOT}/frames/{name}", exist_ok=True)
        for i,b in enumerate(scenes,1):
            hp=f"{ROOT}/html/{name}/{i:02d}.html"; open(hp,"w").write(page(b,1080,1920,chip=chip,video=True))
            jobs += [hp, f"{ROOT}/frames/{name}/{i:02d}.png"]
    return jobs

if __name__ == "__main__":
    import sys
    print(" ".join(build_videos() if sys.argv[1:]==["v"] else build_carousels()))
