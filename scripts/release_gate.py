#!/usr/bin/env python3
"""The two owner gates of the A-Z video pipeline (docs/RUNBOOK.md "Duyệt -> giọng -> tải lên").

  voice   [--send]  silent draft approved in /admin (reviews/{id}.stage == visual_approved) -> render-long voiced
                    (qc=enforce) -> QC POST >= 92 -> video-post -> stage final_review
  upload  [--send]  final video approved (reviews/{id}.stage == approved) -> YouTube PRIVATE + publishAt from
                    pipeline/data/schedule/plan.json, thumbnail + srt, containsSyntheticMedia

An approval is valid only for the exact script text the owner saw: sha unchanged AND approval newer than that
draft / voiced render. Nothing here voices with ElevenLabs, sets a video public, or creates a secret. Without
--send both commands only print the plan. Upload also needs config/upload.json real_uploads_enabled + owner_ok.
Reviews come from Firestore (env REVIEW_FIREBASE_SA, read-only role) or --reviews FILE (tests).
"""
import argparse, datetime, glob, json, os, re, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD
import auto_gate as AUTO

R = AD.ROOT
PLAN = os.path.join(R, "pipeline/data/schedule/plan.json")
CFG = os.path.join(R, "config/upload.json")
HARD_CAP = 5                       # uploads per YouTube quota day; the config can only lower it
VOICE_BATCH = 4


def ts(s):
    """ISO time (Z or offset, optional fraction) -> aware datetime, None if unreadable."""
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc)


def quota_day(d):
    return (d - datetime.timedelta(hours=8)).date().isoformat()      # YouTube quota resets at Pacific midnight


def script_path(it):
    return os.path.join(R, "render" if it.get("kind") == "short" else "render/long", "%s.json" % it["id"])


def channel(it):
    """The channel language: Shorts store their script suffix as lang ("en.v3"), the channel is "en"."""
    return str(it.get("lang") or "").split(".")[0]


def suffix(it):
    """render workflow `langs` value: long = language, Short = id minus slug (<lang>.v3; items store only the language)."""
    return it["id"][len(it["slug"]) + 1:] if it.get("kind") == "short" else it["lang"]


def approved_after(review, stage, since):
    """"" when the decision is a clean `stage` approval made after `since`, else the reason."""
    if not review or review.get("stage") != stage:
        return "not %s" % stage
    if review.get("fix"):
        return "owner asked for a fix"
    at, s = ts(review.get("at")), ts(since)
    if not at or not s:
        return "cannot compare approval time with the render time"
    if at <= s:
        return "approval is older than this version: approve again"
    return ""


def approval(it, review, since):
    """"" = the owner approved this voiced version, or the fail-closed automatic gate does (scripts/auto_gate.py, OFF by default)."""
    why = approved_after(review, "approved", since)
    if why and AUTO.allows(it, review):
        return ""
    return AUTO.veto(it, review) if it.get("hold") else why


def voice_check(it, review):
    """"" = voice it now."""
    if it.get("stage") != "draft_silent":
        return "stage %s" % it.get("stage")
    short = (it.get("kind") or "long") != "long"
    if short and not str(it.get("id")).endswith(".v3"):
        return "only v3 Short scripts use the free voice"
    p = script_path(it)
    if not os.path.exists(p):
        return "script missing"
    S = json.load(open(p, encoding="utf-8"))
    if not short and (S.get("tts") != "auto" or S.get("tts_tier") == "hero"):
        return "script does not use the free voice chain (tts must be auto, not hero)"
    if it.get("script_sha") != AD.sha(p):
        return "script changed since the draft: new draft + approval needed"
    why = approved_after(review, "visual_approved", it.get("drafted_at"))
    if why and AUTO.may_voice(it, review):
        return why
    if it.get("voice_failed_at") and approved_after(review, "visual_approved", it["voice_failed_at"]):
        return "last voiced render failed: approve again to retry"
    return ""


def slot_for(plan, cid, now):
    for s in plan.get("slots", []):
        at = ts(s.get("publish_at"))
        if s.get("id") == cid and s.get("kind") == "long" and s.get("own_api_turn") and at and at > now + datetime.timedelta(minutes=30):
            return s
    return None


