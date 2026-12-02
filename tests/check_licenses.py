#!/usr/bin/env python3
"""Attribution/licence completeness for logos registry + screenshot manifest."""
import json, os, sys
A = "render/assets"; err = []
reg = json.load(open(A + "/logos/registry.json", encoding="utf-8"))
for k, b in reg["brands"].items():
    if b.get("file") or b.get("kind") == "logo":
        if not b.get("source"): err.append("logo %s: missing source" % k)
        if not b.get("file") or not os.path.isfile(os.path.join(A, "logos", b["file"])): err.append("logo %s: file missing" % k)
if not reg["meta"].get("_note"): err.append("logos registry: trademark disclaimer missing")
man = json.load(open(A + "/shots/manifest.json", encoding="utf-8"))
for s in man["shots"]:
    i = s.get("id", "?")
    for f in ("source_url", "publisher", "attribution", "license_note", "captured_at"):
        if not s.get(f): err.append("shot %s: missing %s" % (i, f))
    if not str(s.get("source_url", "")).startswith("https://"): err.append("shot %s: source_url not https" % i)
    if s.get("file") and not os.path.isfile(os.path.join(A, "shots", s["file"])): err.append("shot %s: file %s missing" % (i, s["file"]))
for e in err: print("ERR", e)
print("licenses: brands=%d shots=%d errors=%d" % (len(reg["brands"]), len(man["shots"]), len(err))); sys.exit(1 if err else 0)
