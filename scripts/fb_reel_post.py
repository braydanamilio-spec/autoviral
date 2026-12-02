#!/usr/bin/env python3
"""Facebook Page Reels via Graph API (stdlib) — direct path (no GrabCast, no YouTube quota).
Tokens come from .env (FB_PAGE_ID_<KEY>, FB_PAGE_TOKEN_<KEY>); never printed. Output = ids/status only.

Safe by default: DRY-RUN. --send uploads as a DRAFT reel (video_state=DRAFT, not visible to the public).
--schedule-at ISO (with --send) schedules it (SCHEDULED) ONLY if `<lang>.<kind>` is `approved` in
pipeline/data/items/<story>/state.json (or --approved-id story:lang.kind). There is no "publish now" path.

  python3 scripts/fb_reel_post.py --check [--lang en]                       # GET /{page-id}?fields=name (read-only)
  python3 scripts/fb_reel_post.py --story s-1 --lang en --video out/x.mp4 --description "..." --tags ai,tools   # dry-run
  ... --send                                  # DRAFT reel
  ... --send --schedule-at 2026-12-05T15:00:00Z   # scheduled (needs approved)
"""
import argparse, datetime, json, os, sys, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grabcast_post as gp   # reuse: approved(), DISC, guard_*, key_of(), R

G = "https://graph.facebook.com/v21.0"
ENV = gp.load_env()
for k, v in os.environ.items():
    if k.startswith("FB_"): ENV[k] = v
FILE_ENV = {}
_p = os.path.join(gp.R, ".env")
if os.path.exists(_p):
    for ln in open(_p, encoding="utf-8"):
        if "=" in ln and not ln.lstrip().startswith("#"):
            k, v = ln.strip().split("=", 1); FILE_ENV[k.strip()] = v.strip().strip('"').strip("'")
def env(k): return os.environ.get(k) or FILE_ENV.get(k)

def call(method, url, body=None, headers=None, token=None):
    h = dict(headers or {})
    data = None
    if body is not None: data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=600) as r: txt = r.read().decode("utf-8", "replace"); st = r.status
    except urllib.error.HTTPError as e: txt = e.read().decode("utf-8", "replace"); st = e.code
    except Exception as e: return 599, {"error": "network"}
    if token: txt = txt.replace(token, "***")
    try: return st, json.loads(txt)
    except Exception: return st, {"raw": txt[:200]}

def fberr(d):
    e = d.get("error") if isinstance(d, dict) else None
    return f"{e.get('code')}/{e.get('error_subcode','')} {str(e.get('message',''))[:120]}" if isinstance(e, dict) else str(d)[:120]

def creds(lang):
    k = gp.key_of(lang)
    return env("FB_PAGE_ID_" + k), env("FB_PAGE_TOKEN_" + k)

def check(langs):
    for l in langs:
        pid, tok = creds(l)
        if not pid or not tok: print(l, "missing FB_PAGE_ID/TOKEN"); continue
        st, d = call("GET", f"{G}/{pid}?" + urllib.parse.urlencode({"fields": "name", "access_token": tok}), token=tok)
        print(l, "page", pid, "OK name=" + str(d.get("name")) if st < 400 else "ERR " + fberr(d))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true"); ap.add_argument("--story"); ap.add_argument("--lang"); ap.add_argument("--kind", default="short", choices=["short"])
    ap.add_argument("--video"); ap.add_argument("--description", default=""); ap.add_argument("--tags", default="")
    ap.add_argument("--schedule-at"); ap.add_argument("--approved-id", action="append", default=[]); ap.add_argument("--send", action="store_true")
    a = ap.parse_args()
    if a.check: return check([a.lang] if a.lang else list(gp.DISC))
    for need in ("story", "lang", "video"):
        if not getattr(a, need): ap.error(f"--{need} required")
    if a.lang not in gp.DISC: ap.error("lang must be one of " + ",".join(gp.DISC))
    if not os.path.exists(a.video): sys.exit("video not found")
    sched = bool(a.schedule_at)
    if sched and not a.send: ap.error("--schedule-at needs --send")
    ts = None
    if sched:
        if not gp.approved(a.story, a.lang, a.kind, a.approved_id):
            sys.exit(f"REFUSED: {a.story}:{a.lang}.{a.kind} is not 'approved' → draft only")
        d0 = datetime.datetime.fromisoformat(a.schedule_at.replace("Z", "+00:00"))
        if d0.tzinfo is None: d0 = d0.replace(tzinfo=datetime.timezone.utc)
        ts = int(d0.timestamp())
        now = time.time()
        if not (now + 10 * 60 <= ts <= now + 75 * 86400): sys.exit("schedule-at must be 10 min .. 75 days ahead (Facebook rule)")
    pid, tok = creds(a.lang)
    if not pid or not tok: sys.exit("missing FB_PAGE_ID/TOKEN for " + a.lang)
    tags = [t.strip().lstrip("#") for t in a.tags.split(",") if t.strip()]
    desc = "\n\n".join(x for x in [a.description.strip(), gp.DISC[a.lang], " ".join("#" + t for t in tags)] if x)[:2200]
    q = gp.guard_load(); acc = "fb-" + pid
    size = os.path.getsize(a.video)
    print(f"[{'SEND' if a.send else 'DRY-RUN'}] {a.story} {a.lang}.reel → {'SCHEDULED ' + a.schedule_at if sched else 'DRAFT'}; page={pid}; video={size} bytes; guard={'ok' if gp.guard_ok(q, acc, 'facebook_page') else 'REACHED'}")
    if not a.send: return
    if not gp.guard_ok(q, acc, "facebook_page"): sys.exit("daily guard reached")
    st, d = call("GET", f"{G}/{pid}?" + urllib.parse.urlencode({"fields": "name", "access_token": tok}), token=tok)
    if st >= 400: sys.exit("page check failed: " + fberr(d))
    print("page OK", d.get("name"))
    st, s = call("POST", f"{G}/{pid}/video_reels", {"upload_phase": "start", "access_token": tok}, token=tok)
    if st >= 400 or not s.get("upload_url"): sys.exit("start: " + fberr(s))
    vid = s["video_id"]
    req = urllib.request.Request(s["upload_url"], data=open(a.video, "rb").read(), method="POST", headers={"Authorization": "OAuth " + tok, "offset": "0", "file_size": str(size)})
    try: urllib.request.urlopen(req, timeout=900).read()
    except urllib.error.HTTPError as e: sys.exit(f"upload: {e.code}")
    body = {"upload_phase": "finish", "video_id": vid, "description": desc, "access_token": tok,
            "video_state": "SCHEDULED" if sched else "DRAFT"}
    if sched: body["scheduled_publish_time"] = ts
    st, f = call("POST", f"{G}/{pid}/video_reels", body, token=tok)
    if st >= 400: sys.exit("finish: " + fberr(f))
    print("reel video_id", vid, "state", body["video_state"], "ok" if f.get("success", True) else f)
    gp.guard_add(q, acc)

if __name__ == "__main__":
    main()
