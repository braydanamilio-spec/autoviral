"""Text rules for scripts the original renderer did not cover (stdlib only). For Latin/Vietnamese text split()/join() behave exactly
like str.split() / " ".join(). Japanese has no spaces: split() returns phrase-like tokens (punctuation glued left), join() adds no space
between CJK neighbours. Devanagari vowel marks are not \\w in Python: WORD keeps them inside the word."""
import re

CJK = "　-ヿ㐀-䶿一-鿿豈-﫿＀-￯"
_CJK = re.compile("[%s]" % CJK)
WORD = r"(?:[^\W_]|[ऀ-ॣॱ-ॿ])+"
SENT_END = ".!?…।。！？"
SENT_SPLIT = r"(?<=[.!?…।])\s+|(?<=[。！？])\s*"
NEW = ("es", "id", "hi", "ja")
# one Japanese token: [opening brackets] a run of kanji / katakana / latin-digits (+ trailing hiragana) or hiragana, [closing punctuation]
_OPEN, _CLOSE = "「『（【〈《“", "」』）】〉》”、。！？・：…ー％!?.,:;)%"
_JA = re.compile(
    "[{o}]*(?:(?:[一-鿿々]+|[ァ-ヺー]+|[A-Za-z0-9Ａ-Ｚ０-９][A-Za-z0-9.,%+\\-_/]*)[ぁ-ゟ]{{0,4}}|[ぁ-ゟ]{{1,6}}|\\S)[{c}]*"
    .format(o=re.escape(_OPEN), c=re.escape(_CLOSE)))


def has_cjk(s): return bool(_CJK.search(s or ""))


def split(text):
    out = []
    for chunk in (text or "").split():
        out += _JA.findall(chunk) if has_cjk(chunk) else [chunk]
    return out


def space(a, b):
    """True when a space belongs between tokens a and b."""
    return not (a and b and (_CJK.match(a[-1]) or _CJK.match(b[0])))


def join(tokens):
    out, prev = "", ""
    for t in tokens:
        out += (" " if prev and space(prev, t) else "") + t
        prev = t or prev
    return out


# on-screen kickers of the long videos: (chapter card, default quote tag)
UI = {"vi": ("PHẦN", "Ý CHÍNH"), "en": ("CHAPTER", "KEY IDEA"), "pt-BR": ("CAPÍTULO", "IDEIA CENTRAL"), "de": ("KAPITEL", "KERNIDEE"),
      "fr": ("CHAPITRE", "IDÉE CLÉ"), "es": ("CAPÍTULO", "IDEA CLAVE"), "id": ("BAGIAN", "IDE UTAMA"), "hi": ("अध्याय", "मुख्य विचार"), "ja": ("チャプター", "ポイント")}


def ui(lang): return UI.get(lang, UI["en"])


# terminal / Claude Code panels are written examples, not recordings: the picture must say so
EXAMPLE = {"vi": "minh hoạ", "en": "illustration", "pt-BR": "ilustração", "de": "Beispiel", "fr": "illustration", "es": "ilustrativo",
           "id": "ilustrasi", "hi": "उदाहरण", "ja": "例"}
_MARKED = re.compile(r"(?i)ví dụ|minh ho|illustrat|ilustr|example|exemple|exemplo|beispiel|ejemplo|contoh|उदाहरण|例")


def example_title(title, lang):
    title = title or ""
    if _MARKED.search(title): return title
    mark = EXAMPLE.get(lang, EXAMPLE["en"])
    return "%s (%s)" % (title, mark) if title else mark


def script(lang):
    return {"hi": "deva", "ja": "jpan"}.get(lang, "latin")
