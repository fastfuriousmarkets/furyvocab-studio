# Compact script format: one line per speaker turn, "F text" or "L text", end with |p for a listener pause.
def part(key, title, scene, text):
    out = []
    for ln in text.strip().split("\n"):
        who, t = ln.strip().split(" ", 1)
        sp = {"F": "Fury", "L": "Leo"}[who]
        out.append((sp, t[:-2].strip(), "pause") if t.endswith("|p") else (sp, t))
    return (key, title, scene, out)
