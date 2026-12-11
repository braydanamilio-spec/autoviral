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
PASS = 75   # owner 2026-12-10 (was 92)
SCREEN_EACH = ("visual", "pacing", "layout")                      # the picture criteria a silent draft can show: none may be below 92% of its maximum
AUDIO_PTS, TOTAL_PTS, MARGIN = 40, 100, 1.5   # POST weights: audio criteria 40 of 100
SCREEN = (PASS + MARGIN - AUDIO_PTS) / (TOTAL_PTS - AUDIO_PTS)   # draft must reach the POST gate with perfect audio and a 1.5-point margin (0.892); the 92 POST threshold itself is unchanged
RUNNING = ("draft_running", "voice_running")
WATCHED = RUNNING + ("store_pending",)


# ---------------------------------------------------------------- pure logic (tests/check_video_pipeline.py)
def config(path=None):
    try:
        c = json.load(open(path or CFG, encoding="utf-8"))
        return c if isinstance(c, dict) else {}
    except (OSError, ValueError):
        return {}                     # unreadable: off


def _hash_files(paths):
    h = hashlib.sha256()
    for p in sorted(paths):
        if os.path.isfile(p):
            h.update(os.path.relpath(p, AD.ROOT).encode()); h.update(open(p, "rb").read())
    return h.hexdigest()[:16]


def _tree(*dirs, exts=None):
    out = []
    for d in dirs:
        for root, _dn, fn in os.walk(os.path.join(AD.ROOT, d)):
            if "__pycache__" in root: continue
            out += [os.path.join(root, f) for f in fn if not exts or f.endswith(exts)]
    return out


_SHARED = {}


def _shared():
    """Hashes that do not depend on the video (cached per process): renderer code, visual building blocks, QC code."""
    if not _SHARED:
        r = [p for p in glob.glob(os.path.join(AD.ROOT, "render/*.py")) + glob.glob(os.path.join(AD.ROOT, "render/hf_scenes/*.py"))]
        v = _tree("render/templates", "render/assets", "render/sound") + [os.path.join(AD.ROOT, "config/render/requirements.txt")]
        q = [os.path.join(AD.ROOT, "scripts/qc_post.py"), os.path.join(AD.ROOT, "scripts/qc_scenes.py")]
        _SHARED.update(render=_hash_files(r), visual=_hash_files(v), qc=_hash_files(q))
    return _SHARED


def overlay_path(script):
    """render/hf_scenes/visuals/<slug>.<lang>.json: the hand-made scene overlay of exactly this video (long scripts only)."""
    return os.path.join(AD.ROOT, "render/hf_scenes/visuals", os.path.basename(script))


def signature_parts(script):
    """{"script", "render", "visual", "qc"} hashes apart: the script text; the renderer code (render/*.py, hf_scenes); the visual inputs
    (this video's overlay, templates, assets, sound, requirements); the QC code (qc_post, qc_scenes). Editing an overlay changes only
    this video's "visual" part, so a failed video of it gets another try and no other video does."""
    sh = _shared()
    ov = overlay_path(script)
    return {"script": hashlib.sha256(open(script, "rb").read()).hexdigest()[:16], "render": sh["render"], "qc": sh["qc"],
            "visual": hashlib.sha256((sh["visual"] + (_hash_files([ov]) if os.path.exists(ov) else "")).encode()).hexdigest()[:16]}


def combine(parts):
    return hashlib.sha256("|".join("%s=%s" % (k, parts[k]) for k in sorted(parts)).encode()).hexdigest()[:16]


def signature(script):
    """One string for the four parts of signature_parts: only a change in one of them is worth another try after a QC failure."""
    return combine(signature_parts(script))