def uploads_today(items, now):
    return sum(1 for i in items if ts((i.get("upload") or {}).get("at")) and quota_day(ts(i["upload"]["at"])) == quota_day(now))


def upload_check(it, review, plan, now):
    if AUTO.stopped():
        return "EMERGENCY STOP (config/auto_publish.json)"
    if it.get("upload"):
        return "already %s (never uploaded twice)" % it["upload"].get("state")
    if it.get("stage") not in ("final_review", "approved"):
        return "stage %s" % it.get("stage")
    post = (it.get("qc") or {}).get("post") or {}
    if not (post.get("pass") and (post.get("score") or 0) >= 75 and post.get("critical") == 0):
        return "QC POST is not a clean pass >= 75"
    p = script_path(it)
    if not os.path.exists(p) or not it.get("voiced_sha"):
        return "no record of the voiced script version"
    if it["voiced_sha"] != AD.sha(p):
        return "script changed since the voiced render: draft, approve and voice again"
    why = approval(it, review, it.get("voiced_at"))
    if why:
        return why
    if not slot_for(plan, it["id"], now):
        return "no future API turn in plan.json (re-run scripts/schedule_plan.py)"
    return ""


def upload_config():
    try:
        c = json.load(open(CFG, encoding="utf-8"))
    except (OSError, ValueError):
        c = {}
    on = c.get("real_uploads_enabled") is True and bool(c.get("owner_ok"))
    return on, min(HARD_CAP, int(c.get("max_per_day", HARD_CAP)))


def yt_secrets_missing(lang, env=os.environ):
    k = lang.upper().replace("-", "_")
    miss = [] if env.get("YT_REFRESH_TOKEN_" + k) else ["YT_REFRESH_TOKEN_" + k]
    for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET"):
        if not (env.get(n + "_" + k) or env.get(n)):
            miss.append(n)
    return miss


def facebook_enabled():
    try:
        c = json.load(open(CFG, encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return c.get("facebook_enabled") is True and bool(c.get("facebook_owner_ok"))


def facebook_check(it, review, now):
    """"" = post this video to the language's Page now. Only after the YouTube upload of the approved version."""
    if AUTO.stopped():
        return "EMERGENCY STOP (config/auto_publish.json)"
    if it.get("facebook"):
        return "already %s (never posted twice)" % it["facebook"].get("state")
    up = it.get("upload") or {}
    if up.get("state") != "uploaded" or not up.get("yt_id"):
        return "not on YouTube yet"
    why = approval(it, review, it.get("voiced_at"))   # the owner, or the fail-closed automatic gate (OFF by default)
    if why:
        return why
    p = script_path(it)
    if not os.path.exists(p) or it.get("voiced_sha") != AD.sha(p):
        return "script changed since the voiced render"
    if fb_time(up, now) > now + datetime.timedelta(days=29):
        return "publish time is more than 29 days ahead"
    return ""


def fb_time(up, now):
    """The planned Page time, or 20 minutes from now when YouTube was only confirmed after it."""
    at = ts(up.get("fb_publish_at") or up.get("publish_at"))
    return max(at or now, now + datetime.timedelta(minutes=20))


def fb_secrets_missing(lang, env=os.environ):
    k = lang.upper().replace("-", "_")
    return [n + "_" + k for n in ("FB_PAGE_ID", "FB_PAGE_TOKEN") if not env.get(n + "_" + k)]


# ---------------------------------------------------------------- I/O
def fetch_reviews(path):
    if path:
        return json.load(open(path, encoding="utf-8"))
    raw = os.environ.get("REVIEW_FIREBASE_SA")
    if not raw:
        return None
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    info = json.loads(raw)
    s = AuthorizedSession(service_account.Credentials.from_service_account_info(info, scopes=["https://www.googleapis.com/auth/datastore"]))
    url = "https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents/reviews" % info["project_id"]
    out, token = {}, None
    while True:
        r = s.get(url, params={"pageSize": 300, **({"pageToken": token} if token else {})}, timeout=60)
        r.raise_for_status()
        d = r.json()
        for doc in d.get("documents", []):
            f = doc.get("fields", {})
            out[doc["name"].rsplit("/", 1)[1]] = {k: (f.get(k) or {}).get("booleanValue" if k == "fix" else "stringValue") for k in ("stage", "fix", "at")}
        token = d.get("nextPageToken")
        if not token:
            return out


def update_item(cid, fn, msg, push):
    """Apply fn(item) -> bool to the queue; with push, re-apply on a fresh origin/main until the push lands."""
    for attempt in range(6):
        if push:
            subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=R, check=True)
            subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], cwd=R, check=True)
        d = AD.load()
        it = next((x for x in d["items"] if x.get("id") == cid), None)
        if it is None or not fn(it):
            return False
        it["updated"] = AD.now()
        AD.save(d)
        if not push:
            return True
        subprocess.run(["git", "add", "pipeline/data/review/videos.json"], cwd=R, check=True)
        subprocess.run(["git", "commit", "-qm", msg], cwd=R, check=True)
        if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=R).returncode == 0:
            return True
        time.sleep(5 * (attempt + 1))
    raise SystemExit("could not push videos.json: " + msg)


