#!/usr/bin/env python3
"""PRE-render QC gate (docs/QC-GATES.md). Scores a script JSON 0-100 with a transparent rubric. Stdlib only, no network.
  python3 scripts/qc_pre.py render/long/<slug>.<lang>.json [more.json ...] [--judge judge.json] [--json out.json] [--threshold 92]
Exit 0 = pass (score >= threshold and no critical fail), 1 = qc_failed (fix list printed), 2 = usage error.
Optional script fields (see docs/QC-GATES.md): format, value_types[], sources[{url,verified,claim}], disclosure, scene.src / scene.layer."""
import json, os, re, sys, glob, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "pipeline"))
sys.path.insert(0, os.path.join(REPO, "render"))
import langs
import qc_standards as STD
STDS = STD.load()
try:
    import common as C
except Exception:                                    # keep the gate runnable even without pipeline/
    class C:                                         # minimal stand-in
        LANGS = ["en", "vi", "pt-BR", "de", "fr"]
        @staticmethod
        def fold(s):
            s = unicodedata.normalize("NFKD", (s or "").lower())
            return "".join(c for c in s if not unicodedata.combining(c)).replace("đ", "d")
        @staticmethod
        def words(s): return re.findall(r"[^\W_]+", C.fold(s))
try:
    import gates as G                                # reuse banned/filler/format lists and variety constants from the news pipeline
    BANNED, FILLER, FORMATS = G.BANNED, G.FILLER, G.FORMATS
    SKELETON_MAX, FORMAT_COOLDOWN, HIST_N = G.SKELETON_MAX, G.FORMAT_COOLDOWN, G.HIST_N
    CLICKBAIT = G.G["clickbait"]; STOP = G.G["stopwords"]
except Exception:
    BANNED = {"en": ["guaranteed returns", "financial advice", "miracle", "make money fast"]}
    FILLER = ["in today's fast-paced", "game-changer", "delve into", "unlock the power", "in conclusion,"]
    FORMATS = ["case_study", "comparison", "teardown", "troubleshooting", "myth_vs_fact", "benchmark", "qa", "mini_project", "decision_tree", "mistakes", "glossary", "explainer"]
    SKELETON_MAX, FORMAT_COOLDOWN, HIST_N = 2, 3, 10
    CLICKBAIT = {"en": []}; STOP = {}

WEIGHTS = {"new_value": 13, "depth": 10, "sources": 14, "hook": 10, "structure": 9, "variety": 8, "language": 7, "scene_purpose": 9, "compliance": 6, "spelling": 8, "visual_facts": 6}
assert sum(WEIGHTS.values()) == 100
THRESHOLD = 92
HARD_SCENE_WORDS = os.environ.get("QC_HARD_SCENE_WORDS") == "1"   # off until the scripts are rewritten to the shorter scenes (scripts/qc_data/standards.json): then a >25-word scene fails
SCENE_WORDS_HARD = STDS["long"]["scene_words_max"]
PROTECTED = False   # set by main(): the script is already voiced / in review, so it keeps the old rules
WPM = STDS["wpm"]   # spoken words/min for duration estimates (scripts/qc_data/standards.json; tempo 1.15 already in voice chain)
LONG_TEMPLATES = {"title", "stat", "flow", "points", "compare", "meter", "quote"}
STOCK_KEYS = {"stock", "bg_video", "broll", "b_roll", "pexels", "pixabay", "video_url", "keyword_video"}
DEEP_RE = re.compile(r"(?i)(go deeper|deep dive|under the hood|expert|inside|internals|bên trong|chuyên sâu|nâng cao|por dentro|aprofund|expert|tiefer|innen|en profondeur|dans les coulisses|coulisses|profundiza|por dentro|lebih dalam|अंदर से|गहराई|深掘り|仕組みの中)")
RECAP_RE = re.compile(r"(?i)(recap|summary|next|do this|try|checklist|tóm lại|tóm tắt|mẹo|làm ngay|hãy thử|resumo|próximo|dica|fazer|fazit|nächste|tipp|jetzt|résumé|prochaine|astuce|conseil|resumen|siguiente|prueba|consejo|haz|ringkasan|berikutnya|coba|tips|सार|अगला|आज़मा|करें|まとめ|次回|試し|実践)")
ACTION_RE = re.compile(r"(?i)(do this|try|next step|test it|làm ngay|việc làm|hãy thử|thử ngay|faça|teste|experimente|jetzt|probier|teste das|à faire|essayez|testez|hazlo|pruébalo|prueba|haz esto|coba|lakukan|आज़माएँ|आज़माइए|करके देखें|अभी करें|試して|やってみ|実践)")
STOPW = set("và của là một cho với khi thì có không the and for with this that you your vậy mình bạn nó".split())
DISCLOSE_RE = re.compile(r"(?i)(ai[- ]generated|synthetic|ai voice|ai-voice|giọng (đọc )?ai|giọng nói (do )?ai|voz (gerada|sintética)|ia\b.{0,30}voz|ki-stimme|synthetische|voix (de synthèse|générée|ia)|voz de ia)")
HOOK_PATTERNS = [r"[?？]", r"\d", r"(?i)(nunca|nadie|pero|error|tidak pernah|bukan|tetapi|salah|नहीं|लेकिन|गलत|ではありません|しかし|実は|間違い)", r"(?i)\b(never|nobody|stop|wrong|myth|but|actually|không phải|chưa bao giờ|đừng|nhưng|nunca|ninguém|mas|errado|nie|niemand|aber|falsch|jamais|personne|mais|faux)\b"]
SOURCE_HOSTS_PREF = re.compile(r"(?i)(docs?\.|developer\.|github\.com|arxiv\.org|openai\.com|anthropic\.com|google|microsoft|aws\.amazon|learn\.|\.gov|\.edu|ietf\.org|w3\.org|huggingface\.co)")


# ---- spelling / glyph checks (owner rule: "đúng ngữ pháp chính tả")
VI_ONSET = r"(?:ngh|ng|nh|ch|gh|gi|kh|ph|qu|th|tr|b|c|d|đ|g|h|k|l|m|n|p|r|s|t|v|x)?"
VI_RHYME = r"(?:o|u)?(?:iê|yê|ia|ya|uô|ua|ươ|ưa|oo|a|ă|â|e|ê|i|o|ô|ơ|u|ư|y)(?:ch|nh|ng|c|m|n|p|t|i|y|o|u)?"
VI_SYL = re.compile("^" + VI_ONSET + VI_RHYME + "$")
TONES = {"\u0300", "\u0301", "\u0303", "\u0309", "\u0323"}               # huyền sắc ngã hỏi nặng
STRAY = re.compile(r"[^\W\d_]['’`´][^\W\d_]")                            # letter'letter: stray glyph (e.g. sổ'nháp)
# Third-party brands: REAL logos (owner decision 2026-12-03 evening, CLAUDE.md): Simple Icons CC0 SVGs in render/assets/logos, each listed in
# registry.json with a source; official name spelling everywhere.
OFFICIAL_NAMES = ["ChatGPT", "GPT-4o mini", "GPT-4o", "GPT-4.1", "GPT-5", "OpenAI", "Claude Opus 4", "Claude Sonnet 4", "Claude Haiku", "Claude", "Anthropic",
                  "Gemini 2.5 Pro", "Gemini 2.5 Flash", "Gemini", "Google", "DeepSeek", "Llama", "Meta AI", "Mistral", "Grok", "xAI", "Perplexity",
                  "Midjourney", "Notion", "Canva", "GitHub Copilot", "Microsoft Copilot", "Copilot", "GitHub", "YouTube", "Hugging Face", "Cursor", "Microsoft"]
