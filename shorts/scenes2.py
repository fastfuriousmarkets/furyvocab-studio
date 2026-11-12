from scenes import *

CABIN = wall("#E3ECF7", "#F5F9FF") + floor("#6C8EBF", 90) + "".join(
    f'<div style="position:absolute;left:{40 + i * 210}px;top:40px;width:70px;height:96px;border-radius:36px;border:6px solid {N};background:linear-gradient(#9fd8ff,#e6f6ff);z-index:1"></div>' for i in range(4))

def seat(x, y, w=170, h=260, rot=0, z=2):
    return at(x, y, f'<div style="width:{w}px;height:{h}px;background:{N};border-radius:40px 40px 20px 20px;border:5px solid #000;position:relative"><div style="position:absolute;left:20px;right:20px;top:14px;height:50px;background:{P};border-radius:20px"></div></div>', rot, z)

def cal(x, y, top, big, sub="", topc=P, z=3, w=230):
    s = f'<div style="font-size:24px;font-weight:900;color:#E53935">{sub}</div>' if sub else ""
    return at(x, y, f'<div style="width:{w}px;background:#fff;border:6px solid {N};border-radius:20px;overflow:hidden;text-align:center;box-shadow:6px 6px 0 {N}"><div style="background:{topc};color:#fff;font-family:Baloo;font-size:30px;padding:4px">{top}</div><div style="font-family:Baloo;font-size:80px;line-height:1.1">{big}</div>{s}</div>', z=z)

S2 = {}
# ---------- Monday: plane ----------
S2["aisle seat"] = scene(CABIN, seat(150, 170), seat(340, 170),
    at(560, 150, f'<div style="width:300px;height:260px;background:repeating-linear-gradient(0deg,#5a7bb0 0 20px,#6C8EBF 20px 40px);border-left:6px dashed #FFD84D"></div>', z=1),
    sign("AISLE ➜", 600, 180, 40, "#FFD84D", N), label("window", 170, 440, 26, "#fff"), fz("wave", 300, 170, 250))
S2["window seat"] = scene(CABIN,
    at(430, 40, f'<div style="width:300px;height:360px;border-radius:150px;border:12px solid {N};background:linear-gradient(#7cc8ff,#e6f6ff);position:relative;overflow:hidden"><span style="position:absolute;left:40px;top:60px;font-size:80px">☁️</span><span style="position:absolute;left:150px;top:180px;font-size:70px">☁️</span><span style="position:absolute;left:170px;top:30px;font-size:70px">☀️</span></div>', z=3),
    seat(80, 190), fz("point", 70, 160, 270))
S2["seatbelt"] = scene(CABIN, sign("💺 FASTEN SEATBELT", 420, 40, 36, "#FFD84D", N), seat(110, 160, 220, 300),
    fz("yay", 90, 160, 280, z=5),
    at(120, 330, f'<div style="width:230px;height:26px;background:#8A97A8;border:4px solid {N};border-radius:8px;position:relative"><div style="position:absolute;left:90px;top:-10px;width:44px;height:40px;background:#d9dee6;border:4px solid {N};border-radius:8px"></div></div>', z=7),
    label("click! ✔", 520, 260, 50, "#1BAA5C"))
S2["overhead bin"] = scene(CABIN,
    at(260, 20, f'<div style="width:520px;height:150px;background:#fff;border:6px solid {N};border-radius:20px 20px 30px 30px;position:relative"><span style="position:absolute;left:200px;top:30px;font-size:90px">🧳</span></div>', z=3),
    at(260, 160, f'<div style="width:520px;height:30px;background:#d9dee6;border:6px solid {N};border-radius:10px;transform:rotate(8deg);transform-origin:left"></div>', z=4),
    label("⬆", 500, 210, 80, D), fz("yay", 110, 180, 260))
S2["flight attendant"] = scene(CABIN, emo("💁🏻‍♀️", 470, 110, 190),
    at(620, 230, f'<div style="width:190px;height:170px;background:#d9dee6;border:6px solid {N};border-radius:16px"><div style="font-size:60px;text-align:center">🥤🧃</div></div>', z=3),
    fz("wave", 80, 160, 270), emo("💧", 330, 200, 70))
S2["turbulence"] = scene(at(-40, -30, f'<div style="width:980px;height:560px;transform:rotate(-5deg)">{CABIN}</div>', z=0),
    label("〰️〰️〰️", 520, 160, 60, D), emo("🥤", 600, 250, 100, 15), emo("💦", 690, 220, 60), sign("TURBULENCE ⚠️", 470, 60, 34, "#E53935"),
    fz("oops", 90, 160, 270))
S2["tray table"] = scene(CABIN, seat(380, 120, 320, 300),
    at(400, 300, f'<div style="width:280px;height:30px;background:#d9dee6;border:6px solid {N};border-radius:8px"></div>', z=4),
    emo("🍱", 440, 220, 90, z=5), emo("🧃", 570, 230, 70, z=5), fz("wave", 70, 160, 270))
