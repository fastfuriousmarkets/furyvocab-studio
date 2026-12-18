# Fury "X vs Y" split cards (1080x1350), Vocab app style remixed with Fury. usage: python3 vs.py
import subprocess, json, sys
CARDS = {
 "say_tell": dict(a="SAY", ai="/seɪ/", b="TELL", bi="/tel/", ca="#FFD6EA", cb="#BFE3FF",
   la=[("👋","hello"),("🙏","sorry"),("💐","thank you"),("🚪","goodbye"),("💬","a word")],
   lb=[("✅","the truth"),("📖","a story"),("🤥","a lie"),("😂","a joke"),("⏰","the time")],
   rule_a="the words themselves", rule_b="someone + information"),
 "borrow_lend": dict(a="BORROW", ai="/ˈbɑːroʊ/", b="LEND", bi="/lend/", ca="#FFE3C2", cb="#D6F5DE",
   la=[("🖊️","a pen"),("💵","money"),("📚","a book"),("🚗","dad's car"),("☂️","an umbrella")],
   lb=[("🖊️","me a pen"),("💵","him money"),("📚","her a book"),("🤝","a hand"),("👂","an ear")],
   rule_a="you TAKE it for a while", rule_b="you GIVE it for a while"),
 "bring_take": dict(a="BRING", ai="/brɪŋ/", b="TAKE", bi="/teɪk/", ca="#FFF0A8", cb="#E6DCFF",
   la=[("🍰","a cake"),("👫","a friend"),("🧥","a jacket"),("🎁","me a gift"),("📄","your ID"),],
   lb=[("🚌","the bus"),("📸","a photo"),("💊","medicine"),("🐶","the dog out"),("🗑️","the trash out")],
   rule_a="toward me, to here", rule_b="away from me, to there"),
 "listen_hear": dict(a="LISTEN", ai="/ˈlɪsən/", b="HEAR", bi="/hɪr/", ca="#FFD6EA", cb="#C9F0FF",
   la=[("🎧","to music"),("🎙️","to a podcast"),("👩‍🏫","to the teacher"),("📻","to the radio"),("❤️","to your heart")],
   lb=[("🔔","a noise"),("🐦","birds"),("📢","the news"),("🚪","a knock"),("🔊","you clearly")],
   rule_a="you try, with attention", rule_b="it just reaches your ears"),
 "remember_remind": dict(a="REMEMBER", ai="/rɪˈmembər/", b="REMIND", bi="/rɪˈmaɪnd/", ca="#D6F5DE", cb="#FFE3C2",
   la=[("🎂","her birthday"),("🔑","your keys"),("🧠","the password"),("📍","the way home"),("😊","that day")],
   lb=[("⏰","me at 7"),("📞","him to call"),("🎂","me of Mom"),("💊","you to eat"),("📝","her later")],
   rule_a="it is in YOUR head", rule_b="you help SOMEONE ELSE remember"),
 "fun_funny": dict(a="FUN", ai="/fʌn/", b="FUNNY", bi="/ˈfʌni/", ca="#C9F0FF", cb="#FFF0A8",
   la=[("🎢","a fun ride"),("🎉","a fun party"),("🏖️","a fun trip"),("🎮","a fun game"),("😎","have fun")],
   lb=[("🤡","a funny face"),("😂","a funny joke"),("🐱","a funny video"),("🎬","a funny meme"),("🤔","smells funny")],
   rule_a="you enjoy it", rule_b="it makes you laugh"),
 "lose_miss": dict(a="LOSE", ai="/luːz/", b="MISS", bi="/mɪs/", ca="#E6DCFF", cb="#FFD6EA",
   la=[("🔑","your keys"),("⚽","the game"),("⚖️","weight"),("📱","your phone"),("😤","your temper")],
   lb=[("🚌","the bus"),("✈️","a flight"),("👨‍👩‍👧","my family"),("📞","a call"),("🎯","the target")],
   rule_a="it is gone, or you did not win", rule_b="too late, or you feel sad without it"),
}
import sys as _s
if len(_s.argv)>1:
    sys.path.insert(0,'.')
    if _s.argv[1]=="jan":
        from jan_spec import P
    else:
        from dec_spec import P
    cols=[('#FFD6EA','#BFE3FF'),('#FFE3C2','#D6F5DE'),('#FFF0A8','#E6DCFF'),('#C9F0FF','#FFD6EA'),('#D6F5DE','#FFE3C2'),('#E6DCFF','#FFF0A8')]
    CARDS={p[0]:dict(a=p[1],ai=p[2],b=p[3],bi=p[4],la=p[5],lb=p[6],rule_a=p[7],rule_b=p[8],ca=cols[i%6][0],cb=cols[i%6][1]) for i,p in enumerate(P)}
