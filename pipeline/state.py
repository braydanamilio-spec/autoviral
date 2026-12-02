#!/usr/bin/env python3
"""Review state machine. One JSON per story: data/items/<story_id>/state.json; compact dashboard feed: data/index.json (+ data/status.json).
Artifact key = "<lang>.<kind>" (kind: article|short|long). States:
 queued -> drafted -> needs_review -> approved -> scheduled -> published      (+ blocked, rejected, failed, expired)
CLI: state.py list | approve <story> <pattern> [--by who] | reject <story> <pattern> [--note ..] | unschedule ... | reindex | --selftest
pattern: "en.short", "*.short", "en.*", "*" (fnmatch).  Public repo => the dashboard reads data/index.json from raw.githubusercontent.com (no credentials)."""
from __future__ import annotations
import fnmatch, os, sys
import common as C

STATES = ["queued", "drafted", "needs_review", "approved", "scheduled", "published", "blocked", "rejected", "failed", "expired"]
NEXT = {"queued": {"drafted", "failed", "expired"},
        "drafted": {"needs_review", "blocked", "failed"},
        "blocked": {"queued", "rejected", "expired"},
        "needs_review": {"approved", "rejected", "queued", "expired"},
        "approved": {"scheduled", "rejected", "needs_review", "expired"},
        "scheduled": {"published", "approved", "failed"},
        "published": set(), "rejected": {"queued"}, "failed": {"queued", "expired"}, "expired": set()}
KINDS = ["article", "short", "long"]


class StateError(Exception):
    pass


def dir_for(sid, base=None):
    return os.path.join(base or C.DATA, "items", sid)


def path_for(sid, base=None):
    return os.path.join(dir_for(sid, base), "state.json")


def load_story(sid, base=None):
    return C.load(path_for(sid, base))


def ensure_story(story, langs, base=None):
    st = load_story(story["id"], base)
    if st:
        return st
    ts = C.iso(C.now())
    st = {"story_id": story["id"], "title": story["title"], "url": story["url"], "score": story["score"], "priority": story["priority"],
          "breaking": story["breaking"], "created": ts, "updated": ts,
          "artifacts": {"%s.%s" % (l, k): {"state": "queued", "history": [], "gates_ok": None} for l in langs for k in KINDS}}
    C.save_if_changed(path_for(story["id"], base), st)
    return st


def set_state(sid, key, to, by="pipeline", note="", extra=None, base=None, now=None):
    st = load_story(sid, base)
    if not st or key not in st["artifacts"]:
        raise StateError("unknown artifact %s/%s" % (sid, key))
    a = st["artifacts"][key]
    if to not in NEXT.get(a["state"], set()):
        raise StateError("illegal transition %s -> %s for %s/%s" % (a["state"], to, sid, key))
    ts = C.iso(now or C.now())
    a["history"].append({"ts": ts, "from": a["state"], "to": to, "by": by, "note": note[:200]})
    a["state"] = to
    a.update(extra or {})
    st["updated"] = ts
    C.save_if_changed(path_for(sid, base), st)
    return st


def match(st, pattern):
    return [k for k in st["artifacts"] if fnmatch.fnmatch(k, pattern)]


def bulk(sid, pattern, to, by, note="", only_from=None, base=None):
    st = load_story(sid, base)
    if not st:
        raise StateError("no such story " + sid)
    n = 0
    for k in match(st, pattern):
        if only_from and st["artifacts"][k]["state"] not in only_from:
            continue
        set_state(sid, k, to, by, note, base=base); n += 1
    return n


def story_state(st):
    """Furthest-behind non-terminal state, for a one-word summary."""
    order = ["queued", "drafted", "blocked", "needs_review", "approved", "scheduled", "published"]
    live = [a["state"] for a in st["artifacts"].values() if a["state"] in order]
    return min(live, key=order.index) if live else "closed"


def all_artifacts(base=None, states=None):
    """Scan items/*/state.json (NOT the truncated dashboard index). -> [{story_id,key,lang,kind,state,priority,score,breaking,...}]"""
    root = os.path.join(base or C.DATA, "items")
    out = []
    for sid in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        st = load_story(sid, base)
        if not st:
            continue
        for k, a in sorted(st["artifacts"].items()):
            if states and a["state"] not in states:
                continue
            out.append({"story_id": sid, "key": k, "lang": k.split(".")[0], "kind": k.split(".")[1], "state": a["state"], "priority": st["priority"], "score": st["score"], "publish_at": a.get("publish_at")})
    return out