def next_action(item, sig, sha=None, cfg=None, now=None):
    """"draft" | "voice" | "check" | None for one review item (None item = never seen)."""
    it = item or {}
    p = it.get("pipe") or {}
    st = p.get("state")
    if st in RUNNING:
        return "check"                                  # always follow a started run, whatever changed meanwhile
    if it.get("stage") not in (None, "draft_silent"):
        return None                                     # past the draft stage (done here or by the owner): never rendered again
    if not st:
        return "voice" if is_short(it) else "draft"        # Shorts cost ~5 runner-min: no silent draft, the POST QC is the gate
    if st == "draft_ok":
        # a screened draft is voiced when the script is the one that was screened; a renderer-only change (sig) must not send every draft
        # back to the start (that kept voices from ever starting while renderer fixes were pushed): the POST QC of the voiced render is the real gate
        return "voice" if (p.get("sig") == sig or (sha and p.get("script_sha") == sha)) else "draft"
    if st == "infra_retry":
        return p.get("step")
    if st in ("qc_failed", "blocked") and p.get("sig") != sig:
        c = cfg or {}
        if p.get("fails", 0) >= c.get("max_fails", 3) and sha and p.get("script_sha") == sha and now and hours(p.get("updated") or p.get("since"), now) < c.get("fail_lock_hours", 12):
            return None                                 # failed max_fails times: only a new script, or the lock running out, earns another try (a renderer push alone does not)
        if is_short(it):
            return "voice"                              # Shorts have no silent draft: the POST QC is the gate
        if p.get("fail_kind") == "audio" and sha and p.get("script_sha") == sha:
            return "voice"                              # only the sound failed (same script): a new voice, no new picture
        return "draft"                                  # a picture/pace/layout failure or a changed script: silent draft first, it costs no voice slot
    return None


def render_lang(it):
    """The language suffix the render used (artifact names, run titles): taken from the id, because some Short items store lang "de"
    while the script, the dispatch and the artifacts say "de.v3" (rag.de.v3 run 48700578292 passed POST 95.9 but was read as
    "no QC report": the tick looked for qc-post-rag-de instead of qc-post-rag-de.v3)."""
    it = it or {}
    cid, slug = str(it.get("id") or ""), str(it.get("slug") or "")
    return cid[len(slug) + 1:] if slug and cid.startswith(slug + ".") else str(it.get("lang") or "")


def is_short(it):
    return str((it or {}).get("kind") or "") == "short" or str((it or {}).get("lang") or "").endswith(".v3")


def day_limits(cfg, items, now):
    """{"long","short","in_flight"} voiced renders allowed today. The calendar ramp (config "ramp") only moves up when the last
    7 days were stable: >= ramp_min_samples finished voiced renders and >= ramp_min_pass_pct of them passed POST QC."""
    steps = sorted(cfg.get("ramp") or [], key=lambda s: s["from"])
    if not steps:
        return {"long": cfg.get("max_voiced_per_day", 6), "short": 0, "in_flight": cfg.get("max_in_flight", 2), "step": 0}
    ok = bad = 0
    for x in items:
        p = x.get("pipe") or {}
        if p.get("state") in ("done", "store_pending", "qc_failed") and p.get("step") == "voice" and hours(x.get("updated"), now) <= 168:
            ok += p["state"] != "qc_failed"; bad += p["state"] == "qc_failed"
    need = cfg.get("ramp_min_samples", 4)
    stable = ok + bad >= need and 100.0 * ok / (ok + bad) >= cfg.get("ramp_min_pass_pct", 75)
    i = max([k for k, s in enumerate(steps) if s["from"] <= now[:10]] or [0])
    if i > 0 and not stable:
        i = 0 if ok + bad < need else i - 1             # too few finished renders to trust: first step; bad pass rate: one step down
    s = steps[i]
    return {"long": s.get("longs_per_day", 0), "short": s.get("shorts_per_day", 0), "in_flight": s.get("in_flight", cfg.get("max_in_flight", 2)), "step": i}


def fail_kind(report):
    """"audio" when only audio criteria (loudness, silence, ASR, sync) missed their marks, else "visual" (picture, pace, layout...)."""
    crit = report.get("criteria") or {}
    soft = [k for k, v in crit.items() if k not in AUDIO and v.get("max") and v.get("score", 0) < 0.92 * v["max"]]
    hard = [c for c in report.get("critical", []) if not str(c).startswith(AUDIO_CRITICAL)]
    return "visual" if (soft or hard or not crit) else "audio"


