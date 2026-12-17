#!/usr/bin/env python3
"""Safety net: any API upload whose air time has passed but is still private gets set public.
Needed because YouTube sometimes does not flip a scheduled (publishAt) video on time.
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN_FV, YT_REFRESH_TOKEN_FM, YT_REFRESH_TOKEN_FMG"""
import datetime as dt, json, os, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VN = dt.timezone(dt.timedelta(hours=7))
CH = {"FV": {"FuryVocab", "UCKyxbU2G8CaFDUUwxGij0vA"}, "FM": {"Fury Markets", "UC3PAROzFuF6AAFBSkdYiQpg"},
      "FMG": {"Fury Markets Global", "UCXdiMQHFLA4in9eGpjzVHog"}}
def token(rt):
    b = urllib.parse.urlencode(dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                    refresh_token=rt, grant_type="refresh_token")).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", b))["access_token"]
now = dt.datetime.now(dt.timezone.utc)
q = json.load(open(os.path.join(ROOT, "yt_queue.json")))["queue"]
for key, names in CH.items():
    ids = [i["yt_video"] for i in q if i.get("via") == "api" and i.get("yt_video") and i.get("channel") in names
           and dt.datetime.strptime(i["air"], "%Y-%m-%d %H:%M").replace(tzinfo=VN) <= now - dt.timedelta(minutes=5)
           and dt.datetime.strptime(i["air"], "%Y-%m-%d %H:%M").replace(tzinfo=VN) >= now - dt.timedelta(days=3)]
    if not ids: continue
    tok = token(os.environ["YT_REFRESH_TOKEN_" + key]); H = {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}
    r = urllib.request.Request("https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(dict(part="status", id=",".join(ids[:50]))), headers=H)
    for v in json.load(urllib.request.urlopen(r)).get("items", []):
        if v["status"].get("privacyStatus") == "private":
            body = {"id": v["id"], "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
            urllib.request.urlopen(urllib.request.Request("https://www.googleapis.com/youtube/v3/videos?part=status",
                                                          data=json.dumps(body).encode(), method="PUT", headers=H))
            print("made public:", key, v["id"])
    print(key, "checked", len(ids))
