#!/usr/bin/env python3
"""render/loud.py: two-pass loudnorm lands on -16 LUFS (+-0.5) with true peak <= -1.5 dBTP, for quiet, loud and uneven speech-like input."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "render"))
import loud
if subprocess.run(["ffmpeg", "-version"], capture_output=True).returncode: print("ffmpeg missing: skipped"); sys.exit(0)
d = tempfile.mkdtemp(); bad = 0
for name, expr in (("quiet", "0.02*sin(2*PI*220*t)*(1+0.5*sin(2*PI*3*t))"), ("loud", "0.9*sin(2*PI*180*t)*(1+0.4*sin(2*PI*2*t))"),
                   ("uneven", "(0.05+0.6*lt(mod(t,4),1))*sin(2*PI*200*t)")):
    src = os.path.join(d, name + ".wav"); out = os.path.join(d, name + ".out.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "aevalsrc=%s:s=24000:d=12" % expr.replace(",", "\\,"), src], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", loud.filter_chain(["-i", src]), "-ar", "24000", "-ac", "1", out], check=True)
    i, tp = loud.measure(out)
    ok = abs(i - loud.I) <= 0.5 and tp <= -1.5 + 0.1
    print("%-7s %.2f LUFS  %.2f dBTP  %s" % (name, i, tp, "ok" if ok else "FAIL")); bad += not ok
sys.exit(1 if bad else 0)