def gh(*args, **kw):
    return subprocess.run(["gh", *args], cwd=R, text=True, capture_output=True, **kw)


def latest_run(wf):
    r = gh("run", "list", "--workflow", wf, "--event", "workflow_dispatch", "--limit", "1", "--json", "databaseId", "--jq", ".[0].databaseId // 0", check=True)
    return int(r.stdout.strip() or 0)


def dispatch(wf, *fields):
    before = latest_run(wf)
    gh("workflow", "run", wf, "--ref", "main", *[x for f in fields for x in ("-f", f)], check=True)
    for _ in range(30):
        time.sleep(6)
        run = latest_run(wf)
        if run > before:
            return run
    raise SystemExit("dispatched %s but found no run" % wf)


# ---------------------------------------------------------------- commands
def cmd_voice(a, reviews):
    todo = []
    for it in AD.load()["items"]:
        why = voice_check(it, reviews.get(it["id"]))
        if why:
            print("skip %s: %s" % (it["id"], why))
        else:
            todo.append(dict(it))
    todo = todo[:VOICE_BATCH]
    print("to voice:", " ".join(i["id"] for i in todo) or "nothing")
    if not a.send:
        return 0
    runs = [(it, dispatch("render.yml", "slug=" + it["slug"], "langs=" + suffix(it), "stage=final", "approved_visual=true", "voice=free")
             if it.get("kind") == "short" else
             dispatch("render-long.yml", "slug=" + it["slug"], "langs=" + it["lang"], "draft=false", "qc=enforce", "align=ctc", "hf=true", "shards=%d" % (4 if it["lang"] in ("de", "fr", "pt-BR") else 1))) for it in todo]
    failed = 0
    for it, run in runs:
        cid = it["id"]
        ok = gh("run", "watch", str(run), "--interval", "60", "--exit-status").returncode == 0
        d = tempfile.mkdtemp()
        gh("run", "download", str(run), "-n", "qc-post-%s-%s" % (it["slug"], suffix(it)), "-D", d)
        rep = next(iter(glob.glob(os.path.join(d, "**", "post-%s.json" % cid), recursive=True)), None)
        q = json.load(open(rep, encoding="utf-8")) if rep else {}
        crit = q.get("critical", [])
        good = ok and q.get("status") == "pass" and (q.get("score") or 0) >= 75 and not crit

        def record(x, good=good, q=q, run=run, sha=it["script_sha"], crit=crit):
            if x.get("stage") != "draft_silent" or x.get("script_sha") != sha:
                return False                      # redrafted meanwhile: this render is stale
            x["run_id"] = run
            x["run_url"] = "https://github.com/%s/actions/runs/%s" % (AD.REPO, run)
            x.setdefault("qc", {})["post"] = {"score": q.get("score"), "pass": good, "critical": len(crit), "incomplete": q.get("incomplete", True),
                                              "criteria": {k: round(v["score"] / v["max"], 3) for k, v in (q.get("criteria") or {}).items() if v.get("max")}}
            if good:
                x.update(stage="final_review", voiced_sha=sha, voiced_at=AD.now())
                x.pop("fixes", None); x.pop("voice_failed_at", None)
            else:
                x["voice_failed_at"] = AD.now()
                x["fixes"] = (["CRITICAL: " + c for c in crit] + q.get("fixes", []))[:12] or ["voiced render failed: see the run log"]
            return True
        update_item(cid, record, "review: voiced %s %s (run %s)" % (cid, "passed" if good else "FAILED", run), a.push)
        if good and it.get("kind") != "short":   # video-post packages long videos only
            gh("workflow", "run", "video-post.yml", "--ref", "main", "-f", "run_id=%s" % run)
        if not good:
            failed = 1
            print("::error::voiced render of %s did not pass (run %s)" % (cid, run))
    return failed


