import os, sys, html
import gen
from gen import page, fury, hl, s_word, s_hook, s_quiz, s_cta, s_text, ROOT
from scenes import S as S1
from scenes2 import S2
SC = {**S1, **S2}
gen.SC.update(SC)

def zoomed(key, z=.9, mt=24):
    return f'<div style="zoom:{z};margin-top:{mt}px">{SC[key]}</div>'

def s_vs(tag, ltag, ltxt, rtag, rtxt, key, ipa, mean, mode="rude", sc=None):
    if mode == "rude":
        top = (f'<div style="width:960px;background:#FFE3E3;border:5px solid {gen.N};border-radius:36px;padding:22px 26px;display:flex;align-items:center;gap:18px;box-shadow:6px 6px 0 {gen.N}">'
               f'{fury("warn",190)}<div style="text-align:left"><div style="font-weight:900;font-size:30px;color:#E53935">❌ {ltag}</div><div style="font-size:52px;font-weight:900;line-height:1.15">{hl(ltxt)}</div></div></div>')
        bot = (f'<div style="width:960px;background:#E2F7EA;border:5px solid {gen.N};border-radius:36px;padding:22px 26px;display:flex;align-items:center;gap:18px;margin-top:26px;box-shadow:6px 6px 0 {gen.N}">'
               f'{fury("yay",190)}<div style="text-align:left"><div style="font-weight:900;font-size:30px;color:#1BAA5C">✅ {rtag}</div><div style="font-size:52px;font-weight:900;line-height:1.15">{hl(rtxt)}</div></div></div>')
    else:
        top = (f'<div style="width:960px;background:#fff;border:5px solid {gen.N};border-radius:36px;padding:22px 26px;display:flex;align-items:center;gap:18px;box-shadow:6px 6px 0 {gen.N}">'
               f'<span style="font-size:130px;line-height:1">🧑🏻</span><div style="text-align:left"><div style="font-weight:900;font-size:30px;opacity:.6">💬 {ltag}</div><div style="font-size:56px;font-weight:900;line-height:1.15">{hl(ltxt)}</div></div></div>')
        bot = (f'<div style="width:960px;background:{gen.P};color:#fff;border:5px solid {gen.N};border-radius:36px;padding:22px 26px;display:flex;align-items:center;gap:18px;margin-top:26px;box-shadow:6px 6px 0 {gen.N}">'
               f'<div style="background:#fff;border-radius:50%;padding:6px">{fury("speak",170)}</div><div style="text-align:left"><div style="font-weight:900;font-size:30px;opacity:.9">✅ {rtag}</div><div style="font-size:56px;font-weight:900;line-height:1.15">{html.escape(rtxt)}</div></div></div>')
    return (f'<div class="chip" style="font-size:34px;background:{gen.N};color:#fff;margin-bottom:34px">{tag}</div>{top}{bot}'
            f'<div class="ipa" style="margin-top:26px;font-size:46px">{key} {ipa}</div><div class="def" style="font-size:36px">{html.escape(mean)}</div>' + (zoomed(sc,.62,22) if sc else ''))

def s_sheet(title, h1, h2, rows):
    r = "".join(f'<tr><td style="padding:16px 18px;border-top:3px solid #04213F22;color:#8a8f99;font-weight:800">{html.escape(a)}</td>'
                f'<td style="padding:16px 18px;border-top:3px solid #04213F22;font-weight:900">{html.escape(b)}</td></tr>' for a, b in rows)
    return (f'<div class="hook" style="font-size:80px;margin-bottom:26px">{hl(title)}</div>'
            f'<table style="width:960px;background:#fff;border:5px solid {gen.N};border-radius:30px;border-collapse:separate;border-spacing:0;font-size:38px;text-align:left;box-shadow:8px 8px 0 {gen.N};overflow:hidden">'
            f'<tr><th style="padding:18px;background:#04213F;color:#fff;font-family:Baloo;font-size:40px;border-radius:24px 0 0 0">{h1}</th><th style="padding:18px;background:{gen.P};color:#fff;font-family:Baloo;font-size:40px;border-radius:0 24px 0 0">{h2}</th></tr>{r}</table>'
            f'<div style="margin-top:30px">{fury("point",240)}</div>')