def draft_screen(q):
    """(ok, share %, reason) from a draft QC report: the criteria a silent render can show."""
    crit = q.get("criteria") or {}
    rows = [v for k, v in crit.items() if k not in AUDIO]
    top = sum(v.get("max", 0) for v in rows)
    if not top:
        return False, 0.0, "no draft QC criteria"
    share = sum(v.get("score", 0) for v in rows) / top
    bad = [str(c) for c in q.get("critical", []) if not str(c).startswith(AUDIO_CRITICAL)]
    low = ["%s %.1f/%g" % (k, v["score"], v["max"]) for k, v in crit.items() if k not in AUDIO and v.get("max") and v["score"] < PASS / 100.0 * v["max"]]
    weak = [k for k in SCREEN_EACH if k in crit and crit[k].get("max") and crit[k]["score"] < PASS / 100.0 * crit[k]["max"]]   # each of these must reach 92% of its own maximum
    return share >= SCREEN and not bad and not weak, round(share * 100, 1), "; ".join(bad + low)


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
        if step == "voice" and p.get("voiced"):
            p["voiced"] = p["voiced"][:-1]                 # a machinery failure does not use up the day's voice quota
        limit = cfg.get("max_infra_tries", 3)
        p.update(state="infra_retry" if tries < limit else "blocked", step=step, tries=tries, alert=tries >= limit,
                 reason="run %s ended %s without a QC report (try %d/%d)" % (p.get("run"), (run or {}).get("conclusion"), tries, limit))
        return p
    if step == "draft":
        ok, share, why = draft_screen(report)
        scores["draft"] = share
        p.update(state="draft_ok" if ok else "qc_failed", step=step, tries=0, scores=scores, reason="" if ok else "draft: " + why, alert=False,
                 fails=0 if ok else p.get("fails", 0) + 1)   # consecutive failed attempts: plan() lets other videos go first after max_fails
        return p
    ok = report.get("status") == "pass" and (report.get("score") or 0) >= PASS and not report.get("critical")
    scores["post"] = report.get("score")
    if not ok:
        p["fail_kind"] = fail_kind(report)
        why = "; ".join([str(c) for c in report.get("critical", [])] + [str(f) for f in report.get("fixes", [])])
        p.update(state="qc_failed", step=step, tries=0, scores=scores, reason="POST %s: %s" % (report.get("score"), why[:400]), alert=False, fails=p.get("fails", 0) + 1)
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
    sh = cfg.get("shorts") or {}
    out = [(cid, slug, lang, path) for cid, kind, slug, lang, path in AD.candidates() if kind == "long" and lang in langs
           and (slug in topics or cfg.get("all_topics_after"))]
    if sh.get("enabled") is True:
        stop = sh.get("topics") or []
        out += [(cid, slug, lang, path) for cid, kind, slug, lang, path in AD.candidates() if kind == "short" and lang[:-3] in langs
                and (slug in stop or sh.get("all_topics_after"))]
    return sorted(out, key=lambda x: (x[2].endswith(".v3"), topics.index(x[1]) if x[1] in topics else len(topics), x[1], langs.index(x[2].split(".")[0])))


def plan(cfg, items, reviews, now, pre=None, sig=None):
    """[(action, cid, slug, lang, path)] to start now: follow-ups before new videos, within the concurrency and daily limits."""
    by = {x.get("id"): x for x in items}
    pipes = [x.get("pipe") or {} for x in items]
    lim = day_limits(cfg, items, now)
    room = lim["in_flight"] - sum(p.get("state") in RUNNING for p in pipes)
    voice_room = {k: lim[k] - sum(str(d)[:10] == now[:10] for x in items if is_short(x) == (k == "short") for d in (x.get("pipe") or {}).get("voiced", [])) for k in ("long", "short")}
    todo = []
    voice_wait = voice_room["long"] <= 0 and any((x.get("pipe") or {}).get("state") == "draft_ok" and not is_short(x) for x in items)
    for cid, slug, lang, path in videos(cfg):
        it = by.get(cid)
        act = next_action(it or {"lang": lang}, (sig or signature)(path), AD.sha(path), cfg, now)
        if act not in ("draft", "voice") or AUTO.veto(it or {}, (reviews or {}).get(cid)):
            continue
        S = json.load(open(path, encoding="utf-8"))
        short = is_short({"lang": lang})
        if S.get("tts_tier") == "hero" or (not short and S.get("tts") != "auto"):
            continue                                    # never a paid voice (Shorts are always rendered with --free-voice)
        if act == "draft" and not short and voice_wait:
            continue                                    # long voice quota is used up and renders wait for a voice slot: no new drafts take the slots
        if act == "draft" or (short and act == "voice"):
            q = (pre or AD.pre)(path)
            if not (q and q.get("pass") and q.get("critical") == 0):
                continue
        todo.append((act, cid, slug, lang, path))
    mf = cfg.get("max_fails", 3)
    def rank(x):
        r = 2 if is_short({"lang": x[3]}) else (0 if x[0] == "voice" else 1)   # finish what is half done, then long drafts, then Shorts
        f = ((by.get(x[1]) or {}).get("pipe") or {}).get("fails", 0)
        return (r + (10 if f >= mf else 0), -tpass.get(x[2], 0))   # a video that failed QC max_fails times in a row waits behind the others; topics with more passed languages go first
    tpass = {}
    for x in items:
        if (x.get("pipe") or {}).get("state") in ("draft_ok", "done", "store_pending") or x.get("stage") == "final_review": tpass[x.get("slug")] = tpass.get(x.get("slug"), 0) + 1
    todo.sort(key=rank)   # stable
    out = []
    for x in todo:
        if len(out) >= room:
            break
        if x[0] == "voice":
            k = "short" if is_short({"lang": x[3]}) else "long"
            if voice_room[k] <= 0:
                continue
            voice_room[k] -= 1
        out.append(x)
    return out