AMBIG_NAMES = {"Claude", "Gemini", "Llama", "Mistral", "Notion", "Cursor", "Canva", "Grok", "Perplexity", "Copilot"}   # also ordinary words: lowercase is not flagged
BRAND_KEYS = ["chatgpt", "openai", "gpt", "claude", "anthropic", "gemini", "google", "deepseek", "llama", "meta", "mistral", "grok", "xai", "perplexity",
              "midjourney", "notion", "canva", "copilot", "github", "microsoft", "youtube", "huggingface", "hugging-face", "cursor"]
LOGO_SCAN = [os.path.join(REPO, "assets"), os.path.join(REPO, "render")]
IMG_EXT = (".svg", ".png", ".webp", ".jpg", ".jpeg", ".gif", ".ico")


def name_rx(n):
    parts = re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+(?:\.\d+)?[a-z]?", n)          # camel-case split: ChatGPT -> Chat|GPT, so "Chat GPT" is caught
    return re.compile(r"(?i)(?<![\w-])" + r"[\s\-_.]*".join(re.escape(p) for p in parts) + r"(?![\w-]*\w)")


def brand_name_errors(text):
    """Product names not written in their official spelling (ALL CAPS of the official form is fine on title cards)."""
    out, taken = [], []
    for n in OFFICIAL_NAMES:                                      # longest/specific names first, as listed
        for m in name_rx(n).finditer(text):
            if any(a <= m.start() < b for a, b in taken): continue
            taken.append((m.start(), m.end())); got = m.group(0)
            if got in (n, n.upper()) or (n in AMBIG_NAMES and got.islower()): continue
            out.append((m.start(), got, n))
    return [(g, n) for _p, g, n in sorted(out)]


UI_KINDS = ("terminal", "claudecode")      # code / CLI panels: commands are not prose (no unknown-word or brand-case checks), Vietnamese in them still spell-checked
LOGO_DIR = os.path.join(REPO, "render", "assets", "logos")


def registered_logos():
    """{file: source} for the logo files listed in render/assets/logos/registry.json."""
    try: B = json.load(open(os.path.join(LOGO_DIR, "registry.json"), encoding="utf-8")).get("brands", {})
    except (OSError, ValueError): return {}
    return {b["file"]: b.get("source", "") for b in (B.values() if isinstance(B, dict) else B) if isinstance(b, dict) and b.get("file")}


def unregistered_logos():
    """Brand logo files that are NOT in render/assets/logos with a registry.json entry carrying a source."""
    reg = registered_logos()
    return [f for f in logo_files() if not (os.path.dirname(os.path.join(REPO, f)) == LOGO_DIR and reg.get(os.path.basename(f), "").strip())]


def logo_files():
    """Image files under assets/ and render/ whose name contains a third-party brand key."""
    hits = []
    for base in LOGO_SCAN:
        for d, dirs, files in os.walk(base):
            dirs[:] = [x for x in dirs if x not in ("node_modules", "out", "output", ".cache", "__pycache__", "shots")]
            for f in files:
                low = f.lower()
                if low.endswith(IMG_EXT) and any(k in re.sub(r"[^a-z0-9-]", "", low) for k in BRAND_KEYS): hits.append(os.path.relpath(os.path.join(d, f), REPO))
    return hits


def vi_syllable_ok(tok):
    """True if tok (one syllable) is a well-formed Vietnamese syllable: valid onset + rhyme, at most one tone mark,
    and stop endings (-c -ch -p -t) only with sắc or nặng."""
    d = unicodedata.normalize("NFD", tok.lower())
    tones = [c for c in d if c in TONES]
    if len(tones) > 1: return False
    base = unicodedata.normalize("NFC", "".join(c for c in d if c not in TONES))
    if not VI_SYL.match(base): return False
    if tones and re.search(r"(c|ch|p|t)$", base) and tones[0] not in ("\u0301", "\u0323"): return False
    return True


def vi_allow():
    p = os.path.join(HERE, "qc_data", "vi_allow.txt")
    try: return {w.lower() for line in open(p, encoding="utf-8") if not line.startswith("#") for w in line.split()}
    except OSError: return set()


def spelling_issues(text, lang, allow=None):
    """Deterministic spelling/typography problems. Returns (critical[], soft[]) lists of (kind, token)."""
    crit, soft = [], []
    for m in STRAY.finditer(text):
        ctx = text[max(0, m.start() - 6):m.end() + 6]
        if lang in ("en", "fr", "pt-BR", "de") and re.search(r"(?i)[a-z]['’](s|t|re|ve|ll|d|m|l|d|qu|j|n|c|s)\b|\b(l|d|j|n|qu|s|c|m|t)['’]", ctx): continue
        crit.append(("stray glyph", ctx.strip()))
    for m in re.finditer(r"(?i)(?<![\wऀ-ॿ])([\wऀ-ॣॱ-ॿ]+)\s+\1(?![\wऀ-ॿ])", text):
        if not m.group(1).isdigit(): soft.append(("doubled word", m.group(0)))
    for m in re.finditer(r"\S\s+[,.;:!?](?!\d)", text):
        if lang != "fr": soft.append(("space before punctuation", m.group(0)))
    if re.search(r"  +", text): soft.append(("double space", re.search(r"\S*  +\S*", text).group(0)))
    for o, c_ in ("()", "[]", "“”", "«»"):
        if text.count(o) != text.count(c_): soft.append(("unbalanced", o + c_))
    if lang == "vi":
        allow = allow if allow is not None else vi_allow()
        for tok in re.findall(r"[^\W\d_]+", text):
            if tok.lower() in allow or (tok.isupper() and len(tok) <= 5 and tok.isascii()): continue
            if vi_syllable_ok(tok): continue
            (crit if not tok.isascii() else soft).append(("not a Vietnamese syllable" if not tok.isascii() else "unknown word (add to scripts/qc_data/vi_allow.txt if correct)", tok))
    return crit, soft


def lin_(v, good, bad): return 1.0 if v <= good else 0.0 if v >= bad else 1 - (v - good) / float(bad - good)

