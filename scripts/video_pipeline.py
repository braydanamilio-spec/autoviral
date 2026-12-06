#!/usr/bin/env python3
"""Video pipeline, one tick per schedule (docs/VIDEO-PIPELINE.md). Each video x language moves through
  draft_running -> draft_ok -> voice_running -> done   (or qc_failed / infra_retry / blocked; store_pending = passed, Drive retry)
and its whole state lives in one place: item["pipe"] in pipeline/data/review/videos.json.
A tick never waits for a render: it reads finished runs, then starts new ones up to the limits. Publishing is not touched.

  video_pipeline.py                 plan only        video_pipeline.py --send --push   (CI)
"""
import argparse, datetime, glob, hashlib, json, os, re, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD
import auto_gate as AUTO
import release_gate as RG

CFG = os.path.join(AD.ROOT, "config/video_pipeline.json")
AUDIO = ("loudness", "silence", "voice_asr", "sync")            # cannot be measured on a silent draft
AUDIO_CRITICAL = ("loudness", "voice missing", "ASR", "mixed true peak", "abrupt ending", "ending not verifiable")
SCREEN, PASS = 0.92, 92
RUNNING = ("draft_running", "voice_running")
WATCHED = RUNNING + ("store_pending",)


# ---------------------------------------------------------------- pure logic (tests/check_video_pipeline.py)
def config(path=None):
    try:
        c = json.load(open(path or CFG, encoding="utf-8"))
        return c if isinstance(c, dict) else {}
    except (OSError, ValueError):
        return {}                     # unreadable: off


def signature(script):
    """Script text + renderer code: only a change here is worth another try after a QC failure."""
    h = hashlib.sha256(open(script, "rb").read())
    for p in sorted(glob.glob(os.path.join(AD.ROOT, "render/*.py")) + glob.glob(os.path.join(AD.ROOT, "render/hf_scenes/*.py")) + [os.path.join(AD.ROOT, "scripts/qc_post.py")]):
        h.update(open(p, "rb").read())
    return h.hexdigest()[:16]


def next_action(item, sig):
    """"draft" | "voice" | "check" | None for one review item (None item = never seen)."""
    it = item or {}
    p = it.get("pipe") or {}
    st = p.get("state")
    if st in RUNNING:
        return "check"                                  # always follow a started run, whatever changed meanwhile
    if it.get("stage") not in (None, "draft_silent"):
        return None                                     # past the draft stage (done here or by the owner): never rendered again
    if not st:
        return "draft"
    if st == "draft_ok":
        return "voice" if p.get("sig") == sig else "draft"   # what was screened must be what gets voiced
    if st == "infra_retry":
        return p.get("step")
    if st in ("qc_failed", "blocked") and p.get("sig") != sig:
        return "draft"                                  # script or renderer changed since the failure
    return None


def draft_screen(q):
    """(ok, share %, reason) from a draft QC report: the criteria a silent render can show."""
    crit = q.get("criteria") or {}
    rows = [v for k, v in crit.items() if k not in AUDIO]
    top = sum(v.get("max", 0) for v in rows)
    if not top:
        return False, 0.0, "no draft QC criteria"
    share = sum(v.get("score", 0) for v in rows) / top
    bad = [str(c) for c in q.get("critical", []) if not str(c).startswith(AUDIO_CRITICAL)]
    low = ["%s %.1f/%g" % (k, v["score"], v["max"]) for k, v in crit.items() if k not in AUDIO and v.get("max") and v["score"] < 0.92 * v["max"]]
    return share >= SCREEN and not bad, round(share * 100, 1), "; ".join(bad + low)


