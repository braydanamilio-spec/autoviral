#!/usr/bin/env python3
"""Scheduled voiced renders without a terminal (owner, 2026-12-04: video that passes QC needs no manual approval).

For each long script in an allowed language: silent draft -> screen the non-audio QC criteria (>= 92 % of their points,
no non-audio critical) -> voiced render with free voices, qc=enforce (render-long stores to Drive only on QC POST pass)
-> record in pipeline/data/review/videos.json (stage final_review). Publishing is NOT touched: publish-approved /
GrabCast keep their own switches and gates. A script is tried once per (script text, renderer code).

  auto_voice.py            print the plan        auto_voice.py --send --push   (CI) do it
"""
import argparse, glob, hashlib, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD
import auto_gate as AUTO
import release_gate as RG

CFG = os.path.join(AD.ROOT, "config/auto_voice.json")
AUDIO = ("loudness", "silence", "voice_asr", "sync")            # cannot be measured on a silent draft
AUDIO_CRITICAL = ("loudness", "voice missing", "ASR", "mixed true peak", "abrupt ending", "ending not verifiable")
SCREEN = 0.92


def config(path=None):
    try:
        c = json.load(open(path or CFG, encoding="utf-8"))
        return c if isinstance(c, dict) else {}
    except (OSError, ValueError):
        return {}                     # unreadable: off


def signature(script):
    """Changes when the script or the renderer changes: only then is a failed video worth another try."""
    h = hashlib.sha256(open(script, "rb").read())
    for p in sorted(glob.glob(os.path.join(AD.ROOT, "render/*.py")) + glob.glob(os.path.join(AD.ROOT, "render/hf_scenes/*.py"))):
        h.update(open(p, "rb").read())
    return h.hexdigest()[:16]


def draft_screen(q):
    """(ok, text) for a draft QC report: the criteria a silent render can show."""
    crit = q.get("criteria") or {}
    rows = [v for k, v in crit.items() if k not in AUDIO]
    top = sum(v.get("max", 0) for v in rows)
    if not top:
        return False, "no draft QC criteria"
    share = sum(v.get("score", 0) for v in rows) / top
    bad = [c for c in q.get("critical", []) if not str(c).startswith(AUDIO_CRITICAL)]
    return share >= SCREEN and not bad, "non-audio %.1f%%%s" % (share * 100, "; " + "; ".join(bad) if bad else "")


def voiced_today(items, now):
    return sum(1 for x in items if (x.get("auto_voice") or {}).get("voiced") and str(x["auto_voice"].get("at", ""))[:10] == now[:10])


def candidates(c, items, reviews, pre=None):
    """(todo, skipped) in priority order: languages with the fewest finished videos first."""
    by = {x.get("id"): x for x in items}
    done = {}
    for x in items:
        if x.get("stage") in ("final_review", "approved"):
            done[x.get("lang")] = done.get(x.get("lang"), 0) + 1
    todo, skip = [], []
    for cid, kind, slug, lang, path in AD.candidates():
        if kind != "long":
            continue
        it = by.get(cid) or {}
        S = json.load(open(path, encoding="utf-8"))
        why = ""
        if lang not in (c.get("languages") or []):
            why = "voice not approved by the owner yet"
        elif S.get("tts") != "auto" or S.get("tts_tier") == "hero":
            why = "not the free voice chain"
        elif it.get("stage") not in (None, "draft_silent"):
            why = "stage %s" % it.get("stage")
        elif AUTO.veto(it, (reviews or {}).get(cid)):
            why = AUTO.veto(it, (reviews or {}).get(cid))
        elif (it.get("auto_voice") or {}).get("sig") == signature(path):
            why = "already tried this script with this renderer (%s)" % it["auto_voice"].get("result")
        else:
            q = (pre or AD.pre)(path)
            if not (q and q.get("pass") and q.get("critical") == 0):
                why = "QC PRE is not a clean pass >= 92"
        if why:
            skip.append((cid, why))
        else:
            todo.append({"id": cid, "slug": slug, "lang": lang, "path": path, "pre": q, "sig": signature(path), "sha": AD.sha(path), "title": AD.title_of(path)})
    todo.sort(key=lambda x: (done.get(x["lang"], 0), x["id"] not in by, x["id"]))      # scripts already drafted for review first
    return todo, skip


def report(run, name, file):
    d = tempfile.mkdtemp()
    RG.gh("run", "download", str(run), "-n", name, "-D", d)
    p = next(iter(glob.glob(os.path.join(d, "**", file), recursive=True)), None)
    return json.load(open(p, encoding="utf-8")) if p else {}


