#!/usr/bin/env python3
"""Print privacy and publish status of YouTube videos (ids comma separated in IDS, or every api item sent in the last 3 days)."""
import datetime as dt, json, os, sys, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from yt_upload import token
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = [i for i in os.environ.get("IDS", "").split(",") if i]
if not ids:
    q = json.load(open(os.path.join(ROOT, "yt_queue.json")))["queue"]
    ids = [i["yt_video"] for i in q if i.get("via") == "api" and i.get("yt_video")]
tok = token()
for k in range(0, len(ids), 50):
    r = urllib.request.Request("https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(
        dict(part="status,snippet", id=",".join(ids[k:k + 50]))), headers={"Authorization": "Bearer " + tok})
    for v in json.load(urllib.request.urlopen(r)).get("items", []):
        s = v["status"]
        print("STATUS", v["id"], s.get("privacyStatus"), s.get("publishAt", "-"), s.get("uploadStatus"), v["snippet"]["title"][:50])
