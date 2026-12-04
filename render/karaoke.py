"""Word-timed karaoke subtitles for the 16:9 long-form renderer (render_long.py).

cues(words, font, maxw)  -> list of cues built from script-aligned word timestamps [(word, start, end)]:
    * break at sentence ends / commas / before function words, never inside a known compound ("mô hình", "trí tuệ nhân tạo")
    * <= 2 lines, <= LINE_CH characters and <= maxw px per line, each cue 1.0-3.5 s on screen
draw(im, cue, t, font)   -> draws the cue on a PIL RGB image at cue-relative time t:
    translucent blurred plate in the bottom safe zone, spoken words white, upcoming words dimmed,
    current word in the accent colour with a fade-in, a 4% scale-up and an underline that grows with the word.
srt_text(cue)            -> the cue's lines joined with newlines.
No line re-flow during a cue (positions are fixed when the cue is built), so nothing jumps.
"""
import re
import langs
from PIL import Image, ImageFilter, ImageDraw

LINE_CH, MIN_DUR, MAX_DUR, LEAD = 42, 1.0, 3.5, 0.04
SENT = re.compile(r"[.!?…।。！？]['\")\]」』）]*$"); CLAUSE = re.compile(r"[,;:—–、：]['\")\]」』）]*$")
FUNC = {  # a cue/line may start before these (vi + pt/fr/de/en)
    "và", "nhưng", "thì", "là", "của", "để", "cho", "với", "khi", "nếu", "rồi", "mà", "nên", "vì", "trong", "từ", "đến", "bằng", "như",
    "hay", "hoặc", "nhờ", "sau", "trước", "giúp", "thay", "cũng", "còn", "chỉ", "vẫn", "ở", "tại", "về", "theo", "do", "bởi",
    "e", "mas", "que", "para", "com", "quando", "se", "porque", "como", "ou", "em", "de", "do", "da",
    "et", "mais", "pour", "avec", "quand", "si", "parce", "comme", "ou", "dans", "qui",
    "und", "aber", "dass", "für", "mit", "wenn", "weil", "wie", "oder", "in", "der", "die", "das",
    "and", "but", "that", "for", "with", "when", "if", "because", "like", "or", "in", "to", "so", "which"}
COMPOUND = {tuple(x.split()) for x in """
mô hình|trí tuệ|tuệ nhân|nhân tạo|ngữ cảnh|cửa sổ|câu trả|trả lời|tài liệu|bộ nhớ|ứng dụng|cuộc trò|trò chuyện|văn bản|dữ kiện|chỉ dẫn|
tóm tắt|đầu vào|đầu ra|nhà cung|cung cấp|chi phí|quy tắc|tin nhắn|thông tin|phương pháp|hệ thống|ngôn ngữ|tiếng anh|tiếng việt|nghiên cứu|
kỹ sư|bộ tách|card đồ|đồ họa|trung bình|ví dụ|lịch sử|quan trọng|chính xác|giới hạn|kích thước|suy nghĩ|suy luận|cơ chế|trí nhớ|con người|
thực tế|thời gian|người dùng|dịch vụ|nội dung|hợp đồng|câu hỏi|phần đầu|phần cuối|bình phương|key value|prompt caching|ngân sách|
bộ đệm|truy xuất|danh từ|động từ|trạng thái|quyết định|kiến thức|kết nối|tài khoản|máy tính|phần mềm|điện thoại|dữ liệu|học máy|xử lý|thuật toán|lập trình|mã nguồn|công cụ|tính năng|sản phẩm|người học|giải thích|so sánh|lý do|nguyên nhân|vấn đề|giải pháp|hiệu quả|tốc độ|bộ não|tiếp tục|tập trung|chủ đề|thư viện|mảnh nhỏ|con số|văn bản|tự động|liên quan|đăng ký|hướng dẫn|từng bước|tiếp theo|cuốn sổ|sổ nháp|số không|bắt đầu|kết quả|trung gian|token đầu""".replace("\n", "").split("|") if x.strip()}