def transition(pipe, run, report, now, cfg, stored=True):
    """New pipe dict for a running step. run = {"status","conclusion"} or None (gone); report = QC json or {}."""
    p = dict(pipe)
    step = "draft" if p["state"] == "draft_running" else "voice"
    if run and run.get("status") != "completed":
        if hours(p.get("since"), now) > cfg.get("stuck_hours", 6):
            p.update(state="blocked", step=step, reason="run %s stuck for more than %s h" % (p.get("run"), cfg.get("stuck_hours", 6)), alert=True)
        return p
    scores = dict(p.get("scores") or {})
    if not report:                                      # no QC report = the machinery failed, not the video
        tries = p.get("tries", 0) + 1
        limit = cfg.get("max_infra_tries", 3)
        p.update(state="infra_retry" if tries < limit else "blocked", step=step, tries=tries, alert=tries >= limit,
                 reason="run %s ended %s without a QC report (try %d/%d)" % (p.get("run"), (run or {}).get("conclusion"), tries, limit))
        return p
    if step == "draft":
        ok, share, why = draft_screen(report)
        scores["draft"] = share
        p.update(state="draft_ok" if ok else "qc_failed", step=step, tries=0, scores=scores, reason="" if ok else "draft: " + why, alert=False)
        return p
    ok = report.get("status") == "pass" and (report.get("score") or 0) >= PASS and not report.get("critical")
    scores["post"] = report.get("score")
    if not ok:
        why = "; ".join([str(c) for c in report.get("critical", [])] + [str(f) for f in report.get("fixes", [])])
        p.update(state="qc_failed", step=step, tries=0, scores=scores, reason="POST %s: %s" % (report.get("score"), why[:400]), alert=False)
    elif not stored:                                    # a passed video is kept; only the Drive copy is retried (never a re-render)
        since = p.get("store_since") or now
        p.update(state="store_pending", step=step, tries=0, scores=scores, stored=False, store_since=since,
                 alert=hours(since, now) > cfg.get("store_alert_hours", 26),
                 reason="passed POST QC, not on Drive yet, retrying from the render artifact: %s" % (p.get("store_note") or "see the run"))
    else:
        p.update(state="done", step=step, tries=0, scores=scores, stored=True, alert=False, reason="")
    return p


def hours(since, now):
    try:
        f = lambda s: datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return (f(now) - f(since)).total_seconds() / 3600
    except ValueError:
        return 0.0


def videos(cfg):
    """Scripts in scope, configured topics first, then (optionally) the rest."""
    topics, langs = cfg.get("topics") or [], cfg.get("languages") or []
    out = [(cid, slug, lang, path) for cid, kind, slug, lang, path in AD.candidates() if kind == "long" and lang in langs
           and (slug in topics or cfg.get("all_topics_after"))]
    return sorted(out, key=lambda x: (topics.index(x[1]) if x[1] in topics else len(topics), x[1], langs.index(x[2])))


def plan(cfg, items, reviews, now, pre=None, sig=None):
    """[(action, cid, slug, lang, path)] to start now: follow-ups before new videos, within the concurrency and daily limits."""
    by = {x.get("id"): x for x in items}
    pipes = [x.get("pipe") or {} for x in items]
    room = cfg.get("max_in_flight", 2) - sum(p.get("state") in RUNNING for p in pipes)
    voice_room = cfg.get("max_voiced_per_day", 6) - sum(str(d)[:10] == now[:10] for p in pipes for d in p.get("voiced", []))
    todo = []
    for cid, slug, lang, path in videos(cfg):
        it = by.get(cid)
        act = next_action(it, (sig or signature)(path))
        if act not in ("draft", "voice") or AUTO.veto(it or {}, (reviews or {}).get(cid)):
            continue
        S = json.load(open(path, encoding="utf-8"))
        if S.get("tts") != "auto" or S.get("tts_tier") == "hero":
            continue                                    # never a paid voice
        if act == "draft":
            q = (pre or AD.pre)(path)
            if not (q and q.get("pass") and q.get("critical") == 0):
                continue
        todo.append((act, cid, slug, lang, path))
    todo.sort(key=lambda x: x[0] != "voice")            # stable: finish what is half done first
    out = []
    for x in todo:
        if len(out) >= room:
            break
        if x[0] == "voice":
            if voice_room <= 0:
                continue
            voice_room -= 1
        out.append(x)
    return out


def table(items, cfg):
    rows = ["| video | state | draft % | POST | voice approval | note |", "|---|---|---|---|---|---|"]
    by = {x.get("id"): x for x in items}
    for cid, _slug, lang, _path in videos(dict(cfg, all_topics_after=False)):
        p = (by.get(cid) or {}).get("pipe") or {}
        s = p.get("scores") or {}
        rows.append("| %s | %s | %s | %s | %s | %s |" % (cid, p.get("state") or (by.get(cid) or {}).get("stage") or "queued",
                    s.get("draft", ""), s.get("post", ""), "owner listened" if lang in cfg.get("heard", []) else ("automatic gate only, not listened" if lang in cfg.get("approved_by_gate", []) else "none"), (p.get("reason") or "")[:160].replace("|", "/")))
    return "\n".join(rows)


