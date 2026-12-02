#!/usr/bin/env python3
"""Mechanical content-standard lint (docs/CONTENT-STANDARD.md). Usage: check_content.py [--strict]
Checks per EN article: 'Go deeper' section, >=1 external source link, verified/updated date, worked example (code/table/example heading),
AI-filler phrases; plus suspicious duplicate paragraphs across articles of the same language. Default = report only (exit 0);
--strict exits 1 on any finding. Writes a summary table to $GITHUB_STEP_SUMMARY when set."""
import glob, hashlib, os, re, sys, collections
STRICT = "--strict" in sys.argv
FILLER = ["in today's fast-paced", "in the ever-evolving", "ever-changing landscape", "game-changer", "game changer", "unlock the power", "delve into", "dive into the world",
          "revolutionize", "in conclusion,", "it's important to note that", "it is important to note that", "navigating the", "tapestry", "look no further", "take it to the next level",
          "cutting-edge", "seamlessly", "in the realm of", "harness the power", "unleash"]
findings = collections.defaultdict(list); arts = {}
for p in sorted(glob.glob("site/content/*/articles/*.md")):
    lang = p.split("/")[2]; txt = open(p, encoding="utf-8").read()
    fm, _, body = txt.partition("\n---\n") if txt.startswith("---") else ("", "", txt)
    arts[p] = (lang, fm, body)
    if lang != "en": continue
    low = body.lower(); f = findings[p]
    if not re.search(r"^#{2,3}\s.*(go deeper|under the hood|for experts|expert|advanced|internals)", body, re.I | re.M): f.append("no 'Go deeper' / expert section")
    ext = re.findall(r"\]\((https?://[^)\s]+)\)", body)
    if not ext: f.append("no external/official source link")
    if not re.search(r"(verified|last updated|checked on|updated:|verified:)", txt, re.I) and not re.search(r"^(updated|verified|lastmod):", fm, re.M): f.append("no 'last verified/updated' date")
    if not ("```" in body or re.search(r"^\|[\s:-]+\|", body, re.M) or re.search(r"^#{2,3}\s.*(example|template|checklist|step)", body, re.I | re.M)): f.append("no worked example/code/table/checklist")
    hit = [x for x in FILLER if x in low]
    if hit: f.append("AI-filler phrases: " + ", ".join(hit[:4]))
    if len(body.split()) < 600: f.append("short (%d words)" % len(body.split()))
seen = {}; dups = []
for p, (lang, fm, body) in arts.items():
    for para in re.split(r"\n\s*\n", body):
        n = re.sub(r"\W+", " ", para.lower()).strip()
        if len(n) < 200: continue
        h = hashlib.md5((lang + n).encode()).hexdigest()
        if h in seen and seen[h] != p: dups.append((seen[h], p, n[:60]))
        seen.setdefault(h, p)
n_art = sum(1 for v in arts.values() if v[0] == "en"); bad = {p: f for p, f in findings.items() if f}
agg = collections.Counter(x.split(" (")[0].split(":")[0] for f in bad.values() for x in f)
lines = ["content-lint: EN articles=%d with findings=%d duplicate-paragraph pairs=%d" % (n_art, len(bad), len(dups))] + ["  %4d  %s" % (c, k) for k, c in agg.most_common()]
for p, f in sorted(bad.items())[:40]: lines.append("  %s: %s" % (os.path.basename(p), "; ".join(f)))
for a, b, s in dups[:20]: lines.append("  DUP %s == %s  '%s...'" % (os.path.basename(a), os.path.basename(b), s))
out = "\n".join(lines); print(out)
if os.environ.get("GITHUB_STEP_SUMMARY"): open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("```\n" + out + "\n```\n")
sys.exit(1 if STRICT and (bad or dups) else 0)