def s_pv(n, normal, phrasal, ipa, mean, key, ex):
    return (f'<div class="chip" style="font-size:34px;background:{gen.N};color:#fff">VERB {n}/6</div>'
            f'<div style="display:flex;align-items:center;gap:26px;margin-top:30px"><span class="bad" style="font-size:60px;text-decoration:none;color:#8a8f99">{normal}</span><span style="font-size:60px">➜</span><span class="good" style="font-size:110px;color:{gen.P}">{phrasal}</span></div>'
            f'<div class="ipa">{ipa}</div><div class="def">{html.escape(mean)}</div>{zoomed(key,.92)}<div class="ex" style="margin-top:20px">{hl(ex)}</div>')

def s_quizsc(n, q, a, b, key):
    return (f'<div class="chip" style="font-size:34px;margin-bottom:20px">QUESTION {n}/4</div><div class="q" style="font-size:64px">{hl(q)}</div>'
            f'<div style="display:flex;flex-direction:column;gap:18px;margin-top:30px">'
            f'<div class="o oa" style="width:900px;font-size:44px;white-space:normal;text-align:left;padding:22px 34px">A. {a}</div>'
            f'<div class="o ob" style="width:900px;font-size:44px;white-space:normal;text-align:left;padding:22px 34px">B. {b}</div></div>'
            f'{zoomed(key,.8,30)}')

CTA_STD = s_cta()
DAYS = {}
DAYS["w2_d1_mon_plane"] = ("On the Plane ✈️", [
    s_hook("On the *plane* ✈️", "8 words you need", "wave", "💺"),
    s_word("aisle seat", "/aɪl siːt/", "the seat next to the walkway (the s is silent!)", "", "", "Can I have an *aisle seat*, please?"),
    s_word("window seat", "/ˈwɪndoʊ siːt/", "the seat next to the window", "", "", "I love the *window seat*."),
    s_word("seatbelt", "/ˈsiːtbelt/", "the belt that keeps you safe in your seat", "", "", "Please fasten your *seatbelt*."),
    s_word("overhead bin", "/ˌoʊvɚˈhed bɪn/", "the space above your seat for bags", "", "", "Put your bag in the *overhead bin*."),
    s_word("flight attendant", "/flaɪt əˈtendənt/", "the person who takes care of you on a plane", "", "", "The *flight attendant* brought me water."),
    s_word("turbulence", "/ˈtɝːbjələns/", "when the plane shakes in the air", "", "", "Don't worry, it's just *turbulence*."),
    s_word("tray table", "/treɪ ˈteɪbəl/", "the small table on the seat in front", "", "", "Please put your *tray table* up."),
    s_word("recline", "/rɪˈklaɪn/", "to move your seat back", "", "", "Would you mind if I *recline* my seat?"),
    (f'<div class="chip" style="font-size:34px;margin-bottom:40px">QUICK QUIZ</div><div class="q">Please fasten<br>your <span class="blank"></span></div>'
     f'<div class="sub" style="margin-top:40px">🤔 Answer in the comments!</div><div style="margin-top:40px">{fury("think",340)}</div>'),
    CTA_STD,
])

SCR = ["v_menu","v_again","v_refund","v_meeting","v_hurry","v_either"]
SCT = ["v_friend","v_thanks","v_late","v_smalltalk","v_help","v_bye"]
RUDE = [("AT A RESTAURANT 🍽️", "Give me the menu.", "Could I see the *menu*, please?", "could", "/kʊd/", "a polite way to ask"),
        ("YOU DIDN'T HEAR 👂", "What?", "Sorry, could you say that *again*?", "again", "/əˈɡen/", "one more time"),
        ("RETURNING ITEMS 📦", "I want a refund.", "I'd like a *refund*, please.", "refund", "/ˈriːfʌnd/", "money given back to you"),
        ("IN A MEETING 💼", "You're wrong.", "I see it *differently*.", "differently", "/ˈdɪfrəntli/", "in another way"),
        ("NO TIME LEFT ⏰", "Hurry up!", "Could we *speed* things *up* a bit?", "speed up", "/spiːd ʌp/", "to go faster"),
        ("CHOOSING 🤷", "I don't care.", "*Either way* works for me.", "either way", "/ˈiːðɚ weɪ/", "both options are OK")]