S2["recline"] = scene(CABIN, seat(420, 150, 200, 260, 22), label("↩", 650, 130, 110, D), sign("RECLINE", 650, 300, 36, P),
    fz("listen", 90, 160, 270), label("ahh... 😌", 300, 80, 36, "#7A6FD0"))
S2["asleep"] = scene(at(-40, -30, f'<div style="width:980px;height:560px;transform:rotate(-4deg)">{CABIN}</div>', z=0),
    label("〰️〰️", 560, 220, 60, D), seat(120, 170), fz("listen", 100, 160, 270), label("Zzz...", 380, 80, 60, "#7A6FD0"), emo("🌙", 700, 60, 90))
S2["tokyo"] = scene(wall("#FFE3EF", "#FFF6E8"), floor("#E8D3BE", 90), sign("WELCOME TO TOKYO", 330, 40, 44, P),
    emo("🗼", 600, 140, 220), emo("🌸", 470, 230, 90), emo("🌸", 820, 120, 60), fz("yay", 80, 160, 280))

# ---------- Wednesday: silent letters ----------
S2["island"] = scene(wall("#BFE6FF", "#E9F7FF"),
    at(0, 330, f'<div style="width:900px;height:170px;background:repeating-linear-gradient(0deg,#3FA9F5 0 24px,#59B8F8 24px 48px)"></div>', z=0),
    at(330, 300, f'<div style="width:460px;height:90px;background:#F6D28B;border:5px solid {N};border-radius:50%"></div>', z=1),
    emo("🌴", 560, 110, 200), emo("☀️", 760, 30, 90), fz("wave", 330, 140, 250))
S2["knee"] = scene(ROOM, fz("oops", 100, 150, 280), emo("🦵", 470, 110, 210, -20), emo("🩹", 560, 210, 80), label("ouch!", 690, 120, 50, "#E53935"))
S2["listen"] = scene(ROOM, fz("listen", 120, 140, 290), emo("🎵", 520, 80, 90), emo("🎶", 650, 180, 100), emo("🎧", 700, 40, 90))
S2["half"] = scene(ROOM, counter(330, 330, 520, 70, "#C98B5B"),
    emo("🍕", 450, 120, 200), at(555, 100, f'<div style="width:10px;height:240px;background:#E53935;border-radius:5px"></div>', z=5),
    label("½ + ½", 690, 160, 56, D), fz("point", 70, 150, 270))
S2["Christmas"] = scene(wall("#E7F4EA", "#F7FFF8"), floor("#E8D3BE", 90), emo("🎄", 480, 40, 280), emo("🎁", 720, 280, 100), emo("🎁", 420, 300, 80), emo("⭐", 780, 50, 60),
    fz("yay", 70, 150, 280))

# ---------- Friday: quiz scenes ----------
S2["deadline"] = scene(OFFICE, cal(440, 60, "FRIDAY", "15", "DUE ⏰"), at(470, 120, f'<div style="width:170px;height:120px;border:7px solid #E53935;border-radius:50%"></div>', z=5),
    emo("⏰", 720, 220, 110), fz("think", 80, 150, 270))
S2["postpone"] = scene(OFFICE, cal(380, 70, "MON", "3", "MEETING", N, w=190), label("➜", 590, 120, 90, D), cal(680, 70, "FRI", "7", "MEETING", P, w=190),
    at(395, 160, f'<div style="width:160px;height:8px;background:#E53935;transform:rotate(-30deg)"></div>', z=6), fz("think", 60, 150, 260))
S2["colleague"] = scene(OFFICE, counter(240, 320, 620, 80, "#B9875E"), emo("🧑🏻‍💼", 560, 150, 170), emo("💻", 450, 230, 90), emo("💻", 750, 230, 90),
    fz("wave", 60, 150, 270), bubble("Hi team! 👋", 330, 60, 30))
S2["follow up"] = scene(OFFICE, at(450, 40, f'<div style="width:220px;height:350px;background:{N};border-radius:34px;border:6px solid #000;padding:30px 16px"><div style="background:#fff;border-radius:16px;padding:12px;font-size:20px;font-weight:900">✉️ Re: Proposal</div><div style="background:{P};color:#fff;border-radius:16px;padding:12px;font-size:20px;font-weight:900;margin-top:14px">Hi! Just checking in 😊</div><div style="font-size:18px;color:#fff;margin-top:14px;text-align:center">Tomorrow 9:00 AM</div></div>', 4),
    emo("📞", 720, 220, 90), fz("think", 70, 150, 270))

# ---------- Saturday: phrasal verbs ----------
S2["put off"] = scene(OFFICE, cal(380, 70, "LAUNCH", "1", "DEC", N, w=190), label("➜", 590, 120, 90, D), cal(680, 70, "LAUNCH", "15", "DEC", P, w=190),
    fz("oops", 60, 150, 270))
