"""Per-article cover art (16:9 SVG) built ONLY from the article's own text: its table, code block, process steps,
takeaway bullets or FAQ. No stock images, no brand logos, no invented numbers. Used for guide cards and the article hero.
The layout follows the article's front-matter `format`, so neighbouring cards do not share one template."""
import unicodedata
import functools
import subprocess
import json
import html
import re

W, H = 800, 450
BG, PANEL, PANEL2, LINE = "#0a0e1a", "#121a30", "#18223d", "#243052"
TEXT, MUTED, ONACC = "#e8edf8", "#93a1bf", "#04121a"
OK, BAD = "#79c295", "#ea8d99"
FONT = "Inter,system-ui,'Segoe UI',Roboto,'Noto Sans','Noto Sans Arabic','Noto Sans Devanagari','Noto Sans Thai',sans-serif"
MONO = "'JetBrains Mono',ui-monospace,Menlo,Consolas,monospace"


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s or "")
    return re.sub(r"[*_`]+", "", s).strip()


def _wide(c):
    return "⺀" <= c <= "鿿" or "가" <= c <= "힯" or "＀" <= c <= "｠"


# break units for scripts written without spaces: a Latin word / number stays whole, a Thai syllable keeps its vowels and tone marks
CLUSTER = r"[A-Za-z0-9]+(?:[._'-][A-Za-z0-9]+)*|[\u0e40-\u0e44]?[\s\S][\u0e30-\u0e3a\u0e45\u0e47-\u0e4e]*"


_SEG = ("require('readline').createInterface({input:process.stdin}).on('line',l=>process.stdout.write(JSON.stringify("
        "[...new Intl.Segmenter('th',{granularity:'word'}).segment(JSON.parse(l))].map(x=>x.segment))+'\\n'))")
_node = None