def next_wait(cfg, items, reviews, now, pre=None, sig=None):
    """Seconds until the next tick has work, or -1 (nothing to do: event ticks are enough). The live tick dispatches a chained
    tick with this wait, because GitHub cron fires a few times a day here and quiet days have no ci push to tick after."""
    if any((x.get("pipe") or {}).get("state") in RUNNING + ("infra_retry",) for x in items):
        return 300                                       # a render is in flight: poll it
    if plan(cfg, items, reviews, now, pre, sig):
        return 60                                        # startable now (e.g. a start failed): retry soon
    t = datetime.datetime.strptime(now[:10], "%Y-%m-%d") + datetime.timedelta(days=1)
    tomorrow = t.strftime("%Y-%m-%dT00:02:00Z")
    if plan(cfg, items, reviews, tomorrow, pre, sig):              # only the daily voice quota holds them: tick right after it resets (UTC)
        return max(60, int((t - datetime.datetime.strptime(now[:19], "%Y-%m-%dT%H:%M:%S")).total_seconds()) + 120)
    return -1


def status(items, cfg, now):
    """Numbers for the admin page (pipeline/data/review/pipeline-status.json): per kind how many videos passed QC, are stored, are scheduled."""
    by = {x.get("id"): x for x in items}
    out = {"updated": now, "limits_today": day_limits(cfg, items, now), "kinds": {}}
    for kind in ("long", "short"):
        ids = [cid for cid, _s, lang, _p in videos(dict(cfg, all_topics_after=True)) if is_short({"lang": lang}) == (kind == "short")]
        pipes = [(by.get(cid) or {}).get("pipe") or {} for cid in ids]
        st = lambda *s: sum(p.get("state") in s for p in pipes)
        out["kinds"][kind] = {"in_scope": len(ids), "running": st(*RUNNING), "passed_qc": st("done", "store_pending"), "stored": st("done"), "store_pending": st("store_pending"),
                              "qc_failed": st("qc_failed"), "blocked": st("blocked", "infra_retry"),
                              "scheduled": sum(bool(((by.get(cid) or {}).get("upload") or {}).get("publish_at")) for cid in ids),
                              "voiced_today": sum(str(d)[:10] == now[:10] for p in pipes for d in p.get("voiced", []))}
    return out


def table(items, cfg):
    rows = ["| video | state | draft % | POST | voice approval | note |", "|---|---|---|---|---|---|"]
    by = {x.get("id"): x for x in items}
    for cid, _slug, lang, _path in videos(dict(cfg, all_topics_after=False)):
        p = (by.get(cid) or {}).get("pipe") or {}
        s = p.get("scores") or {}
        rows.append("| %s | %s | %s | %s | %s | %s |" % (cid, p.get("state") or (by.get(cid) or {}).get("stage") or "queued",
                    s.get("draft", ""), s.get("post", ""), "owner listened" if lang.split(".")[0] in cfg.get("heard", []) else ("automatic gate only, not listened" if lang.split(".")[0] in cfg.get("approved_by_gate", []) else "none"), (p.get("reason") or "")[:160].replace("|", "/")))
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
            it = {"id": cid, "slug": slug, "lang": lang, "kind": "short" if is_short({"lang": lang}) else "long", "title": AD.title_of(path) or slug, "stage": "draft_silent", "script_sha": AD.sha(path)}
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
    if is_short({"lang": lang}):
        return "render-video %s %s final" % (slug, lang)      # render.yml run-name
    return "render-long %s %s draft=%s" % (slug, lang, "true" if draft else "false")