S2["call off"] = scene(MEET, at(470, 30, f'<div style="width:260px;height:370px;background:#C98B5B;border:6px solid {N};border-radius:16px 16px 0 0"></div>', z=1),
    sign("MEETING<br>CANCELLED ❌", 470, 120, 34, "#E53935", "#fff", -6), fz("oops", 80, 150, 270))
S2["carry on"] = scene(MEET, at(400, 30, f'<div style="width:420px;height:270px;background:#fff;border:6px solid {N};border-radius:12px;position:relative"><div style="position:absolute;left:20px;top:14px;font-family:Baloo;font-size:28px">PART 2 ▶</div><svg width="400" height="200" style="position:absolute;left:10px;top:60px"><rect x="30" y="120" width="50" height="70" fill="{P}"/><rect x="110" y="90" width="50" height="100" fill="{P}"/><rect x="190" y="50" width="50" height="140" fill="{P}"/><rect x="270" y="20" width="50" height="170" fill="#FFD84D" stroke="{N}" stroke-width="4"/></svg></div>'),
    fz("point", 70, 150, 270), sign("Let's carry on!", 470, 330, 32, P))
S2["look into"] = scene(OFFICE, paper(430, 50, 300, 340, "REPORT", 4, 8), emo("🔍", 560, 140, 170, -15, z=6), fz("think", 70, 150, 270))
S2["put up with"] = scene(OFFICE, emo("🔨", 640, 90, 140, 20), label("BRRRR!", 400, 50, 60, "#E53935"), label("〰️〰️", 600, 260, 60, D), emo("😣", 470, 220, 90),
    fz("oops", 80, 150, 270))
S2["show up"] = scene(OFFICE, at(560, 40, f'<div style="width:200px;height:360px;background:#C98B5B;border:6px solid {N};border-radius:12px 12px 0 0"></div>', z=1),
    emo("🧑🏻", 590, 150, 140, z=3), emo("💦", 730, 150, 50, z=4), at(380, 50, f'<div style="width:150px;height:150px;border-radius:50%;background:#fff;border:7px solid {N};display:flex;align-items:center;justify-content:center;font-family:Baloo;font-size:44px">9:30</div>', z=3),
    fz("warn", 60, 150, 270))

def mini(bg, items, pose, extra=""):
    return scene(bg, *[emo(e, x, y, sz) for e, x, y, sz in items], extra, fz(pose, 70, 150, 270))
S2["v_menu"] = mini(ROOM, [("📜", 480, 110, 150), ("🍽️", 680, 170, 130)], "speak", counter(380, 330, 480, 70, "#C98B5B"))
S2["v_again"] = mini(MEET, [("🔊", 470, 90, 140), ("👂", 680, 150, 130)], "oops", label("?!", 620, 60, 70, "#E53935"))
S2["v_refund"] = mini(ROOM, [("📦", 470, 140, 150), ("🧾", 670, 120, 130)], "point", sign("RETURNS", 520, 30, 36))
S2["v_meeting"] = mini(MEET, [("🧑🏻‍💼", 520, 110, 160), ("📊", 720, 170, 110)], "think", counter(380, 330, 480, 70, "#B9875E"))
S2["v_hurry"] = mini(OFFICE, [("⏰", 480, 100, 160), ("🏃", 700, 150, 130)], "warn")
S2["v_either"] = mini(ROOM, [("🍕", 460, 130, 140), ("🍔", 700, 130, 140)], "yay", label("or", 630, 190, 50, "#D93A96"))
S2["v_friend"] = mini(wall("#E2F3FF", "#F5FBFF") + floor("#CFD8E3", 90), [("🧑🏻", 560, 110, 170), ("👋", 740, 90, 100)], "wave")
S2["v_thanks"] = mini(ROOM, [("🧑🏻", 560, 110, 170), ("🙏", 740, 140, 100), ("🎁", 450, 260, 90)], "yay")
S2["v_late"] = mini(OFFICE, [("🧑🏻", 600, 130, 160), ("💦", 760, 120, 60)], "wave", at(400, 60, f'<div style="width:150px;height:150px;border-radius:50%;background:#fff;border:7px solid #04213F;display:flex;align-items:center;justify-content:center;font-family:Baloo;font-size:44px">9:15</div>', z=3))
S2["v_smalltalk"] = mini(MEET, [("🧑🏻‍💼", 560, 110, 170), ("🤝", 440, 230, 100), ("☕", 760, 230, 80)], "speak")
S2["v_help"] = mini(OFFICE, [("🧑🏻", 600, 100, 160), ("📦", 480, 260, 100), ("📦", 760, 250, 110)], "point")
S2["v_bye"] = mini(wall("#E2F3FF", "#F5FBFF") + floor("#CFD8E3", 90), [("📱", 480, 120, 140), ("🧑🏻", 650, 110, 160)], "wave", label("See you! 👋", 560, 30, 40, "#D93A96"))
