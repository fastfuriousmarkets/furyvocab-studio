# Illustrated scenes (900x500) where Fury acts out each word.
N, P, C, D = "#04213F", "#FF5CB8", "#FFF3E6", "#D93A96"

def at(x, y, inner, rot=0, z=2, w=None):
    ws = f"width:{w}px;" if w else ""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{ws}transform:rotate({rot}deg);z-index:{z}">{inner}</div>'

def fz(pose, x, y, size=260, z=5, say=""):
    s = f' say="{say}"' if say else ""
    size = int(size * 1.25); y = y - int(size * 0.2); x = x - int(size * 0.08)
    return at(x, y, f'<ff-fury pose="{pose}" size="{size}"{s}></ff-fury>', z=z)

def emo(e, x, y, size=120, rot=0, z=3):
    return at(x, y, f'<span style="font-size:{size}px;line-height:1">{e}</span>', rot, z)

def sign(text, x, y, fs=34, bg=N, fg="#fff", rot=0, pad="10px 22px", z=3):
    return at(x, y, f'<div style="background:{bg};color:{fg};font-family:Baloo;font-size:{fs}px;padding:{pad};border-radius:14px;border:4px solid {N};box-shadow:5px 5px 0 {N};white-space:nowrap;line-height:1.1">{text}</div>', rot, z)

def label(text, x, y, fs=30, color=N, rot=0, z=4, weight=900):
    return at(x, y, f'<div style="font-size:{fs}px;font-weight:{weight};color:{color};white-space:nowrap;font-family:Nunito">{text}</div>', rot, z)

def board(title, rows, x, y, w=440, z=3):
    r = "".join(f'<div style="display:flex;justify-content:space-between;font-family:monospace;font-size:24px;font-weight:700;color:#fff;padding:5px 0;border-top:2px dashed #2a4a6b"><span>{a}</span><span style="color:{c};font-weight:900">{b}</span></div>' for a, b, c in rows)
    return at(x, y, f'<div style="width:{w}px;background:{N};border:5px solid {N};border-radius:18px;padding:14px 20px;box-shadow:6px 6px 0 #00000033"><div style="font-family:Baloo;font-size:32px;color:#FFD84D;margin-bottom:6px">{title}</div>{r}</div>', z=z)

def window(x, y, w=260, h=190, inside="✈️", z=1):
    return at(x, y, f'<div style="width:{w}px;height:{h}px;border:8px solid {N};border-radius:26px;background:linear-gradient(#9fd8ff,#dff3ff);position:relative;overflow:hidden"><span style="position:absolute;left:18px;top:24px;font-size:34px">☁️</span><span style="position:absolute;right:20px;top:60px;font-size:30px">☁️</span><span style="position:absolute;left:{w//2-50}px;top:{h//2-40}px;font-size:84px">{inside}</span></div>', z=z)

def floor(color="#E9D7C4", h=110):
    return f'<div style="position:absolute;left:0;right:0;bottom:0;height:{h}px;background:{color};border-top:5px solid {N}22;z-index:0"></div>'

def wall(c1, c2):
    return f'<div style="position:absolute;inset:0;background:linear-gradient({c1},{c2});z-index:0"></div>'

def paper(x, y, w, h, title="", rot=0, lines=5, z=3, extra=""):
    ln = "".join(f'<div style="height:8px;background:#d7dbe3;border-radius:4px;margin:12px 0;width:{90 - (i % 3) * 18}%"></div>' for i in range(lines))
    t = f'<div style="font-family:Baloo;font-size:26px;color:{N}">{title}</div>' if title else ""
    return at(x, y, f'<div style="width:{w}px;height:{h}px;background:#fff;border:4px solid {N};border-radius:12px;padding:14px 18px;box-shadow:5px 5px 0 #00000022">{t}{ln}{extra}</div>', rot, z)

def counter(x, y, w, h=120, color="#C98B5B", text="", z=4):
    t = f'<div style="font-family:Baloo;font-size:26px;color:#fff;text-align:center;padding-top:14px">{text}</div>' if text else ""
    return at(x, y, f'<div style="width:{w}px;height:{h}px;background:{color};border:5px solid {N};border-radius:16px 16px 0 0">{t}</div>', z=z)

def bubble(text, x, y, fs=30, bg="#fff", z=6, tail="left"):
    side = "left:30px" if tail == "left" else "right:30px"
    return at(x, y, f'<div style="position:relative;background:{bg};border:4px solid {N};border-radius:26px;padding:12px 22px;font-size:{fs}px;font-weight:900;color:{N};white-space:nowrap;box-shadow:4px 4px 0 {N}">{text}<div style="position:absolute;{side};bottom:-18px;width:24px;height:24px;background:{bg};border-right:4px solid {N};border-bottom:4px solid {N};transform:rotate(45deg)"></div></div>', z=z)

