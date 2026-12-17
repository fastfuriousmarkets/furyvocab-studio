#!/usr/bin/env python3
"""Send YouTube items of yt_queue.json with Joy's own API project (free, no daily cap of 3).

Handles only items that carry an "api" job (see scripts/yt_upload.py for its fields).
Old items without "api" stay with the vidIQ queue task until they run out.
Picks pending api items of one channel whose "air" (GMT+7, "YYYY-MM-DD HH:MM") is within
the next 48 hours, uploads them scheduled for that air time (publishAt), and marks them done.
An item whose air time has already passed is uploaded public at once.

env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, CLOUDFLARE_API_TOKEN, R2, CHANNEL
"""
import datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from yt_upload import token, upload

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALIASES = {"FuryVocab": {"FuryVocab", "UCKyxbU2G8CaFDUUwxGij0vA"},
           "Fury Markets": {"Fury Markets", "UC3PAROzFuF6AAFBSkdYiQpg"},
           "Fury Markets Global": {"Fury Markets Global", "UCXdiMQHFLA4in9eGpjzVHog"}}
VN = dt.timezone(dt.timedelta(hours=7))


def main():
    ch = os.environ["CHANNEL"]
    path = os.path.join(ROOT, "yt_queue.json")
    q = json.load(open(path))
    now = dt.datetime.now(dt.timezone.utc)
    todo = []
    for it in q["queue"]:
        if it.get("status") != "pending" or "api" not in it or it.get("channel") not in ALIASES[ch]:
            continue
        air = dt.datetime.strptime(it["air"], "%Y-%m-%d %H:%M").replace(tzinfo=VN).astimezone(dt.timezone.utc)
        if air <= now + dt.timedelta(hours=48):
            todo.append((air, it))
    todo.sort(key=lambda x: x[0])
    print(ch, "items to send:", len(todo))
    if not todo:
        return
    tok = token()
    os.environ.setdefault("YT_WAIT_ROUNDS", "1")
    for air, it in todo:
        job = dict(it["api"])
        if air > now + dt.timedelta(minutes=20):
            job["publishAt"] = air.strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            job["privacy"] = "public"
        try:
            vid, _ = upload(job, tok)
        except Exception as e:
            print("FAILED", it["item"], e)
            continue
        it.update(status="done", sent=now.strftime("%Y-%m-%d"), via="api", yt_video=vid)
        json.dump(q, open(path, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
