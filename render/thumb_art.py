"""Focal illustrations for render/thumbs.py, drawn with PIL inside a given box.
Long thumbnails may use numbers the script sources; `generic` art (Shorts posters) carries no numbers."""
CYAN, YELLOW, GREEN, WHITE, INK = (34, 211, 238), (250, 204, 21), (74, 222, 128), (240, 244, 250), (10, 14, 26)
RED, DIM, PANEL = (248, 113, 113), (88, 102, 140), (22, 32, 58)


# art labels in the channel's language (English art text on a German thumbnail is a mixed-language fail). Order: de fr pt-BR es id hi ja
_LANGS = ("de", "fr", "pt-BR", "es", "id", "hi", "ja")
_TR = {
    "2000 pages": ("2000 Seiten", "2000 pages", "2000 páginas", "2000 páginas", "2000 halaman", "2000 पेज", "2000ページ"),
    "20 chunks": ("20 Abschnitte", "20 extraits", "20 trechos", "20 fragmentos", "20 potongan", "20 टुकड़े", "20の断片"),
    "Send it all": ("Alles senden", "Tout envoyer", "Enviar tudo", "Enviar todo", "Kirim semua", "सब भेजें", "全部送る"),
    "full price": ("voller Preis", "plein tarif", "preço cheio", "precio completo", "harga penuh", "पूरी कीमत", "通常料金"),
    "cache read": ("aus Cache", "lu en cache", "lido do cache", "desde caché", "baca cache", "कैश से", "キャッシュ"),
    "new question: full price": ("neue Frage: voller Preis", "nouvelle question : plein tarif", "pergunta nova: preço cheio", "pregunta nueva: precio completo", "pertanyaan baru: harga penuh", "नया सवाल: पूरी कीमत", "新しい質問：通常料金"),
    "No cache": ("Ohne Cache", "Sans cache", "Sem cache", "Sin caché", "Tanpa cache", "बिना कैश", "キャッシュなし"),
    "Cached": ("Mit Cache", "Avec cache", "Com cache", "Con caché", "Pakai cache", "कैश के साथ", "キャッシュあり"),
    "Input": ("Eingabe", "Entrée", "Entrada", "Entrada", "Input", "इनपुट", "入力"),
    "Output": ("Ausgabe", "Sortie", "Saída", "Salida", "Output", "आउटपुट", "出力"),
    "gap up to": ("Abstand bis", "écart jusqu'à", "diferença até", "brecha hasta", "selisih hingga", "अंतर", "最大の差"),
    "between languages": ("zwischen Sprachen", "entre les langues", "entre idiomas", "entre idiomas", "antarbahasa", "भाषाओं के बीच", "言語間"),
    "up to 15×": ("bis 15×", "jusqu'à 15×", "até 15×", "hasta 15×", "hingga 15×", "15× तक", "最大15倍"),
    "gap between languages": ("Abstand zwischen Sprachen", "écart entre les langues", "diferença entre idiomas", "brecha entre idiomas", "selisih antarbahasa", "भाषाओं के बीच अंतर", "言語間の差"),
    "over 10 steps": ("über 10 Schritte", "en 10 étapes", "em 10 passos", "en 10 pasos", "dalam 10 langkah", "10 कदमों में", "10ステップで"),
    "Multi-agent": ("Multi-Agent", "Multi-agents", "Multiagente", "Multiagente", "Multi-agen", "कई एजेंट", "複数AI"),
    "Document": ("Dokument", "Document", "Documento", "Documento", "Dokumen", "दस्तावेज़", "文書"),
    "Chat so far": ("Bisheriger Chat", "Chat déjà fait", "Conversa", "Chat previo", "Obrolan", "अब तक चैट", "会話履歴"),
    "Left": ("Frei", "Reste", "Livre", "Libre", "Sisa", "बाकी", "残り"),
    "start": ("Anfang", "début", "início", "inicio", "awal", "शुरू", "最初"),
    "middle": ("Mitte", "milieu", "meio", "medio", "tengah", "बीच", "中央"),
    "end": ("Ende", "fin", "fim", "final", "akhir", "अंत", "最後"),
}


def L(lang, vi, en):
    if lang == "vi": return vi
    return _TR[en][_LANGS.index(lang)] if lang in _LANGS and en in _TR else en


def panel(cv, b, outline=DIM, fill=PANEL, width=5, r=22):
    cv.d.rounded_rectangle([int(v) for v in b], r, fill=fill, outline=outline, width=width)