def find_runs(title):
    r = RG.gh("run", "list", "--workflow", "render.yml" if title.startswith("render-video ") else "render-long.yml", "--event", "workflow_dispatch", "--limit", "40",
              "--json", "databaseId,displayTitle,status", check=True)
    return [x for x in json.loads(r.stdout or "[]") if x["displayTitle"] == title]


def start(slug, lang, draft):
    """Run id of a render for exactly this video: adopt one already queued/running (a lost tick), else dispatch."""
    title = run_title(slug, lang, draft)
    before = find_runs(title)
    live = [x for x in before if x["status"] != "completed"]
    if live:
        return live[0]["databaseId"]
    if is_short({"lang": lang}):    # free voice only; no silent draft exists for Shorts, POST QC (--short, >= 92) decides
        wf, args = "render.yml", ["slug=" + slug, "langs=" + lang, "stage=final", "approved_visual=true", "voice=free"]
    else:
        wf, args = "render-long.yml", ["slug=" + slug, "langs=" + lang, "draft=" + ("true" if draft else "false"), "hf=true"]
        if not draft:
            args += ["qc=enforce", "align=ctc", "shards=%d" % (4 if lang in ("de", "fr", "pt-BR") else 1)]
    RG.gh("workflow", "run", wf, "--ref", "main", *[x for f in args for x in ("-f", f)], check=True)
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
    short = is_short({"lang": lang})
    art = "videos-%s" % slug if short else "long-%s-%s" % (slug, lang)
    r = RG.gh("run", "download", str(run), "-n", art, "-D", d)
    pats = ["%s.%s.mp4" % (slug, lang), "%s.%s.srt" % (slug, lang), "%s.%s.poster*.png" % (slug, lang)] if short else ["*.mp4", "*.srt", "*.thumb.png"]
    files = sorted(f for pat in pats for f in glob.glob(os.path.join(d, "**", pat), recursive=True))
    if r.returncode or not files:
        return False, "render artifact %s is not available (expired?)" % art
    r = subprocess.run([sys.executable, os.path.join(AD.ROOT, "scripts/drive_upload.py"), lang.split(".")[0], slug + ("-short" if short else ""), *files], capture_output=True, text=True)
    if r.returncode == 0 and glob.glob(os.path.join(d, "**", "drive-links.json"), recursive=True):
        return True, "stored"
    if os.environ.get("HF_TOKEN") and os.environ.get("HF_BACKUP_REPO"):    # Drive deferred: the private HF dataset keeps the copy
        h = subprocess.run([sys.executable, os.path.join(AD.ROOT, "scripts/hf_store.py"), lang.split(".")[0], slug + ("-short" if short else ""), *files], capture_output=True, text=True)
        if h.returncode == 0 and glob.glob(os.path.join(d, "**", "hf-links.json"), recursive=True): return True, "stored:hf"
    m = re.search(r"::(?:error|warning)[^:]*::(.*)", r.stdout or "")
    return False, (m.group(1) if m else "upload failed")[:200]


def check(cfg, it, path, push):
    cid, slug, lang, p = it["id"], it["slug"], render_lang(it), it["pipe"]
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
            stored = (bool(artifact(p["run"], "drive-links-%s-%s" % (slug, lang), "drive-links.json")) or bool(artifact(p["run"], "hf-links-%s-%s" % (slug, lang), "hf-links.json"))) if not is_short(it) else False   # Drive or the private HF dataset
    new = transition(p, info, rep, AD.now(), cfg, stored)
    # Scheduling (gc_release.py) downloads the render artifact and uploads it to GrabCast itself: Drive is the owner's archive copy, not a
    # precondition. A render that passed POST QC is therefore ready for review/scheduling as soon as it exists, store_pending or not.
    ready = new["state"] in ("done", "store_pending") and it.get("stage") in (None, "draft_silent")
    if new == p and not ready:
        return None
    if new["state"] == "store_pending" and it["pipe"].get("state") == "store_pending" and new.get("store_at") == it["pipe"].get("store_at") and not ready:
        return None

    def fn(x):
        x["pipe"] = dict(new, updated=AD.now())
        if new["state"] in ("done", "store_pending"):
            sha = new.get("script_sha")
            same = x.get("voiced_sha") == sha and str(x.get("run_id")) == str(new["run"]) and x.get("voiced_at")   # a Drive retry of the same render keeps voiced_at: the owner's approval stays valid
            x.update(stage=x.get("stage") if same and x.get("stage") in ("final_review", "approved") else "final_review", voiced_sha=sha, voiced_at=x["voiced_at"] if same else AD.now(), script_sha=sha, run_id=str(new["run"]),
                     run_url="https://github.com/%s/actions/runs/%s" % (AD.REPO, new["run"]), artifact=("videos-%s" % slug) if is_short(it) else "long-%s-%s" % (slug, lang))
            x.setdefault("qc", {})["post"] = {"score": rep.get("score"), "pass": True, "critical": 0, "incomplete": rep.get("incomplete", True),
                                              "criteria": {k: round(v["score"] / v["max"], 3) for k, v in (rep.get("criteria") or {}).items() if v.get("max")}}
            x.pop("fixes", None)
    save_item(cid, slug, lang, path, fn, "pipeline: %s %s (run %s)" % (cid, new["state"], new.get("run")), push)
    return new


