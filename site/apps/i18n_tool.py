#!/usr/bin/env python3
"""i18n helper for site/apps.
  python3 site/apps/i18n_tool.py export          -> lang/_source.en.json (everything a translator needs, EN)
  python3 site/apps/i18n_tool.py check [l ...]   -> validate lang/<l>.json against the source (keys, {placeholders}, list sizes, non-empty)
Bundle shape: {"common": {...}, "compare": {...}, "tools": {slug: {"lang": {...}, "ui": {...}}}}"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
KEEP_EN = {("prompt-injection-checklist", "ui", "sp_good"), ("prompt-injection-checklist", "ui", "sp_weak"), ("prompt-injection-checklist", "ui", "ut_ex"),
           ("tokenizer-visualizer", "ui", "ex1_text"), ("tokenizer-visualizer", "ui", "ex3_text"), ("ai-token-counter", "ui", "pre1_text"), ("ai-token-counter", "ui", "pre3_text")}


def source():
    import compare
    out = {"common": json.load(open(os.path.join(HERE, "i18n", "en.json"), encoding="utf-8")), "compare": compare.S["en"], "tools": {}}
    for t in sorted(os.listdir(os.path.join(HERE, "tools"))):
        p = os.path.join(HERE, "tools", t, "meta.json")
        if os.path.exists(p):
            m = json.load(open(p, encoding="utf-8"))
            out["tools"][t] = {"lang": m["lang"]["en"], "ui": m["ui"]["en"]}
    return out


PH = re.compile(r"\{[a-z0-9_]+\}|\$\{[A-Z_]+\}|%s")


def walk(a, b, path, errs):
    if isinstance(a, dict):
        if not isinstance(b, dict):
            errs.append("%s: not an object" % path); return
        for k in a:
            if k not in b: errs.append("%s.%s: missing" % (path, k))
            else: walk(a[k], b[k], path + "." + k, errs)
        for k in b:
            if k not in a: errs.append("%s.%s: extra key" % (path, k))
    elif isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b):
            errs.append("%s: list size differs" % path); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, "%s[%d]" % (path, i), errs)
    elif isinstance(a, str):
        if not isinstance(b, str) or (a.strip() and not b.strip()):
            errs.append("%s: empty or not a string" % path); return
        if sorted(PH.findall(a)) != sorted(PH.findall(b)):
            errs.append("%s: placeholders differ %s vs %s" % (path, PH.findall(a), PH.findall(b)))


def check(lang):
    src = source(); p = os.path.join(HERE, "lang", lang + ".json")
    try:
        tr = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        return ["%s: %s" % (p, e)]
    import dashboard
    src["tools"] = {t: v for t, v in src["tools"].items() if dashboard.allowed(t, lang)}
    tr = dict(tr, tools={t: v for t, v in tr.get("tools", {}).items() if dashboard.allowed(t, lang)})
    errs = []; walk(src, tr, lang, errs)
    # untranslated: long strings identical to English (except allowed ones)
    same = 0
    for t, v in src["tools"].items():
        for part in ("lang", "ui"):
            for k, s in v[part].items():
                if isinstance(s, str) and len(s) > 25 and (t, part, k) not in KEEP_EN and tr.get("tools", {}).get(t, {}).get(part, {}).get(k) == s: same += 1
    if same > 3: errs.append("%s: %d long strings still identical to English" % (lang, same))
    return errs


if __name__ == "__main__":
    if sys.argv[1:2] == ["export"]:
        json.dump(source(), open(os.path.join(HERE, "lang", "_source.en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote lang/_source.en.json")
    else:
        langs = sys.argv[2:] or sorted(f[:-5] for f in os.listdir(os.path.join(HERE, "lang")) if not f.startswith("_") and f.endswith(".json"))
        bad = 0
        for l in langs:
            e = check(l); bad += len(e)
            print("%s: %s" % (l, "ok" if not e else "%d problems" % len(e)))
            for x in e[:15]: print("  " + x)
        sys.exit(1 if bad else 0)