def is_protected(path):
    """A script that is already voiced or in review keeps the rules it was made under (a stricter rule must not strand it)."""
    try:
        cid = os.path.basename(path)[:-5]
        for it in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline/data/review/videos.json"), encoding="utf-8"))["items"]:
            if it.get("id") == cid: return it.get("stage") in ("final_review", "approved") or bool(it.get("voiced_sha"))
    except Exception: pass
    return False

def sent_split(t): return [x for x in re.split(langs.SENT_SPLIT, (t or "").strip()) if x]
def nwords(t): return len(langs.split(t)) if langs.has_cjk(t) else len(re.findall(langs.WORD, t or ""))
# languages added after pipeline/common.py (that list also drives the news pipeline, so they are kept here)
EXTRA_STOP = {"es": "de la que el en y a los del se las por un para con no una su al lo como más pero", "id": "yang dan di itu dengan untuk tidak ini dari dalam akan pada juga saya ke bisa ada kita anda atau"}
SCRIPT_RE = {"hi": r"[\u0900-\u097f]", "ja": r"[\u3040-\u30ff\u4e00-\u9fff]"}
DISCLOSE_MORE = r"(?i)(suara (buatan )?(ai|mesin)|dibuat (oleh )?ai|आवाज़.{0,30}(ai|मशीन)|(ai|मशीन).{0,30}आवाज़|(ai|機械).{0,15}(音声|ナレーション|生成)|(音声|ナレーション).{0,15}(ai|機械))"


EN_ONLY = {"the", "you", "your", "with", "this", "that", "what", "how", "and", "are"}
VI_LETTERS = re.compile("[\u0103\u01a1\u01b0\u0111\u1ea1-\u1ef9]", re.I)


def foreign_sentence(s, lang):
    """A whole English phrase in a non-English script, or a Vietnamese one in a non-Vietnamese script (single quoted terms pass)."""
    words = re.findall(r"[^\W\d_]+", s.lower())
    if lang != "en" and len(EN_ONLY.intersection(words)) >= 3: return True
    return lang != "vi" and sum(1 for w in words if VI_LETTERS.search(w)) >= 4


def match_tokens(t):
    """Content tokens for "does the picture show what is said": 5-letter stems; character pairs for Japanese (no spaces)."""
    t = (t or "").lower()
    if langs.has_cjk(t):
        runs = re.findall(r"[\u3040-\u30ff\u4e00-\u9fff]+|[a-z0-9]+", t)
        return {r[i:i + 2] for r in runs if not r.isascii() for i in range(len(r) - 1)} | {r for r in runs if r.isascii() and (len(r) > 2 or r.isdigit())}
    return {w[:5] for w in re.findall(langs.WORD, t) if (len(w) > 2 or w.isdigit()) and w not in STOPW}


