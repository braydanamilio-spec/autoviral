#!/usr/bin/env python3
"""Lighthouse failure bundle (lighthouse.yml, only when the job is red): reads .lighthouseci/ (LHCI assertion-results.json + lhr-*.json)
and writes <out>/failure.json and one final screenshot per failing URL, so a red run can be diagnosed without re-running CI.
For every failed assertion: URL, audit / category, expected vs actual, and the culprit elements the audit names (selector, snippet,
page box [x, y, w, h], CLS score / LCP element), plus the command that reproduces that URL locally.
Usage: lh_failure.py <form desktop|mobile> [out=out/lighthouse]. Diagnostic only: always exits 0, never changes a threshold."""
import base64, glob, json, os, sys

FORM = sys.argv[1] if len(sys.argv) > 1 else "mobile"
OUT = sys.argv[2] if len(sys.argv) > 2 else "out/lighthouse"
os.makedirs(OUT, exist_ok=True)


def nodes(audit):
    """culprit elements of one audit: every 'node' item (table/list/opportunity details, nested sub-items too)."""
    found = []
    def add(x, score=None):
        r = x.get("boundingRect") or {}
        found.append({"selector": x.get("selector"), "snippet": (x.get("snippet") or "")[:200], "label": x.get("nodeLabel"),
                      "box": [r.get("left"), r.get("top"), r.get("width"), r.get("height")] if r else None, "score": score})
    def walk(x):
        if isinstance(x, dict):
            if x.get("type") == "node" and (x.get("selector") or x.get("snippet")):
                add(x); return
            n = x.get("node")
            if isinstance(n, dict) and n.get("type") == "node":   # table row {node, score|...}: keep the row's own score (CLS shift)
                add(n, x.get("score") if isinstance(x.get("score"), (int, float)) else None)
                x = {k: v for k, v in x.items() if k != "node"}
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(audit.get("details") or {})
    uniq, seen = [], set()
    for n in found:
        k = (n["selector"], n["snippet"])
        if k not in seen:
            seen.add(k); uniq.append(n)
    return uniq[:15]


PARTNER = {"cumulative-layout-shift": "layout-shifts", "largest-contentful-paint": "largest-contentful-paint-element"}   # metric -> the audit that names the elements
lhrs = {}
for f in sorted(glob.glob(".lighthouseci/lhr-*.json")):
    try:
        r = json.load(open(f))
    except Exception:
        continue
    lhrs.setdefault(r.get("requestedUrl") or r.get("finalUrl"), []).append(r)

try:
    results = json.load(open(".lighthouseci/assertion-results.json"))
except Exception:
    results = []

preset = " --preset=desktop" if FORM == "desktop" else ""
repro = lambda u: "npx -y lighthouse@12 %s%s --only-categories=performance,accessibility,best-practices,seo --view" % (u, preset)
out = {"form": FORM, "failed": [], "runtime_errors": [], "shots": {}}
for a in results:
    if a.get("passed") or a.get("level") != "error":
        continue
    u = a.get("url"); aid = a.get("auditId") or a.get("auditProperty") or ""
    item = {"url": u, "assertion": a.get("name"), "audit": aid, "operator": a.get("operator"), "expected": a.get("expected"), "actual": a.get("actual"),
            "values": a.get("values"), "repro": repro(u)}
    runs = lhrs.get(u, [])
    if runs and aid and not aid.startswith("categories"):
        au = runs[len(runs) // 2].get("audits", {}).get(aid.split(".")[0], {})   # the middle run of the 3
        item.update(title=au.get("title"), display=au.get("displayValue"), culprits=nodes(au))
    if runs and aid.startswith("categories"):   # a category below budget: name its weakest audits so the cause is visible
        r = runs[len(runs) // 2]; cat = aid.split(":")[-1].split(".")[0]
        refs = r.get("categories", {}).get(cat, {}).get("auditRefs", [])
        weak = sorted(((r["audits"][x["id"]].get("score"), x["weight"], x["id"]) for x in refs if x.get("weight") and r["audits"].get(x["id"], {}).get("score") is not None), key=lambda t: (t[0], -t[1]))[:5]
        item["weakest"] = [{"audit": i, "score": s, "weight": w, "display": r["audits"][i].get("displayValue"), "culprits": nodes(r["audits"].get(PARTNER.get(i, i), {}))[:5]} for s, w, i in weak if s < 1]
    out["failed"].append(item)

for u, runs in lhrs.items():
    for r in runs:
        if r.get("runtimeError"):
            out["runtime_errors"].append({"url": u, "code": r["runtimeError"].get("code"), "message": r["runtimeError"].get("message")})
    if any(f["url"] == u for f in out["failed"]):
        shot = (runs[len(runs) // 2].get("audits", {}).get("final-screenshot", {}).get("details") or {}).get("data", "")
        if shot.startswith("data:image"):
            name = u.replace("https://", "").replace("/", "_").strip("_") + ".jpg"
            open(os.path.join(OUT, name), "wb").write(base64.b64decode(shot.split(",", 1)[1])); out["shots"][u] = name

json.dump(out, open(os.path.join(OUT, "failure.json"), "w"), ensure_ascii=False, indent=1)
for f in out["failed"][:8]:
    c = (f.get("culprits") or [{}])[0] if f.get("culprits") else {}
    print("::error title=lighthouse %s %s::%s actual %s expected %s %s%s" % (FORM, f["audit"], f["url"], f.get("actual"), f.get("operator") or "", f.get("expected"),
          (" | culprit %s %s" % (c.get("selector"), c.get("box"))) if c else ""))
print("failure bundle: %d failed assertions, %d runtime errors -> %s/failure.json" % (len(out["failed"]), len(out["runtime_errors"]), OUT))
