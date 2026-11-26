# 12:30 photo posts, week 07 to 13 Dec 2026 (theme FOOD). Sat 12/12 Fix the mistake, Sun 13/12 weekly recap quiz.
# usage (after ./setup.sh): python3 photo/w50.py  -> /home/claude/fv/carousels/<name>/NN.jpg (picked up by the Build week workflow)
import os, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
H = open(os.path.join(HERE, "head.html")).read()
FOOT = ('<div class="site" style="left:60px;bottom:40px">english.fastfuriousmarkets.com</div>'
        '<div class="brand" style="right:40px;bottom:30px">🦊 FuryVocab</div>')
CSS = '''<style>body{background:%s}
.k{position:absolute;left:60px;top:56px;font:900 30px Nunito;color:#D93A96;letter-spacing:2px}
h1{position:absolute;left:60px;top:96px;font:800 84px Baloo;line-height:1}
.f{position:absolute;left:60px;top:200px;font:900 34px Nunito;background:#fff;border:3px solid #04213F;border-radius:20px;padding:8px 20px}
.cards{position:absolute;left:60px;top:300px;width:960px}
.c{background:#fff;border:4px solid #04213F;border-radius:26px;padding:20px 26px;margin-bottom:26px;box-shadow:6px 6px 0 #04213F}
.c .e{font-size:54px;float:left;margin-right:18px}
.c .bad{font:900 46px Nunito;color:#8a8f99;text-decoration:line-through;text-decoration-color:#E53935;text-decoration-thickness:5px}
.c .good{font:900 46px Nunito}.c .good b{color:#D93A96}
.c .why{font:700 32px Nunito;margin-top:6px;opacity:.85}.c .why i{font-style:normal;color:#D93A96}
.grid{position:absolute;left:60px;top:300px;width:960px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.g{background:#fff;border:4px solid #04213F;border-radius:26px;height:190px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.g .n{position:absolute;left:14px;top:8px;font:900 30px Nunito;color:#D93A96}.g .p{font-size:100px;line-height:1}
.odd{position:absolute;left:60px;top:300px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:30px}
.o{background:#fff;border:5px solid #04213F;border-radius:30px;height:330px;display:flex;align-items:center;justify-content:center;font-size:190px;position:relative;box-shadow:8px 8px 0 #04213F}
.o .n{position:absolute;left:20px;top:12px;font:900 44px Baloo;color:#D93A96}
.ans{position:absolute;left:60px;top:290px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:14px 26px}
.w{background:#fff;border:3px solid #04213F;border-radius:22px;padding:10px 18px;font:900 34px Nunito}
.w i{display:block;font:700 28px Nunito;color:#D93A96;font-style:normal}
.tip{position:absolute;left:60px;width:720px;background:#FFE3F1;border-radius:22px;padding:18px 24px;font:700 32px Nunito}
</style>'''
def page(bg, body, pose, size=230, fury="right:40px;bottom:100px"):
    return H + CSS % bg + body + f'<ff-fury pose="{pose}" size="{size}" style="{fury}"></ff-fury>' + FOOT + '</body></html>'

FIX = [("😋", "This soup is very delicious.", "This soup is <b>really</b> delicious.", "<i>delicious</i> already means very good, so use <i>really</i> or <i>absolutely</i>, not <i>very</i>."),
       ("🍝", "Can I have one more pasta?", "Can I have <b>some more</b> pasta?", "<i>pasta</i> is uncountable: <i>some more pasta</i> or <i>another plate of pasta</i>."),
       ("🍽️", "I have hungry. Let's eat!", "I<b>'m</b> hungry. Let's eat!", "Use <i>be</i> for hungry, thirsty and full: <i>I'm hungry</i>, not <i>I have hungry</i>.")]
p12 = [page("#FFF7E6", '<div class="k">🔍 FIX THE MISTAKE</div><h1>Food English</h1><div class="f">3 sentences, 3 mistakes. Can you fix them?</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="bad">{b}</div><div class="why">Mistake {i}: what is wrong? 🤔</div></div>' for i, (e, b, g, w) in enumerate(FIX, 1))
            + '</div><div class="tip" style="top:1010px">✍️ Write your answers in the comments,<br>then swipe for the answers 👉</div>', "think"),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h1>Food English</h1><div class="f">Did you get 3/3?</div><div class="cards">'
            + "".join(f'<div class="c"><span class="e">{e}</span><div class="good">✅ {g}</div><div class="why">{w}</div></div>' for e, b, g, w in FIX)
            + '</div>', "yay")]

TEN = [("🔪", "knife", "/naɪf/"), ("🍐", "pear", "/per/"), ("🥑", "avocado", "/ˌævəˈkɑːdoʊ/"), ("🧅", "onion", "/ˈʌnjən/"), ("🍄", "mushroom", "/ˈmʌʃruːm/"),
       ("🥔", "potato", "/pəˈteɪtoʊ/"), ("🧃", "juice", "/dʒuːs/"), ("🌿", "herb", "/ɝːb/"), ("🥐", "croissant", "/krəˈsɑːnt/"), ("🥯", "bagel", "/ˈbeɪɡəl/")]
ODD = [("A", "🍐"), ("B", "🍓"), ("C", "🍑"), ("D", "🥦")]
p13 = [page("#FFF4FA", '<div class="k">📝 WEEKLY RECAP QUIZ</div><h1>Name the 10 foods</h1><div class="f">All from this week\'s Shorts. Say them out loud 🔊</div><div class="grid">'
            + "".join(f'<div class="g"><span class="n">{i}</span><span class="p">{e}</span></div>' for i, (e, w, ipa) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:1080px;width:600px">How many can you name? 👇</div>', "think", 210),
       page("#EEF6FF", '<div class="k">🧩 ODD ONE OUT</div><h1>Find the odd one</h1><div class="f">One of these is not like the others</div><div class="odd">'
            + "".join(f'<div class="o"><span class="n">{n}</span>{e}</div>' for n, e in ODD)
            + '</div>', "point", 200, "right:40px;bottom:90px"),
       page("#F0FFF4", '<div class="k">✅ ANSWERS</div><h1>Recap answers</h1><div class="ans">'
            + "".join(f'<div class="w">{i}. {w}<i>{ipa}</i></div>' for i, (e, w, ipa) in enumerate(TEN, 1))
            + '</div><div class="tip" style="top:960px">🧩 Odd one out: <b>D, broccoli</b> 🥦 /ˈbrɑːkəli/<br>It\'s a vegetable. A, B and C are fruits:<br>pear, raspberry /ˈræzberi/, apricot /ˈæprɪkɑːt/</div>', "yay", 200)]

for name, pages in (("p12_fixmistake", p12), ("p13_recap", p13)):
    out = f"/home/claude/fv/carousels/{name}"; os.makedirs(out, exist_ok=True)
    args = []
    for k, h in enumerate(pages, 1):
        open(f"{out}/{k:02d}.html", "w").write(h); args += [f"{out}/{k:02d}.html", f"{out}/{k:02d}.png"]
    subprocess.run(["python3", "/tmp/shot.py", "1080", "1350"] + args, check=True)
    for k in range(1, len(pages) + 1):
        Image.open(f"{out}/{k:02d}.png").convert("RGB").save(f"{out}/{k:02d}.jpg", quality=90)
    print(name, len(pages), "slides")