def _merge(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return dict(a, **{k: _merge(a[k], v) if k in a else v for k, v in b.items()})
    return b


def load(path):
    S = json.load(open(path, encoding="utf-8"))
    if S.get("base"):                                # translation file: check what is rendered, incl. text inherited from the base (same merge as render.load_script)
        B = json.load(open(os.path.join(os.path.dirname(path), S["base"]), encoding="utf-8"))
        scenes = [_merge(bs, S["scenes"][i] if i < len(S.get("scenes", [])) else {}) for i, bs in enumerate(B["scenes"])]
        S = dict(B, **{k: v for k, v in S.items() if k not in ("scenes", "base")}); S["scenes"] = scenes
    if "chapters" in S:                              # long-form
        kind, chaps = "long", S["chapters"]
        scenes = [dict(sc, _ch=i, _chtitle=ch.get("title", ""), _intro=bool(ch.get("intro"))) for i, ch in enumerate(chaps) for sc in ch.get("scenes", [])]
    else:                                            # short
        kind, scenes = "short", [dict(sc, _ch=0, _chtitle="", _intro=(i == 0)) for i, sc in enumerate(S.get("scenes", []))]
        chaps = [{"title": "", "scenes": S.get("scenes", [])}]
    return S, kind, chaps, scenes


PANEL_KEYS = ("term", "cc", "editor")       # uikit long scenes: v=terminal -> term{}, v=claudecode -> cc{}; Shorts: visual{kind: terminal|claudecode|editor}
ID_KEYS = ("brands", "shot")                 # logo / screenshot ids, not on-screen text


def panels(sc):
    """Terminal / Claude Code / editor panel dicts of a scene (their text is code or UI, not prose)."""
    v = sc.get("visual"); out = [sc[k] for k in PANEL_KEYS if isinstance(sc.get(k), dict)]
    if isinstance(v, dict) and v.get("kind") in UI_KINDS + ("editor",): out.append(v)
    return out


def ui_text(sc):
    """Text inside the scene's panels: checked only for real misspellings (non-ASCII syllables), never as prose / numbers needing a source."""
    out = []
    def walk(x):
        if isinstance(x, str): out.append(x)
        elif isinstance(x, list): [walk(y) for y in x]
        elif isinstance(x, dict): [walk(y) for k, y in x.items() if not k.startswith("_") and k != "kind"]
    skip = {"term": "lines", "cc": "events"}          # verbatim commands / tool output (same skip as hf_scenes/textcheck.py); titles and cc.prompt are still checked
    walk([{k: x for k, x in sc[key].items() if k != skip[key]} if key in skip else sc[key] for key in PANEL_KEYS if isinstance(sc.get(key), dict)])
    walk([p for p in panels(sc) if p is sc.get("visual")]); return " ".join(out)


def tkey(sc):
    """Scene template id for variety checks: long scenes have v; Shorts scenes carry visual.kind or a key-shaped visual (one painter, many kinds)."""
    if sc.get("v"): return sc["v"]
    v = sc.get("visual")
    return (v.get("kind") or "+".join(sorted(k for k in v if not k.startswith("_")))) if isinstance(v, dict) else None


def ui_code(sc):
    """True if the scene shows a terminal / Claude Code / editor panel with a real command, prompt or tool call (runnable_code evidence)."""
    return any(p.get("prompt") or any(isinstance(l, dict) and l.get("cmd") for l in p.get("lines") or []) or any(isinstance(e, dict) and e.get("tool") for e in p.get("events") or [])
               for p in panels(sc))


def visible_text(sc):
    out = []
    v = sc.get("visual")
    drop = set(PANEL_KEYS + ID_KEYS) | ({"visual"} if isinstance(v, dict) and v.get("kind") in UI_KINDS + ("editor", "logos") else set())   # panels: ui_text(); ids are not text
    sc = {k: x for k, x in sc.items() if k not in drop}
    def walk(v):
        if isinstance(v, str): out.append(v)
        elif isinstance(v, list): [walk(x) for x in v]
        elif isinstance(v, dict): [walk(x) for k, x in v.items() if not k.startswith("_") and k not in ("say", "src", "layer", "beats", "color", "logo", "icon", "y_min", "axis")]
    walk({k: v for k, v in sc.items() if k not in ("v", "say")}); return " ".join(out)


REVEAL_EVERY, THIN_SECONDS, DOMINANT = 3.0, 12.0, 0.4


def pace_notes(scenes, lang):
    """Advice only (never scored): predict before rendering where a scene holds still or looks thin.
    A scene needs roughly one new thing on screen every REVEAL_EVERY s; the renderer's camera steps only paper over the rest."""
    notes, kinds = [], [sc.get("v") for sc in scenes]
    for i, sc in enumerate(scenes):
        sec = nwords(str(sc.get("say", ""))) / WPM.get(lang, 150) * 60
        things = 1 + sum(len(sc[k]) for k in ("items", "nodes", "lines", "chips", "beats") if isinstance(sc.get(k), list))
        things += sum(len(sc[k].get("items", [])) for k in ("left", "right") if isinstance(sc.get(k), dict))
        things += len((sc.get("viz") or {}).get("items", []))
        if sec > THIN_SECONDS and things <= 2 and sc.get("v") in ("quote", "stat", "meter", "title"):
            notes.append("scene %d (%s): ~%.0f s of narration over a thin card: add items / beats / a diagram, or split" % (i, sc.get("v"), sec))
        elif sec > REVEAL_EVERY * (things + 2):
            notes.append("scene %d (%s): ~%.0f s with %d things to reveal: picture will hold still" % (i, sc.get("v"), sec, things))
    for k in sorted(set(kinds), key=str):
        if len(kinds) >= 10 and kinds.count(k) > DOMINANT * len(kinds):
            notes.append("one card type dominates: %s is %d of %d scenes" % (k, kinds.count(k), len(kinds)))
    return notes


class Crit:
    """One rubric criterion = list of (name, weight, fraction 0-1, note). Critical fails are collected separately."""
    def __init__(s, key): s.key, s.checks = key, []
    def add(s, name, w, frac, note=""): s.checks.append((name, w, max(0.0, min(1.0, frac)), note))
    def score(s):
        tw = sum(w for _, w, _, _ in s.checks) or 1
        return WEIGHTS[s.key] * sum(w * f for _, w, f, _ in s.checks) / tw


def history(lang, slug, base=None):
    """Last HIST_N other scripts in the same language (render/long/*.<lang>.json), newest mtime first -> variety baseline."""
    rows = []
    for p in glob.glob(os.path.join(base or os.path.join(REPO, "render", "long"), "*.%s.json" % lang)):
        if os.path.basename(p).startswith(slug + "."): continue
        try: S, kind, _c, sc = load(p)
        except Exception: continue
        rows.append((os.path.getmtime(p), p, S, sc))
    rows.sort(reverse=True)
    return [{"p": p, "title": S.get("title", ""), "format": S.get("format", ""), "first": sent_split((sc[0].get("say") if sc else ""))[:1] and sent_split(sc[0].get("say"))[0] or "",
             "skeleton": [tkey(s) for s in sc]} for _m, p, S, sc in rows[:HIST_N]]


def evaluate(path, hist_base=None, judge=None):
    S, kind, chaps, scenes = load(path)
    lang = S.get("lang", "en"); slug = os.path.basename(path).split(".")[0]
    global PROTECTED
    PROTECTED = is_protected(path)
    says = [sc.get("say", "") for sc in scenes]
    allsay = " ".join(says)
    nw = nwords(allsay); est_min = nw / WPM.get(lang, 150) / 1.0
    crit, critical, fixes = {}, [], []
    def C_(k): crit[k] = Crit(k); return crit[k]
    def fix(c, msg): fixes.append("[%s] %s" % (c, msg))

    # ---- new value (15)
    c = C_("new_value")
    vt = [v for v in S.get("value_types", []) if isinstance(v, str)]
    c.add("declared value types >=2", 5, len(set(vt)) / 2, "%d declared" % len(set(vt)))
    if len(set(vt)) < 2: fix("new_value", "add top-level value_types (>=2 of: analysis, own_benchmark, runnable_code, decision_framework, pitfalls, calculation, comparison_table, checklist) and make scenes actually show them")
    tpl = [sc.get("v") for sc in scenes]
    ev = {"comparison_table": "compare" in tpl, "calculation": "meter" in tpl or any(re.search(r"\d", str(sc.get("value", ""))) for sc in scenes if sc.get("v") == "stat"),
          "decision_framework": "compare" in tpl or "flow" in tpl, "runnable_code": any(ui_code(sc) or re.search(r"(?m)^\s*[$>]|```", visible_text(sc)) for sc in scenes),
          "pitfalls": bool(re.search(r"(?i)(pitfall|mistake|trap|wrong|sai lầm|lỗi|bẫy|armadilha|erro|fehler|falle|erreur|piège|trampa|fallo|kesalahan|jebakan|keliru|गलती|गलत|जाल|間違い|失敗|落とし穴|ミス)", allsay)), "checklist": "points" in tpl}
    backed = [t for t in vt if ev.get(t, t in ("analysis", "own_benchmark"))]
    c.add("declared types are visible in scenes", 6, (len(backed) / max(1, len(vt))) if vt else 0, "backed: %s" % backed)
    c.add("own evidence (benchmark/code/real numbers)", 4, 1 if ({"own_benchmark", "runnable_code", "calculation"} & set(vt) and any(ev.get(t) for t in ("runnable_code", "calculation"))) else 0)
    if not ({"own_benchmark", "runnable_code", "calculation"} & set(vt)): fix("new_value", "no own measurement/code/calculation scene: add a tested example or a calculation with stated assumptions")

    # ---- depth layers (12)
    c = C_("depth")
    has_plain = bool(chaps) and (chaps[0].get("intro") or kind == "short")
    deep = [i for i, sc in enumerate(scenes) if sc.get("layer") == "expert" or DEEP_RE.search(sc["_chtitle"])]
    c.add("plain-language opening", 3, 1 if has_plain else 0)
    c.add("marked expert layer (chapter title or scene.layer=expert)", 6, min(1, len(deep) / 3.0), "%d expert scenes" % len(deep))
    if not deep: fix("depth", "no marked expert layer: add a chapter titled 'Go deeper' (or scene layer:'expert') with internals, limits, numbers, cost/security notes")
    late = bool(deep) and min(deep) >= len(scenes) * 0.35
    c.add("expert layer comes after the plain explanation", 3, 1 if late else 0)

    # ---- sources (15)
    c = C_("sources")
    src = [x for x in S.get("sources", []) if isinstance(x, dict)]
    good = [x for x in src if str(x.get("url", "")).startswith("https://") and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(x.get("verified", "")))]
    pref = [x for x in good if SOURCE_HOSTS_PREF.search(x["url"])]
    c.add(">=3 sources with https URL + verified date", 7, len(good) / 3.0, "%d valid of %d" % (len(good), len(src)))
    c.add("primary/official sources", 3, min(1, len(pref) / 2.0))
    numeric = [sc for sc in scenes if sc.get("v") in ("stat", "meter") or re.search(r"\d", visible_text(sc))]
    numeric_src = [sc for sc in numeric if sc.get("src") is not None or sc.get("claim_id") is not None]
    c.add("every number-bearing scene cites a source (scene.src)", 5, (len(numeric_src) / len(numeric)) if numeric else 1, "%d/%d" % (len(numeric_src), len(numeric)))
    if not good:
        critical.append("no verifiable sources (CONTENT-STANDARD §1.3: zero on Verifiable blocks publishing)")
        fix("sources", "add top-level sources[] = {url (https, official docs first), verified:'YYYY-MM-DD', claim} and scene.src on each stat/meter/number scene")
    elif len(good) < 3: fix("sources", "need >=3 independent sources")
    if numeric and len(numeric_src) < len(numeric): fix("sources", "scenes with numbers but no src: %s" % [scenes.index(s) for s in numeric if s not in numeric_src][:12])

    # ---- hook (12)
    c = C_("hook")
    first = sent_split(says[0])[0] if says and says[0] else ""
    # first 3 s of spoken audio ~ words/3s
    w3 = WPM.get(lang, 150) / 60 * 3
    hits = sum(1 for p in HOOK_PATTERNS if re.search(p, " ".join(sent_split(says[0])[:2]) if says else ""))
    c.add("first sentence lands within ~3 s (<= %.0f words)" % (w3 * 1.5), 4, 1 if 0 < nwords(first) <= w3 * 1.5 else max(0, 1 - (nwords(first) - w3 * 1.5) / 15), "%d words" % nwords(first))
    opener = " ".join(sent_split(says[0])[:1]) if says else ""
    has_q, has_num = bool(re.search(r"[?？]", opener)), bool(re.search(r"\d", opener))
    spec = has_num and bool(re.search(r"\d", visible_text(scenes[0]) if scenes else ""))   # a concrete number in the first sentence AND on the first screen
    dev = min(1, hits / 2.0)
    if not (has_q and spec): dev = min(dev, 0.6)                 # "?" plus any digit is not enough: the number must be in the first sentence and shown
    c.add("hook device: a question with a concrete number, said in sentence 1 and shown on screen", 5, dev, "%d device(s), number in first sentence+screen: %s" % (hits, spec))
    if not spec: fix("hook", "put a concrete number in the first sentence and show it on the first screen (not only a '?')")
    c.add("first scene is visual-purposeful (title/stat with text)", 3, 1 if scenes and scenes[0].get("v") in ("title", "stat", "quote") and visible_text(scenes[0]).strip() else 0)
    shown = len(match_tokens(visible_text(scenes[0]) + " " + ui_text(scenes[0])) & match_tokens(says[0])) if scenes else 0
    c.add("first screen shows what the hook says (>=2 shared content words)", 5, shown / 2.0, "%d shared" % shown)
    if shown < 2: fix("hook", "the first screen does not show the hook: put its subject / number on screen (%d shared words)" % shown)
    if not first: critical.append("no opening narration")
    elif nwords(first) > w3 * 1.5: fix("hook", "first sentence has %d words (~%.0fs): cut to <= %d words or split" % (nwords(first), nwords(first) / (w3 / 3), w3 * 1.5))
    if hits < 1: critical.append("no hook: the first two sentences have no question, number or contradiction")
    if kind == "long" and len(says) > 1 and nwords(says[1]) > 18 and re.search(r"(?i)(lộ trình|roadmap|đi qua .* câu hỏi|today we|agenda)", says[1]): fix("hook", "roadmap right after the hook is %d words: cut to one short sentence" % nwords(says[1]))
    if hits < 2: fix("hook", "open with a question + a concrete number or a contradiction/mistake in the first 2 sentences")
    if re.match(r"(?i)\s*(hi|hello|hey|welcome|xin chào|chào các bạn|olá|oi|hallo|willkommen|bonjour|salut)\b", first): critical.append("hook starts with a greeting")

    # ---- structure / pacing (10)
    c = C_("structure")
    kd = STDS["long" if kind == "long" else "short"]
    target = (kd["duration_s"][0] / 60.0, kd["duration_s"][1] / 60.0)
    est_min = STD.estimate_s(nw, len(scenes), sum(1 for ch in chaps if not ch.get("intro")), lang, "long" if kind == "long" else "short", STDS) / 60.0   # speech + chapter cards + pauses
    c.add("estimated duration %.1f min in %s" % (est_min, target), 3, 1 if target[0] <= est_min <= target[1] else max(0, 1 - abs(est_min - (target[0] if est_min < target[0] else target[1])) / target[0]))
    nsc = len(scenes); lo, hi = (tuple(STDS["long"]["scene_count_legacy" if PROTECTED else "scene_count"]) if kind == "long" else tuple(STDS["short"]["scene_count"]))
    c.add("scene count %d in %d-%d" % (nsc, lo, hi), 2, 1 if lo <= nsc <= hi else max(0, 1 - abs(nsc - (lo if nsc < lo else hi)) / hi))
    wl = [nwords(s) / (WPM.get(lang, 150) / 60) for s in says if s]
    longest = max(wl) if wl else 0; shortest = min(wl) if wl else 0
    c.add("no scene longer than 24 s / shorter than 2.5 s of speech", 2, 1 if longest <= 24 and shortest >= 2.5 else 0.4, "max %.0fs min %.1fs" % (longest, shortest))
    nch = len([ch for ch in chaps if not ch.get("intro")])
    c.add("chapters 4-8" if kind == "long" else "steps", 1, 1 if (4 <= nch <= 8 or kind == "short") else 0.3)
    last_ok = bool(scenes) and bool(RECAP_RE.search(says[-1] + " " + scenes[-1]["_chtitle"] + " " + visible_text(scenes[-1])))
    c.add("ends with recap / next action", 2, 1 if last_ok else 0)
    # complete ending: do-now near the end, callback to the opening promise, silent end-card text
    tail_say = " ".join(says[-3:])
    if not ACTION_RE.search(tail_say): critical.append("no ending: the last scenes give the viewer nothing to do next")
    words_of = lambda t: {w.strip("。、！？") for w in (langs.split(t.lower()) if langs.has_cjk(t) else re.findall(langs.WORD, t.lower())) if (len(w) > 2 or w.isdigit()) and w not in STOPW}
    back = len(words_of(" ".join(says[:1])) & words_of(tail_say))
    c.add("ending answers the opening hook (>=2 shared words)", 3, back / 2.0, "%d shared" % back)
    if back < 2: fix("structure", "ending does not answer the opening hook: call back its question / number")
    oc = S.get("outro") or {}
    if not all(str(oc.get(k, "")).strip() for k in ("takeaway", "action", "next")): critical.append("no end card text: add outro {takeaway, action, next}")
    if not (target[0] <= est_min <= target[1]): fix("structure", "estimated %.1f min, target %s" % (est_min, target))
    if not last_ok: fix("structure", "final scene must recap and give the viewer one thing to do next")
    if est_min < 3 and kind == "long" or est_min > 12 and kind == "long": critical.append("duration %.1f min far outside 5-8 min long-form target" % est_min)

    # ---- variety vs last 10 (10)
    c = C_("variety")
    recent = history(lang, slug, hist_base)
    fmt = S.get("format", "")
    c.add("format tag from the allowed list", 3, 1 if fmt in FORMATS else 0, fmt or "missing")
    if fmt not in FORMATS: fix("variety", "set top-level format: one of " + "/".join(FORMATS))
    cd = [r["format"] for r in recent[:FORMAT_COOLDOWN]]
    c.add("format not used in last %d items" % FORMAT_COOLDOWN, 2, 0 if fmt and fmt in cd else 1, "recent: %s" % cd)
    if fmt and fmt in cd: fix("variety", "format %r was used in the last %d scripts" % (fmt, FORMAT_COOLDOWN))
    sk = [tkey(s) for s in scenes]
    same = [r for r in recent if r["skeleton"] == sk]
    # compare template histogram too (skeletons rarely identical): >0.9 sequence similarity
    import difflib
    sim = [r for r in recent if difflib.SequenceMatcher(None, r["skeleton"], sk).ratio() > 0.85]
    c.add("scene-template skeleton differs from recent (< %d similar)" % SKELETON_MAX, 3, 1 if len(sim) < SKELETON_MAX else 0, "%d similar of %d" % (len(sim), len(recent)))
    if len(sim) >= SKELETON_MAX: fix("variety", "scene-template sequence is >85%% identical to %d of the last %d scripts - change visual types" % (len(sim), len(recent)))
    ft = set(C.words(first)[:8]); clash = [r for r in recent if ft and set(C.words(r["first"])[:8]) and len(ft & set(C.words(r["first"])[:8])) / len(ft | set(C.words(r["first"])[:8])) >= 0.6]
    c.add("opening differs from recent openings", 2, 0 if clash else 1)
    if clash: fix("variety", "first sentence repeats the opening of %s" % os.path.basename(clash[0]["p"]) if "p" in clash[0] else "first sentence repeats a recent opening")
    runs = max((len(list(g)) for _, g in __import__("itertools").groupby(sk)), default=0)
    if runs > 2: fix("variety", "same template used %d times in a row" % runs)
    c.add("no template repeated >2 in a row", 1, 1 if runs <= 2 else 0.3)
    if kind == "long":   # layout-variety guards (video QC fails on these): no 3 same-type scenes in a row, a stat/flow per chapter, short narration per scene
        vs_ = [x.get("v") for x in scenes]
        r3 = [i for i in range(2, len(vs_)) if vs_[i] == vs_[i - 1] == vs_[i - 2]]
        c.add("no 3 consecutive scenes of the same type (v)", 1, 0 if r3 else 1, "at scene %s" % r3[:3])
        if r3: fix("variety", "3 consecutive '%s' scenes at scene index %s: vary the visual type" % (vs_[r3[0]], r3[:3]))
        nostat = [ch.get("title", i) for i, ch in enumerate(chaps) if not ch.get("intro") and not any(x.get("v") in ("stat", "flow") for x in ch.get("scenes", []))]
        c.add("each chapter has a stat or flow scene", 1, 1 - len(nostat) / float(max(1, len(chaps))), "missing: %s" % nostat[:3])
        if nostat: fix("variety", "chapters without a stat/flow scene: %s" % nostat)
        cap = SCENE_WORDS_HARD if (HARD_SCENE_WORDS and not PROTECTED) else STDS["long"]["scene_words_max_legacy"]   # protected scripts (voiced / in review) keep the old cap
        longsay = [i for i, t in enumerate(says) if nwords(t) > cap]
        c.add("narration <= %d words per scene" % cap, 3 if cap < 35 else 1, 1 - len(longsay) / float(max(1, len(says))) if cap == 35 else (0 if longsay else 1), "%d scenes over %d words" % (len(longsay), cap))
        if longsay: fix("pace", "%d scenes have more than %d words of narration (scene index %s): split or trim" % (len(longsay), cap, longsay[:6]))
        # a visual beat for every ~3 s of speech: items/nodes/lines/chips/beats or a second visual element (stat unit / chips)
        wps = WPM.get(lang, 150) / 60.0
        thin = [i for i, sc_ in enumerate(scenes) if i < len(says) and nwords(says[i]) / wps > 3.0 * (1 + sum(len(sc_[k]) for k in ("items", "nodes", "lines", "chips", "beats") if isinstance(sc_.get(k), list)))]
        c.add("a visual beat per ~3 s of narration", 2 if (HARD_SCENE_WORDS and not PROTECTED) else 1, 1 - len(thin) / float(max(1, len(says))), "%d scenes under-staged" % len(thin))
        if thin: fix("pace", "%d scenes speak >3 s per visual element (scene index %s): add items/beats or split" % (len(thin), thin[:6]))
    if not recent: c.checks.append(("no history to compare (baseline run)", 0, 1, ""))

    # ---- language quality (8)
    c = C_("language")
    prose = allsay
    ws = C.words(re.sub(r"https?://\S+", "", prose))
    ratio = {l: sum(1 for w in ws if w in {C.fold(x) for x in STOP.get(l, [])}) / max(1, len(ws)) for l in C.LANGS if STOP.get(l)}
    for l, words_ in EXTRA_STOP.items():
        if l == lang: ratio[l] = sum(1 for w in ws if w in {C.fold(x) for x in words_.split()}) / max(1, len(ws))
    best = max(ratio, key=ratio.get) if ratio else lang
    right = (not ratio) or (ratio.get(lang, 0) >= 0.05 and not (best != lang and ratio[best] > ratio[lang] * 1.5))
    if lang in SCRIPT_RE:   # own script: judged by the share of letters in it (product names stay Latin)
        letters = [ch for ch in prose if ch.isalpha()]
        share = sum(1 for ch in letters if re.match(SCRIPT_RE[lang], ch)) / max(1, len(letters))
        right = share >= 0.6; ratio = {lang + " script": share}
    c.add("text is really %s (stopword ratio)" % lang, 3, 1 if right else 0, str({k: round(v, 3) for k, v in ratio.items()}))
    if not right: critical.append("narration does not look like %s" % lang)
    if lang == "vi":
        al = sum(ch.isalpha() for ch in prose) or 1
        dia = sum(1 for ch in prose if ord(ch) > 127 and ch.isalpha()) / al
        c.add("Vietnamese diacritics present", 1, 1 if dia >= 0.12 else 0, "%.2f" % dia)
    sl = [nwords(x) for x in sent_split(prose)] or [0]
    avg = sum(sl) / len(sl)
    c.add("short sentences (avg <= 18, max <= 32 words)", 2, (1 if avg <= 18 else max(0, 1 - (avg - 18) / 10)) * (1 if max(sl) <= 32 else 0.6), "avg %.1f max %d" % (avg, max(sl)))
    if avg > 18 or max(sl) > 32: fix("language", "sentences too long (avg %.1f, max %d): split them" % (avg, max(sl)))
    bad = [sc for sc in says if sc and not re.search(r"[.!?…。।！？]$", sc.strip())]
    c.add("each narration ends with punctuation (TTS pacing)", 1, 1 - len(bad) / max(1, len(says)))
    if bad: fix("language", "%d narration lines lack final punctuation (TTS pauses)" % len(bad))
    ph = re.search(r"(?i:\{\{|lorem ipsum|as an ai language model|\[fixture\]|\bTBD\b|xxx)|\bTODO\b", json.dumps(S, ensure_ascii=False))
    c.add("no placeholders / leftovers", 1, 0 if ph else 1)
    if ph: critical.append("placeholder text: %r" % ph.group(0))
    low = C.fold(allsay + " " + " ".join(visible_text(s) for s in scenes))
    fl = [f for f in FILLER if C.fold(f) in low]
    c.add("no AI-filler phrases", 1, 1 if not fl else 0)
    if fl: fix("language", "filler phrases: %s" % fl)

    # ---- scene purpose (10)
    c = C_("scene_purpose")
    stock = [i for i, sc in enumerate(scenes) if STOCK_KEYS & set(sc)]
    if stock: critical.append("stock/keyword-video scenes %s (Top-1 bar: no generic stock filler)" % stock[:8])
    c.add("no stock / b-roll keys", 3, 0 if stock else 1)
    empty = [i for i, sc in enumerate(scenes) if sc.get("v") != "title" and len(visible_text(sc).strip()) < 8]
    c.add("every scene carries real content on screen", 3, 1 - len(empty) / max(1, nsc), "empty: %s" % empty[:8])
    if empty: fix("scene_purpose", "scenes with (almost) no on-screen content: %s" % empty[:10])
    unk = [i for i, sc in enumerate(scenes) if kind == "long" and sc.get("v") not in LONG_TEMPLATES]
    c.add("known purpose-built templates", 1, 1 - len(unk) / max(1, nsc))
    diversity = len(set(sk)) / (7.0 if kind == "long" else 4.0)
    c.add("visual-type diversity", 2, min(1, diversity), "%d types" % len(set(sk)))
    # picture matches narration: share of scenes whose screen shows at least one content word / number being said
    pairs = [(i, match_tokens(visible_text(sc) + " " + ui_text(sc)), match_tokens(sc.get("say", ""))) for i, sc in enumerate(scenes)]
    pairs = [p for p in pairs if p[1] and p[2]]
    off = [i for i, a, b in pairs if not a & b]
    share = 1 - len(off) / max(1, len(pairs))
    c.add("on-screen content matches the narration", 6, (share - 0.6) / 0.35, "%.0f%% of scenes" % (share * 100))
    if share < 0.6: critical.append("picture does not match narration in %d of %d scenes" % (len(off), len(pairs)))
    elif off: fix("scene_purpose", "screen shares no word with the narration in scenes %s" % off[:10])
    # visual numbers should be spoken: a number shown but never said = disconnected visual
    mism = 0
    for sc in scenes:
        nums = set(re.findall(r"\d[\d.,]*", visible_text(sc))) - {"1", "2", "3", "4", "5"}
        spoken = re.sub(r"[^\d]", "", sc.get("say", ""))
        if nums and not any(re.sub(r"[^\d]", "", n) in spoken or re.sub(r"[^\d]", "", n) == "" for n in nums) and not re.search(r"\d", sc.get("say", "")) and sc.get("v") in ("stat", "meter"): mism += 1
    c.add("stat/meter numbers are explained in the narration", 1, 1 - mism / max(1, sum(1 for s in scenes if s.get("v") in ("stat", "meter"))))

    # ---- compliance (8)
    c = C_("compliance")
    dis = bool(S.get("disclosure")) or bool(re.search(DISCLOSE_MORE, allsay)) or bool(DISCLOSE_RE.search(allsay + " " + json.dumps(S.get("meta", {}), ensure_ascii=False)))
    c.add("AI-voice disclosure (script.disclosure or spoken/meta)", 3, 1 if dis else 0)
    if not dis: fix("compliance", "add top-level disclosure (text used in description + containsSyntheticMedia=true) or a spoken line")
    b = [w for w in BANNED.get(lang, []) + BANNED.get("en", []) if C.fold(w) in low]
    c.add("no banned / financial-advice phrases", 2, 0 if b else 1)
    if b: critical.append("banned phrases: %s" % b)
    cb = [w for w in CLICKBAIT.get(lang, []) + CLICKBAIT.get("en", []) if w != "!!!" and C.fold(w) in low]
    c.add("no clickbait", 1, 0 if cb else 1)
    if cb: fix("compliance", "clickbait phrases: %s" % cb)
    c.add("series, ep, title, thumb present", 1, 1 if all(S.get(k) for k in ("series", "ep", "title")) and (kind == "short" or S.get("thumb")) else 0)
    if re.search(r"(?i)\b(official partner|sponsored by|in partnership with)\b", low): critical.append("implies partnership/sponsorship")

    # ---- spelling on every on-screen text + subtitles (8)
    c = C_("spelling")
    allow = vi_allow() if lang == "vi" else None
    screen = [("title", S.get("title", "")), ("series", S.get("series", ""))] + [("chapter %d" % i, ch.get("title", "")) for i, ch in enumerate(chaps)] + \
             [("scene %d" % i, visible_text(sc)) for i, sc in enumerate(scenes)]
    subs = [("say %d" % i, x) for i, x in enumerate(says)]
    sc_crit, sc_soft, su_crit, su_soft = [], [], [], []
    for where, txt in screen:
        cr_, so_ = spelling_issues(txt, lang, allow); sc_crit += [(where,) + x for x in cr_]; sc_soft += [(where,) + x for x in so_]
    for where, txt in subs:
        cr_, so_ = spelling_issues(txt, lang, allow); su_crit += [(where,) + x for x in cr_]; su_soft += [(where,) + x for x in so_]
    for i, sc in enumerate(scenes):   # terminal / Claude Code panels: only real misspellings (non-ASCII syllables), code tokens are not words
        t = ui_text(sc)
        if t: sc_crit += [("scene %d ui" % i,) + x for x in spelling_issues(t, lang, allow)[0]]
    c.add("on-screen text: no misspelled syllable / stray glyph", 4, 0 if sc_crit else 1, "%d" % len(sc_crit))
    c.add("subtitles (narration): no misspelled syllable / stray glyph", 2, 0 if su_crit else 1, "%d" % len(su_crit))
    c.add("no typography slips (doubled word, spacing, brackets, unknown words)", 2, lin_(len(sc_soft) + len(su_soft), 0, 8), "%d" % (len(sc_soft) + len(su_soft)))
    if sc_crit or su_crit: critical.append("spelling: %s" % ["%s: %s %r" % x for x in (sc_crit + su_crit)[:8]])
    if sc_soft or su_soft: fix("spelling", "check: %s" % ["%s: %s %r" % x for x in (sc_soft + su_soft)[:12]])

    # ---- visual facts: logos, chart numbers, chart axes (6)
    c = C_("visual_facts")
    lf = unregistered_logos()
    c.add("every brand logo file is in render/assets/logos/registry.json with a source", 1, 0 if lf else 1, "%d unregistered" % len(lf))
    if lf: critical.append("brand logo files without a registry.json entry + source (render/assets/logos): %s" % lf[:6])
    bn = [(where, g, n) for where, txt in screen + subs for g, n in brand_name_errors(txt)]
    c.add("product names in official spelling", 1, 0 if bn else 1, "%d" % len(bn))
    if bn: critical.append("product names not in official spelling: %s" % ["%s: %r -> %r" % x for x in bn[:8]])
    def chart_data(sc):
        for k in ("bars", "data", "series", "points_data"):
            v = sc.get(k)
            if isinstance(v, list) and v and all(isinstance(x, dict) and "value" in x for x in v): return v
        return None
    charts = [(i, sc, chart_data(sc)) for i, sc in enumerate(scenes) if chart_data(sc) or sc.get("v") in ("chart", "bars", "bar", "line")]
    unsrc = [i for i, sc, d in charts if sc.get("src") is None and not (d and all(x.get("src") is not None for x in d))]
    axis = [(i, v) for i, sc, d in charts for v in [sc.get("y_min", (sc.get("axis") or {}).get("min", 0) if isinstance(sc.get("axis"), dict) else 0)] if v not in (0, None)]
    neg = [i for i, sc, d in charts if d and any(isinstance(x.get("value"), (int, float)) and x["value"] < 0 for x in d)]
    meters = [(i, sc.get("pct")) for i, sc in enumerate(scenes) if sc.get("v") == "meter" and not (isinstance(sc.get("pct"), (int, float)) and 0 <= sc["pct"] <= 100)]
    c.add("every chart value cites a source", 2, 1 - len(unsrc) / max(1, len(charts)), "%d charts" % len(charts))
    c.add("chart axes start at 0, meters 0-100", 2, 0 if (axis or neg or meters) else 1)
    if unsrc: critical.append("chart values without a source (scene.src or per-value src): scenes %s" % unsrc[:8])
    if axis: critical.append("chart axis does not start at 0: %s" % axis[:6])
    if neg or meters: fix("visual_facts", "chart values below 0 %s / meter pct outside 0-100 %s" % (neg[:6], meters[:6]))

    # ---- hard fails (owner 2026-12-04): whatever the score, an unsourced figure or another language on screen / in the voice blocks
    bare = [i for i, sc in enumerate(scenes) if sc.get("v") in ("stat", "meter", "big") and re.search(r"\d", str(sc.get("value", sc.get("pct", "")))) and sc.get("src") is None and sc.get("claim_id") is None]
    if bare: critical.append("figures without a source (scene.src): scenes %s" % bare[:8])
    mixed = []
    for i, sc in enumerate(scenes):
        text = str(sc.get("say", "")) + " . " + visible_text({k: v for k, v in sc.items() if k not in PANEL_KEYS and k != "visual"})
        for part in sent_split(text):
            if foreign_sentence(part, lang): mixed.append((i, part.strip()[:60])); break
    if mixed: critical.append("mixed languages: %s" % ["scene %d %r" % x for x in mixed[:4]])

    per = {k: {"score": round(cr.score(), 2), "max": WEIGHTS[k], "checks": [{"name": n, "weight": w, "fraction": round(f, 2), "note": note} for n, w, f, note in cr.checks]} for k, cr in crit.items()}
    total = sum(v["score"] for v in per.values())
    judge_info = None
    if judge:                                        # human/Opus review: per criterion keep the LOWER of deterministic and judge score
        jc = judge.get("criteria", {})
        for k in per:
            if k in jc:
                js = max(0, min(1, float(jc[k].get("score", 0)) / float(jc[k].get("max", WEIGHTS[k]))))
                per[k]["judge"] = round(js * WEIGHTS[k], 2); per[k]["score"] = round(min(per[k]["score"], js * WEIGHTS[k]), 2)
                for m in jc[k].get("fixes", []): fixes.append("[%s/judge] %s" % (k, m))
        total = sum(v["score"] for v in per.values())
        critical += ["judge: " + x for x in judge.get("critical", [])]
        judge_info = {"model": judge.get("model"), "reviewed": judge.get("reviewed")}
    return {"file": path, "kind": kind, "lang": lang, "gate": "pre", "score": round(total, 1), "threshold": THRESHOLD, "criteria": per, "critical": critical,
            "fixes": fixes, "advice": pace_notes(scenes, lang), "judge": judge_info, "stats": {"scenes": nsc, "words": nw, "est_min": round(est_min, 2)},
            "status": "pass" if total >= THRESHOLD and not critical else "qc_failed" if total < THRESHOLD or critical else "pass"}