def human_approved(it, review):
    return not approved_after(review, "approved", it.get("voiced_at"))


def release_meta(it, slot, words_file, reviewed=False):
    import long_release as LR
    base = json.load(open(os.path.join(R, "site/config.json"), encoding="utf-8"))["base_url"].rstrip("/")
    S = json.load(open(script_path(it), encoding="utf-8"))
    if it.get("kind") == "short":
        return LR.short_meta(it["slug"], channel(it), it, S, base, slot["publish_at"], reviewed)
    words = json.load(open(words_file, encoding="utf-8")) if os.path.exists(words_file) else []
    return LR.meta(it["slug"], it["lang"], it, S, words, base, slot["publish_at"], reviewed)


def cmd_upload(a, reviews):
    on, cap = upload_config()
    send = a.send and on
    if a.send and not on:
        print("real uploads are OFF (config/upload.json): dry-run only")
    plan = json.load(open(PLAN, encoding="utf-8"))
    items = AD.load()["items"]
    now = utcnow()
    room = cap - uploads_today(items, now)
    todo = []
    for it in items:
        why = upload_check(it, reviews.get(it["id"]), plan, now)
        if why:
            print("skip %s: %s" % (it["id"], why))
        else:
            todo.append((slot_for(plan, it["id"], now), dict(it)))
    todo.sort(key=lambda x: ts(x[0]["publish_at"]))
    for slot, it in todo[max(0, room):]:
        print("wait %s: daily cap %d reached" % (it["id"], cap))
    failed = 0
    for slot, it in todo[:max(0, room)]:
        cid = it["id"]
        print("%s %s -> private, publishAt %s (run %s)" % ("UPLOAD" if send else "DRY-RUN", cid, slot["publish_at"], it.get("run_id")))
        if not send:
            continue
        miss = yt_secrets_missing(it["lang"])
        if miss:
            print("skip %s: secrets not set yet: %s" % (cid, ", ".join(miss)))
            continue
        d = tempfile.mkdtemp()
        name = "long-%s-%s" % (it["slug"], it["lang"])
        if gh("run", "download", str(it["run_id"]), "-n", name, "-D", d).returncode:
            print("::warning::%s: artifact %s of run %s is gone (14 days): voice it again" % (cid, name, it["run_id"]))
            continue
        files = {k: os.path.join(d, cid + k) for k in (".mp4", ".thumb.png", ".srt", ".words.json")}
        if not all(os.path.exists(files[k]) for k in (".mp4", ".thumb.png", ".srt")):
            print("::error::%s: artifact lacks mp4/thumbnail/srt" % cid); failed = 1
            continue
        mp = os.path.join(d, "meta.json")
        json.dump(release_meta(it, slot, files[".words.json"], human_approved(it, reviews.get(cid))), open(mp, "w", encoding="utf-8"), ensure_ascii=False)

        def claim(x, slot=slot, sha=it["voiced_sha"]):   # the lock: pushed BEFORE the upload, never removed automatically
            if x.get("upload") or x.get("voiced_sha") != sha or uploads_today(AD.load()["items"], utcnow()) >= cap:
                return False
            x["upload"] = {"state": "uploading", "at": AD.now(), "publish_at": slot["publish_at"], "fb_publish_at": slot.get("fb_publish_at")}
            return True
        if not update_item(cid, claim, "upload: claim " + cid, a.push):
            print("skip %s: claimed elsewhere or cap reached" % cid)
            continue
        p = subprocess.run([sys.executable, os.path.join(R, "scripts/yt_upload.py"), it["slug"], "private", it["lang"], "--long",
                            "--file", files[".mp4"], "--meta", mp, "--thumb", files[".thumb.png"], "--srt", files[".srt"],
                            "--publish-at", slot["publish_at"], "--send"], cwd=R, text=True, capture_output=True)
        print(p.stdout[-3000:], p.stderr[-1000:])
        m = re.search(r"https://youtu\.be/([\w-]{6,})", p.stdout)

        def done(x, m=m):
            if m:
                x["upload"].update(state="uploaded", yt_id=m.group(1))
            else:
                x["upload"]["state"] = "check_studio"      # may or may not exist on YouTube: a person decides
            return True
        update_item(cid, done, "upload: %s %s" % (cid, "ok" if m else "check Studio"), a.push)
        if not m:
            failed = 1
            print("::error::%s: no video id; check YouTube Studio before removing item.upload" % cid)
    return failed


