#!/usr/bin/env python3
"""render/textnorm.py: spoken form of numbers, prices, percentages, dates, units, URLs, versions. Offline, no deps."""
import os, re, sys, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "render"))
import textnorm as T
fails, n = [], 0
def eq(got, want, what):
    global n; n += 1
    if got != want: fails.append("%s\n   got : %s\n   want: %s" % (what, got, want))
# integers per language
CASES = {
    "en": {0: "zero", 21: "twenty-one", 105: "one hundred five", 1234567: "one million two hundred thirty-four thousand five hundred sixty-seven"},
    "vi": {0: "không", 11: "mười một", 15: "mười lăm", 21: "hai mươi mốt", 24: "hai mươi tư", 25: "hai mươi lăm", 105: "một trăm linh năm", 1005: "một nghìn không trăm linh năm", 100000: "một trăm nghìn", 1250000: "một triệu hai trăm năm mươi nghìn", 2026: "hai nghìn không trăm hai mươi sáu"},
    "es": {21: "veintiuno", 100: "cien", 2026: "dos mil veintiséis", 1000000: "un millón"},
    "pt": {101: "cento e um", 2026: "dois mil e vinte e seis", 1500: "mil e quinhentos"},
    "fr": {71: "soixante et onze", 80: "quatre-vingts", 91: "quatre-vingt-onze", 200: "deux cents", 2026: "deux mille vingt-six", 80000: "quatre-vingt mille"},
    "de": {21: "einundzwanzig", 101: "einhunderteins", 2026: "zweitausendsechsundzwanzig"},
    "it": {23: "ventitré", 81: "ottantuno", 2026: "duemila ventisei"},
    "id": {11: "sebelas", 2026: "dua ribu dua puluh enam", 1500: "seribu lima ratus"},
}
for lang, cs in CASES.items():
    for x, want in cs.items(): eq(T.NUM[lang](x), want, "%s %d" % (lang, x))
# sentences
S = [
    ("en", "It costs $15.50, $3 per 1M tokens, 15% less, 2026-12-06, v2.3.1.", "It costs fifteen dollars fifty, three dollars per one million tokens, fifteen percent less, December sixth, twenty twenty-six, version two dot three dot one."),
    ("en", "See https://aistepguide.com/apps/x/ or me@example.com", "See aistepguide dot com or me at example dot com"),
    ("en", "Claude Sonnet 5.5 and 128K context, 2.5 GB, 200 ms.", "Claude Sonnet five point five and one hundred twenty-eight thousand context, two point five gigabytes, two hundred milliseconds."),
    ("en", "e.g. the U.S. team", "for example the U S team"),
    ("vi", "Giá $1.250 hoặc 50.000đ, giảm 15%, ngày 2026-12-06.", "Giá một nghìn hai trăm năm mươi đô la hoặc năm mươi nghìn đồng, giảm mười lăm phần trăm, ngày sáu tháng một năm hai nghìn không trăm hai mươi sáu."),
    ("vi", "Có 1.000.000 token, 3,5 GB và v2.3.1.", "Có một triệu token, ba phẩy năm gi ga bai và phiên bản hai chấm ba chấm một."),
    ("es", "versión v2.3.1 por 12,99 €", "versión dos punto tres punto uno por doce euros noventa y nueve"),
    ("fr", "3,5 Go et 80 000 €", "trois virgule cinq gigaoctets et quatre-vingt mille euros"),
    ("pt", "R$ 30,50 e 15%", "trinta reais cinquenta e quinze por cento"),
    ("id", "Rp 1.250.000, versi 2.3.1", "satu juta dua ratus lima puluh ribu rupiah, versi dua titik tiga titik satu"),
    ("ja", "15% v2.3.1 API", "15% v2.3.1 A P I"),
]
for lang, src, want in S: eq(T.normalize(src, lang), want, "%s: %s" % (lang, src))
# no digit survives in a covered language (except huge numbers), plain text is untouched, never crashes
for lang in T.LANGS:
    out = T.normalize("In 2026 we had 1,250 users, 15% growth, 3.5 points and 7 teams.", lang if lang != "id" else "id")
    if re.search(r"\d", out): fails.append("digits left in %s: %s" % (lang, out))
for lang in list(T.LANGS) + ["ja", "ko", "hi", "ar", "th", "ru", "tr", "pt-BR", "zh", ""]:
    eq(T.normalize("Just words, no numbers here.", lang), "Just words, no numbers here.", "plain " + lang)
eq(T.normalize("12345678901234567890", "en"), "12345678901234567890", "too large stays")
random.seed(1); alpha = list("0123456789.,%$€ vVkKMBGg-/:@xa\n")
for i in range(3000):
    t = "".join(random.choice(alpha) for _ in range(random.randint(0, 40)))
    for lang in ("en", "vi", "fr", "de", "ja"):
        try: T.normalize(t, lang)
        except Exception as e: fails.append("crash %s %r: %r" % (lang, t, e)); break
eq(T.normalize("a  b", "en"), "a b", "spaces")
for lang, t, want in (("ru", "Цена 12,5% на https://openai.com/api в 2026 году", "openai точка com в 2026 году"), ("tr", "API için foo@bar.com", "A P I için foo et bar nokta com"),
                      ("ja", "APIはhttps://x.dev/aを参照", "A P Iはx ドット devを参照"), ("ko", "문서 example.co 와 API", "문서 example 닷 co 와 A P I"),
                      ("ar", "السعر 1,200 على example.org", "السعر 1,200 على example نقطة org"), ("hi", "कीमत 500 है example.com पर", "कीमत 500 है example डॉट com पर"),
                      ("th", "ราคา 1,500 บาท example.io", "ราคา 1,500 บาท example ดอท io")):
    n += 1
    if want not in T.normalize(t, lang): fails.append("other-lang %s: %r -> %r" % (lang, t, T.normalize(t, lang)))
if fails:
    print("FAIL check_textnorm (%d of %d):\n" % (len(fails), n) + "\n".join(fails[:20])); sys.exit(1)
print("check_textnorm: ok (%d checks)" % n)
