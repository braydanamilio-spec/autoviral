#!/usr/bin/env python3
"""Facebook Page NATIVE video (16:9 long-form) with scheduled_publish_time — stdlib, Graph API resumable upload.
Reels (scripts/fb_reel_post.py) are for short vertical clips; long videos go to /{page-id}/videos as a normal Page video post.
Tokens from env / .env (FB_PAGE_ID_<KEY>, FB_PAGE_TOKEN_<KEY>), never printed. DRY-RUN by default.
--send needs --schedule-at (no publish-now path) AND the video approved by the owner: stage 'approved' in
pipeline/data/review/videos.json, or --approved <slug.lang> given by a human who has the owner's OK.
  python3 scripts/fb_video_post.py --meta out/release/rag.vi.meta.json --video voice-samples/review/<run>/rag.vi.mp4 --yt <YouTube id> [--send --approved rag.vi]
The schedule time is the meta's publish_at (same moment as the YouTube premiere); --schedule-at overrides."""
import argparse, datetime, json, os, sys, urllib.error, urllib.request, uuid
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
G = "https://graph-video.facebook.com/v21.0"


def env(k):
    if os.environ.get(k): return os.environ[k]
    p = os.path.join(R, ".env")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            if ln.startswith(k + "="): return ln.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def multipart(fields, file_field=None, data=None):
    b = uuid.uuid4().hex; out = []
    for k, v in fields.items(): out += [("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (b, k, v)).encode()]
    if file_field: out += [("--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"chunk\"\r\nContent-Type: application/octet-stream\r\n\r\n" % (b, file_field)).encode(), data, b"\r\n"]
    out.append(("--%s--\r\n" % b).encode()); return b"".join(out), "multipart/form-data; boundary=" + b


def post(url, fields, tok, file_field=None, data=None):
    body, ct = multipart(dict(fields, access_token=tok), file_field, data)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, headers={"Content-Type": ct}, method="POST"), timeout=900) as r: txt = r.read().decode()
    except urllib.error.HTTPError as e: txt = e.read().decode("utf-8", "replace")
    return json.loads(txt.replace(tok, "***"))


def approved(sid):
    try: V = {i["id"]: i for i in json.load(open(os.path.join(R, "pipeline", "data", "review", "videos.json"), encoding="utf-8"))["items"]}
    except (OSError, ValueError): return False
    return V.get(sid, {}).get("stage") == "approved"


def main(a=None):
    p = argparse.ArgumentParser(); p.add_argument("--meta", required=True); p.add_argument("--video", required=True); p.add_argument("--thumb"); p.add_argument("--yt", help="YouTube video id (fills the caption link)")
    p.add_argument("--schedule-at"); p.add_argument("--approved", action="append", default=[]); p.add_argument("--send", action="store_true")
    o = p.parse_args(a); M = json.load(open(o.meta, encoding="utf-8")); sid = "%s.%s" % (M["slug"], M["lang"]); key = M["lang"].upper().replace("-", "_")
    at = datetime.datetime.fromisoformat((o.schedule_at or M["publish_at"]).replace("Z", "+00:00")); ts = int(at.timestamp())
    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    if not (now + 600 <= ts <= now + 75 * 86400): sys.exit("schedule must be 10 min .. 75 days ahead (Facebook limit): %s" % at.isoformat())
    pid, tok = env("FB_PAGE_ID_" + key), env("FB_PAGE_TOKEN_" + key); size = os.path.getsize(o.video)
    caption = M.get("fb_caption") or M["description"]
    PH = "(link added after upload)"
    if o.yt: caption = caption.replace(PH, "https://youtu.be/" + o.yt)
    print("[%s] %s -> Page %s (%s) native video, SCHEDULED %s UTC, %.1f MB, caption %d chars%s" % ("SEND" if o.send else "DRY-RUN", sid, key, "id+token ok" if pid and tok else "MISSING FB_PAGE_ID/TOKEN_" + key,
          datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"), size / 1e6, len(caption), "" if approved(sid) or sid in o.approved else "; NOT approved yet (send refused)"))
    if not o.send: return
    if not (approved(sid) or sid in o.approved): sys.exit("REFUSED: %s is not approved by the owner" % sid)
    if PH in caption: sys.exit("REFUSED: pass --yt <YouTube id> so the caption links the video")
    if not (pid and tok): sys.exit("missing FB_PAGE_ID_%s / FB_PAGE_TOKEN_%s" % (key, key))
    s = post("%s/%s/videos" % (G, pid), {"upload_phase": "start", "file_size": size}, tok)
    if "upload_session_id" not in s: sys.exit("start failed: %s" % s)
    sess, vid, st, en = s["upload_session_id"], s["video_id"], int(s["start_offset"]), int(s["end_offset"])
    with open(o.video, "rb") as f:
        while st < en:
            f.seek(st); r = post("%s/%s/videos" % (G, pid), {"upload_phase": "transfer", "upload_session_id": sess, "start_offset": st}, tok, "video_file_chunk", f.read(en - st))
            if "start_offset" not in r: sys.exit("transfer failed: %s" % r)
            st, en = int(r["start_offset"]), int(r["end_offset"])
    fin = {"upload_phase": "finish", "upload_session_id": sess, "title": M["title"], "description": caption, "published": "false", "scheduled_publish_time": ts}
    r = post("%s/%s/videos" % (G, pid), fin, tok)
    print("facebook video_id", vid, "scheduled" if r.get("success") else r)


if __name__ == "__main__": main()