DAYS["w2_d2_tue_polite"] = ("Polite English 🙏", [
    (f'<div class="hook">Rude English ❌<br>vs <span class="k">Polite</span> ✅</div><div style="display:flex;gap:40px;margin-top:50px">{fury("warn",340)}{fury("yay",340)}</div>'),
    *[s_vs(t, "RUDE", r, "POLITE", p, k, i, m, sc=SCR[j]) for j, (t, r, p, k, i, m) in enumerate(RUDE)],
    s_sheet("Save this *cheat sheet* 📌", "❌ Rude", "✅ Polite", [(r, p.replace("*", "")) for _, r, p, *_ in RUDE]),
    s_text("Make it *polite* ✍️", ["\"Send me the file.\"", "Your answer in the comments 👇"], "think"),
    CTA_STD,
])

REPLY = [("MEETING A FRIEND 👋", "How's it going?", "Not bad, you?", "not bad", "/nɑːt bæd/", "pretty good"),
         ("SOMEONE THANKS YOU 🙏", "Thank you so much!", "Anytime!", "anytime", "/ˈenitaɪm/", "happy to help, any time"),
         ("SOMEONE IS LATE ⏰", "Sorry I'm late.", "No worries.", "no worries", "/noʊ ˈwɝːiz/", "it's OK, don't worry"),
         ("SMALL TALK 🤝", "What do you do?", "I work in marketing.", "marketing", "/ˈmɑːrkɪɾɪŋ/", "the job of selling and promoting"),
         ("ASKING FOR HELP 🙋", "Can you help me?", "Sure, what do you need?", "sure", "/ʃʊr/", "yes, of course"),
         ("SAYING GOODBYE 📱", "Let's keep in touch.", "Definitely!", "definitely", "/ˈdefənətli/", "100% yes")]
DAYS["w2_d4_thu_reply"] = ("Say vs Reply 💬", [
    (f'<div class="hook">They say... 💬<br>You <span class="k">reply</span> like a native ✅</div><div style="margin-top:50px">{fury("speak",420)}</div>'),
    *[s_vs(t, "THEY SAY", s, "YOU REPLY", r, k, i, m, "reply", sc=SCT[j]) for j, (t, s, r, k, i, m) in enumerate(REPLY)],
    s_sheet("Save this *cheat sheet* 📌", "💬 They say", "✅ You reply", [(s, r) for _, s, r, *_ in REPLY]),
    s_text("Your turn 💬", ["They say:", "*\"Thanks for your help!\"*", "What do YOU reply? 👇"], "speak", 320),
    CTA_STD,
])

def s_ans(rows):
    out = '<div class="hook" style="font-size:76px;margin-bottom:24px">Answers: <span class="k">A B A A</span> ✅</div>'
    for w, ipa, m, ex in rows:
        out += (f'<div class="row"><div style="flex:1"><div style="font-family:Baloo;font-size:52px;line-height:1.05">{w}</div>'
                f'<div style="font-size:30px;font-weight:700;color:{gen.D}">{ipa}</div><div style="font-size:30px;font-weight:800;opacity:.8">{m}</div></div>'
                f'<div style="width:420px;font-size:30px;font-weight:800">{hl(ex)}</div></div>')
    return out

DAYS["w2_d5_fri_quiz"] = ("Work Quiz 💼", [
    s_hook("Work English *quiz* 💼", "Can you get 4/4?", "think", ""),
    s_quizsc(1, "What does *\"deadline\"* mean?", "the last time to finish a task", "the first meeting of a project", "deadline"),
    s_quizsc(2, "*\"Let's postpone the meeting\"* means...", "cancel it forever", "move it to a later time", "postpone"),
    s_quizsc(3, "Who is your *\"colleague\"*?", "a person you work with", "the owner of the company", "colleague"),
    s_quizsc(4, "*\"I'll follow up tomorrow\"* means...", "I will contact you again", "I will stop working on it", "follow up"),
    s_ans([("deadline", "/ˈdedlaɪn/", "the last time to finish", "Can we extend the *deadline*?"),
           ("postpone", "/poʊstˈpoʊn/", "move to a later time", "We need to *postpone* the signing."),
           ("colleague", "/ˈkɑːliːɡ/", "a person you work with", "Let me check with my *colleague*."),
           ("follow up", "/ˈfɑːloʊ ʌp/", "contact again later", "I'll *follow up* tomorrow.")]),
    (f'{fury("yay",420)}<div class="hook" style="margin-top:20px">{hl("Got *4/4*? 🎉")}</div>'
     f'<div class="sub">More work English packs<br>with real American audio</div>'
     f'<div class="btn">english.fastfuriousmarkets.com</div><div class="sub" style="font-size:38px">👆 link in bio</div>'),
])