def doc(cv, x, y, w, h, color=WHITE, lines=5):
    c = w * .28
    cv.d.polygon([(x, y), (x + w - c, y), (x + w, y + c), (x + w, y + h), (x, y + h)], fill=color)
    cv.d.polygon([(x + w - c, y), (x + w - c, y + c), (x + w, y + c)], fill=DIM)
    for k in range(lines):
        yy = y + h * .36 + k * h * .55 / lines
        cv.d.rounded_rectangle((int(x + w * .14), int(yy), int(x + w * (.86 if k % 2 == 0 else .66)), int(yy + max(3, h * .05))), 2, fill=DIM)


def arrow(cv, a, b, color=YELLOW, width=16):
    import math
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); h = width * 2.2
    end = (b[0] - h * math.cos(ang) * .8, b[1] - h * math.sin(ang) * .8)
    cv.d.line([a, end], fill=color, width=width)
    cv.d.polygon([b, (b[0] - h * math.cos(ang - .55), b[1] - h * math.sin(ang - .55)), (b[0] - h * math.cos(ang + .55), b[1] - h * math.sin(ang + .55))], fill=color)


def blocks(cv, b, cols, rows, colors, gap=10):
    x0, y0, x1, y1 = b; w = (x1 - x0 - gap * (cols - 1)) / cols; h = (y1 - y0 - gap * (rows - 1)) / rows
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * (w + gap); y = y0 + r * (h + gap)
            cv.d.rounded_rectangle((int(x), int(y), int(x + w), int(y + h)), 8, fill=colors(r * cols + c))


def hbars(cv, b, rows):
    """rows: (label, fraction, value, colour): label and value on one line, bar under it."""
    x0, y0, x1, y1 = b; each = (y1 - y0) / len(rows); px = int(min(58, max(42, each * .36)))
    if (x1 - x0) > (y1 - y0) * 2.5:   # wide band: label | bar | value on one line
        w = x1 - x0
        for k, (name, frac, value, col) in enumerate(rows):
            y = y0 + k * each; mid = y + each / 2 - px * .5
            cv.label(name, x0, mid, w * .27, px, WHITE)
            bx0, bx1 = x0 + w * .30, x0 + w * .82
            cv.d.rounded_rectangle((int(bx0), int(y + 8), int(bx1), int(y + each - 8)), 14, fill=PANEL)
            cv.d.rounded_rectangle((int(bx0), int(y + 8), int(bx0 + max(24, (bx1 - bx0) * frac)), int(y + each - 8)), 14, fill=col)
            cv.label(value, x1, mid, w * .16, px, col, right=True)
        return
    for k, (name, frac, value, col) in enumerate(rows):
        y = y0 + k * each; w = x1 - x0
        cv.label(name, x0, y + 4, w * .62, px, WHITE)
        cv.label(value, x1, y + 4, w * .34, px, col, right=True)
        top = y + px * 1.55
        cv.d.rounded_rectangle((x0, int(top), x1, int(y + each * .88)), 14, fill=PANEL)
        cv.d.rounded_rectangle((x0, int(top), int(x0 + max(24, w * frac)), int(y + each * .88)), 14, fill=col)