SUMMARY_MARK, SUMMARY_END = "<!-- video-pipeline table -->", "<!-- /video-pipeline table -->"
SUMMARY_MAX = 900_000                                   # GitHub rejects a step summary over 1024k (a long tick wrote the table 10 times: 1498k)


def write_summary(path, table):
    """The step summary keeps only the latest table (a tick that keeps polling rewrites it), and stays under GitHub's size limit."""
    try: old = open(path, encoding="utf-8").read()
    except OSError: old = ""
    head, _, rest = old.partition(SUMMARY_MARK)
    tail = rest.partition(SUMMARY_END)[2] if rest else ""       # notes other steps/scripts added after the last table stay
    head += tail[-200_000:]
    block = SUMMARY_MARK + "\n" + table + "\n"
    room = SUMMARY_MAX - len(head.encode("utf-8")) - 300
    if len(block.encode("utf-8")) > room:
        block = block.encode("utf-8")[:max(0, room)].decode("utf-8", "ignore").rsplit("\n", 1)[0] + "\n\n(table cut to fit the summary size limit; full table in the log)\n"
    open(path, "w", encoding="utf-8").write(head + block + SUMMARY_END + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("--send", action="store_true"); ap.add_argument("--push", action="store_true"); ap.add_argument("--reviews")
    ap.add_argument("--next-wait", action="store_true", help="print seconds until the next useful tick (-1 = none); changes nothing")
    a = ap.parse_args(argv)
    cfg = config()
    if a.next_wait:
        on = cfg.get("enabled") is True and not AUTO.stopped()
        print(next_wait(cfg, AD.load()["items"], RG.fetch_reviews(a.reviews), AD.now()) if on else -1); return 0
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
            p.update(state=act + "_running", step=act, run=run, since=AD.now(), sig=sig, sig_parts=signature_parts(path), script_sha=sha, reason="", alert=False)
            if act == "voice":
                p["voiced"] = (p.get("voiced", []) + [AD.now()])[-10:]
            x["pipe"] = p
        save_item(cid, slug, lang, path, fn, "pipeline: %s %s started (run %s)" % (cid, act, run), a.push)
    out = table(AD.load()["items"], cfg)
    print(out)
    if a.send and a.push:
        sp = os.path.join(AD.ROOT, "pipeline/data/review/pipeline-status.json")
        new = status(AD.load()["items"], cfg, AD.now())
        try: old = json.load(open(sp, encoding="utf-8"))
        except (OSError, ValueError): old = {}
        if {k: v for k, v in old.items() if k != "updated"} != {k: v for k, v in new.items() if k != "updated"}:
            json.dump(new, open(sp, "w", encoding="utf-8"), indent=1)
            git("add", "pipeline/data/review/pipeline-status.json"); git("commit", "-qm", "pipeline: status counters")
            subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"], cwd=AD.ROOT); subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=AD.ROOT)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        write_summary(os.environ["GITHUB_STEP_SUMMARY"], out)
    if a.send:
        print("::notice title=Video pipeline::" + out.replace("%", "%25").replace("\n", "%0A")[:3800])
    for x in alerts:
        print("::error title=Video pipeline needs attention::" + x.replace("\n", " ")[:500])
    return 1 if alerts else 0                           # red run = GitHub e-mails the owner; raised once per transition


if __name__ == "__main__":
    sys.exit(main())