def _n(w): return re.sub(r"[^\w]", "", w.lower())
def _brk(ws, i):
    """Score for a break after word i (before i+1). < 0 = forbidden."""
    a, b = ws[i][0], ws[i + 1][0]
    if (_n(a), _n(b)) in COMPOUND: return -100
    if SENT.search(a): return 100
    if CLAUSE.search(a): return 60
    if _n(b) in FUNC: return 30
    if b[:1].isupper() and not a[:1].isupper(): return 10
    if a[:1].isdigit() or b[:1].isdigit(): return -20   # keep numbers with their unit
    return 0

def _wpx(font, s): return font.getlength(s)
def _j(ws): return langs.join([w[0] for w in ws])

def _lines(ws, font, maxw):
    """Split one cue's words into 1-2 lines: best break near the middle, both lines fit."""
    txt = _j(ws)
    if len(txt) <= LINE_CH and _wpx(font, txt) <= maxw: return [list(range(len(ws)))]
    best = None
    for i in range(len(ws) - 1):
        l1 = _j(ws[:i + 1]); l2 = _j(ws[i + 1:])
        fit = len(l1) <= LINE_CH + 4 and len(l2) <= LINE_CH + 4 and _wpx(font, l1) <= maxw and _wpx(font, l2) <= maxw
        sc = _brk(ws, i)
        cost = (0 if fit else 1000) + abs(len(l1) - len(l2)) * 1.2 - max(sc, -100) * 0.6 + (40 if len(l1) < len(l2) * 0.45 else 0)
        if best is None or cost < best[0]: best = (cost, i)
    i = best[1]; return [list(range(i + 1)), list(range(i + 1, len(ws)))]

def _fits(ws, font, maxw):
    txt = _j(ws)
    return len(txt) <= 2 * LINE_CH and all(_wpx(font, _j([ws[j] for j in l])) <= maxw for l in _lines(ws, font, maxw))

def cues(words, font, maxw, scene_end=None):
    """words: [(word, start, end)] relative to the scene. Returns [{'w': [...], 'lines': [[idx]], 's': start, 'e': end}]."""
    words = [tuple(w) for w in words if str(w[0]).strip()]
    out, i = [], 0
    while i < len(words):
        j = i
        while j + 1 < len(words):   # grow the cue while it still fits 2 lines and 3.5 s
            cand = words[i:j + 2]
            if not _fits(cand, font, maxw) or cand[-1][2] - cand[0][1] > MAX_DUR: break
            j += 1
            if SENT.search(words[j - 1][0]) and words[j - 1][2] - words[i][1] >= 0.9 and not SENT.search(words[j][0]):
                j -= 1; break   # a sentence ended inside: stop there if the cue is long enough
        if j + 1 < len(words) and j > i:   # cue is full: move the cut back to the best phrase boundary
            cands = [(k, _brk(words, k)) for k in range(i, j + 1) if words[k][2] - words[i][1] >= MIN_DUR * 0.7 or k == j]
            k_best = max(cands, key=lambda kv: (kv[1] >= 0, kv[1] + (kv[0] - i) * 2.5))[0]
            if _brk(words, j) < 0 and k_best == j: k_best = max(i, j - 1)
            j = k_best
        out.append({"w": words[i:j + 1]}); i = j + 1
    for k, c in enumerate(out):   # timing: from first word (minus one frame) to the next cue / last word + tail; >= 1.0 s when possible
        c["s"] = max(0.0, c["w"][0][1] - LEAD) if k == 0 else max(out[k - 1]["e"], c["w"][0][1] - LEAD)
        nxt = out[k + 1]["w"][0][1] - LEAD if k + 1 < len(out) else None
        tail = c["w"][-1][2] + 0.35
        c["e"] = min(nxt, max(tail, c["s"] + MIN_DUR)) if nxt is not None else max(tail, c["s"] + MIN_DUR)
        if nxt is not None and nxt - c["e"] < 0.3: c["e"] = nxt   # no flicker between close cues
        c["e"] = min(c["e"], max(c["w"][-1][2] + 0.1, c["s"] + MAX_DUR))   # never longer than 3.5 s unless the words themselves are
        if scene_end is not None: c["e"] = min(c["e"], scene_end)
        c["lines"] = _lines(c["w"], font, maxw)
    return out

