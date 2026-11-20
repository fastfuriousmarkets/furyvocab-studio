# Fury "X vs Y" split cards (1080x1350), Vocab app style remixed with Fury. usage: python3 vs.py
import subprocess, json, sys
CARDS = {
 "say_tell": dict(a="SAY", ai="/seɪ/", b="TELL", bi="/tel/", ca="#FFD6EA", cb="#BFE3FF",
   la=[("👋","hello"),("🙏","sorry"),("💐","thank you"),("🚪","goodbye"),("💬","a word")],
   lb=[("✅","the truth"),("📖","a story"),("🤥","a lie"),("😂","a joke"),("⏰","the time")],
   rule_a="the words themselves", rule_b="someone + information"),
}
for k, c in CARDS.items():
    rows = lambda L: "".join(f'<div class="r"><span class="e">{e}</span>{w}</div>' for e, w in L)
    h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url(file:///home/claude/fv/fonts/baloo-2-latin-800-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:900;src:url(file:///home/claude/fv/fonts/nunito-latin-900-normal.woff2)}}
@font-face{{font-family:Nunito;font-weight:700;src:url(file:///home/claude/fv/fonts/nunito-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;font-family:Nunito,'Noto Color Emoji';color:#04213F;display:flex;position:relative}}
.c{{width:540px;height:1350px;padding:120px 0 0 70px}} .a{{background:{c["ca"]}}} .b{{background:{c["cb"]};padding-left:90px}}
h1{{font-family:Baloo;font-size:130px;line-height:1}} .ipa{{font:700 44px Nunito;color:#D93A96;margin:6px 0 60px}} .b .ipa{{color:#2F7DE1}}
.r{{font:900 54px Nunito;margin-bottom:46px;display:flex;align-items:center}} .e{{font-size:64px;width:96px}}
.rule{{position:absolute;top:1060px;font:700 34px Nunito;opacity:.8}}
.brand{{position:absolute;left:50%;transform:translateX(-50%);top:30px;background:#FF5CB8;color:#fff;font:900 34px Nunito;padding:8px 28px;border-radius:30px;border:4px solid #04213F}}
.vs{{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:110px;height:110px;border-radius:50%;background:#04213F;color:#fff;font-family:Baloo;font-size:56px;display:flex;align-items:center;justify-content:center;border:6px solid #fff}}
ff-fury{{position:absolute;left:50%;bottom:20px;transform:translateX(-50%)}}
.site{{position:absolute;right:30px;bottom:24px;font:700 28px Nunito;opacity:.7}}
</style><script src="file:///home/claude/fv/fury.js"></script></head><body>
<div class="c a"><h1>{c["a"]}</h1><div class="ipa">{c["ai"]}</div>{rows(c["la"])}<div class="rule">= {c["rule_a"]}</div></div>
<div class="c b"><h1>{c["b"]}</h1><div class="ipa">{c["bi"]}</div>{rows(c["lb"])}<div class="rule">= {c["rule_b"]}</div></div>
<div class="brand">🦊 FuryVocab</div><div class="vs">VS</div><ff-fury pose="think" size="230"></ff-fury>
</body></html>'''
    open(f"{k}.html","w").write(h)
    subprocess.run(["python3","/tmp/shot.py","1080","1350",f"/home/claude/fv/vs/{k}.html",f"/home/claude/fv/vs/{k}.png"],check=True)