def belt(x, y, w, z=2):
    return at(x, y, f'<div style="width:{w}px;height:46px;border:5px solid {N};border-radius:30px;background:repeating-linear-gradient(90deg,#5b6b80 0 30px,#41505f 30px 60px)"></div>', z=z)

def scene(*parts):
    return f'<div class="card scene" style="padding:0">{"".join(parts)}</div>'

AIRPORT = wall("#DDEFFF", "#F4FAFF") + floor("#CFD8E3", 100)
OFFICE = wall("#F1E8FF", "#FBF7FF") + floor("#E2C9A8", 100)
ROOM = wall("#FFE9F4", "#FFF7FB") + floor("#E8D3BE", 100)
MEET = wall("#E6F6EF", "#F6FFFB") + floor("#D9CBB8", 100)

S = {}
# ---------- Monday: airport ----------
S["passport"] = scene(AIRPORT, sign("PASSPORT CONTROL", 40, 30, 30), counter(440, 270, 400, 130, "#7FA7D9", "🛂"),
    emo("👮", 560, 150, 130, z=3), fz("point", 70, 150, 270),
    at(300, 230, f'<div style="width:96px;height:130px;background:{N};border-radius:10px;border:4px solid #000;color:#FFD84D;font-family:Baloo;font-size:16px;text-align:center;padding-top:20px">PASSPORT<div style="font-size:46px;line-height:1.2">🌐</div></div>', -12, 6),
    bubble("Passport, please.", 560, 40, 26, tail="left"))
S["boarding pass"] = scene(AIRPORT, window(560, 40, 280, 200),
    at(70, 120, f'<div style="width:380px;height:190px;background:#fff;border:5px solid {N};border-radius:22px;display:flex;overflow:hidden;box-shadow:6px 6px 0 {N}"><div style="flex:1;padding:16px 20px"><div style="font-family:Baloo;font-size:28px;color:{P}">BOARDING PASS</div><div style="font-size:22px;font-weight:900;margin-top:6px">FURY ✈ TOKYO</div><div style="font-size:20px;font-weight:800;margin-top:10px;opacity:.8">GATE 12 · SEAT 7A</div><div style="height:26px;margin-top:12px;background:repeating-linear-gradient(90deg,{N} 0 4px,#fff 4px 8px,{N} 8px 10px,#fff 10px 16px)"></div></div><div style="width:80px;background:{P};border-left:4px dashed {N}"></div></div>', -6, 4),
    fz("yay", 520, 190, 260))
S["gate"] = scene(AIRPORT, window(440, 110, 420, 240, "🛫"),
    sign("GATE 12 ➜", 480, 24, 46, "#FFD84D", N), fz("point", 90, 160, 290), label("Boarding now", 120, 420, 28, D))
S["suitcase"] = scene(ROOM, fz("oops", 90, 160, 270),
    at(400, 120, f'<div style="width:300px;height:290px;background:#2F7DE1;border:6px solid {N};border-radius:34px;position:relative;box-shadow:8px 8px 0 {N}"><div style="position:absolute;left:100px;top:-46px;width:100px;height:46px;border:8px solid {N};border-bottom:none;border-radius:20px 20px 0 0"></div><span style="position:absolute;left:30px;top:40px;font-size:60px">🌸</span><span style="position:absolute;right:30px;top:120px;font-size:56px">⭐</span><span style="position:absolute;left:50px;bottom:30px;font-size:50px">🗼</span></div>', 6),
    sign("50 kg!", 690, 70, 34, "#E53935", "#fff", 10), emo("💦", 300, 120, 60))
S["security check"] = scene(AIRPORT,
    at(330, 40, f'<div style="width:260px;height:360px;border:26px solid #8A97A8;border-bottom:none;border-radius:30px 30px 0 0;box-shadow:inset 0 0 0 4px {N}"></div>', z=2),
    sign("SCAN", 405, 10, 28, "#E53935"), fz("wave", 345, 140, 230, z=4),
    belt(600, 330, 270), emo("🎒", 640, 230, 100), emo("💻", 760, 250, 80), sign("SECURITY", 40, 40, 32), emo("👮", 70, 220, 130))
S["delayed"] = scene(AIRPORT, board("DEPARTURES", [("TOKYO   10:30", "DELAYED", "#FF4D4D"), ("SEOUL   11:05", "ON TIME", "#4DE38A"), ("PARIS   11:40", "ON TIME", "#4DE38A")], 380, 40, 470),
    fz("oops", 60, 150, 280), emo("⏰", 420, 300, 110), label("+2 hours 😩", 560, 340, 40, "#E53935"))
S["departure"] = scene(AIRPORT, board("DEPARTURES 🛫", [("FY 101  TOKYO", "10:30", "#FFD84D"), ("FY 205  SEOUL", "11:05", "#FFD84D"), ("FY 330  PARIS", "11:40", "#FFD84D"), ("FY 412  NEW YORK", "12:15", "#FFD84D")], 380, 30, 480),
    fz("point", 60, 160, 290))
