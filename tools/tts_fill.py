# Fills the English site's AI voice cache with FREE edge-tts audio for sentences that hit the
# Workers AI free limit. The site API queues them (KV ttsq:), this script makes the mp3 and uploads it.
# The queue key is read from Cloudflare KV (ff-english-html, cfg:ttsq_key) with the CF token secret.
import asyncio, hashlib, json, os, urllib.request
import edge_tts
API = "https://english.fastfuriousmarkets.com/api/ttsq"
CFKV = "https://api.cloudflare.com/client/v4/accounts/%s/storage/kv/namespaces/9ccb5a89661f40ae9b2d1e5431bed604/values/cfg:ttsq_key"
VOICES = {"helena": "en-US-AvaNeural", "hera": "en-US-EmmaNeural", "orion": "en-US-AndrewNeural", "apollo": "en-US-BrianNeural"}
def get(url, headers, data=None):
    r = urllib.request.Request(url, data=data, headers={**headers, "User-Agent": "ff-tts-fill"}, method="POST" if data else "GET")
    with urllib.request.urlopen(r, timeout=60) as f: return f.read()
KEY = get(CFKV % os.environ["CLOUDFLARE_ACCOUNT_ID"], {"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"]}).decode().strip()
H = {"X-Q-Key": KEY}
async def one(it):
    v, t, k = it.get("v") or "helena", it.get("t") or "", it["k"]
    if not t or hashlib.sha256((v + "|" + t).encode()).hexdigest()[:40] != k: return False
    buf = b""
    async for c in edge_tts.Communicate(t, VOICES.get(v, VOICES["helena"])).stream():
        if c["type"] == "audio": buf += c["data"]
    if len(buf) < 800: return False
    get(API + "?k=" + k, H, buf); return True
async def main():
    items = json.loads(get(API, H) or b"[]"); ok = 0
    for it in items:
        try: ok += await one(it)
        except Exception as e: print("fail", it.get("k"), e)
    print(f"queue {len(items)}, filled {ok}")
asyncio.run(main())
