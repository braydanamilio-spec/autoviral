#!/usr/bin/env python3
"""Put the report-only QC of silent drafts into the review queue (pipeline/data/review/videos.json -> item.qc.draft).

  qc_draft.py --dir DIR --run RUN_ID     reads every draft-<slug>.<lang>.json (qc_post --json) below DIR

Only existing items are updated and their stage never changes; a silent draft cannot pass the audio criteria,
so item.qc.post (the publish gate) is not touched.
"""
import argparse, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD


def summary(r):
    c = r.get("criteria", {})
    return {"total": r.get("score"), "visual": c.get("visual", {}).get("score"), "pacing": c.get("pacing", {}).get("score")}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True); ap.add_argument("--run", required=True)
    a = ap.parse_args()
    d = AD.load(); by = {x.get("id"): x for x in d["items"]}; n = 0
    for p in sorted(glob.glob(os.path.join(a.dir, "**", "draft-*.json"), recursive=True)):
        cid = re.sub(r"^draft-|\.json$", "", os.path.basename(p))
        it = by.get(cid)
        if it is None:
            print(f"skip {cid}: not in the review queue"); continue
        it.setdefault("qc", {})["draft"] = dict(summary(json.load(open(p, encoding="utf-8"))), run_id=str(a.run), updated=AD.now())
        n += 1
    if n:
        AD.save(d)
    print(f"draft QC recorded for {n} item(s)")


if __name__ == "__main__":
    main()