def render(it, draft):
    args = ["slug=" + it["slug"], "langs=" + it["lang"], "draft=" + ("true" if draft else "false"), "hf=true"]
    if not draft:
        args += ["qc=enforce", "align=ctc", "shards=%d" % (4 if it["lang"] in ("de", "fr", "pt-BR") else 1)]
    run = RG.dispatch("render-long.yml", *args)
    ok = RG.gh("run", "watch", str(run), "--interval", "60", "--exit-status").returncode == 0
    return run, ok


def record(it, entry, q, run, push):
    def fn(x):
        if x.get("stage") not in (None, "draft_silent"):
            return False
        x["auto_voice"] = dict(entry, sig=it["sig"], at=AD.now(), run_id=str(run))
        x.setdefault("qc", {})["pre"] = it["pre"]
        if entry["result"] == "passed":
            x.update(stage="final_review", voiced_sha=it["sha"], voiced_at=AD.now(), script_sha=it["sha"], run_id=str(run),
                     run_url="https://github.com/%s/actions/runs/%s" % (AD.REPO, run), artifact="long-%s-%s" % (it["slug"], it["lang"]))
            x["qc"]["post"] = {"score": q.get("score"), "pass": True, "critical": 0, "incomplete": q.get("incomplete", True),
                               "criteria": {k: round(v["score"] / v["max"], 3) for k, v in (q.get("criteria") or {}).items() if v.get("max")}}
            x.pop("fixes", None)
        return True
    if push:                                        # make sure the item exists on the fresh main that update_item resets to
        RG.subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=AD.ROOT, check=True)
        RG.subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], cwd=AD.ROOT, check=True)
    d = AD.load()
    if not any(x.get("id") == it["id"] for x in d["items"]):
        new = {"id": it["id"], "slug": it["slug"], "lang": it["lang"], "kind": "long", "title": it["title"] or it["slug"], "stage": "draft_silent", "script_sha": it["sha"]}
        fn(new); new["updated"] = AD.now(); d["items"].append(new); AD.save(d)
        if push:
            for cmd in (["git", "add", "pipeline/data/review/videos.json"], ["git", "commit", "-qm", "review: auto voice %s %s" % (it["id"], entry["result"])], ["git", "push", "-q", "origin", "HEAD:main"]):
                RG.subprocess.run(cmd, cwd=AD.ROOT, check=True)
        return
    RG.update_item(it["id"], fn, "review: auto voice %s %s (run %s)" % (it["id"], entry["result"], run), push)


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("--send", action="store_true"); ap.add_argument("--push", action="store_true"); ap.add_argument("--reviews")
    a = ap.parse_args(argv)
    c = config()
    if c.get("enabled") is not True or AUTO.stopped():
        print("auto voice is OFF (config/auto_voice.json) or EMERGENCY STOP"); return 0
    reviews = RG.fetch_reviews(a.reviews)          # None without the secret: videos.json holds / stages still apply
    items = AD.load()["items"]
    todo, skip = candidates(c, items, reviews)
    for cid, why in skip:
        print("skip %s: %s" % (cid, why))
    room = int(c.get("max_voiced_per_day", 2)) - voiced_today(items, AD.now())
    print("voiced today: room for %d; queue: %s" % (max(0, room), " ".join(x["id"] for x in todo) or "empty"))
    if not a.send or room <= 0:
        return 0
    failed = 0
    for it in todo[: int(c.get("max_drafts_per_run", 3))]:
        run, ok = render(it, True)
        q = report(run, "qc-draft-%s-%s" % (it["slug"], it["lang"]), "draft-%s.json" % it["id"])
        good, text = draft_screen(q)
        print("draft %s run %s: %s" % (it["id"], run, text))
        if not (ok and good):
            if not q:                                # infrastructure failure: nothing learned, try again next time
                failed = 1; print("::error::draft run %s of %s produced no QC report" % (run, it["id"])); continue
            record(it, {"result": "draft_failed", "voiced": False, "note": text}, q, run, a.push)
            continue
        run, ok = render(it, False)                  # one voiced render per run of this workflow
        q = report(run, "qc-post-%s-%s" % (it["slug"], it["lang"]), "post-%s.json" % it["id"])
        passed = q.get("status") == "pass" and (q.get("score") or 0) >= 92 and not q.get("critical")
        if not q:
            failed = 1; print("::error::voiced run %s of %s produced no POST QC report" % (run, it["id"]))
        else:
            record(it, {"result": "passed" if passed else "post_failed", "voiced": True, "note": "POST %s" % q.get("score")}, q, run, a.push)
            print("::notice title=Auto voice %s::%s, POST %s, run %s" % (it["id"], "passed" if passed else "FAILED", q.get("score"), run))
        break
    return failed


if __name__ == "__main__":
    sys.exit(main())
