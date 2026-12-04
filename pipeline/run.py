#!/usr/bin/env python3
"""One-shot orchestrator used by the workflows.  run.py crawl  -> crawl + dedupe + score + index   |   run.py draft | run.py handoff | run.py status"""
import os, sys, json
import common as C

def status():
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    st = {"paused": cfg["paused"], "stories": len(C.load(os.path.join(C.DATA, "stories.json"), {"stories": []})["stories"]),
          "breaking": [s["id"] for s in C.load(os.path.join(C.DATA, "stories.json"), {"stories": []})["stories"] if s["breaking"]],
          "sources_disabled": [k for k, v in C.load(os.path.join(C.DATA, "source_health.json"), {}).items() if v.get("disabled")]}
    C.save_if_changed(os.path.join(C.DATA, "status.json"), st)
    return st

if __name__ == "__main__":
    cmd = (sys.argv[1:] or ["status"])[0]
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    if cmd == "crawl":
        if cfg["paused"] or os.environ.get("NEWS_PAUSED") == "true": print("paused"); sys.exit(0)
        import crawl, dedupe, score, state
        log, _ = crawl.run(force="--force" in sys.argv, max_sources=None)
        print("\n".join(log))
        dedupe.run(); score.run(); state.rebuild_index(); print(status())
        try:
            import radar; print("radar rows:", len(radar.run()["items"]))
        except Exception as e:      # the radar is an extra: it must never break the crawl
            print("radar failed:", e)
    elif cmd == "draft":
        import draft; draft.run_auto(max_stories=int(os.environ.get("NEWS_MAX_STORIES") or "1"), only=os.environ.get("NEWS_STORY_ID") or None,
                                   kinds=[k for k in (os.environ.get("NEWS_KINDS") or "").split(",") if k] or None,
                                   langs=[l for l in (os.environ.get("NEWS_LANGS") or "").split(",") if l in C.LANGS] or None)
        import state; state.rebuild_index()
    elif cmd == "handoff":
        import handoff; w, c = handoff.run(); print("\n".join(w)); print("\n".join(c))
    elif cmd == "newbreaking":      # prints number of breaking stories that have no draft yet (workflow trigger)
        import state
        st = C.load(os.path.join(C.DATA, "stories.json"), {"stories": []})["stories"]
        print(sum(1 for s in st if s["breaking"] and not state.load_story(s["id"])))
    elif cmd == "publish":
        import budget, handoff, state
        if cfg["paused"] or os.environ.get("NEWS_PAUSED") == "true": print("paused"); sys.exit(0)
        appr = state.all_artifacts(states={"approved"})           # from items/*/state.json, never the truncated index
        plan = budget.plan_day([{k: r[k] for k in ("story_id", "key", "lang", "kind", "priority", "score")} for r in appr])
        only = {(p["story_id"], p["key"]) for p in plan} | {(r["story_id"], r["key"]) for r in appr if r["kind"] == "article"}
        written, cmds = handoff.run(only=only)
        now = C.iso(C.now())
        for p in plan:
            state.set_state(p["story_id"], p["key"], "scheduled", note="plan_day", extra={"publish_at": p["publish_at"]})
            budget.note_upload(p["kind"], p["lang"], p["units"])  # quota reserved at scheduling => 5/day cap holds across runs
        for sid, key in only:
            if key.endswith(".article"): state.set_state(sid, key, "scheduled", note="handed to site", extra={"publish_at": now})
        up = ["python3 scripts/yt_upload.py news-%s private %s --publish-at %s   # %s (after the render artifact is in out/)" % (p["story_id"], p["lang"], p["publish_at"], p["kind"]) for p in plan]
        planp = os.path.join(C.DATA, "plan.json")
        if plan or only:
            C.save_if_changed(planp, {"generated": now, "render": cmds, "upload": up, "units": sum(p["units"] for p in plan), "items": plan})
        elif os.path.exists(planp):
            os.remove(planp)                                       # never leave a stale plan behind
        state.rebuild_index(); print("\n".join(written + cmds + up))
    else: print(status())