PV = [("postpone", "put off", "/pʊt ɔːf/", "to move to a later time", "We had to *put off* the launch."),
      ("cancel", "call off", "/kɔːl ɔːf/", "to stop a plan", "They *called off* the meeting."),
      ("continue", "carry on", "/ˈkæri ɑːn/", "to keep going", "Let's *carry on* after the break."),
      ("investigate", "look into", "/lʊk ˈɪntuː/", "to check something carefully", "I'll *look into* it today."),
      ("tolerate", "put up with", "/pʊt ʌp wɪð/", "to accept something you don't like", "I can't *put up with* this noise."),
      ("arrive", "show up", "/ʃoʊ ʌp/", "to arrive, often late or unexpected", "He *showed up* late again.")]
DAYS["w2_d6_sat_phrasal"] = ("Work English 💼", [
    (f'<div class="hook">Normal verbs vs<br><span class="k">Phrasal verbs</span> 💼</div><div class="sub">Sound like a native at work</div><div style="margin-top:40px">{fury("point",400)}</div>'),
    *[s_pv(i, n, p, ipa, m, p, ex) for i, (n, p, ipa, m, ex) in enumerate(PV, 1)],
    s_sheet("Save this *cheat sheet* 📌", "Normal", "Phrasal", [(n, p) for n, p, *_ in PV]),
    s_text("Your turn ✍️", ["\"We will *continue* tomorrow.\"", "Say it with a phrasal verb 👇"], "think"),
    (f'{fury("wave",400)}<div class="hook" style="margin-top:20px">{hl("Save this for your next *meeting* 📌")}</div>'
     f'<div class="sub">More work English packs: interviews,<br>meetings, marketing and data</div>'
     f'<div class="btn">english.fastfuriousmarkets.com</div><div class="sub" style="font-size:38px">👆 link in bio</div>'),
])

# ---------- videos ----------
def sil(word, idx):
    return "".join(f'<span style="color:#b9bec7;text-decoration:line-through;text-decoration-color:#E53935;text-decoration-thickness:8px">{c}</span>' if i == idx else c for i, c in enumerate(word))

def v_sil(n, word, idx, letter, ipa, mean, ex):
    return (f'<div class="chip" style="font-size:38px;background:{gen.N};color:#fff">WORD {n}/5</div>'
            f'<div class="good" style="font-size:150px;margin-top:40px">{sil(word, idx)}</div>'
            f'<div class="ipa" style="font-size:64px">{ipa}</div><div class="sub" style="font-size:52px;color:{gen.D}">🤫 silent {letter.upper()}</div>'
            f'<div class="def" style="font-size:44px">{mean}</div>'
            f'<div style="margin-top:20px">{SC[word]}</div><div class="ex" style="font-size:58px;margin-top:10px">{hl(ex)}</div>')

WED = [
    s_hook("5 words with a *secret* silent letter 🤫", "Can you find it?", "think", "", 520),
    v_sil(1, "island", 1, "s", "/ˈaɪlənd/", "land with water all around", "We stayed on a small *island*."),
    v_sil(2, "knee", 0, "k", "/niː/", "the middle joint of your leg", "My *knee* hurts after running."),
    v_sil(3, "listen", 3, "t", "/ˈlɪsən/", "to pay attention to sounds", "Please *listen* carefully."),
    v_sil(4, "half", 2, "l", "/hæf/", "one of two equal parts", "Let's split it in *half*."),
    v_sil(5, "Christmas", 5, "t", "/ˈkrɪsməs/", "a holiday on December 25", "Merry *Christmas*!"),
    (f'{fury("speak",520)}<div class="hook" style="margin-top:30px">Which one <span class="k">surprised</span> you? 👇</div>'
     f'<div class="sub" style="font-size:52px">Practice every English sound<br>with IPA and real audio</div>'
     f'<div class="btn" style="font-size:44px">english.fastfuriousmarkets.com</div><div class="sub">👆 link in bio</div>'),
]

