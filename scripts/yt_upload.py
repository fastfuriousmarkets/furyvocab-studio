#!/usr/bin/env python3
"""Upload one video from R2 to YouTube with the owner's own API project (free).

Reads one job (JSON) from the env var JOB or the file given as argument:
  {"r2_key": "week/.../x.mp4" OR "url": "https://...mp4",
   "cover_key": "week/.../x_cover.jpg" OR "cover_url": "https://...jpg" (optional),
   "title": "...", "description": "...", "tags": [...], "categoryId": "27",
   "privacy": "public" | "private" | "unlisted", "publishAt": "2026-12-20T23:30:00Z" (optional)}
publishAt needs privacy "private"; YouTube makes it public at that time.

After upload it reads the video back and prints its real status, so a lock to
private by YouTube is visible at once (line "RESULT ...").

env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, CLOUDFLARE_API_TOKEN, R2 (objects base URL)
"""
import json, os, sys, time, urllib.parse, urllib.request


def token():
    body = urllib.parse.urlencode(dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                       refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token")).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", body))["access_token"]


def fetch(job, key_field, url_field):
    """A file from R2 (key) or from a public https URL (url), e.g. fastfuriousmarkets.com/social/lo-X/..."""
    if job.get(url_field):
        return urllib.request.urlopen(urllib.request.Request(job[url_field], headers={"User-Agent": "fury-yt"})).read()
    return r2(job[key_field])


def r2(key):
    req = urllib.request.Request(os.environ["R2"] + "/" + urllib.parse.quote(key),
                                 headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"]})
    return urllib.request.urlopen(req).read()


def upload(job, tok):
    data = fetch(job, "r2_key", "url")
    print("video bytes:", len(data))
    status = {"privacyStatus": job.get("privacy", "public"), "selfDeclaredMadeForKids": False}
    if job.get("publishAt"):
        status.update(privacyStatus="private", publishAt=job["publishAt"])
    meta = {"snippet": {"title": job["title"][:100], "description": job.get("description", "")[:5000],
                        "tags": job.get("tags", []), "categoryId": str(job.get("categoryId", "27"))},
            "status": status}
    init = urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(meta).encode(), method="POST",
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))})
    loc = urllib.request.urlopen(init).headers["Location"]
    up = urllib.request.Request(loc, data=data, method="PUT",
                                headers={"Authorization": "Bearer " + tok, "Content-Type": "video/mp4"})
    vid = json.load(urllib.request.urlopen(up))["id"]
    print("uploaded:", vid, "https://youtu.be/" + vid)

    if job.get("cover_key") or job.get("cover_url"):
        try:
            img = fetch(job, "cover_key", "cover_url")
            t = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                                       data=img, method="POST",
                                       headers={"Authorization": "Bearer " + tok, "Content-Type": "image/jpeg"})
            urllib.request.urlopen(t)
            print("thumbnail: set")
        except Exception as e:
            print("thumbnail: not set:", e)

    st = {}
    for _ in range(int(os.environ.get("YT_WAIT_ROUNDS", "6"))):
        time.sleep(30)
        r = urllib.request.Request(
            "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(dict(part="status,processingDetails", id=vid)),
            headers={"Authorization": "Bearer " + tok})
        items = json.load(urllib.request.urlopen(r)).get("items", [])
        if not items:
            continue
        st = items[0]["status"]
        print("status:", json.dumps(st))
        if st.get("uploadStatus") in ("processed", "rejected", "failed"):
            break
    print("RESULT", json.dumps({"id": vid, "asked": status["privacyStatus"], "now": st.get("privacyStatus"),
                                "upload": st.get("uploadStatus"), "reason": st.get("rejectionReason") or st.get("failureReason")}))
    return vid, st


def main():
    job = json.loads(os.environ["JOB"]) if os.environ.get("JOB") else json.load(open(sys.argv[1]))
    upload(job, token())


if __name__ == "__main__":
    main()