def main(argv):
    thr = THRESHOLD; out = None; judge = None; files = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--threshold": thr = float(argv[i + 1]); i += 1
        elif a == "--json": out = argv[i + 1]; i += 1
        elif a == "--judge": judge = json.load(open(argv[i + 1], encoding="utf-8")); i += 1
        else: files.append(a)
        i += 1
    if not files: print(__doc__); return 2
    res = []; rc = 0
    for f in files:
        r = evaluate(f, judge=judge); r["threshold"] = thr
        r["status"] = "pass" if r["score"] >= thr and not r["critical"] else "qc_failed"
        res.append(r); rc |= r["status"] != "pass"
        print("%s  PRE %.1f/100 (min %g) -> %s%s" % (os.path.basename(f), r["score"], thr, r["status"].upper(), "" if judge else "  [deterministic only; LLM judge not applied]"))
        for k, v in r["criteria"].items(): print("   %-14s %5.1f / %d" % (k, v["score"], v["max"]))
        for x in r["critical"]: print("   CRITICAL:", x)
        for x in r["fixes"]: print("   fix:", x)
        for x in r["advice"][:12]: print("   advice:", x)
    if out: json.dump(res if len(res) > 1 else res[0], open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sm = os.environ.get("GITHUB_STEP_SUMMARY")
    if sm:
        with open(sm, "a", encoding="utf-8") as fh:
            for r in res: fh.write("### QC pre `%s` — %.1f/100 — **%s**\n%s\n\n" % (os.path.basename(r["file"]), r["score"], r["status"], "\n".join("- " + x for x in (["CRITICAL: " + c for c in r["critical"]] + r["fixes"])[:30])))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
