#!/usr/bin/env python3
"""The render legs of ci.yml (tests/render_shard.sh: short i/6, long i/4) cover every render script exactly once:
the union of all legs == render/*.json (without voice.json, _*.json) + render/long/*.json, no script twice, no script missing. Offline."""
import glob, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ci = open(os.path.join(R, ".github", "workflows", "ci.yml"), encoding="utf-8").read()
legs = re.findall(r"\{ kind: (short|long|tests), i: (\d+), n: (\d+) \}", ci)
assert legs, "ci.yml render matrix not found"
got = []
for kind, i, n in legs:
    out = subprocess.run(["bash", os.path.join(R, "tests", "render_shard.sh"), kind, i, n], cwd=os.path.join(R, "render"),
                         capture_output=True, text=True, check=True).stdout.split()
    got += out
for kind in ("short", "long"):
    ns = {n for k, i, n in legs if k == kind}
    assert len(ns) == 1 and sorted(int(i) for k, i, n in legs if k == kind) == list(range(int(ns.pop()))), "%s legs must be i = 0..n-1 with one n" % kind
want = sorted([os.path.basename(f) for f in glob.glob(os.path.join(R, "render", "*.json")) if os.path.basename(f) != "voice.json" and not os.path.basename(f).startswith("_")]
              + ["long/" + os.path.basename(f) for f in glob.glob(os.path.join(R, "render", "long", "*.json"))])
dup = sorted({f for f in got if got.count(f) > 1})
missing, extra = sorted(set(want) - set(got)), sorted(set(got) - set(want))
if dup or missing or extra:
    print("render shards: duplicates %s, missing %s, unexpected %s" % (dup[:10], missing[:10], extra[:10])); sys.exit(1)
print("render shards: %d legs cover %d scripts exactly once" % (len(legs), len(want)))