def cmd_facebook(a, reviews):
    on = facebook_enabled()
    send = a.send and on
    if a.send and not on:
        print("Facebook posting is OFF (config/upload.json): dry-run only")
    now, failed = utcnow(), 0
    for it in [dict(x) for x in AD.load()["items"]]:
        cid = it["id"]
        why = facebook_check(it, reviews.get(cid), now)
        if why:
            print("skip %s: %s" % (cid, why))
            continue
        at = fb_time(it["upload"], now).strftime("%Y-%m-%dT%H:%M:%SZ")
        print("%s %s -> Facebook Page %s, scheduled %s" % ("POST" if send else "DRY-RUN", cid, it["lang"], at))
        if not send:
            continue
        miss = fb_secrets_missing(it["lang"])
        if miss:
            print("skip %s: secrets not set yet: %s" % (cid, ", ".join(miss)))
            continue
        d = tempfile.mkdtemp()
        if gh("run", "download", str(it["run_id"]), "-n", "long-%s-%s" % (it["slug"], it["lang"]), "-D", d).returncode:
            print("::warning::%s: render artifact is gone (14 days): post by hand" % cid)
            continue
        mp = os.path.join(d, "meta.json")
        json.dump(release_meta(it, {"publish_at": at}, os.path.join(d, cid + ".words.json"), human_approved(it, reviews.get(cid))), open(mp, "w", encoding="utf-8"), ensure_ascii=False)

        def claim(x, at=at):
            if x.get("facebook"):
                return False
            x["facebook"] = {"state": "posting", "at": AD.now(), "publish_at": at}
            return True
        if not update_item(cid, claim, "facebook: claim " + cid, a.push):
            continue
        p = subprocess.run([sys.executable, os.path.join(R, "scripts/fb_video_post.py"), "--meta", mp, "--video", os.path.join(d, cid + ".mp4"),
                            "--yt", it["upload"]["yt_id"], "--approved", cid, "--send"], cwd=R, text=True, capture_output=True)
        print(p.stdout[-2000:], p.stderr[-1000:])
        m = re.search(r"facebook video_id (\d+) scheduled", p.stdout)

        def done(x, m=m):
            if m:
                x["facebook"].update(state="scheduled", video_id=m.group(1))
            else:
                x["facebook"]["state"] = "check_page"
            return True
        update_item(cid, done, "facebook: %s %s" % (cid, "ok" if m else "check the Page"), a.push)
        if not m:
            failed = 1
            print("::error::%s: Facebook post unclear; check the Page before removing item.facebook" % cid)
    return failed


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("voice", "upload", "facebook"))
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--push", action="store_true", help="commit videos.json to origin/main (CI only: resets the checkout)")
    ap.add_argument("--reviews", help="JSON file {id: {stage, at, fix}} instead of Firestore")
    a = ap.parse_args(argv)
    reviews = fetch_reviews(a.reviews)
    if reviews is None:
        print("::notice::REVIEW_FIREBASE_SA is not set: owner decisions cannot be read, nothing to do")
        return 0
    return {"voice": cmd_voice, "upload": cmd_upload, "facebook": cmd_facebook}[a.cmd](a, reviews)


if __name__ == "__main__":
    sys.exit(main())
