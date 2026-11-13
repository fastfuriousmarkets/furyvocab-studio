#!/usr/bin/env python3
"""Put new @FuryVocab uploads into the right playlist, automatically and for free.

Uses the YouTube Data API (playlistItems.insert, 50 quota units each; free
daily quota is 10,000). Reads playlists.json at the repo root: map (exact title -> playlist), rules
(regex -> playlist), create_missing (playlists to create if absent).

First matching rule wins. Videos already in that playlist are skipped, so the
script is safe to run many times a day. Unmatched videos and the channel's
playlist titles are printed, so a missing rule is easy to add.

env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (scope: youtube)
usage: [PLAYLIST_CONFIG=playlists-fm.json] python3 scripts/yt_playlists.py [--dry] [--recent 50]
"""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(t):
    return " ".join(re.sub(r"[^\w ]", "", t.lower()).replace("_", " ").split())


def find(pls, name):
    n = norm(name)
    return pls.get(n) or next((v for k, v in pls.items() if k.startswith(n)), None)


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
    cfg = json.load(open(os.path.join(ROOT, os.environ.get("PLAYLIST_CONFIG", "playlists.json"))))
    rules, tmap = cfg["rules"], cfg.get("map", {})
    tok = token()
    ch = call(tok, "channels", dict(part="contentDetails,snippet", mine="true"))["items"][0]
    print("channel:", ch["snippet"]["title"])
    if cfg.get("channel_id") and cfg["channel_id"] != ch["id"]:
        sys.exit(f"wrong channel: token is for {ch['id']}, config expects {cfg['channel_id']}")
    pls = {norm(p["snippet"]["title"]): p["id"] for p in pages(tok, "playlists", dict(part="snippet", mine="true"))}
    for name in cfg.get("create_missing", []):
        if find(pls, name) or dry: continue
        r = call(tok, "playlists", dict(part="snippet,status"),
                 {"snippet": {"title": name, "description": cfg.get("playlist_description", "")}, "status": {"privacyStatus": "public"}})
        pls[norm(name)] = r["id"]; print("created playlist:", name)
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    vids = pages(tok, "playlistItems", dict(part="snippet", playlistId=uploads), limit=recent)[:recent]
    members = {}
    added = 0
    for v in vids:
        vid, title = v["snippet"]["resourceId"]["videoId"], v["snippet"]["title"]
        target = tmap.get(title) or next((r["playlist"] for r in rules if re.search(r["match"], title, re.I)), None)
        if not target:
            print("no rule:", title); continue
        pid = find(pls, target)
        if not pid:
            print("playlist not found:", target); continue
        if pid not in members:
            try:
                members[pid] = {i["snippet"]["resourceId"]["videoId"] for i in pages(tok, "playlistItems", dict(part="snippet", playlistId=pid), limit=2000)}
            except urllib.error.HTTPError:
                members[pid] = set()  # playlist just created, not readable yet
        if vid in members[pid]: continue
        print(("would add" if dry else "add"), title, "->", target)
        if not dry:
            call(tok, "playlistItems", dict(part="snippet"),
                 {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            members[pid].add(vid); added += 1
    print("playlists on channel:", " | ".join(pls))
    print("added:", added)


if __name__ == "__main__":
    main()