# ---------------------------------------------------------------- CI I/O
def git(*a):
    subprocess.run(["git", *a], cwd=AD.ROOT, check=True)


def save_item(cid, slug, lang, path, fn, msg, push):
    """Get-or-create the item, apply fn, and push on a fresh main (others write this file too)."""
    for attempt in range(6):
        if push:
            git("fetch", "-q", "origin", "main"); git("reset", "-q", "--hard", "origin/main")
        d = AD.load()
        it = next((x for x in d["items"] if x.get("id") == cid), None)
        if it is None:
            it = {"id": cid, "slug": slug, "lang": lang, "kind": "long", "title": AD.title_of(path) or slug, "stage": "draft_silent", "script_sha": AD.sha(path)}
            d["items"].append(it)
        fn(it)
        it["updated"] = AD.now()
        AD.save(d)
        if not push:
            return
        git("add", "pipeline/data/review/videos.json"); git("commit", "-qm", msg)
        if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=AD.ROOT).returncode == 0:
            return
        time.sleep(5 * (attempt + 1))
    raise SystemExit("could not push videos.json: " + msg)


def run_title(slug, lang, draft):
    return "render-long %s %s draft=%s" % (slug, lang, "true" if draft else "false")


def find_runs(title):
    r = RG.gh("run", "list", "--workflow", "render-long.yml", "--event", "workflow_dispatch", "--limit", "40",
              "--json", "databaseId,displayTitle,status", check=True)
    return [x for x in json.loads(r.stdout or "[]") if x["displayTitle"] == title]


def start(slug, lang, draft):
    """Run id of a render for exactly this video: adopt one already queued/running (a lost tick), else dispatch."""
    title = run_title(slug, lang, draft)
    before = find_runs(title)
    live = [x for x in before if x["status"] != "completed"]
    if live:
        return live[0]["databaseId"]
    args = ["slug=" + slug, "langs=" + lang, "draft=" + ("true" if draft else "false"), "hf=true"]
    if not draft:
        args += ["qc=enforce", "align=ctc", "shards=%d" % (4 if lang in ("de", "fr", "pt-BR") else 1)]
    RG.gh("workflow", "run", "render-long.yml", "--ref", "main", *[x for f in args for x in ("-f", f)], check=True)
    seen = {x["databaseId"] for x in before}
    for _ in range(30):
        time.sleep(6)
        new = [x for x in find_runs(title) if x["databaseId"] not in seen]
        if new:
            return new[0]["databaseId"]
    raise RuntimeError("dispatched %s but found no run" % title)


def run_info(run):
    r = RG.gh("run", "view", str(run), "--json", "status,conclusion")
    return json.loads(r.stdout) if r.returncode == 0 else None


def artifact(run, name, file):
    d = tempfile.mkdtemp()
    RG.gh("run", "download", str(run), "-n", name, "-D", d)
    p = next(iter(glob.glob(os.path.join(d, "**", file), recursive=True)), None)
    return json.load(open(p, encoding="utf-8")) if p else {}


def store(run, slug, lang):
    """(ok, note): upload the finished render's own artifact to Drive again. Never renders anything."""
    d = tempfile.mkdtemp()
    r = RG.gh("run", "download", str(run), "-n", "long-%s-%s" % (slug, lang), "-D", d)
    files = sorted(f for pat in ("*.mp4", "*.srt", "*.thumb.png") for f in glob.glob(os.path.join(d, "**", pat), recursive=True))
    if r.returncode or not files:
        return False, "render artifact long-%s-%s is not available (expired?)" % (slug, lang)
    r = subprocess.run([sys.executable, os.path.join(AD.ROOT, "scripts/drive_upload.py"), lang, slug, *files], capture_output=True, text=True)
    if r.returncode == 0 and glob.glob(os.path.join(d, "**", "drive-links.json"), recursive=True):
        return True, "stored"
    m = re.search(r"::error[^:]*::(.*)", r.stdout or "")
    return False, (m.group(1) if m else "upload failed")[:200]