@functools.lru_cache(maxsize=None)
def thai_words(s):
    """Thai has no spaces between words and SVG text does not wrap: ask ICU (node's Intl.Segmenter) where the words are.
    Spaces stay as their own items. Without node: syllable-like clusters, as before."""
    global _node
    try:
        if _node is None:
            _node = subprocess.Popen(["node", "-e", _SEG], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8")
        _node.stdin.write(json.dumps(s) + "\n"); _node.stdin.flush()
        return tuple(json.loads(_node.stdout.readline()))
    except (OSError, ValueError):
        _node = False
        return tuple(re.findall(CLUSTER + r"|\s", s))


def is_thai(s):
    return any("\u0e00" <= c <= "\u0e7f" for c in s)


def _units(s):
    # non-spacing marks (Devanagari virama / Thai vowels above and below) take no width
    return sum(0.0 if unicodedata.category(c) == "Mn" else 1.75 if _wide(c) else 1.0 for c in s)


def fit(s, px, size, lines=1):
    """wrap to <= `lines` lines of about `px` pixels; ellipsis when cut. Character-width estimate, deliberately generous."""
    limit = max(3, px / (size * 0.57))
    words = s.split()
    if is_thai(s):
        words, sep = list(thai_words(s)), ""
    elif any(_wide(c) for c in s) or any("฀" <= c <= "๿" for c in s):
        words, sep = re.findall(CLUSTER, s), ""
    else:
        sep = " "
    out, cur, cut = [], "", False
    for w in words:
        t = (cur + sep + w) if cur else w
        if _units(t) <= limit:
            cur = t
            continue
        if cur:
            out.append(cur)
        cur = w
        while _units(cur) > limit:
            cur, cut = cur[:-1], True
        if len(out) >= lines:
            break
    if cur and len(out) < lines:
        out.append(cur)
    if cut or len(sep.join(out).replace(" ", "")) < len(s.replace(" ", "")):
        if out:
            last = out[-1]
            while last and _units(last) > limit - 1:
                last = last[:-1]
            out[-1] = last.rstrip(" .,;:-") + "…"
    return out or [""]


def shrink(s, px, size, height, least=13):
    """Largest size (<= size) at which the whole label fits a px x height box -> (rows, size). Cut only below `least`."""
    for sz in range(size, least - 1, -1):
        ls = fit(s, px, sz, max(1, int(height // (sz * 1.2))))
        if not ls[-1].endswith("…") or s.rstrip().endswith("…"):
            break
    return ls, sz


class Canvas:
    def __init__(self, rtl):
        self.rtl, self.p = rtl, []

    def x(self, x, w=0):
        return W - x - w if self.rtl else x

    def rect(self, x, y, w, h, fill, r=14, stroke=None, sw=2, op=1):
        self.p.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="%d" fill="%s"%s%s/>' % (
            self.x(x, w), y, w, h, r, fill, ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else "", ' fill-opacity="%s"' % op if op != 1 else ""))

    def circle(self, x, y, r, fill):
        self.p.append('<circle cx="%.0f" cy="%.0f" r="%d" fill="%s"/>' % (self.x(x), y, r, fill))

    def path(self, pts, color, sw=3):
        d = "M" + " L".join("%.0f %.0f" % (self.x(a), b) for a, b in pts)
        self.p.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % (d, color, sw))

    def text(self, x, y, s, size=26, fill=TEXT, weight=500, mid=False, mono=False):
        anchor = "middle" if mid else "start"
        extra = ' direction="rtl"' if self.rtl and not mono else ""
        if mono and self.rtl:   # code stays left-to-right, right-aligned in the mirrored layout
            anchor = "end"
        self.p.append('<text x="%.0f" y="%.0f" font-family="%s" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s"%s xml:space="preserve">%s</text>' % (
            self.x(x), y, MONO if mono else FONT, size, weight, fill, anchor, extra, html.escape(s, quote=False)))

    def lines(self, x, y, rows, size=26, fill=TEXT, weight=500, mid=False, lh=1.3):
        for i, r in enumerate(rows):
            self.text(x, y + i * size * lh, r, size, fill, weight, mid)

    def mark(self, x, y, ok, color):
        """tick or cross centred in the mirrored position (the shape itself is never mirrored)"""
        cx = self.x(x)
        d = "M%d %d l8 8 l15 -17" % (cx - 11, y) if ok else "M%d %d l18 18 M%d %d l-18 18" % (cx - 9, y - 9, cx + 9, y - 9)
        self.p.append('<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (d, color))

    def svg(self, color, label):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
                '<defs><radialGradient id="g" cx="%d%%" cy="0%%" r="90%%"><stop offset="0" stop-color="%s" stop-opacity=".07"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>'
                '<rect width="%d" height="%d" fill="%s"/><rect width="%d" height="%d" fill="url(#g)"/>%s</svg>'
                % (W, H, W, H, html.escape(label), 90 if self.rtl else 10, color, color, W, H, BG, W, H, "".join(self.p)))


class Raster(Canvas):
    """same drawing calls painted with Pillow: the 1200x630 social image. svg() returns the PIL image."""
    S, DX = 1.4, 40
    fonts = ("", "")   # (text font file, mono font file), set by the caller

    def __init__(self, rtl):
        from PIL import Image, ImageDraw
        super().__init__(rtl)
        self.im = Image.new("RGB", (1200, 630), BG)
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def _p(self, x, y):
        return (self.DX + x * self.S, y * self.S)

    def rect(self, x, y, w, h, fill, r=14, stroke=None, sw=2, op=1):
        x = self.x(x, w)
        rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
        self.d.rounded_rectangle([self._p(x, y), self._p(x + w, y + h)], r * self.S, fill=rgb + (int(255 * op),), outline=stroke, width=round(sw * self.S) if stroke else 0)

    def circle(self, x, y, r, fill):
        x = self.x(x)
        self.d.ellipse([self._p(x - r, y - r), self._p(x + r, y + r)], fill=fill)

    def _line(self, pts, color, sw):
        self.d.line([self._p(a, b) for a, b in pts], fill=color, width=max(1, round(sw * self.S)), joint="curve")

    def path(self, pts, color, sw=3):
        self._line([(self.x(a), b) for a, b in pts], color, sw)

    def text(self, x, y, s, size=26, fill=TEXT, weight=500, mid=False, mono=False):
        from PIL import ImageFont
        file = self.fonts[1 if mono and not any(_wide(c) for c in s) else 0]
        px = size * self.S
        f = ImageFont.truetype(file, round(px))
        room = _units(s) * px * 0.57   # the width fit() planned for; a wider font is scaled down into it
        w = self.d.textlength(s, font=f)
        if w > room > 0:
            f = ImageFont.truetype(file, int(px * room / w))
        anchor = "ms" if mid else "rs" if self.rtl else "ls"
        self.d.text(self._p(self.x(x), y), s, font=f, fill=fill, anchor=anchor, stroke_width=1 if weight >= 700 else 0, stroke_fill=fill)

    def mark(self, x, y, ok, color):
        cx = self.x(x)
        if ok:
            self._line([(cx - 11, y), (cx - 3, y + 8), (cx + 12, y - 9)], color, 4)
        else:
            self._line([(cx - 9, y - 9), (cx + 9, y + 9)], color, 4)
            self._line([(cx + 9, y - 9), (cx - 9, y + 9)], color, 4)

    def svg(self, color, label):
        return self.im


# ---------------------------------------------------------------- data taken from the article
def tables(body):
    out, cur, fence = [], [], False
    for ln in body.split("\n") + [""]:
        if ln.startswith("```"):
            fence = not fence
        if not fence and ln.strip().startswith("|"):
            cells = [plain(c) for c in ln.strip().strip("|").split("|")]
            if not all(re.match(r"^:?-+:?$", c) for c in cells if c):
                cur.append(cells)
        elif cur:
            if len(cur) >= 3:
                out.append(cur)
            cur = []
    return out


def codes(body):
    return [[l.rstrip() for l in m.group(2).split("\n") if l.strip()] for m in re.finditer(r"^```(\w*)\n(.*?)^```", body, re.M | re.S)]


def bullets(body):
    for m in re.finditer(r"(?:^(?:[-*]|\d+\.)\s+.+\n?){3,}", body, re.M):
        raw = [re.sub(r"^(?:[-*]|\d+\.)\s+(?:\[[ x]\]\s*)?", "", x) for x in m.group(0).strip().split("\n")]
        if sum(x.startswith(("[", "http")) for x in raw) * 2 < len(raw):
            return [plain(x) for x in raw]
    return []


def questions(body):
    return [plain(q) for q in re.findall(r"^### (.+\?|.+？|.+؟)\s*$", body, re.M)]


# ---------------------------------------------------------------- layouts (each returns True when it had the data)
def lay_table(c, d, color):
    """Excerpt of the first rows of the table, but EVERY column: a comparison that loses an option is wrong."""
    t = d["table"]
    if not t or not 2 <= len(t[0]) <= 4:   # 5+ columns can't be read at this size: another layout is used
        return False
    cols = len(t[0])
    widths = {2: [270, 430], 3: [210, 245, 245], 4: [175, 175, 175, 175]}[cols]
    size = 19 if cols == 4 else 21 if cols == 3 else 24
    rows = t[:4 if len(t) > 3 else 3]
    rh = min(96, 370 // len(rows))
    y = (H - rh * len(rows)) // 2
    c.rect(36, y - 8, 728, rh * len(rows) + 16, PANEL, 18, LINE)
    for r, row in enumerate(rows):
        x = 50
        if r == 0:
            c.rect(44, y, 712, rh - 6, color, 12, op=0.16)
        elif r > 1:
            c.path([(52, y + r * rh - 3), (748, y + r * rh - 3)], LINE, 1)
        for k in range(cols):
            cell = row[k] if k < len(row) else ""
            ls, cs = shrink(cell, widths[k] - 18, size, rh - 6, 11)
            c.lines(x + 8, y + r * rh + rh / 2 + 4 - int((len(ls) - 1) * cs * 0.59), ls, cs, color if r == 0 else (TEXT if k == 0 else MUTED), 700 if r == 0 or k == 0 else 500, lh=1.18)
            x += widths[k]
    return True


def lay_tree(c, d, color):
    t = d["table"]
    if not t or len(t[0]) > 3 or len(t) < 3:
        return False
    rows = t[1:4]
    c.rect(36, 165, 190, 120, PANEL2, 18, color, 3)
    q, qs = shrink(t[0][0], 170, 24, 90) if t[0][0] else (["?"], 64)
    c.lines(131, 233 - int((len(q) - 1) * qs * 0.6) if t[0][0] else 240, q, qs, TEXT, 700, True, 1.2)
    for i, row in enumerate(rows):
        y = 40 + i * 132
        c.path([(226, 225), (262, 225), (262, y + 53), (298, y + 53)], color)
        c.rect(298, y, 466, 106, PANEL, 16, LINE)
        head, hs = shrink(row[0], 436, 22, 28, 12)
        c.lines(318, y + 34, head, hs, MUTED, 500)
        ls, bs = shrink(row[1], 436, 24, 58, 12)
        c.lines(318, y + 68 + (6 if len(ls) == 1 else 0), ls, bs, TEXT, 700, lh=1.2)
    return True


def lay_code(c, d, color):
    code = d["code"]
    if not code or len(code) < 3:
        return False
    c.rect(36, 36, 728, 378, "#060a14", 18, LINE)
    for i, col in enumerate((BAD, "#d9bd6a", OK)):
        c.circle(66 + i * 26, 66, 7, col)
    c.path([(38, 96), (762, 96)], LINE, 2)
    rows = []
    for ln in code[:8]:
        ln = ln.replace("\t", "  ")
        hot = bool(re.match(r"^\s*([#$>]|//|\w[\w ]{0,18}:)", ln))
        fs = max(15, min(24, int(680 / (max(_units(ln), 1) * 0.61))))
        room = int(680 / (fs * 0.61))
        while True:
            cut = len(ln)
            if _units(ln) > room:
                cut = len(ln)
                while _units(ln[:cut]) > room:
                    cut -= 1
                sp = ln.rfind(" ", cut // 2, cut)
                cut = sp if sp > 0 else cut
            rows.append((ln[:cut], fs, hot))
            if cut >= len(ln):
                break
            ln = "  " + ln[cut:].lstrip()
    # rows that do not fit in the window are left out (it is an excerpt)
    step = max(26, min(36, 262 // max(len(rows) - 1, 1)))
    for i, (ln, fs, hot) in enumerate(rows[:262 // step + 1]):
        c.text(60, 134 + i * step, ln, fs, color if hot else TEXT, 500, mono=True)
    return True


def lay_flow(c, d, color):
    steps = d["steps"][:5]
    if len(steps) < 3:
        return False
    n = len(steps)
    gap = 12
    bw = (728 - gap * (n - 1)) / n
    for i, s in enumerate(steps):
        x = 36 + i * (bw + gap)
        y = 82 if i % 2 == 0 else 162
        if i < n - 1:
            ny = 82 if (i + 1) % 2 == 0 else 162
            c.path([(x + bw / 2, y + 100), (x + bw + gap + bw / 2, ny + 100)], LINE, 4)
        c.rect(x, y, bw, 210, PANEL, 18, color if i == 0 else LINE, 3 if i == 0 else 2)
        c.circle(x + bw / 2, y + 44, 24, color)
        c.text(x + bw / 2, y + 53, str(i + 1), 26, ONACC, 800, True)
        size = 24 if n < 5 else 21
        ls, fs = shrink(s, bw - 14, size, 105)
        c.lines(x + bw / 2, y + 104, ls, fs, TEXT, 600, True, 1.2)
    return True


def lay_checks(c, d, color, bad=False):
    items = d["bullets"][:4]
    if len(items) < 3:
        return False
    rh = 94
    y = (H - rh * len(items) + 12) // 2
    for i, s in enumerate(items):
        yy = y + i * rh
        c.rect(36, yy, 728, rh - 12, PANEL, 16, LINE)
        mark = BAD if bad else OK
        c.rect(56, yy + 21, 40, 40, mark, 10, op=0.18)
        c.mark(76, yy + 41, not bad, mark)
        ls, fs = shrink(s, 620, 24, 68)
        c.lines(116, yy + 49 - (len(ls) - 1) * fs * 0.6, ls, fs, TEXT, 500, lh=1.2)
    return True


def lay_mistakes(c, d, color):
    return lay_checks(c, d, color, bad=True)


def lay_chat(c, d, color):
    qs = d["questions"][:3]
    if len(qs) < 3:
        return False
    for i, q in enumerate(qs):
        y = 44 + i * 128
        left = 36 if i % 2 == 0 else 154
        c.rect(left, y, 610, 108, PANEL if i % 2 == 0 else PANEL2, 24, color if i == 0 else LINE)
        ls, fs = shrink(q, 560, 28, 80)
        c.lines(left + 26, y + 62 - int((len(ls) - 1) * fs * 0.62), ls, fs, TEXT, 600, lh=1.25)
    return True


def lay_cards(c, d, color):
    t = d["table"]
    if not t or len(t[0]) > 3 or len(t) < 5 or len(t[0]) < 2:
        return False
    for i, row in enumerate(t[1:5]):
        x, y = 36 + (i % 2) * 372, 36 + (i // 2) * 196
        c.rect(x, y, 356, 182, PANEL, 18, LINE)
        c.rect(x + 20, y + 20, 44, 6, color, 3)
        head, hs = shrink(row[0], 316, 27, 66)
        c.lines(x + 20, y + 62, head, hs, TEXT, 800, lh=1.15)
        top = 62 + int(hs * 1.15) * len(head) + 12
        body, bs = shrink(row[1], 316, 23, 182 - top + 12)
        c.lines(x + 20, y + top, body, bs, MUTED, 500, lh=1.28)
    return True


LAYOUTS = {"table": lay_table, "tree": lay_tree, "code": lay_code, "flow": lay_flow, "checks": lay_checks,
           "mistakes": lay_mistakes, "chat": lay_chat, "cards": lay_cards}
BY_FORMAT = {   # first layout the article has data for wins
    "head-to-head": ("table", "flow"), "decision-tree": ("tree", "flow"), "mini-project": ("code", "flow"),
    "teardown": ("code", "table", "flow"), "troubleshooting": ("flow", "code"), "mistakes": ("mistakes", "table", "flow"),
    "checklist": ("checks", "flow"), "qa-interview": ("chat", "table", "flow"), "myth-fact": ("cards", "table", "flow"),
    "glossary": ("cards", "table", "flow"), "experiment": ("table", "code", "flow"), "story-case": ("table", "flow"),
    "explainer-deep": ("flow", "table"), "catalog": ("code", "table", "flow"),
}


def cover(body, fmt, steps, color, label, rtl=False, canvas=Canvas):
    """SVG string, or None when the article has nothing to draw (the caller keeps its old fallback)."""
    t = tables(body)
    cs = codes(body)
    d = {"table": t[0] if t else None, "code": next((x for x in cs if len(x) >= 4), cs[0] if cs else None),
         "steps": [plain(s) for s in steps], "bullets": bullets(body), "questions": questions(body)}
    order = BY_FORMAT.get(fmt, ("flow", "table", "code", "checks")) + ("flow", "table", "checks")
    for name in order:
        c = canvas(rtl)
        if LAYOUTS[name](c, d, color):
            return c.svg(color, label)
    return None
