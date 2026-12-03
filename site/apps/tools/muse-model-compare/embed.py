#!/usr/bin/env python3
"""Embed muse.json into the body.html of the Muse tools (build_apps inlines only data/*.json, which this session does not own)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.dumps(json.load(open(os.path.join(HERE, "muse.json"), encoding="utf-8")), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
for t in ("muse-model-compare", "muse-api-request-builder", "script-to-video-studio"):
    p = os.path.join(HERE, "..", t, "body.html")
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read()
    if "<!--MUSE-->" not in s: continue
    s = re.sub(r"<!--MUSE-->.*?<!--/MUSE-->", lambda m: '<!--MUSE--><script id="data-muse" type="application/json">%s</script><!--/MUSE-->' % data, s, flags=re.S)
    open(p, "w", encoding="utf-8").write(s); print("embedded into", t)
