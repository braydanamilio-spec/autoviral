#!/usr/bin/env python3
"""Spoken-form text normaliser: runs BEFORE any TTS so the voice never has to guess how to read a number, price, percentage,
date, unit, abbreviation, URL or version. Pure Python, no dependencies, offline.

    from textnorm import normalize, VERSION
    normalize("Giá $1.250, giảm 15% từ 2026-12-06", "vi")

Languages with full number words: en vi pt es fr de it id. Other languages (hi ja ko ru tr ar th) get the language-neutral
parts only (URLs, versions, spelled acronyms) and keep their digits (their engines read digits natively).
VERSION goes into the audio hash cache: change a rule -> bump VERSION -> pages are re-voiced.
"""
import re

VERSION = "tn2"
LANGS = ("en", "vi", "pt", "es", "fr", "de", "it", "id")


def _lang(l):
    l = (l or "en").lower().replace("_", "-").split("-")[0]
    return l


# ------------------------------------------------------------------ integers -> words
def _en(n):
    o = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    t = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
    sc = ["", " thousand", " million", " billion", " trillion"]
    def u(x):
        if x < 20: return o[x]
        if x < 100: return t[x // 10] + ("-" + o[x % 10] if x % 10 else "")
        return o[x // 100] + " hundred" + (" " + u(x % 100) if x % 100 else "")
    return _grp(n, 1000, u, sc, " ", "zero")


def _grp(n, base, unit, scales, sep, zero):
    if n == 0: return zero
    parts, i = [], 0
    while n and i < len(scales):
        n, r = divmod(n, base)
        if r: parts.append(unit(r) + scales[i])
        i += 1
    return sep.join(reversed(parts))


def _vi(n):
    d = "không một hai ba bốn năm sáu bảy tám chín".split()
    def u(x, lead=True):
        h, r = divmod(x, 100); t, o = divmod(r, 10); s = []
        if h or not lead: s.append(d[h] + " trăm")
        if t == 0:
            if o: s.append(("linh " if (h or not lead) else "") + d[o])
        elif t == 1:
            s.append("mười" + (" " + ("lăm" if o == 5 else d[o]) if o else ""))
        else:
            s.append(d[t] + " mươi")
            if o: s.append("mốt" if o == 1 else "tư" if o == 4 else "lăm" if o == 5 else d[o])
        return " ".join(s)
    if n == 0: return "không"
    sc = ["", " nghìn", " triệu", " tỷ", " nghìn tỷ", " triệu tỷ"]
    parts, i, g = [], 0, []
    while n:
        n, r = divmod(n, 1000); g.append(r)
    for i in range(len(g) - 1, -1, -1):
        if g[i]:
            parts.append(u(g[i], lead=(i == len(g) - 1 or not any(g[j] for j in range(i + 1, len(g))))) + sc[i])
        elif i == 0 or True:
            pass
    return " ".join(parts)


def _es(n):
    o = "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve".split()
    t = "_ _ _ treinta cuarenta cincuenta sesenta setenta ochenta noventa".split()
    h = "_ ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos".split()
    def u(x):
        if x < 30: return o[x]
        if x < 100: return t[x // 10] + (" y " + o[x % 10] if x % 10 else "")
        if x == 100: return "cien"
        return h[x // 100] + (" " + u(x % 100) if x % 100 else "")
    def big(n):
        if n == 0: return "cero"
        out = []
        mi, r = divmod(n, 10 ** 6)
        if mi: out.append("un millón" if mi == 1 else big(mi) + " millones")
        th, r = divmod(r, 1000)
        if th: out.append("mil" if th == 1 else u(th).replace("uno", "un").replace("veintiuno", "veintiún") + " mil")
        if r: out.append(u(r))
        return " ".join(out)
    return big(n)


def _pt(n):
    o = "zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezesseis dezessete dezoito dezenove".split()
    t = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
    h = "_ cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
    def u(x):
        if x < 20: return o[x]
        if x < 100: return t[x // 10] + (" e " + o[x % 10] if x % 10 else "")
        if x == 100: return "cem"
        return h[x // 100] + (" e " + u(x % 100) if x % 100 else "")
    def big(n):
        if n == 0: return "zero"
        out = []
        mi, r = divmod(n, 10 ** 6)
        if mi: out.append("um milhão" if mi == 1 else big(mi) + " milhões")
        th, r = divmod(r, 1000)
        if th: out.append("mil" if th == 1 else u(th) + " mil")
        if r: out.append(u(r))
        s = (" e " if (r and (r < 100 or r % 100 == 0) and (th or mi)) else " ").join(out) if len(out) > 1 else out[0]
        return s
    return big(n)


def _fr(n):
    o = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf".split()
    t = "_ _ vingt trente quarante cinquante soixante".split()
    def u(x):
        if x < 20: return o[x]
        if x < 70:
            d, r = divmod(x, 10)
            return t[d] + ((" et un" if r == 1 else "-" + o[r]) if r else "")
        if x < 80:
            r = x - 60
            return "soixante" + (" et " + o[r] if r == 11 or r == 1 else "-" + o[r])
        if x == 80: return "quatre-vingts"
        r = x - 80
        return "quatre-vingt-" + o[r]
    def hund(x):
        h, r = divmod(x, 100)
        s = "" if h == 0 else ("cent" if h == 1 else o[h] + " cent")
        if h > 1 and r == 0: s += "s"
        if r: s += (" " if s else "") + u(r)
        return s
    def big(n):
        if n == 0: return "zéro"
        out = []
        mi, r = divmod(n, 10 ** 6)
        if mi: out.append("un million" if mi == 1 else big(mi) + " millions")
        th, r = divmod(r, 1000)
        if th:
            ths = hund(th)
            if ths.endswith(("vingts", "cents")): ths = ths[:-1]   # no plural s before "mille"
            out.append("mille" if th == 1 else ths + " mille")
        if r: out.append(hund(r))
        return " ".join(out)
    return big(n)


def _de(n):
    o = "null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn".split()
    t = "_ _ zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig".split()
    def u(x, attach=False):
        if x < 20: return ("ein" if (x == 1 and attach) else o[x])
        if x < 100:
            d, r = divmod(x, 10)
            return (u(r, True) + "und" + t[d]) if r else t[d]
        h, r = divmod(x, 100)
        return ("ein" if h == 1 else o[h]) + "hundert" + (u(r, attach) if r else "")
    def big(n):
        if n == 0: return "null"
        out = ""
        mi, r = divmod(n, 10 ** 6)
        if mi: out += ("eine Million " if mi == 1 else big(mi) + " Millionen ")
        th, r = divmod(r, 1000)
        if th: out += ("eintausend" if th == 1 else u(th, True) + "tausend")
        if r: out += u(r)
        return out.strip()
    return big(n)


def _it(n):
    o = "zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove".split()
    t = "_ _ venti trenta quaranta cinquanta sessanta settanta ottanta novanta".split()
    def u(x):
        if x < 20: return o[x]
        if x < 100:
            d, r = divmod(x, 10); w = t[d]
            if r in (1, 8): w = w[:-1]
            return w + ({1: "uno", 3: "tré"}.get(r, o[r]) if r else "")
        h, r = divmod(x, 100)
        w = "cento" if h == 1 else o[h] + "cento"
        if r:
            rr = u(r)
            if 80 <= r < 90: w = w[:-1]
            w += rr
        return w
    def big(n):
        if n == 0: return "zero"
        out = []
        mi, r = divmod(n, 10 ** 6)
        if mi: out.append("un milione" if mi == 1 else big(mi) + " milioni")
        th, r = divmod(r, 1000)
        if th: out.append("mille" if th == 1 else u(th) + "mila")
        if r: out.append(u(r))
        return " ".join(out)
    return big(n)


def _id(n):
    o = "nol satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas".split()
    def u(x):
        if x < 12: return o[x]
        if x < 20: return o[x - 10] + " belas"
        if x < 100: return o[x // 10] + " puluh" + (" " + o[x % 10] if x % 10 else "")
        if x < 200: return "seratus" + (" " + u(x - 100) if x > 100 else "")
        return o[x // 100] + " ratus" + (" " + u(x % 100) if x % 100 else "")
    def big(n):
        if n == 0: return "nol"
        out = []
        for base, name in ((10 ** 12, "triliun"), (10 ** 9, "miliar"), (10 ** 6, "juta")):
            q, n = divmod(n, base)
            if q: out.append(big(q) + " " + name)
        th, r = divmod(n, 1000)
        if th: out.append("seribu" if th == 1 else u(th) + " ribu")
        if r: out.append(u(r))
        return " ".join(out)
    return big(n)


NUM = {"en": _en, "vi": _vi, "es": _es, "pt": _pt, "fr": _fr, "de": _de, "it": _it, "id": _id}
MAXINT = 10 ** 12 - 1

# ------------------------------------------------------------------ per-language words
W = {
    "en": dict(pct="percent", dot="dot", at="at", ver="version", point="point", slash="slash", minus="minus", cur={"$": "dollars", "€": "euros", "£": "pounds", "¥": "yen", "₫": "dong", "R$": "reais", "Rp": "rupiah"}, cur1={"$": "dollar", "€": "euro", "£": "pound"},
               months="January February March April May June July August September October November December".split()),
    "vi": dict(pct="phần trăm", dot="chấm", at="a còng", ver="phiên bản", point="phẩy", slash="gạch chéo", minus="âm", cur={"$": "đô la", "€": "ơ rô", "£": "bảng Anh", "¥": "yên", "₫": "đồng", "R$": "rê an"}, cur1={},
               months=["tháng " + x for x in "một hai ba tư năm sáu bảy tám chín mười mười một mười hai".split()]),
    "pt": dict(pct="por cento", dot="ponto", at="arroba", ver="versão", point="vírgula", slash="barra", minus="menos", cur={"$": "dólares", "€": "euros", "£": "libras", "¥": "ienes", "₫": "dongs", "R$": "reais"}, cur1={"$": "dólar", "€": "euro", "R$": "real"},
               months="janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()),
    "es": dict(pct="por ciento", dot="punto", at="arroba", ver="versión", point="coma", slash="barra", minus="menos", cur={"$": "dólares", "€": "euros", "£": "libras", "¥": "yenes", "₫": "dongs", "R$": "reales"}, cur1={"$": "dólar", "€": "euro"},
               months="enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()),
    "fr": dict(pct="pour cent", dot="point", at="arobase", ver="version", point="virgule", slash="barre oblique", minus="moins", cur={"$": "dollars", "€": "euros", "£": "livres", "¥": "yens", "₫": "dongs", "R$": "reais"}, cur1={"$": "dollar", "€": "euro"},
               months="janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()),
    "de": dict(pct="Prozent", dot="Punkt", at="at", ver="Version", point="Komma", slash="Schrägstrich", minus="minus", cur={"$": "Dollar", "€": "Euro", "£": "Pfund", "¥": "Yen", "₫": "Dong", "R$": "Real"}, cur1={},
               months="Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()),
    "it": dict(pct="per cento", dot="punto", at="chiocciola", ver="versione", point="virgola", slash="barra", minus="meno", cur={"$": "dollari", "€": "euro", "£": "sterline", "¥": "yen", "₫": "dong", "R$": "real"}, cur1={"$": "dollaro"},
               months="gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()),
    "id": dict(pct="persen", dot="titik", at="et", ver="versi", point="koma", slash="garis miring", minus="minus", cur={"$": "dolar", "€": "euro", "£": "pound", "¥": "yen", "₫": "dong", "R$": "real", "Rp": "rupiah"}, cur1={},
               months="Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()),
}
# decimal separator of the language's own writing; "." is used by en only (and by versions everywhere)
DEC = {"en": ".", "vi": ",", "pt": ",", "es": ",", "fr": ",", "de": ",", "it": ",", "id": ","}
THOU = {"en": ",", "vi": ".", "pt": ".", "es": ".", "fr": " ", "de": ".", "it": ".", "id": "."}

UNITS = {  # (symbol) -> {lang: spoken}; spoken is plural; en keeps one singular
    "km/h": {"en": "kilometers per hour", "vi": "ki lô mét trên giờ", "pt": "quilômetros por hora", "es": "kilómetros por hora", "fr": "kilomètres par heure", "de": "Kilometer pro Stunde", "it": "chilometri orari", "id": "kilometer per jam"},
    "km": {"en": "kilometers", "vi": "ki lô mét", "pt": "quilômetros", "es": "kilómetros", "fr": "kilomètres", "de": "Kilometer", "it": "chilometri", "id": "kilometer"},
    "kg": {"en": "kilograms", "vi": "ki lô gam", "pt": "quilos", "es": "kilos", "fr": "kilos", "de": "Kilogramm", "it": "chili", "id": "kilogram"},
    "mg": {"en": "milligrams", "vi": "mi li gam", "pt": "miligramas", "es": "miligramos", "fr": "milligrammes", "de": "Milligramm", "it": "milligrammi", "id": "miligram"},
    "cm": {"en": "centimeters", "vi": "xen ti mét", "pt": "centímetros", "es": "centímetros", "fr": "centimètres", "de": "Zentimeter", "it": "centimetri", "id": "sentimeter"},
    "mm": {"en": "millimeters", "vi": "mi li mét", "pt": "milímetros", "es": "milímetros", "fr": "millimètres", "de": "Millimeter", "it": "millimetri", "id": "milimeter"},
    "GB": {"en": "gigabytes", "vi": "gi ga bai", "pt": "gigabytes", "es": "gigabytes", "fr": "gigaoctets", "de": "Gigabyte", "it": "gigabyte", "id": "gigabita"},
    "MB": {"en": "megabytes", "vi": "mê ga bai", "pt": "megabytes", "es": "megabytes", "fr": "mégaoctets", "de": "Megabyte", "it": "megabyte", "id": "megabita"},
    "KB": {"en": "kilobytes", "vi": "ki lô bai", "pt": "kilobytes", "es": "kilobytes", "fr": "kilooctets", "de": "Kilobyte", "it": "kilobyte", "id": "kilobita"},
    "TB": {"en": "terabytes", "vi": "tê ra bai", "pt": "terabytes", "es": "terabytes", "fr": "téraoctets", "de": "Terabyte", "it": "terabyte", "id": "terabita"},
    "ms": {"en": "milliseconds", "vi": "mi li giây", "pt": "milissegundos", "es": "milisegundos", "fr": "millisecondes", "de": "Millisekunden", "it": "millisecondi", "id": "milidetik"},
    "GHz": {"en": "gigahertz", "vi": "gi ga héc", "pt": "gigahertz", "es": "gigahercios", "fr": "gigahertz", "de": "Gigahertz", "it": "gigahertz", "id": "gigahertz"},
    "°C": {"en": "degrees Celsius", "vi": "độ C", "pt": "graus Celsius", "es": "grados Celsius", "fr": "degrés Celsius", "de": "Grad Celsius", "it": "gradi Celsius", "id": "derajat Celsius"},
    "Go": {"fr": "gigaoctets"}, "Mo": {"fr": "mégaoctets"}, "Ko": {"fr": "kilooctets"}, "To": {"fr": "téraoctets"},
}
TOKEN_UNITS = {  # AI vocabulary that appears right after numbers
    "M": {"en": "million", "vi": "triệu", "pt": "milhões", "es": "millones", "fr": "millions", "de": "Millionen", "it": "milioni", "id": "juta"},
    "K": {"en": "thousand", "vi": "nghìn", "pt": "mil", "es": "mil", "fr": "mille", "de": "tausend", "it": "mila", "id": "ribu"},
    "B": {"en": "billion", "vi": "tỷ", "pt": "bilhões", "es": "mil millones", "fr": "milliards", "de": "Milliarden", "it": "miliardi", "id": "miliar"},
}
ABBR = {
    "en": [(r"\be\.g\.", "for example"), (r"\bi\.e\.", "that is"), (r"\betc\.", "et cetera"), (r"\bvs\.?(?=\s)", "versus"), (r"\bDr\.", "Doctor"), (r"\bMr\.", "Mister"), (r"\bMrs\.", "Missus"), (r"\bMs\.", "Miss"),
           (r"\bU\.S\.A?\.?", "U S"), (r"\bU\.K\.", "U K"), (r"\bapprox\.", "approximately"), (r"\bno\.(?=\s*\d)", "number")],
    "vi": [(r"\bVD:", "Ví dụ:"), (r"\bvd:", "ví dụ:"), (r"\bv\.v\.", "vân vân"), (r"\bTP\.\s?HCM", "Thành phố Hồ Chí Minh"), (r"\bTP\.", "Thành phố"), (r"\bTS\.", "Tiến sĩ"), (r"\bGS\.", "Giáo sư"), (r"\bPGS\.", "Phó giáo sư"), (r"\bkhoảng\s*~", "khoảng")],
    "pt": [(r"\bex\.:", "por exemplo:"), (r"\betc\.", "etcetera"), (r"\bDr\.", "Doutor"), (r"\bSr\.", "Senhor"), (r"\bSra\.", "Senhora")],
    "es": [(r"\bp\. ej\.", "por ejemplo"), (r"\betc\.", "etcétera"), (r"\bDr\.", "Doctor"), (r"\bSr\.", "Señor"), (r"\bSra\.", "Señora")],
    "fr": [(r"\bp\. ex\.", "par exemple"), (r"\betc\.", "et cetera"), (r"\bM\.", "Monsieur"), (r"\bMme\.?", "Madame"), (r"\bDr\.", "Docteur")],
    "de": [(r"\bz\. ?B\.", "zum Beispiel"), (r"\bd\. ?h\.", "das heißt"), (r"\busw\.", "und so weiter"), (r"\bDr\.", "Doktor"), (r"\bca\.", "circa")],
    "it": [(r"\bad es\.", "ad esempio"), (r"\becc\.", "eccetera"), (r"\bDr\.", "Dottor"), (r"\bSig\.", "Signor")],
    "id": [(r"\bmis\.", "misalnya"), (r"\bdll\.", "dan lain-lain"), (r"\bdst\.", "dan seterusnya"), (r"\bdsb\.", "dan sebagainya"), (r"\bDr\.", "Dokter")],
}
SPELL = ("API", "LLM", "GPU", "CPU", "RAG", "URL", "JSON", "SQL", "CSV", "PDF", "HTML", "CSS", "SDK", "CLI", "MCP", "RAM", "SSD", "VPN", "USB", "TTS", "OCR", "SEO", "FAQ", "PNG", "SRT")


def _num_words(x, lang):
    return NUM[lang](x)


def _parse_num(tok, lang):
    """token like 1.250,50 / 1,250.50 / 3,5 / 5.5 -> (int part, frac digits or '')"""
    t = tok.replace(" ", " ").replace(" ", " ")
    thou, dec = THOU[lang], DEC[lang]
    m = re.fullmatch(r"\d{1,3}(?:%s\d{3})+(?:%s(\d+))?" % (re.escape(thou), re.escape(dec)), t)
    if m:
        ip = re.sub(r"\D", "", t.split(dec)[0]) if dec in t else re.sub(r"\D", "", t)
        return int(ip), m.group(1) or ""
    # the other separator style is common in technical text ("1,250" in vi, "1.250" in en): accept thousands groups of exactly 3 digits
    other = "," if thou == "." else "."
    m = re.fullmatch(r"\d{1,3}(?:%s\d{3})+" % re.escape(other), t)
    if m and other != dec: return int(re.sub(r"\D", "", t)), ""
    m = re.fullmatch(r"(\d+)[.,](\d+)", t)
    if m: return int(m.group(1)), m.group(2)
    if t.isdigit(): return int(t), ""
    return None


def _say_num(tok, lang, frac_sep=None):
    p = _parse_num(tok, lang)
    if not p: return tok
    ip, fr = p
    if ip > MAXINT: return tok
    s = _num_words(ip, lang)
    if fr:
        sep = frac_sep or W[lang]["point"]
        s += " " + sep + " " + " ".join(_num_words(int(d), lang) for d in fr)
    return s


NUMTOK = r"\d{1,3}(?:[.,   ]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?"


SAYDOT = {"ru": ("точка", "собака"), "tr": ("nokta", "et"), "ar": ("نقطة", "آت"), "hi": ("डॉट", "एट"), "ja": ("ドット", "アット"),
          "ko": ("닷", "골뱅이"), "th": ("ดอท", "แอท"), "zh": ("点", "艾特")}   # the other languages: only URLs / e-mails / acronyms (their engines read digits and % natively)


def _urls(t, lang):
    w = W[lang] if lang in W else {"dot": SAYDOT.get(lang, ("dot", "at"))[0], "at": SAYDOT.get(lang, ("dot", "at"))[1]}
    def dom(m):
        host = re.sub(r"^www\.", "", m.group(1).lower())
        return (" " + w["dot"] + " ").join(host.split("."))
    t = re.sub(r"https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?:[/?#][^\s)\]\u0080-\uffff]*)?", dom, t)
    def mail(m):
        return m.group(1) + " " + w["at"] + " " + (" " + w["dot"] + " ").join(m.group(2).lower().split("."))
    t = re.sub(r"\b([\w.+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)\b", mail, t)
    t = re.sub(r"\b(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|ai|dev|app|vn|br|de|fr|co|info|edu|gov))\b(?:/[^\s)\]\u0080-\uffff]*)?", lambda m: (" " + w["dot"] + " ").join(m.group(1).split(".")), t)
    return t


def _vm(m, lang, text=""):
    w = W[lang]
    pre = m.group(1) or m.group(3) or ""
    nums = m.group(2) or m.group(4)
    spoken = (" " + w["dot"] + " ").join(_num_words(int(p), lang) for p in nums.split("."))
    before = text[max(0, m.start() - 16):m.start()].lower().rstrip()
    say_ver = pre and not before.endswith(w["ver"].lower())   # "versión v2.3.1" must not say it twice
    return ((w["ver"] + " ") if say_ver else "") + spoken


def _dates(t, lang):
    w = W[lang]
    def d(m):
        y, mo, da = int(m.group(1)), int(m.group(2)), int(m.group(3))
        day_word = "ngày " if lang == "vi" and not t[max(0, m.start() - 6):m.start()].lower().rstrip().endswith("ngày") else ""
        if not (1 <= mo <= 12 and 1 <= da <= 31): return m.group(0)
        yw = _year(y, lang)
        if lang == "en": return "%s %s, %s" % (w["months"][mo - 1], _ord_en(da), yw)
        if lang == "vi": return "%s%s %s năm %s" % (day_word, _num_words(da, lang), w["months"][mo - 1], yw)
        if lang == "pt": return "%s de %s de %s" % (_num_words(da, lang), w["months"][mo - 1], yw)
        if lang == "es": return "%s de %s de %s" % (_num_words(da, lang), w["months"][mo - 1], yw)
        if lang == "fr": return "%s %s %s" % ("premier" if da == 1 else _num_words(da, lang), w["months"][mo - 1], yw)
        if lang == "de": return "%s. %s %s" % (_num_words(da, lang), w["months"][mo - 1], yw)
        if lang == "it": return "%s %s %s" % ("primo" if da == 1 else _num_words(da, lang), w["months"][mo - 1], yw)
        return "%s %s %s" % (_num_words(da, lang), w["months"][mo - 1], yw)
    return re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", d, t)


def _year(y, lang):
    if lang == "en" and 1100 <= y <= 2099 and y % 100 and not 2000 <= y <= 2009:
        a, b = divmod(y, 100)
        return _en(a) + " " + (("oh " + _en(b)) if b < 10 else _en(b))
    return _num_words(y, lang)


def _ord_en(n):
    s = _en(n)
    irr = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth", "twelve": "twelfth"}
    last = re.split(r"[ -]", s)[-1]
    if last in irr: return s[: len(s) - len(last)] + irr[last]
    if last.endswith("y"): return s[:-1] + "ieth"
    return s + "th"


def normalize(text, lang="en"):
    lang = _lang(lang)
    t = text
    if lang in W:
        w = W[lang]
        t = _dates(t, lang)
        t = _urls(t, lang)
        t = re.sub(r"\b([vV])?(\d{1,2}(?:\.\d{1,2}){2,})\b|\b([vV])(\d{1,2}\.\d{1,2})\b", lambda m: _vm(m, lang, t), t)
        for pat, rep in ABBR.get(lang, []):
            t = re.sub(pat, rep, t)
        # currency before numbers: $1,250 / 1.250 € / R$ 30 / 50.000đ / 20 USD
        def cur_pre(m):
            sym = m.group(1); num = m.group(2); suf = m.group(3) or ""
            name = _cur_name(sym, num, lang)
            if suf:   # $5k, $2M: "five thousand dollars"
                u = TOKEN_UNITS["K" if suf in "kK" else suf][lang]
                return _say_num(num, lang) + " " + u + " " + name
            return _money(num, lang, name)
        t = re.sub(r"(R\$|Rp|\$|€|£|¥)\s?(%s)(?:\s?([kKMB])\b)?" % NUMTOK, cur_pre, t)
        t = re.sub(r"(%s)\s?(€|₫|đ(?![a-zà-ỹ])|£|¥)" % NUMTOK, lambda m: _money(m.group(1), lang, _cur_name(m.group(2).replace("đ", "₫"), m.group(1), lang)), t)
        t = re.sub(r"(%s)\s?(USD|EUR|VND|BRL)\b" % NUMTOK, lambda m: _money(m.group(1), lang, _cur_name({"USD": "$", "EUR": "€", "VND": "₫", "BRL": "R$"}[m.group(2)], m.group(1), lang)), t)
        # percent
        t = re.sub(r"(%s)\s?%%" % NUMTOK, lambda m: _say_num(m.group(1), lang) + " " + w["pct"], t)
        # units
        for sym in sorted((k for k, v in UNITS.items() if v), key=len, reverse=True):
            t = re.sub(r"(%s)\s?%s(?![\w/])" % (NUMTOK, re.escape(sym)), lambda m, s=sym: _say_num(m.group(1), lang) + " " + UNITS[s].get(lang, s), t) if lang in UNITS[sym] else t
        # 128K / 1M / 2B context sizes and token counts
        t = re.sub(r"\b(\d+(?:[.,]\d+)?)\s?([KMB])\b(?!\w)", lambda m: _say_num(m.group(1), lang) + " " + TOKEN_UNITS[m.group(2)][lang], t)
        # negative numbers, remaining numbers
        t = re.sub(r"(?<![\w.,])-(%s)\b" % NUMTOK, lambda m: w["minus"] + " " + _say_num(m.group(1), lang), t)
        t = re.sub(r"(?<![\w])(%s)(?![\w])" % NUMTOK, lambda m: _say_num(m.group(0), lang), t)
        t = t.replace("&", {"en": " and ", "vi": " và ", "pt": " e ", "es": " y ", "fr": " et ", "de": " und ", "it": " e ", "id": " dan "}[lang])
        t = re.sub(r"\s*[→⇒]\s*", {"en": " to ", "vi": " thành ", "pt": " para ", "es": " a ", "fr": " vers ", "de": " zu ", "it": " a ", "id": " ke "}[lang], t)
    else:
        t = _urls(t, lang)
        t = re.sub(r"\b([vV])?(\d+(?:\.\d+){2,})\b", lambda m: m.group(0), t)
    # acronyms: spell the ones engines tend to read as a word
    t = re.sub(r"(?<![A-Za-z0-9])(%s)(?![A-Za-z0-9])" % "|".join(SPELL), lambda m: " ".join(m.group(1)), t)
    return re.sub(r"[ \t]{2,}", " ", t).strip()


def _money(num, lang, name):
    """1,250.50 -> 'one thousand two hundred fifty <name> fifty' (the cents as a plain number); no decimals -> 'N <name>'"""
    p = _parse_num(num, lang)
    if not p or p[0] > MAXINT: return num + " " + name
    ip, fr = p
    out = _num_words(ip, lang) + " " + name
    if fr.strip("0"): out += " " + _num_words(int((fr + "0")[:2]), lang)
    return out


def _cur_name(sym, num, lang):
    w = W[lang]
    p = _parse_num(num, lang)
    one = bool(p) and p[0] == 1 and not p[1]
    if one and sym in w["cur1"]: return w["cur1"][sym]
    return w["cur"].get(sym, sym)


if __name__ == "__main__":
    import sys
    print(normalize(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "en"))
