#!/usr/bin/env python3
"""Nightly silent-draft queue (handoff §11 top item, step 1-2).

Picks scripts that pass the PRE gate (>= 92, no critical) and have no draft for their current text yet,
and keeps their state in pipeline/data/review/videos.json (schema: docs/ADMIN.md v14) so they show in /admin Review.

  pick   [--max 4]                      -> JSON {"items":[{id,kind,slug,lang,sha,pre,title}]} on stdout
  record --pick F --id I --run R        -> stage "draft_silent" (called only for a draft run that succeeded;
                                           a failed one leaves no trace, fails the job and is retried next night)

Rules: items keep every key they already have (e.g. "post"). An item past the draft stage (visual_approved, voiced,
final_review, approved, or anything with a voiced run) is never touched. A draft is redone only when the script text
changed since it (script_sha) and the owner has not approved it yet. Free tier only; nothing here voices or publishes.
"""
import argparse, glob, hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEOS = os.path.join(ROOT, "pipeline/data/review/videos.json")
THRESHOLD = 92.0
REDRAFT_STAGES = {"draft_silent"}   # script edited -> new silent draft (only stages the admin UI knows)
REPO = os.environ.get("GITHUB_REPOSITORY", "braydanamilio-spec/autoviral")


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load():
    try:
        d = json.load(open(VIDEOS, encoding="utf-8"))
    except FileNotFoundError:
        d = {"schema": 1, "items": []}
    d.setdefault("schema", 1); d.setdefault("items", [])
    return d


def save(d):
    d["updated"] = now()
    os.makedirs(os.path.dirname(VIDEOS), exist_ok=True)
    with open(VIDEOS, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write("\n")


def candidates():
    """(id, kind, slug, lang-suffix, path). Long: render/long/<slug>.<lang>.json; Shorts: render/<slug>.<lang>.v3.json."""
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "render/long/*.json"))):
        m = re.fullmatch(r"([a-z0-9-]+)\.(pt-BR|en|de|fr|vi|es|id|hi|ja)\.json", os.path.basename(p))
        if m:
            out.append((f"{m[1]}.{m[2]}", "long", m[1], m[2], p))
    for p in sorted(glob.glob(os.path.join(ROOT, "render/*.v3.json"))):
        m = re.fullmatch(r"([a-z0-9-]+)\.(pt-BR|en|de|fr|vi|es|id|hi|ja)\.v3\.json", os.path.basename(p))
        if m:
            out.append((f"{m[1]}.{m[2]}.v3", "short", m[1], f"{m[2]}.v3", p))
    return out


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def pre(path):
    js = os.path.join(os.environ.get("RUNNER_TEMP") or os.environ.get("TMPDIR") or "/tmp", "autodraft-pre.json")
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts/qc_pre.py"), path, "--json", js],
                   cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        r = json.load(open(js, encoding="utf-8"))
    except Exception:
        return None
    r = r[0] if isinstance(r, list) else r
    crit = r.get("critical") or []
    return {"score": r.get("score"), "pass": bool(r.get("score", 0) >= THRESHOLD and not crit),
            "critical": len(crit) if isinstance(crit, list) else int(bool(crit))}


def title_of(path):
    try:
        S = json.load(open(path, encoding="utf-8"))
    except Exception:
        return ""
    meta = S.get("meta") or {}
    return S.get("title") or meta.get("title") or S.get("topic") or ""


def rolling(cands, items, buffer_days=7):
    """Least-stocked channel first, one per channel per round; long before Short; a channel with a full buffer waits."""
    stock = {}
    for it in items:
        if not it.get("upload") and it.get("stage") and (it.get("kind") or "long") == "long":
            stock[it.get("lang")] = stock.get(it.get("lang"), 0) + 1
    queues = {}
    for x in sorted(cands, key=lambda x: (x["kind"] != "long", -(x["pre"]["score"] or 0), x["id"])):
        queues.setdefault(x["lang"].split(".")[0], []).append(x)
    out = []
    while queues:
        lang = min(queues, key=lambda l: (stock.get(l, 0), l))
        x = queues[lang].pop(0)
        if not queues[lang]:
            del queues[lang]
        if x["kind"] == "long":
            if stock.get(lang, 0) >= buffer_days:
                continue
        stock[lang] = stock.get(lang, 0) + 1
        out.append(x)
    return out


def cmd_pick(a):
    d = load(); by = {x.get("id"): x for x in d["items"]}
    picked = []; redo = set((a.redo or "").split())
    for cid, kind, slug, lang, path in candidates():
        it = by.get(cid); h = sha(path)
        if redo and cid not in redo:
            continue
        if redo and (it or {}).get("upload"):
            print(f"skip {cid}: already uploaded, not redrafting", file=sys.stderr); continue
        if it is not None and not redo:
            if it.get("stage") not in REDRAFT_STAGES or it.get("script_sha") in (None, h):
                continue            # past draft stage, legacy item, or draft already matches the script
        q = pre(path)
        if not q or not q["pass"]:
            print(f"skip {cid}: PRE {q and q['score']} (needs >= {THRESHOLD:g}, no critical)", file=sys.stderr)
            continue
        picked.append({"id": cid, "kind": kind, "slug": slug, "lang": lang, "sha": h, "pre": q, "title": title_of(path), "redo": cid in redo})
    picked = picked if redo else rolling(picked, d["items"])
    picked = picked[: a.max]
    json.dump({"items": picked}, sys.stdout, ensure_ascii=False)
    print()


def cmd_record(a):
    """Write one successful silent draft as a review item (existing keys such as "post" are kept)."""
    d = load(); by = {x.get("id"): x for x in d["items"]}
    p = {x["id"]: x for x in json.load(open(a.pick, encoding="utf-8"))["items"]}[a.id]
    it = by.get(a.id)
    if it is not None and it.get("stage") not in REDRAFT_STAGES and not (p.get("redo") and not it.get("upload")):
        print(f"skip {a.id}: item moved to stage {it.get('stage')} meanwhile", file=sys.stderr)
        return
    if it is None:
        it = {"id": a.id, "slug": p["slug"], "lang": p["lang"].split(".")[0]}
        d["items"].append(it)
    it.update({"kind": p["kind"], "title": it.get("title") or p["title"] or p["slug"], "stage": "draft_silent",
               "script_sha": p["sha"], "run_id": str(a.run),
               "run_url": f"https://github.com/{REPO}/actions/runs/{a.run}",
               "artifact": f"long-{p['slug']}-{p['lang']}" if p["kind"] == "long" else f"videos-{p['slug']}",
               "drafted_at": now(), "updated": now()})
    for k in ("voiced_sha", "voiced_at", "voice_failed_at"):
        it.pop(k, None)
    it.setdefault("qc", {})["pre"] = p["pre"]
    it["qc"].pop("post", None)
    it.pop("fixes", None)
    save(d)


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("pick"); p.add_argument("--max", type=int, default=4); p.add_argument("--redo", default="", help="space-separated ids to draft again (silent) even if past the draft stage, e.g. after a script rewrite")
    p = sp.add_parser("record"); p.add_argument("--pick", required=True); p.add_argument("--id", required=True); p.add_argument("--run", required=True)
    a = ap.parse_args()
    {"pick": cmd_pick, "record": cmd_record}[a.cmd](a)


if __name__ == "__main__":
    main()