def srt_text(c): return "\n".join(_j([c["w"][j] for j in l]) for l in c["lines"])

def even_words(text, t0, t1):
    """Fallback (silent drafts only): spread words over [t0, t1] by character count."""
    ws = langs.split(text); tot = sum(len(w) + 1 for w in ws) or 1; out, acc = [], t0
    for w in ws:
        d = (t1 - t0) * (len(w) + 1) / tot; out.append((w, acc, acc + d * 0.92)); acc += d
    return out

def _mix(c, k, base=(0, 0, 0)): return tuple(int(base[i] + (c[i] - base[i]) * k) for i in range(3))

def draw(im, c, t, font, zone, white=(240, 244, 255), accent=(255, 214, 10), dim=(168, 178, 200)):
    """Draw cue c at scene time t onto RGB image im, inside zone=(x0, y0, x1, y1). Returns im."""
    lh = int(font.size * 1.36); lines = c["lines"]; ws = c["w"]
    texts = [_j([ws[j] for j in l]) for l in lines]; widths = [_wpx(font, s) for s in texts]
    cx = (zone[0] + zone[2]) / 2; H = lh * len(lines); y0 = zone[1] + (zone[3] - zone[1] - H) / 2
    px0, py0, px1, py1 = int(cx - max(widths) / 2 - 30), int(y0 - 10), int(cx + max(widths) / 2 + 30), int(y0 + H + 8)
    reg = im.crop((px0, py0, px1, py1)).filter(ImageFilter.GaussianBlur(10))
    reg = Image.blend(reg, Image.new("RGB", reg.size, (6, 9, 18)), 0.72)
    m = Image.new("L", reg.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, reg.size[0] - 1, reg.size[1] - 1), 16, fill=255)
    im.paste(reg, (px0, py0), m)
    d = ImageDraw.Draw(im); sp = _wpx(font, " ")
    cur = max([k for k, w in enumerate(ws) if w[1] <= t + 0.02], default=-1)   # current word holds until the next one starts
    for li, l in enumerate(lines):
        x = cx - widths[li] / 2; y = y0 + li * lh
        for j in l:
            w, s, e = ws[j]; ww = _wpx(font, w)
            if j < cur: d.text((x, y), w, font=font, fill=white)
            elif j > cur: d.text((x, y), w, font=font, fill=dim)
            else:
                k = min(1.0, max(0.0, (t - s) / 0.10)); col = tuple(int(white[i] + (accent[i] - white[i]) * k) for i in range(3))
                sc = 1 + 0.04 * k
                if sc > 1.005:   # subtle scale-up around the word's centre (no re-flow)
                    from render import font as _f
                    f2 = _f(int(round(font.size * sc)), True); w2 = _wpx(f2, w)
                    d.text((x + ww / 2 - w2 / 2, y - (f2.size - font.size) * 0.6), w, font=f2, fill=col)
                else: d.text((x, y), w, font=font, fill=col)
                p = min(1.0, max(0.0, (t - s) / max(0.08, e - s)))
                uy = y + font.size * 1.12
                d.rounded_rectangle((x, uy, x + max(4, ww * p), uy + 5), 2, fill=_mix(accent, 0.35 + 0.65 * k))
            x += ww + (sp if j + 1 < len(ws) and langs.space(w, ws[j + 1][0]) else 0)
    return im