# ---------- context window ----------
def ctx_overflow(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    win = (x0 + w * .04, y0 + h * .34, x1 - w * .04, y1)
    for k, (fx, fy, s) in enumerate([(.10, .02, 1.0), (.42, .08, .85), (.72, .0, .95), (.27, .2, .7), (.60, .22, .6)]):   # pages falling out
        doc(cv, x0 + w * fx, y0 + h * fy, w * .16 * s, min(h * .2, w * .2) * s, (150, 80, 90) if k > 2 else RED, 3)
    panel(cv, win, CYAN, width=10)
    blocks(cv, (win[0] + 26, win[1] + 26, win[2] - 26, win[3] - 26), 5, 3, lambda i: CYAN if i > 4 else (40, 90, 120))


def ctx_budget(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b
    hbars(cv, b, [(L(lang, "Tài liệu", "Document"), .25, "50K", CYAN), (L(lang, "Đã chat", "Chat so far"), .15, "30K", YELLOW),
                  (L(lang, "Còn lại", "Left"), .60, "120K", GREEN)])


def ctx_middle(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; n = 9
    gap = w * .018; bw = (w - gap * (n - 1)) / n; floor = y1 - 70
    for i in range(n):   # schematic U shape from "Lost in the Middle": no values claimed
        t = abs(i - (n - 1) / 2) / ((n - 1) / 2); bh = (floor - y0) * (.28 + .72 * t ** 1.6)
        cv.d.rounded_rectangle((int(x0 + i * (bw + gap)), int(floor - bh), int(x0 + i * (bw + gap) + bw), int(floor)), 10, fill=GREEN if t > .7 else YELLOW if t > .3 else RED)
    for fx, s, col in ((.16, L(lang, "đầu", "start"), GREEN), (.5, L(lang, "giữa", "middle"), RED), (.84, L(lang, "cuối", "end"), GREEN)):
        cv.label(s, x0 + w * fx, floor + 18, w * .33, 46, col, center=True)


# ---------- RAG ----------
def rag_funnel(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; wide = w > h * 1.6
    if wide:
        pile, cards = (x0, y0, x0 + w * .30, y1 - 64), (x0 + w * .70, y0, x1, y1 - 64)
    else:
        pile, cards = (x0 + w * .16, y0, x1 - w * .16, y0 + h * .36), (x0 + w * .08, y0 + h * .62, x1 - w * .08, y1 - 64)
    pw = (pile[2] - pile[0]) * .72; ph = (pile[3] - pile[1]) - 40
    for k in range(5): doc(cv, pile[0] + k * (pile[2] - pile[0] - pw) / 4, pile[1] + (4 - k) * 10, pw, ph, (170, 180, 205) if k < 4 else WHITE, 6)
    for k in range(3):
        cw = (cards[2] - cards[0] - 32) / 3; x = cards[0] + k * (cw + 16)
        doc(cv, x, cards[1] + 20, cw, cards[3] - cards[1] - 30, GREEN, 4)
    if wide:
        arrow(cv, (pile[2] + 30, y0 + h * .4), (cards[0] - 30, y0 + h * .4), width=24)
        if not generic:
            cv.label(L(lang, "2000 trang", "2000 pages"), (pile[0] + pile[2]) / 2, y1 - 48, w * .3, 46, WHITE, center=True)
            cv.label(L(lang, "20 đoạn", "20 chunks"), (cards[0] + cards[2]) / 2, y1 - 48, w * .3, 46, GREEN, center=True)
    else:
        arrow(cv, ((x0 + x1) / 2, pile[3] + (14 if generic else 76)), ((x0 + x1) / 2, cards[1]), width=26)
        if not generic:
            cv.label(L(lang, "2000 trang", "2000 pages"), (x0 + x1) / 2, pile[3] + 16, w * .8, 46, WHITE, center=True)
            cv.label(L(lang, "20 đoạn", "20 chunks"), (x0 + x1) / 2, y1 - 48, w * .8, 50, GREEN, center=True)


def rag_grid(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; wide = (x1 - x0) > (y1 - y0) * 1.6
    cols, rows = (20, 4) if wide else (8, 8); hot = {7, 19, 26, 44, 52} if wide else {10, 21, 35, 44, 57}
    gx, gy = (x1 - x0) / cols, (y1 - y0) / rows
    for i in range(cols * rows):
        x, y = x0 + (i % cols) * gx, y0 + (i // cols) * gy
        doc(cv, x + gx * .1, y + gy * .06, gx * .72, gy * .86, GREEN if i in hot else (74, 88, 124), 3)


def rag_tokens(cv, b, lang, generic=False):
    hbars(cv, b, [(L(lang, "Đưa cả bộ", "Send it all"), 1.0, "800K", RED), (L(lang, "Chỉ 20 đoạn", "20 chunks"), .02, "16K", GREEN)])


# ---------- prompt caching ----------
def cache_price(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w = x1 - x0; floor = y1 - 70
    for fx, frac, col, value, name in ((.0, 1.0, RED, "1×", L(lang, "giá đủ", "full price")), (.52, .1, GREEN, "0,1×" if lang == "vi" else "0.1×", L(lang, "đọc cache", "cache read"))):
        x = x0 + w * fx; bw = w * .48; top = floor - (floor - y0 - 90) * frac
        cv.d.rounded_rectangle((int(x), int(top), int(x + bw), int(floor)), 16, fill=col)
        cv.label(value, x + bw / 2, top - 86, bw, 64, col, center=True)
        cv.label(name, x + bw / 2, floor + 18, bw, 44, WHITE, center=True)


def cache_prefix(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    cut = y0 + h * .70
    panel(cv, (x0, y0, x1, cut - 14), GREEN, width=10)
    blocks(cv, (x0 + 24, y0 + 24, x1 - 24, cut - 38), 6 if w > h else 4, 3 if w < h * 1.6 else 2, lambda i: GREEN)
    panel(cv, (x0, cut + 14, x1, y1), YELLOW, width=8)
    if generic:
        blocks(cv, (x0 + 24, cut + 38, x0 + w * .5, y1 - 24), 3, 1, lambda i: YELLOW)
    else:
        cv.label(L(lang, "câu hỏi mới: giá đủ", "new question: full price"), (x0 + x1) / 2, (cut + 14 + y1) / 2 - 24, w - 60, 44, YELLOW, center=True)


def cache_total(cv, b, lang, generic=False):
    c = lambda s: s if lang == "vi" else s.replace(",", ".")
    hbars(cv, b, [(L(lang, "Không cache", "No cache"), 1.0, "200K", RED), (L(lang, "Có cache", "Cached"), 31.5 / 200, c("31,5K"), GREEN)])


# ---------- tokens ----------
def tok_bytes(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    for row, (ch, col) in enumerate((("a", GREEN), ("ệ", RED))):
        y = y0 + row * h / 2; bh = h / 2 - 24; data = ch.encode("utf-8")
        panel(cv, (x0, y, x0 + w * .28, y + bh), col, width=8)
        cv.glyph(ch, x0 + w * .14, y + bh / 2, min(w * .2, bh * .62), WHITE)
        cell = w * .66 / 3
        for k, byte in enumerate(data):
            x = x0 + w * .34 + k * cell
            cv.d.rounded_rectangle((int(x), int(y + bh * .16), int(x + cell - 14), int(y + bh * .84)), 14, fill=col)
            if not generic: cv.label(f"{byte:02X}", x + (cell - 14) / 2, y + bh / 2 - 24, cell - 28, 46, INK, center=True, slab_bg=col)


def tok_spread(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w = x1 - x0; floor = y1 - 80
    if w > (y1 - y0) * 2.5:   # wide band: number on the left, tall bars on the right
        cv.label(L(lang, "chênh tới", "gap up to"), x0, y0 + 30, w * .3, 52, WHITE)
        cv.label("15×", x0, y0 + 100, w * .3, 130, YELLOW)
        for i, f in enumerate((.07, .16, .28, .45, 1.0)):
            x = x0 + w * .34 + i * w * .132
            cv.d.rounded_rectangle((int(x), int(floor - (floor - y0) * f), int(x + w * .11), int(floor)), 12, fill=RED if f == 1 else CYAN)
        cv.label(L(lang, "giữa các ngôn ngữ", "between languages"), x0 + w * .66, floor + 18, w * .66, 46, WHITE, center=True)
        return
    heights = (.07, .16, .28, .45, 1.0)
    for i, f in enumerate(heights):
        bw = w / 5 - 18; x = x0 + i * w / 5
        cv.d.rounded_rectangle((int(x), int(floor - (floor - y0 - 100) * f), int(x + bw), int(floor)), 12, fill=RED if f == 1 else CYAN)
    cv.label(L(lang, "tới 15×", "up to 15×"), x0, y0, w * .66, 76, YELLOW)
    cv.label(L(lang, "chênh giữa các ngôn ngữ", "gap between languages"), (x0 + x1) / 2, floor + 22, w, 44, WHITE, center=True)


def tok_price(cv, b, lang, generic=False):
    hbars(cv, b, [(L(lang, "Token vào", "Input"), .2, "$3", CYAN), (L(lang, "Token ra", "Output"), 1.0, "$15", RED)])


def tok_chips(cv, b, lang, generic=True):   # number-free: a line of text cut into pieces
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    rows = ((.34, .2, .4), (.22, .3, .16, .24), (.46, .5))
    cols = (CYAN, YELLOW, GREEN, RED)
    k = 0
    for r, parts in enumerate(rows):
        x = x0; total = sum(parts)
        for p in parts:
            pw = (w - 14 * (len(parts) - 1)) * p / total
            cv.d.rounded_rectangle((int(x), int(y0 + r * h / 3 + 8), int(x + pw), int(y0 + (r + 1) * h / 3 - 8)), 18, fill=cols[k % 4]); x += pw + 14; k += 1


# ---------- agents ----------
def node(cv, x, y, s, col, kind):
    panel(cv, (x - s / 2, y - s / 2, x + s / 2, y + s / 2), col, col, 8)
    if kind == "chip":
        for k in (-1, 0, 1):
            cv.d.line([(x + k * s * .13, y - s * .36), (x + k * s * .13, y + s * .36)], fill=INK, width=7)
        panel(cv, (x - s * .22, y - s * .22, x + s * .22, y + s * .22), INK, INK, 2, 8)
    elif kind == "term":
        cv.d.line([(x - s * .28, y - s * .18), (x - s * .06, y), (x - s * .28, y + s * .18)], fill=INK, width=14)
        cv.d.line([(x + s * .02, y + s * .2), (x + s * .3, y + s * .2)], fill=INK, width=14)
    else:
        doc(cv, x - s * .24, y - s * .32, s * .48, s * .64, INK, 4)

def agent_decay(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w = x1 - x0; floor = y1 - 70; top = y0 + 90
    for i in range(10):
        p = .95 ** (i + 1); bw = w / 10 - 10; x = x0 + i * w / 10
        cv.d.rounded_rectangle((int(x), int(floor - (floor - top) * (p - .4) / .55), int(x + bw), int(floor)), 8, fill=RED if i == 9 else CYAN)
    cv.label("95%", x0, y0, w * .4, 66, CYAN)
    cv.label("≈60%", x1, y0, w * .4, 66, RED, right=True)
    cv.label(L(lang, "qua 10 bước", "over 10 steps"), (x0 + x1) / 2, floor + 18, w, 46, WHITE, center=True)


def agent_loop(cv, b, lang, generic=False):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx = w * .36; ry = h * .34
    if w > h * 2.5:   # wide band: three big steps in a row with the return arrow underneath
        s = min(h * .78, w * .2); mid = y0 + s / 2
        xs = [x0 + s / 2, cx, x1 - s / 2]
        for a, c in ((0, 1), (1, 2)): arrow(cv, (xs[a] + s / 2 + 24, mid), (xs[c] - s / 2 - 24, mid), width=22)
        cv.d.line([(xs[2], mid + s / 2), (xs[2], y1 - 14), (xs[0], y1 - 14)], fill=YELLOW, width=18)
        arrow(cv, (xs[0], y1 - 8), (xs[0], mid + s / 2 + 8), width=18)
        for x, col, kind in zip(xs, (CYAN, GREEN, WHITE), ("chip", "term", "doc")): node(cv, x, mid, s, col, kind)
        return
    cv.d.ellipse((int(cx - rx), int(cy - ry), int(cx + rx), int(cy + ry)), outline=YELLOW, width=18)
    s = min(w, h) * .34
    nodes = [(cx, cy - ry, CYAN, "chip"), (cx + rx, cy + ry * .5, GREEN, "term"), (cx - rx, cy + ry * .5, WHITE, "doc")]
    for x, y, col, kind in nodes:
        x = min(max(x, x0 + s / 2), x1 - s / 2); y = min(max(y, y0 + s / 2), y1 - s / 2)
        node(cv, x, y, s, col, kind)
    arrow(cv, (cx - 10, cy + ry), (cx - 70, cy + ry), width=18)


def agent_cost(cv, b, lang, generic=False):
    hbars(cv, b, [("Chat", 1 / 15, "1×", CYAN), ("Agent", 4 / 15, "≈4×", YELLOW), (L(lang, "Nhiều agent", "Multi-agent"), 1.0, "≈15×", RED)])


# ---------- project memory file ----------
def memory_file(cv, b, lang, generic=True):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    panel(cv, b, CYAN, width=8)
    cv.label("CLAUDE.md", x0 + 40, y0 + 34, w - 80, 60, YELLOW)
    for k in range(4):
        y = y0 + 130 + k * (h - 160) / 4
        cv.d.ellipse((int(x0 + 44), int(y), int(x0 + 74), int(y + 30)), fill=GREEN)
        cv.d.rounded_rectangle((int(x0 + 98), int(y + 4), int(x0 + w * (.9 if k % 2 == 0 else .7)), int(y + 28)), 8, fill=DIM)


# slug -> the three long-thumbnail ideas (variants a, b, c) and the two number-free poster ideas
LONG = {"context-windows": (ctx_overflow, ctx_budget, ctx_middle), "rag": (rag_funnel, rag_grid, rag_tokens),
        "caching": (cache_price, cache_prefix, cache_total), "tokens": (tok_bytes, tok_spread, tok_price),
        "agents": (agent_decay, agent_loop, agent_cost)}
SHORT = {"rag": (rag_funnel, rag_grid), "caching": (cache_prefix, cache_prefix), "tokens": (tok_chips, ctx_overflow),
         "agents": (agent_loop, agent_loop), "ctx-tips": (memory_file, memory_file)}
