#!/usr/bin/env python3
"""Karaoke subtitle rules (render/karaoke.py): phrase breaks, never split compounds, <=2 lines of <=42(+4) chars, 1-3.5 s cues, word-exact starts.
Run: python3 tests/check_karaoke.py [--png DIR]  (renders sample frames of the vi long-form script)"""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render"); sys.path.insert(0, R)
import karaoke as K, render_long as L
from PIL import Image
f = L.font(44, True); maxw = L.W - 2 * L.MX - 140; errs = []
S = json.load(open(os.path.join(R, "long", "context-windows.vi.json"))); L.R.VI_MODE = True
allc = []
for ch in S["chapters"]:
    for sc in ch["scenes"]:
        ws = K.even_words(sc["say"], 0.1, len(sc["say"]) / 15.0); cs = K.cues(ws, f, maxw); allc += cs
        if [w[0] for c in cs for w in c["w"]] != sc["say"].split(): errs.append("words lost/reordered: " + sc["say"][:40])
        for c in cs:
            ls = K.srt_text(c).split("\n")
            if len(ls) > 2: errs.append("3 lines: " + K.srt_text(c))
            if any(len(l) > K.LINE_CH + 4 or f.getlength(l) > maxw for l in ls): errs.append("line too long: " + K.srt_text(c))
            if c["e"] - c["s"] > K.MAX_DUR + 0.4: errs.append("cue > 3.5 s: %.2f %s" % (c["e"] - c["s"], K.srt_text(c)))
            if abs(c["s"] - (c["w"][0][1] - K.LEAD)) > 0.01 and c is not cs[0]: errs.append("cue start not at its first word")
        for a, b in zip(cs, cs[1:]):
            x, y = K._n(a["w"][-1][0]), K._n(b["w"][0][0])
            if (x, y) in K.COMPOUND: errs.append("compound split across cues: %s | %s" % (x, y))
        for c in cs:
            if len(c["lines"]) == 2:
                x, y = K._n(c["w"][c["lines"][0][-1]][0]), K._n(c["w"][c["lines"][1][0]][0])
                if (x, y) in K.COMPOUND: errs.append("compound split across lines: %s | %s" % (x, y))
short = [c for c in allc if c["e"] - c["s"] < K.MIN_DUR - 0.01]
print("cues:", len(allc), "| <1 s:", len(short), "| avg %.2f s" % (sum(c["e"] - c["s"] for c in allc) / len(allc)))
if "--png" in sys.argv:
    out = sys.argv[sys.argv.index("--png") + 1]; os.makedirs(out, exist_ok=True); it = L.flatten(S)
    for n, i in enumerate((3, 9)):
        sc = it[i]; ws = K.even_words(sc["say"], 0.1, 8); c = K.cues(ws, f, maxw)[0]
        im = L.paint(S, sc, 1.0).im; z = (L.ZONES["sub"][0], L.ZONES["sub"][1] - 6, L.ZONES["sub"][2], L.ZONES["sub"][3] + 6)
        K.draw(im, c, (c["w"][2][1] + c["w"][2][2]) / 2, f, z).save(os.path.join(out, "karaoke%d.png" % n))
    print("wrote", out)
print("\n".join(errs[:20]) or "OK"); sys.exit(1 if errs else 0)
