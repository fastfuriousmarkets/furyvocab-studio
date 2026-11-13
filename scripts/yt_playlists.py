#!/usr/bin/env python3
"""Put new @FuryVocab uploads into the right playlist, automatically and for free.

Uses the YouTube Data API (playlistItems.insert, 50 quota units each; free
daily quota is 10,000). Reads rules from playlists.json at the repo root:

  {"rules": [{"match": "regex on the video title", "playlist": "exact playlist title"}]}

First matching rule wins. Videos already in that playlist are skipped, so the
script is safe to run many times a day. Unmatched videos and the channel's
playlist titles are printed, so a missing rule is easy to add.

env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (scope: youtube)
usage: python3 scripts/yt_playlists.py [--dry] [--recent 50]
"""
import json, os, re, sys, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def token():
    body = urllib.parse.urlencode(dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                       refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token")).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", body))["access_token"]


def call(tok, path, params, body=None):
    url = API + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"},
                                 method="POST" if body else "GET")
    return json.load(urllib.request.urlopen(req))


def pages(tok, path, params, limit=500):
    out, p = [], dict(params, maxResults=50)
    while len(out) < limit:
        r = call(tok, path, p); out += r.get("items", [])
        if "nextPageToken" not in r: break
        p["pageToken"] = r["nextPageToken"]
    return out


def main():
    dry = "--dry" in sys.argv
    recent = int(sys.argv[sys.argv.index("--recent") + 1]) if "--recent" in sys.argv else 50
    rules = json.load(open(os.path.join(ROOT, "playlists.json")))["rules"]
    tok = token()
    ch = call(tok, "channels", dict(part="contentDetails,snippet", mine="true"))["items"][0]
    print("channel:", ch["snippet"]["title"])
    pls = {p["snippet"]["title"]: p["id"] for p in pages(tok, "playlists", dict(part="snippet", mine="true"))}
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    vids = pages(tok, "playlistItems", dict(part="snippet", playlistId=uploads), limit=recent)[:recent]
    members = {}
    added = 0
    for v in vids:
        vid, title = v["snippet"]["resourceId"]["videoId"], v["snippet"]["title"]
        rule = next((r for r in rules if re.search(r["match"], title, re.I)), None)
        if not rule:
            print("no rule:", title); continue
        pid = pls.get(rule["playlist"])
        if not pid:
            print("playlist not found:", rule["playlist"]); continue
        if pid not in members:
            members[pid] = {i["snippet"]["resourceId"]["videoId"] for i in pages(tok, "playlistItems", dict(part="snippet", playlistId=pid), limit=2000)}
        if vid in members[pid]: continue
        print(("would add" if dry else "add"), title, "->", rule["playlist"])
        if not dry:
            call(tok, "playlistItems", dict(part="snippet"),
                 {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            members[pid].add(vid); added += 1
    print("playlists on channel:", " | ".join(pls))
    print("added:", added)


if __name__ == "__main__":
    main()