for k, c in CARDS.items():
    if len(_s.argv)>2 and k not in _s.argv[2:]: continue
    fs = lambda L: min(52, int(330/(0.56*max(len(w) for e,w in L))))
    rows = lambda L: "".join(f'<div class="r" style="font-size:{fs(L)}px"><span class="e">{e}</span>{w}</div>' for e, w in L)
    h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file:///home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:900;src:url(file:///home/claude/fv/fonts/nunito-latin-900-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:700;src:url(file:///home/claude/fv/fonts/nunito-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;font-family:Nunito,'Noto Color Emoji';color:#04213F;display:flex;position:relative}}
.c{{width:540px;height:1350px;padding:120px 0 0 60px}} .a{{background:{c["ca"]}}} .b{{background:{c["cb"]};padding-left:90px}}
h1{{font-family:Baloo;line-height:1;white-space:nowrap}} .ipa{{font:700 44px Nunito;color:#D93A96;margin:6px 0 60px}} .b .ipa{{color:#2F7DE1}}
.r{{font:900 52px Nunito;margin-bottom:40px;white-space:nowrap;display:flex;align-items:center}} .e{{font-size:64px;width:96px}}
.rule{{margin-top:24px;font:700 34px Nunito;opacity:.85;padding-right:30px}}
.brand{{position:absolute;left:50%;transform:translateX(-50%);top:30px;background:#FF5CB8;color:#fff;font:900 34px Nunito;padding:8px 28px;border-radius:30px;border:4px solid #04213F}}
.vs{{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:110px;height:110px;border-radius:50%;background:#04213F;color:#fff;font-family:Baloo;font-size:56px;display:flex;align-items:center;justify-content:center;border:6px solid #fff}}
ff-fury{{position:absolute;left:50%;bottom:20px;transform:translateX(-50%)}}
.site{{position:absolute;right:30px;bottom:24px;font:700 28px Nunito;opacity:.7}}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="c a"><h1 style="font-size:{min(130,int(520/len(c["a"])))}px">{c["a"]}</h1><div class="ipa">{c["ai"]}</div>{rows(c["la"])}<div class="rule">= {c["rule_a"]}</div></div>
<div class="c b"><h1 style="font-size:{min(130,int(520/len(c["b"])))}px">{c["b"]}</h1><div class="ipa">{c["bi"]}</div>{rows(c["lb"])}<div class="rule">= {c["rule_b"]}</div></div>
<div class="brand">🦊 FuryVocab</div><div class="vs">VS</div><ff-fury pose="think" size="230"></ff-fury>
</body></html>'''
    open(f"{k}.html","w").write(h)
    out=f"/home/claude/fv/vs/dec/{k}.png" if len(_s.argv)>1 else f"/home/claude/fv/vs/{k}.png"
    if (len(_s.argv)>1 and _s.argv[1]=="jan"):  # January cards go out with the other photo posts
        import os; os.makedirs(f"/home/claude/fv/carousels/vs_{k}",exist_ok=True); out=f"/home/claude/fv/carousels/vs_{k}/01.png"
    subprocess.run(["python3","/tmp/shot.py","1080","1350",f"/home/claude/fv/vs/{k}.html",out],check=True)
    if (len(_s.argv)>1 and _s.argv[1]=="jan"):
        from PIL import Image; Image.open(out).convert("RGB").save(out[:-3]+"jpg",quality=90)