def v_story(n, key):
    return (f'<div class="chip" style="font-size:40px;background:{gen.N};color:#fff">🎧 LISTEN · PART {n}/5</div>'
            f'<div style="zoom:1.0;margin-top:60px">{SC[key]}</div><div class="sub" style="font-size:44px;margin-top:40px;opacity:.6">no subtitles 🤫</div>')

def v_q(n, q, a, b, correct=None):
    def opt(l, t, base):
        ok = correct == l
        bg = "#1BAA5C" if ok else base
        op = "1" if (correct is None or ok) else ".35"
        return f'<div class="o" style="width:960px;background:{bg};color:#fff;font-size:50px;white-space:normal;text-align:left;padding:26px 36px;opacity:{op}">{l}. {t}{" ✅" if ok else ""}</div>'
    return (f'<div class="chip" style="font-size:40px">QUESTION {n}/2</div><div class="q" style="font-size:70px;margin-top:30px">{hl(q)}</div>'
            f'<div style="display:flex;flex-direction:column;gap:22px;margin-top:40px">{opt("A", a, gen.N)}{opt("B", b, gen.P)}</div>'
            f'<div style="margin-top:50px">{fury("yay" if correct else "think",400)}</div>')

SUN = [
    (f'<div class="hook" style="font-size:120px">B2 if you<br><span class="k">understand</span> 🎧</div><div class="sub" style="font-size:56px">No subtitles. Just listen.</div><div style="margin-top:60px">{fury("listen",520)}</div>'),
    v_story(1, "delayed"), v_story(2, "to go"), v_story(3, "aisle seat"), v_story(4, "asleep"), v_story(5, "tokyo"),
    v_q(1, "Why did Fury buy a *coffee*?", "She was hungry.", "Her flight was delayed."),
    v_q(1, "Why did Fury buy a *coffee*?", "She was hungry.", "Her flight was delayed.", "B"),
    v_q(2, "What did Fury do during the *turbulence*?", "She fell asleep.", "She called the flight attendant."),
    v_q(2, "What did Fury do during the *turbulence*?", "She fell asleep.", "She called the flight attendant.", "A"),
    (f'{fury("yay",520)}<div class="hook" style="margin-top:30px">Score <span class="k">/2</span> in the comments 👇</div>'
     f'<div class="sub" style="font-size:52px">Train your listening<br>every week with Fury</div>'
     f'<div class="btn" style="font-size:44px">english.fastfuriousmarkets.com</div><div class="sub">👆 link in bio</div>'),
]

def build(kind):
    jobs = []
    if kind == "c":
        for day, (chip, slides) in DAYS.items():
            d = f"{ROOT}/out2/{day}"; h = f"{ROOT}/html2/{day}"; os.makedirs(d, exist_ok=True); os.makedirs(h, exist_ok=True)
            for i, b in enumerate(slides, 1):
                hp = f"{h}/{i:02d}.html"; open(hp, "w").write(page(b, chip=chip, num=f"{i}/{len(slides)}"))
                jobs += [hp, f"{d}/{day}_{i:02d}.png"]
    else:
        for name, scenes, chip in (("w2_d3_wed_silent", WED, "Silent Letters 🤫"), ("w2_d7_sun_listening", SUN, "Listening Test 🎧")):
            h = f"{ROOT}/html2/{name}"; d = f"{ROOT}/frames/{name}"; os.makedirs(h, exist_ok=True); os.makedirs(d, exist_ok=True)
            for i, b in enumerate(scenes, 1):
                hp = f"{h}/{i:02d}.html"; open(hp, "w").write(page(b, 1080, 1920, chip=chip, video=True))
                jobs += [hp, f"{d}/{i:02d}.png"]
    return jobs

if __name__ == "__main__":
    print(" ".join(build(sys.argv[1])))
