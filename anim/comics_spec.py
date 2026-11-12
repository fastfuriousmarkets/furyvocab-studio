BAR = "🧑‍🍳"
FP = (60, 960, 540)
OP = (680, 1110, 330)
SMALLF = (40, 1230, 330)
COMICS = {
"k01_togo": dict(lead=0.4, beats=[
  dict(caption="When the barista talks <b>too fast</b> ☕", keep=True, hold=1.3, fury="listen", fpos=FP, ffx=("walkin",), other=BAR, opos=OP, ofx=("dropin",)),
  dict(who="B", say="Hi! For here or to go?", tempo=1.5, punch=True, fury="think", fpos=FP, ffx=("tilt",), other=BAR, opos=OP, ofx=("bob",), bubble="Forhereortogo?", bpos=(430, 560), side="r", props=[("☕", 880, 1330, 120)]),
  dict(who="F", say="Um... yes!", fury="yay", fpos=FP, ffx=("jump",), other=BAR, opos=OP, bubble="Um... YES! 😅", bpos=(90, 600), side="l"),
  dict(who="B", say="Yes?", fury="oops", fpos=FP, ffx=("shake",), other=BAR, opos=OP, ofx=("tilt",), bubble="...Yes? 🤨", bpos=(560, 620), side="r", props=[("❓", 820, 960, 120), ("💧", 470, 1000, 90)]),
  dict(hold=1.3, punch=True, fury="oops", fpos=FP, ffx=("spin",), other=BAR, opos=OP, bubble="Fury.exe stopped working 💀", bpos=(110, 640), side="l"),
  dict(who="F", say="Quick quiz! You want to take your coffee with you. What do you say?", hold=1.8,
       quiz=dict(q="You want to take it with you ☕ What do you say?", opts=[("A", "For here, please."), ("B", "To go, please.")], correct="B", reveal=4.6),
       fury="think", fpos=SMALLF, ffx=("float",)),
  dict(who="F", say="To go! To go, please.", chips=["tə", "goʊ"], chipx=270, fury="speak", fpos=SMALLF, ffx=("squash",),
       props=[("🥤", 760, 640, 170), ("🚶", 600, 700, 120)]),
  dict(hold=3.2, yourturn="To go, please!", fury="listen", fpos=SMALLF, ffx=("pulse",)),
  dict(who="F", say="Nice! Now comment: for here, or to go?", hold=0.8, fury="yay", fpos=(300, 960, 520), ffx=("jump", ("exit", 1.6)), props=[("💬", 120, 700, 180), ("🎉", 760, 760, 160)]),
 ]),
}
