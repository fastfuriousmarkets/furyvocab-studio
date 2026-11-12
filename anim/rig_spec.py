# Rigged animated Shorts. Each beat: who speaks (F=Fury helena, L=Leo orion) + what, caption (HTML ok),
# acts = [(char, action, rel_t0, rel_t1|"end"|"+n", params)] relative to beat start.
# Global extra: title (first-frame keyword card), card overlays, cta.
SHORTS = {
"r01_bored": dict(
    title="I'm <b>BORING</b> 😬<br>or I'm <b>BORED</b>?",
    bg="room",
    chars={"F": dict(x=-200, y=1350, palette="fury", dir=1, scale=2.9), "L": dict(x=760, y=1350, palette="leo", dir=-1, acc=["glasses"], scale=2.9)},
    beats=[
        dict(who="L", say="Ugh. I'm so boring.", cap="I'm so <s>boring</s> 😩", hold=.3,
             acts=[("L", "slump", 0, "end"), ("F", "walk", 0, "end", dict(x0=-200, x1=320))]),
        dict(who="F", say="Wait. You're boring?", cap="Wait. You're <b>boring</b>?",
             acts=[("F", "stop", 0, .5), ("F", "tilt", .4, "end", dict(deg=-16)), ("F", "qmark", .3, "end"), ("L", "slump", 0, "end")]),
        dict(who="L", say="Yes! There's nothing to do all day!", cap="Yes! Nothing to do all day!",
             acts=[("L", "shrug", 0, "end"), ("L", "sweat", 0, "end")]),
        dict(who="F", say="Oh no. You mean bored.", cap="Oh no. You mean <b>BORED</b>.", hold=.4,
             acts=[("F", "facepalm", 0, "end")]),
        dict(who="F", say="Bored is how you feel. Boring is what makes you feel it.", cap="<b>bored</b> = you feel it<br><b>boring</b> = it causes it",
             card=dict(html="<div class='w'>bored <i>/bɔːrd/</i></div><div class='m'>😩 how YOU feel</div><div class='w2'>boring <i>/ˈbɔːrɪŋ/</i></div><div class='m'>📺 the THING that does it</div>"),
             acts=[("F", "point", 0, "+1.4"), ("F", "nod", 1.6, "end"), ("L", "look", 0, "end", dict(lx=-4)), ("L", "think", 0, "end")]),
        dict(who="F", say="This movie is boring, so I'm bored.", cap="This movie is <b>boring</b>,<br>so I'm <b>bored</b>.",
             acts=[("F", "hips", 0, "end"), ("L", "nod", .4, "end")]),
        dict(who="L", say="Okay! I'm bored. But I'm not boring!", cap="I'm <b>bored</b>…<br>but I'm NOT <b>boring</b>! 😎",
             acts=[("L", "expr", 0, "end", dict(eyes="normal", mouth="grin")), ("L", "jump", .2, 1.1, dict(h=170)), ("L", "cheer", 1.1, "end"), ("L", "sparkle", 1.1, "end")]),
        dict(who="F", say="Prove it.", cap="Prove it. 🤨", hold=.2,
             acts=[("F", "hips", 0, "end"), ("F", "expr", 0, "end", dict(eyes="angry", mouth="flat"))]),
        dict(who=None, hold=2.4, cap="💃",
             acts=[("L", "dance", 0, "end"), ("F", "laugh", .5, "end")]),
        dict(who="F", say="Same trap: tired or tiring, excited or exciting. Comment one sentence!", cap="Same trap 👇<br><b>tired/tiring</b> · <b>excited/exciting</b>",
             cta=True, acts=[("F", "wave", 0, "end"), ("L", "cheer", 0, "end", None)]),
    ],
),
}