S["baggage claim"] = scene(AIRPORT, sign("BAGGAGE CLAIM 🛄", 360, 24, 36), belt(250, 330, 620),
    emo("🧳", 300, 220, 110), emo("💼", 480, 245, 90), emo("🧳", 660, 220, 110, -8), fz("wave", 40, 150, 270))

# ---------- Tuesday: stronger words ----------
S["exhausted"] = scene(OFFICE, window(600, 40, 230, 170, "🌙"), counter(330, 300, 520, 100, "#B9875E"),
    emo("💻", 430, 200, 110), emo("☕", 590, 240, 60), emo("☕", 660, 250, 50), emo("☕", 720, 245, 55),
    fz("oops", 80, 150, 270), label("Zzz...", 220, 60, 48, "#7A6FD0"), sign("11:58 PM", 610, 220, 26, "#fff", N))
S["starving"] = scene(ROOM, counter(280, 320, 580, 80, "#C98B5B"),
    at(460, 240, f'<div style="width:200px;height:90px;border-radius:50%;background:#fff;border:5px solid {N}"></div>'), emo("🍴", 680, 220, 80),
    fz("oops", 70, 150, 270), bubble("GRRR... 😫", 300, 70, 34), at(560, 30, f'<div style="width:220px;height:170px;border-radius:50%;background:#fff;border:4px dashed {N};display:flex;align-items:center;justify-content:center;font-size:96px">🍔</div>'))
S["thrilled"] = scene(ROOM, paper(450, 60, 260, 300, "TEST RESULT", 6, 3, extra=f'<div style="font-family:Baloo;font-size:110px;color:#1BAA5C;text-align:center;line-height:1.2">A+</div>'),
    fz("yay", 90, 140, 280), emo("🎉", 740, 60, 90), emo("🎊", 360, 40, 70), emo("⭐", 760, 300, 60))
S["excellent"] = scene(MEET, at(380, 40, f'<div style="width:460px;height:300px;background:#fff;border:6px solid {N};border-radius:16px;position:relative"><div style="position:absolute;left:30px;top:20px;font-family:Baloo;font-size:30px">TEAM SCORE</div><svg width="440" height="230" style="position:absolute;left:10px;top:60px"><polyline points="20,200 110,160 200,170 290,90 400,30" fill="none" stroke="{P}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="400" cy="30" r="14" fill="#FFD84D" stroke="{N}" stroke-width="4"/></svg></div>'),
    fz("yay", 70, 150, 270), label("⭐⭐⭐⭐⭐", 440, 360, 46))
S["huge"] = scene(ROOM, emo("🐘", 380, 20, 330), emo("🐭", 820, 330, 50), fz("point", 50, 170, 250),
    label("HUGE", 720, 80, 54, D), label("tiny", 790, 290, 26, "#888"))
S["crucial"] = scene(MEET, at(440, 50, f'<div style="width:220px;height:220px;border-radius:50%;background:#fff;border:8px solid {N};position:relative"><div style="position:absolute;left:104px;top:30px;width:12px;height:80px;background:{N};border-radius:6px"></div><div style="position:absolute;left:104px;top:100px;width:70px;height:12px;background:{P};border-radius:6px"></div></div>'),
    emo("🤝", 690, 230, 120), sign("TIMING = KEY 🔑", 420, 330, 32, "#FFD84D", N), fz("warn", 70, 150, 270))
S["swamped"] = scene(OFFICE, counter(300, 330, 560, 70, "#B9875E"),
    *[paper(380 + (i % 2) * 14, 280 - i * 34, 230, 60, "", (i % 3 - 1) * 4, 1, z=3 + i) for i in range(7)],
    sign("INBOX 99+", 650, 60, 34, "#E53935"), emo("📞", 680, 220, 70), fz("oops", 60, 150, 270), emo("💦", 250, 110, 56))

# ---------- Saturday: work & deal ----------
S["meet halfway"] = scene(MEET, sign("$5,000", 60, 50, 40, "#fff", N), sign("$4,500", 690, 50, 40, "#fff", N),
    label("➜", 290, 50, 70, D), label("⬅", 560, 50, 70, D), sign("$4,750 🤝", 360, 150, 44, P, "#fff"),
    fz("point", 80, 200, 240), emo("🧑🏻", 690, 240, 140))
S["get back to you"] = scene(OFFICE, at(450, 60, f'<div style="width:190px;height:300px;background:{N};border-radius:34px;border:6px solid #000;padding:24px 14px"><div style="background:#fff;border-radius:16px;padding:10px;font-size:20px;font-weight:900">Partner: Deal? 🤔</div><div style="background:{P};color:#fff;border-radius:16px;padding:10px;font-size:20px;font-weight:900;margin-top:12px">Let me get back to you! ⏳</div></div>', 4),
    emo("📅", 700, 120, 110), label("tomorrow ✔", 680, 250, 30, "#1BAA5C"), fz("think", 80, 150, 270))
