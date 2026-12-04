#!/usr/bin/env python3
"""On-screen text gate for HyperFrames visuals (runs before render; exit 1 on any error).
Usage: python3 hf_scenes/textcheck.py render/long/<slug>.<lang>.json [--dump out.json]
Collects every string that will be drawn (script fields + hf_scenes/visuals overlay) and checks:
  NFC form, stray apostrophes inside words (vi only: the 'sổ'nháp' class of bug; other languages use them), doubled spaces, space before punctuation
  (French spacing allowed), and for vi: every word is a well-formed Vietnamese syllable (one tone mark, on a vowel,
  valid onset/coda) or plain ASCII (code, names, units).
--dump writes all strings for the language review step (prompts/qc-judge.md 'language' criterion: LLM/human judge)."""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import render_long as RL

TONES = {"̀", "́", "̃", "̉", "̣"}
VOW = set("aeiouy")
SKIP = {"_about", "_i", "src", "verify", "tokens", "groups", "code", "sentences", "expect", "v", "color", "icon", "who", "cmd", "out", "arg", "result", "diff", "cwd", "shot"}   # terminal / Claude Code panels: code and tool output, verbatim by design

def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in SKIP: yield from strings(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")

NUCLEI = set("a ă â e ê i o ô ơ u ư y ai ao au ay âu ây eo êu ia iê iu oa oă oe oi ôi ơi ua uâ uê ui uô uơ ưa ưi ươ ưu uy yê iêu yêu oai oay oeo uây uôi ươi ươu uya uyê uyu".split())
MODV = set("ăâêôơư")
SYL = re.compile(r"^(ngh|ng|nh|ch|gh|kh|ph|th|tr|qu|gi|[bcdđghklmnpqrstvx])?([aăâeêioôơuưy]+)(ng|nh|ch|[cmnpt])?$")

def vi_word_ok(w):
    """Well-formed Vietnamese syllable: known onset/nucleus/coda, at most one tone mark, tone on the right vowel
    (both old 'hoà' and new 'hòa' placements accepted for oa/oe/uy)."""
    if w.isascii(): return True
    w = w.lower(); d = unicodedata.normalize("NFD", w)
    tones = [c for c in d if c in TONES]
    if len(tones) > 1: return False
    letters, tpos = [], None
    for c in d:
        if c in TONES:
            if not letters: return False
            tpos = len(letters) - 1
        elif unicodedata.combining(c): letters[-1] = unicodedata.normalize("NFC", letters[-1] + c)
        else: letters.append(c)
    base = "".join(letters); m = SYL.match(base)
    if not m: return False
    on, nu, co = m.group(1) or "", m.group(2), m.group(3) or ""
    if on == "gi" and not nu: nu = "i"
    if nu not in NUCLEI and not (on in ("qu", "gi") and nu in NUCLEI | {""}): return False
    if tpos is None: return True
    k = tpos - len(on)                       # tone index inside the nucleus
    if not 0 <= k < len(nu): return False
    mods = [i for i, c in enumerate(nu) if c in MODV]
    if mods: return k == mods[-1] if nu in ("ươ", "ươi", "ươu", "uơ") else k in mods
    if len(nu) == 1: return True
    if co: return k == len(nu) - 1
    if nu in ("oa", "oe", "uy"): return k in (0, 1)
    if len(nu) == 3: return k == 1
    return k == 0

def check(lang, items):
    errs = []
    for where, s in items:
        if unicodedata.normalize("NFC", s) != s: errs.append((where, s, "not NFC"))
        if lang == "vi" and re.search(r"\w['’`´]\w", s): errs.append((where, s, "apostrophe inside a word"))
        if "  " in s: errs.append((where, s, "double space"))
        if re.search(r"\s[,.]", s) or (lang != "fr" and re.search(r"\w\s[;:!?](\s|$)", s)): errs.append((where, s, "space before punctuation"))
        if lang == "vi":
            for w in ("".join(c for c in w0 if unicodedata.category(c).startswith("L")) for w0 in re.findall(r"[^\W\d_]+", s)):
                if not vi_word_ok(w): errs.append((where, s, f"not a valid Vietnamese syllable: {w!r}"))
    return errs

def main():
    src = sys.argv[1]; S = json.load(open(src)); lang = S["lang"]; items = []
    for i, sc in enumerate(RL.flatten(S)):
        items += [(f"scene{i}{p}", s) for p, s in strings({k: v for k, v in sc.items() if k not in ("say", "beats", "ch", "cn", "nch", "vsay")})]
    items += [("series", S.get("series", "")), ("ep", S.get("ep", ""))]
    ov = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visuals", os.path.basename(src))
    if os.path.exists(ov): items += [(f"visual{p}", s) for p, s in strings(json.load(open(ov)))]
    errs = check(lang, items)
    if "--dump" in sys.argv: json.dump([s for _, s in items], open(sys.argv[sys.argv.index("--dump") + 1], "w"), ensure_ascii=False, indent=0)
    for w, s, m in errs: print(f"TEXT ERROR {w}: {m} -> {s!r}")
    print(f"textcheck {os.path.basename(src)}: {len(items)} strings, {len(errs)} errors")
    sys.exit(1 if errs else 0)

if __name__ == "__main__": main()