def rebuild_index(base=None, extra_status=None):
    """data/index.json = compact list the admin dashboard fetches; no secrets, no full drafts."""
    root = os.path.join(base or C.DATA, "items")
    rows, stories = [], []
    for sid in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        st = load_story(sid, base)
        if not st:
            continue
        stories.append({"story_id": sid, "title": st["title"], "score": st["score"], "priority": st["priority"], "breaking": st["breaking"],
                        "state": story_state(st), "updated": st["updated"], "url": st["url"]})
        for k, a in sorted(st["artifacts"].items()):
            if a["state"] == "queued" and not a["history"]:
                continue
            rows.append({"story_id": sid, "key": k, "lang": k.split(".")[0], "kind": k.split(".")[1], "state": a["state"],
                         "gates_ok": a.get("gates_ok"), "title": a.get("title", st["title"]), "path": a.get("path"), "updated": (a["history"] or [{"ts": st["created"]}])[-1]["ts"],
                         "publish_at": a.get("publish_at"), "video_id": a.get("video_id")})
    stories.sort(key=lambda s: s["updated"], reverse=True); rows.sort(key=lambda r: r["updated"], reverse=True)
    counts = {}
    for r in rows:
        counts[r["state"]] = counts.get(r["state"], 0) + 1
    cfg = C.load(os.path.join(C.ROOT, "config.json"), {})
    idx = {"schema": 1, "paused": cfg.get("paused", False), "counts": counts, "stories": stories[:80], "artifacts": [r for r in rows if r["state"] not in ("published", "rejected", "expired")] + [r for r in rows if r["state"] in ("published", "rejected", "expired")][:150]}
    ch = C.save_if_changed(os.path.join(base or C.DATA, "index.json"), idx)
    return idx, ch


def selftest():
    import tempfile
    base = tempfile.mkdtemp()
    story = {"id": "s-1", "title": "T", "url": "https://x/y", "score": 80, "priority": "breaking", "breaking": True}
    ensure_story(story, ["en", "vi"], base)
    set_state("s-1", "en.short", "drafted", base=base)
    set_state("s-1", "en.short", "needs_review", base=base)
    try:
        set_state("s-1", "en.short", "published", base=base); raise SystemExit("illegal transition accepted")
    except StateError:
        pass
    assert bulk("s-1", "en.*", "approved", "owner", only_from={"needs_review"}, base=base) == 1
    set_state("s-1", "en.short", "scheduled", base=base, extra={"publish_at": "2026-12-03T15:00:00Z"})
    set_state("s-1", "en.short", "published", base=base, extra={"video_id": "abc"})
    idx, ch = rebuild_index(base)
    assert idx["counts"] == {"published": 1} and idx["artifacts"][0]["video_id"] == "abc", idx
    assert not rebuild_index(base)[1], "idempotent index"
    print("state selftest OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "--selftest":
        selftest()
    elif a[0] == "approve":
        by = a[a.index("--by") + 1] if "--by" in a else "owner"
        print(bulk(a[1], a[2], "approved", by, "approved via workflow", only_from={"needs_review"}), "approved"); rebuild_index()
    elif a[0] == "reject":
        note = a[a.index("--note") + 1] if "--note" in a else ""
        print(bulk(a[1], a[2], "rejected", "owner", note, only_from={"needs_review", "approved", "blocked"}), "rejected"); rebuild_index()
    elif a[0] == "unschedule":
        print(bulk(a[1], a[2], "approved", "owner", "unscheduled", only_from={"scheduled"}), "unscheduled"); rebuild_index()
    elif a[0] == "published":      # published <story> <key> <video_id>   (called after upload; records quota)
        set_state(a[1], a[2], "published", "uploader", extra={"video_id": a[3]}); kind = a[2].split(".")[1]
        # quota was already counted when the item was scheduled (run.py publish -> budget.note_upload)
        rebuild_index()
    elif a[0] == "reindex":
        print(rebuild_index()[0]["counts"])
    elif a[0] == "list":
        for r in rebuild_index()[0]["artifacts"]: print(r["story_id"], r["key"], r["state"], r["gates_ok"])