S["works"] = scene(MEET, at(470, 40, f'<div style="width:300px;background:#fff;border:6px solid {N};border-radius:20px;overflow:hidden"><div style="background:{P};color:#fff;font-family:Baloo;font-size:34px;text-align:center;padding:6px">TUESDAY</div><div style="font-family:Baloo;font-size:80px;text-align:center">3 PM</div></div>'),
    emo("✅", 700, 230, 120), fz("yay", 90, 140, 270), bubble("That works for me!", 380, 330, 30))
S["timeline"] = scene(OFFICE, at(330, 210, f'<div style="width:520px;height:12px;background:{N};border-radius:6px"></div>'),
    *[at(330 + i * 160, 180, f'<div style="text-align:center;width:80px;margin-left:-30px"><div style="font-size:50px">{f}</div><div style="width:26px;height:26px;border-radius:50%;background:{P};border:5px solid {N};margin:4px auto"></div><div style="font-weight:900;font-size:26px">{m}</div></div>') for i, (f, m) in enumerate([("🚩", "JAN"), ("📦", "MAR"), ("🚀", "JUN"), ("🏁", "SEP")])],
    sign("PROJECT TIMELINE", 400, 40, 34), fz("think", 50, 150, 260))
S["in writing"] = scene(OFFICE, paper(430, 30, 330, 360, "AGREEMENT", -3, 7,
    extra=f'<div style="font-family:cursive;font-size:40px;color:{D};margin-top:10px">Fury ✍️</div>'),
    emo("🖊️", 720, 260, 90), fz("warn", 80, 150, 270))
S["point"] = scene(MEET, counter(250, 330, 600, 70, "#B9875E"), emo("🧑🏻", 640, 150, 150), bubble("My idea is... 💡", 560, 40, 30, tail="right"),
    fz("listen", 140, 140, 270))
S["flexibility"] = scene(ROOM, at(430, 60, f'<div style="width:300px;height:170px;background:#FFD84D;border:6px solid {N};border-radius:20px 60px 60px 20px;display:flex;align-items:center;justify-content:center;font-family:Baloo;font-size:56px;transform:rotate(-6deg)">$5,000</div>'),
    label("⬅ ➜", 520, 260, 70, D), label("$4,500 ... $5,000", 450, 350, 34, N), fz("point", 70, 150, 270))

# ---------- Wednesday video (meaning helpers) ----------
S["comfortable"] = scene(ROOM, at(400, 170, f'<div style="width:420px;height:150px;background:{P};border:6px solid {N};border-radius:40px 40px 20px 20px"></div>'),
    at(380, 110, f'<div style="width:460px;height:90px;background:#ff8fd0;border:6px solid {N};border-radius:40px"></div>'), emo("😌", 560, 40, 90), fz("listen", 80, 150, 270))
S["vegetable"] = scene(ROOM, emo("🥕", 420, 120, 130, -20), emo("🥦", 560, 110, 130), emo("🍅", 700, 160, 110), emo("🥬", 470, 260, 100), fz("listen", 80, 150, 270))
S["Wednesday"] = scene(OFFICE, at(370, 80, "".join(f'<div style="display:inline-block;width:88px;margin:4px;text-align:center;background:{P if d=="WED" else "#fff"};color:{"#fff" if d=="WED" else N};border:4px solid {N};border-radius:14px;font-family:Baloo;font-size:30px;padding:16px 0">{d}</div>' for d in ["MON", "TUE", "WED", "THU", "FRI"])),
    label("We<s style='color:#E53935'>d</s>n<s style='color:#E53935'>e</s>sday", 420, 230, 54), fz("listen", 60, 150, 270))
S["chocolate"] = scene(ROOM, emo("🍫", 470, 80, 200, -10), emo("😋", 700, 60, 90), fz("listen", 80, 150, 270))
S["interesting"] = scene(OFFICE, emo("📖", 470, 110, 170), emo("✨", 450, 70, 70), emo("🤩", 680, 70, 90), fz("listen", 80, 150, 270))

# ---------- Sunday recap reuses ----------
S["to go"] = scene(ROOM, counter(280, 320, 580, 80, "#C98B5B", "FURY'S CAFÉ"), emo("🥤", 520, 150, 150), sign("TO GO ✔", 680, 140, 34, P), fz("speak", 70, 150, 270))
S["lend"] = scene(ROOM, emo("🖊️", 420, 120, 120, 20), label("➜", 520, 140, 90, D), emo("🧑🏻", 650, 120, 150), fz("point", 80, 150, 270))
