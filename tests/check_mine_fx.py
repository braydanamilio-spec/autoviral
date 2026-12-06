#!/usr/bin/env python3
"""Pixel rewards guard: bundled pixelfx effects stay small, resolve their imports, carry the MIT notice, never ship the non-MIT font,
are lazy (mine.js only import()s on a reward), and really render (node, no DOM: step each effect, composite, expect pixels)."""
import os, re, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX = os.path.join(ROOT, "site", "static", "fx")
bad = []
files = [os.path.join(r, f) for r, _d, fs in os.walk(FX) for f in fs]
if sum(os.path.getsize(f) for f in files) > 160_000:
    bad.append("fx bundle over 160 KB")
for need in ("LICENSE", "NOTICE.md"):
    if not os.path.exists(os.path.join(FX, need)):
        bad.append("missing " + need)
if any(re.search(r"\.(woff2?|ttf|otf)$", f) for f in files):
    bad.append("font file in fx bundle (Patch Pixel is not MIT)")
for f in files:
    if f.endswith(".js"):
        for m in re.finditer(r'from "(\.[^"]+)"', open(f, encoding="utf-8").read()):
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), m.group(1)))):
                bad.append("unresolved import %s in %s" % (m.group(1), os.path.relpath(f, FX)))
mj = open(os.path.join(ROOT, "site", "static", "mine.js"), encoding="utf-8").read()
if mj.count("import(") != 1 or "prefers-reduced-motion" not in mj or "mine:fx" not in mj:
    bad.append("mine.js: reward must be one lazy import() guarded by reduced-motion and the mine:fx switch")
if not bad and shutil.which("node"):
    t = tempfile.mkdtemp()
    shutil.copytree(FX, os.path.join(t, "fx"))
    open(os.path.join(t, "fx", "package.json"), "w").write('{"type":"module"}')
    open(os.path.join(t, "t.mjs"), "w").write("""
import { createFrame, clearFrame, createFx, composite } from "./fx/core/index.js";
for (const f of ["ui/confetti", "pickups/gem-spin", "pickups/heart-pickup"]) {
  const mod = await import("./fx/" + f + ".js"), [w, h] = mod.meta.size, [ox, oy] = mod.meta.origin;
  const fr = createFrame(w, h), img = new Uint8ClampedArray(w * h * 4), fx = createFx(mod, { x: ox, y: oy });
  let on = 0; for (let i = 0; i < 90; i++) { fx.update(1 / 30); clearFrame(fr); fx.draw(fr); composite(fr, img, null); }
  for (let i = 3; i < img.length; i += 4) if (img[i]) on++;
  if (on < 20) { console.log("EMPTY " + f); process.exit(1); }
}
""")
    r = subprocess.run(["node", os.path.join(t, "t.mjs")], capture_output=True, text=True)
    if r.returncode:
        bad.append("effect render failed: " + (r.stdout + r.stderr).strip()[:300])
    shutil.rmtree(t, ignore_errors=True)
for b in bad:
    print("FAIL:", b)
print("mine fx: %d problem(s)" % len(bad))
sys.exit(1 if bad else 0)