def check(cfg, it, path, push):
    cid, slug, lang, p = it["id"], it["slug"], it["lang"], it["pipe"]
    info = run_info(p["run"])
    draft = p["state"] == "draft_running"
    rep, stored = {}, False
    if p["state"] == "store_pending":
        if p.get("store_at") and hours(p["store_at"], AD.now()) < cfg.get("store_wait_hours", 3):
            return None
        stored, note = store(p["run"], slug, lang)
        p = dict(p, store_at=AD.now(), store_note=note)
    if info is None or info.get("status") == "completed":
        rep = artifact(p["run"], "qc-%s-%s-%s" % ("draft" if draft else "post", slug, lang), "%s-%s.json" % ("draft" if draft else "post", cid))
        if rep and not draft and p["state"] != "store_pending" and not stored:
            stored = bool(artifact(p["run"], "drive-links-%s-%s" % (slug, lang), "drive-links.json"))
    new = transition(p, info, rep, AD.now(), cfg, stored)
    if new == p:
        return None
    if new["state"] == "store_pending" and it["pipe"].get("state") == "store_pending" and new.get("store_at") == it["pipe"].get("store_at"):
        return None

    def fn(x):
        x["pipe"] = dict(new, updated=AD.now())
        if new["state"] == "done":
            sha = new.get("script_sha")
            x.update(stage="final_review", voiced_sha=sha, voiced_at=AD.now(), script_sha=sha, run_id=str(new["run"]),
                     run_url="https://github.com/%s/actions/runs/%s" % (AD.REPO, new["run"]), artifact="long-%s-%s" % (slug, lang))
            x.setdefault("qc", {})["post"] = {"score": rep.get("score"), "pass": True, "critical": 0, "incomplete": rep.get("incomplete", True),
                                              "criteria": {k: round(v["score"] / v["max"], 3) for k, v in (rep.get("criteria") or {}).items() if v.get("max")}}
            x.pop("fixes", None)
    save_item(cid, slug, lang, path, fn, "pipeline: %s %s (run %s)" % (cid, new["state"], new.get("run")), push)
    return new


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("--send", action="store_true"); ap.add_argument("--push", action="store_true"); ap.add_argument("--reviews")
    a = ap.parse_args(argv)
    cfg = config()
    if cfg.get("enabled") is not True or AUTO.stopped():
        print("video pipeline is OFF (config/video_pipeline.json) or EMERGENCY STOP"); return 0
    paths = {cid: path for cid, _s, _l, path in videos(dict(cfg, all_topics_after=True))}
    alerts = []
    if a.send:
        for it in [dict(x) for x in AD.load()["items"]]:
            if (it.get("pipe") or {}).get("state") in WATCHED and it["id"] in paths:
                try:
                    new = check(cfg, it, paths[it["id"]], a.push)
                except Exception as e:                  # one video's trouble never blocks the others
                    alerts.append("%s: check failed: %r" % (it["id"], e)); continue
                if new:
                    print("%s -> %s %s" % (it["id"], new["state"], new.get("reason", "")))
                    if new.get("alert"):
                        alerts.append("%s: %s" % (it["id"], new.get("reason")))
    reviews = RG.fetch_reviews(a.reviews)
    for act, cid, slug, lang, path in plan(cfg, AD.load()["items"], reviews, AD.now()):
        print("start %s %s" % (act, cid))
        if not a.send:
            continue
        sig, sha = signature(path), AD.sha(path)
        try:
            run = start(slug, lang, act == "draft")
        except Exception as e:
            alerts.append("%s: could not start %s: %r" % (cid, act, e)); continue

        def fn(x, run=run, act=act, sig=sig, sha=sha):
            p = dict(x.get("pipe") or {})
            if act == "draft" and p.get("sig") != sig:
                p = {"voiced": p.get("voiced", [])}
            p.update(state=act + "_running", step=act, run=run, since=AD.now(), sig=sig, script_sha=sha, reason="", alert=False)
            if act == "voice":
                p["voiced"] = (p.get("voiced", []) + [AD.now()])[-10:]
            x["pipe"] = p
        save_item(cid, slug, lang, path, fn, "pipeline: %s %s started (run %s)" % (cid, act, run), a.push)
    out = table(AD.load()["items"], cfg)
    print(out)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(out + "\n")
    if a.send:
        print("::notice title=Video pipeline::" + out.replace("%", "%25").replace("\n", "%0A")[:3800])
    for x in alerts:
        print("::error title=Video pipeline needs attention::" + x.replace("\n", " ")[:500])
    return 1 if alerts else 0                           # red run = GitHub e-mails the owner; raised once per transition


if __name__ == "__main__":
    sys.exit(main())
