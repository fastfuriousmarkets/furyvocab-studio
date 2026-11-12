BAR = "🧑‍🍳"
FP = (60, 960, 540)
OP = (680, 1110, 330)
COMICS = {
"k01_togo": dict(lead=0.6, beats=[
  dict(caption="When the barista talks <b>too fast</b> ☕", keep=True, hold=0.9, fury="listen", fpos=FP, other=BAR, opos=OP),
  dict(who="B", say="Hi! For here or to go?", tempo=1.45, fury="think", fpos=FP, other=BAR, opos=OP, bubble="Forhereortogo?", bpos=(430, 560), side="r", props=[("☕", 880, 1330, 120)]),
  dict(who="F", say="Um... yes!", fury="yay", fpos=FP, other=BAR, opos=OP, bubble="Um... YES! 😅", bpos=(90, 600), side="l"),
  dict(who="B", say="Yes?", fury="oops", fpos=FP, other=BAR, opos=OP, bubble="...Yes? 🤨", bpos=(560, 620), side="r", props=[("❓", 820, 960, 120), ("💧", 470, 1000, 90)]),
  dict(hold=1.2, fury="oops", fpos=FP, other=BAR, opos=OP, bubble="Fury.exe stopped working 💀", bpos=(110, 640), side="l"),
  dict(who="F", say="For here means you drink it in the café. To go means you take it with you. Just say: To go, please!", fury="point", fpos=(60, 1080, 420),
       card='<h2>For here or to go?</h2><div>🪑 <b>For here</b>: drink it in the café</div><div>🥤 <b>To go</b> <span class="ipa">/tə ɡoʊ/</span>: take it with you</div><div style="margin-top:16px;color:#FF5CB8">✅ "To go, please!"</div>', until="end"),
  dict(who="F", say="Comment: for here, or to go?", hold=1.0, props=[("💬", 520, 1200, 160)], until="end"),
 ]),
}
