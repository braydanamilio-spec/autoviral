#!/usr/bin/env python3
"""Lighthouse assertions that follow the noindex policy (docs/SEO-POLICY.md) instead of a hand-kept URL list.

Apps and resources outside CORE_LANGS (site/build.py) are `noindex,follow` on purpose, so Lighthouse's `is-crawlable` audit cannot pass there and
drags the SEO category to 0.69. For exactly those URLs the SEO category is replaced by every other SEO audit at full score; everything else
(all other categories, and SEO + is-crawlable on every indexable URL, en/vi included) keeps the original gate.
  lh_policy.py BASE_RC > rc.json     lh_policy.py --check      (self-test, run by ci-fast)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# tap-targets is gone in Lighthouse 12 (auditRan failure if asserted); the rest are the SEO category's current audits
OTHER_SEO = ["document-title", "meta-description", "http-status-code", "link-text", "crawlable-anchors", "robots-txt", "image-alt", "hreflang", "canonical", "font-size", "viewport", "html-has-lang", "html-lang-valid"]


def core_langs():
    m = re.search(r"^CORE_LANGS\s*=\s*\(([^)]*)\)", open(os.path.join(ROOT, "site", "build.py"), encoding="utf-8").read(), re.M)
    return re.findall(r"[\"'](\w+)[\"']", m.group(1))


def kept():
    f = os.path.join(ROOT, "config", "seo_keep_indexed.txt")
    return [l.strip() for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")] if os.path.exists(f) else []


def noindex_pattern():
    """URLs the build marks noindex: /<lang>/apps|resources/ for a non-core language, minus config/seo_keep_indexed.txt. en has no prefix and is core."""
    prefixed = [l for l in core_langs() if l != "en"]
    keep = "".join("(?!https://aistepguide\\.com%s$)" % re.escape(p).replace("/", "\\/") for p in kept())
    return "^%s(?!https://aistepguide\\.com/(?:%s)/)https://aistepguide\\.com/[a-z]{2}/(?:apps|resources)(?:/|$)" % (keep, "|".join(prefixed))


def build(base):
    a = dict(base["ci"]["assert"]["assertions"])
    if "assertMatrix" in base["ci"]["assert"]: raise SystemExit("base config already has assertMatrix")
    noindex = {k: v for k, v in a.items() if k != "categories:seo"}
    noindex.update({i: ["error", {"minScore": 1}] for i in OTHER_SEO})   # LHCI keys audit assertions by the bare audit id; "audits:x" is read as an audit named "audits" -> auditRan failures
    indexable = dict(a); indexable["is-crawlable"] = ["error", {"minScore": 1}]
    out = json.loads(json.dumps(base)); out["ci"]["assert"] = {"assertMatrix": [{"matchingUrlPattern": noindex_pattern(), "assertions": noindex}, {"matchingUrlPattern": "^(?!" + noindex_pattern()[1:] + ").*", "assertions": indexable}]}
    return out


def check():
    pat = re.compile(noindex_pattern())   # python re == js for these constructs
    bad = []
    for u in ["https://aistepguide.com/", "https://aistepguide.com/apps/", "https://aistepguide.com/apps/ai-token-counter/", "https://aistepguide.com/resources/claude-code-cheat-sheet/", "https://aistepguide.com/vi/apps/", "https://aistepguide.com/vi/apps/qr-code/", "https://aistepguide.com/vi/resources/cheat-sheet-claude-code/", "https://aistepguide.com/ar/", "https://aistepguide.com/ar/guides/wukala-al-dhaka-al-istinai/", "https://aistepguide.com/vi/guides/ai-agent-la-gi/"]:
        if pat.search(u): bad.append("must stay crawlable (gate applies): " + u)
    for u in ["https://aistepguide.com/ar/apps/", "https://aistepguide.com/ar/apps/pdf-toolkit/", "https://aistepguide.com/ar/resources/waraqat-ghish-claude-code/", "https://aistepguide.com/hi/apps/x/"]:
        if kept() and any(u.endswith(k) for k in kept()): continue
        if not pat.search(u): bad.append("noindex by policy but not matched: " + u)
    if "en" not in core_langs() or "vi" not in core_langs(): bad.append("CORE_LANGS lost en/vi")
    for rc in ("lighthouserc.live.json", "lighthouserc.live.mobile.json"):
        o = build(json.load(open(os.path.join(ROOT, "tests", rc)))); m = o["ci"]["assert"]["assertMatrix"]
        if "categories:seo" in m[0]["assertions"] or "is-crawlable" in m[0]["assertions"]: bad.append(rc + ": noindex entry must drop only the SEO category")
        if "categories:seo" not in m[1]["assertions"] or "is-crawlable" not in m[1]["assertions"]: bad.append(rc + ": indexable entry lost the SEO gate")
        if set(m[0]["assertions"]) - {"categories:seo"} < set(json.load(open(os.path.join(ROOT, "tests", rc)))["ci"]["assert"]["assertions"]) - {"categories:seo"}: bad.append(rc + ": other categories dropped")
    for rc in ("lighthouserc.live.json", "lighthouserc.live.mobile.json"):   # every assertion key must be categories:<id> or a bare audit id
        for e in build(json.load(open(os.path.join(ROOT, "tests", rc))))["ci"]["assert"]["assertMatrix"]:
            for k in e["assertions"]:
                if ":" in k and not k.startswith("categories:"): bad.append(rc + ": invalid assertion key " + k)
    print("\n".join("FAIL " + b for b in bad) or "lh_policy: ok"); return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]: sys.exit(check())
    json.dump(build(json.load(open(sys.argv[1]))), sys.stdout, indent=1)
