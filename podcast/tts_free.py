"""Free voiceover for FuryVocab (replaces the paid Workers AI fv-tts worker, 25/11/2026).

fetch(voice, text, path) writes an mp3. Engine: edge-tts (Microsoft neural voices, no key, no cost),
runs fine on GitHub Actions. The old fv-tts worker is only used as a last resort when edge-tts fails
3 times for one line, so a broken line never breaks a whole video (set FV_TTS_PAID_FALLBACK=0 to forbid it).

Voice map keeps the old names so specs do not change:
  helena (Fury) -> en-US-AvaNeural      orion (Leo) -> en-US-AndrewNeural
"""
import asyncio, os, subprocess, sys, time, urllib.parse

VOICES = {
    "helena": ("en-US-AvaNeural", "+0%"),
    "orion": ("en-US-AndrewNeural", "+0%"),
}
_HERE = os.path.dirname(os.path.abspath(__file__))


def _key():
    k = os.environ.get("FV_TTS_KEY", "").strip()
    if k:
        return k
    for p in (os.path.join(_HERE, ".ttskey"), "/home/claude/fv/pod/.ttskey"):
        if os.path.exists(p):
            return open(p).read().strip()
    return ""


def _ok(f):
    return os.path.exists(f) and os.path.getsize(f) > 2000


def fetch(v, t, f):
    """Write speech for text t in voice v to mp3 file f. Returns the engine used."""
    if _ok(f):
        return "cache"
    voice, rate = VOICES.get(v, VOICES["helena"])
    err = None
    for i in range(3):
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(t, voice, rate=rate).save(f))
            if _ok(f):
                return "edge"
        except Exception as e:  # network hiccup or rate limit: wait and retry
            err = e
        time.sleep(2 + 3 * i)
    key = _key()
    if key and os.environ.get("FV_TTS_PAID_FALLBACK", "1") == "1":
        print(f"TTS FALLBACK (paid worker) for: {t[:60]!r} ({err})", file=sys.stderr)
        u = "https://fv-tts.summerbabie2004.workers.dev/?" + urllib.parse.urlencode({"v": v, "t": t})
        subprocess.run(["curl", "-sS", "-m", "90", "-H", "X-Key: " + key, "-o", f, u])
        if _ok(f):
            return "worker"
    raise RuntimeError(f"TTS failed for {t[:60]!r}: {err}")


if __name__ == "__main__":
    # quick test: python3 tts_free.py out_dir
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/tts_test"
    os.makedirs(out, exist_ok=True)
    for v, t in [("helena", "Hi, I'm Fury! Today we learn five words that most people say wrong. Ready?"),
                 ("orion", "And I'm Leo. Could I get the check, please? Let's practice that together.")]:
        print(v, fetch(v, t, os.path.join(out, f"{v}.mp3")))
