#!/usr/bin/env python3
"""No page may offer 'Listen' with the device's own (robot) voice.
  python3 tests/check_listen_audio.py            static checks on site/build.py (fast, runs in prepush / ci-fast)
  python3 tests/check_listen_audio.py site/public   also scans every built page: a Listen button must carry data-audio and data-timing (a pre-built voice)
Every page without an mp3 must have no button and no listen loader."""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []
src = open(os.path.join(ROOT, "site", "build.py"), encoding="utf-8").read()
m = re.search(r"LISTEN_LOADER = \((.*?)\)\n\n", src, re.S)
if not m: fails.append("LISTEN_LOADER not found in site/build.py")
else:
    ld = m.group(1)
    for bad in ("speechSynthesis", "getVoices", "SpeechSynthesisUtterance"):
        if bad in ld: fails.append("LISTEN_LOADER still falls back to the device voice (%s)" % bad)
    if "!A" not in ld: fails.append("LISTEN_LOADER must stay hidden when the page has no data-audio")
j = re.search(r"def listen_button\(.*?\n(.*?)\n    st = ", src, re.S)
if not j or "if not ag" not in j.group(1) or 'return "", ""' not in j.group(1):
    fails.append("listen_button must return no button and no script when there is no pre-built audio")
# resources can carry a pre-built voice (files res-<slug>) and the hash cache covers voice + render parameters
bsrc = src
if "(guides|resources)" not in bsrc or '"res-"' not in bsrc: fails.append("build.py listen_audio must map /resources/<slug>/ to listen_audio/<lang>/res-<slug>.json")
ts = open(os.path.join(ROOT, "site", "listen_tts.py"), encoding="utf-8").read()
if '"--kind"' not in ts or '"res-" + raw_slug' not in ts: fails.append("listen_tts.py needs --kind resources (res-<slug> file keys)")
if "render_params()" not in ts.split("def text_hash")[1].split("\n\n")[0]: fails.append("text_hash must include render_params() (voice + parameters)")
n = bad = 0
if len(sys.argv) > 1:
    for f in glob.glob(os.path.join(sys.argv[1], "**", "*.html"), recursive=True):
        t = open(f, encoding="utf-8", errors="ignore").read()
        for b in re.findall(r"<button[^>]*data-listen-btn[^>]*>", t):
            n += 1
            if "data-audio=" not in b or "data-timing=" not in b:
                bad += 1
                if bad <= 10: fails.append("Listen button without a pre-built voice: " + os.path.relpath(f, sys.argv[1]))
        if "data-listen-btn" not in t and re.search(r"listen-loader-[0-9a-f]+\.js", t):
            fails.append("listen loader on a page without a Listen button: " + os.path.relpath(f, sys.argv[1]))
if fails:
    print("FAIL check_listen_audio:\n  " + "\n  ".join(fails)); sys.exit(1)
print("check_listen_audio: ok (%d buttons scanned, all with a pre-built voice)" % n if len(sys.argv) > 1 else "check_listen_audio: ok (static)")
