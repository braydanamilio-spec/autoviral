"""Faithful product-UI kit (pure PIL, renderer-agnostic): macOS terminal window, Claude Code CLI panel, real-screenshot Ken-Burns,
brand logo cards/rows. Used by Shorts (templates/kit.py visual kinds `terminal`, `claudecode`, `logos`) and long-form
(install_long(): scene types `terminal`, `claudecode`, `shot`, `logos`).

Every painter takes (img, box, spec, p, a=1, reg=None):
  img  PIL RGB/RGBA image drawn in place      box (x0, y0, x1, y1) available area
  p    0..1 reveal progress of the whole panel (typing, outputs, tool calls). Shorts map scene time -> p, long-form uses u.
  a    global alpha (fade in)                 reg(name, bbox, parent) optional layout registry (collision checker)
Returns the panel bbox actually used.
Look references: Claude Code README hero image (github.com/anthropics/claude-code, captured in assets/shots/gh-claude-code-readme.png),
macOS Terminal chrome, GitHub-dark syntax palette. Fonts: JetBrains Mono (OFL) for every terminal glyph, Inter (OFL) for UI labels.
Glyphs missing from JetBrains Mono (record dot, tool-result elbow, spinner star) are drawn as shapes, never tofu."""
import math, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from . import logos as LG

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
_F = {}

# ---------------- palette (GitHub dark + Claude Code accents) ----------------
TERM = dict(bar=(44, 47, 56), body=(13, 17, 23), border=(58, 63, 75), title=(120, 128, 142), text=(230, 237, 243), dim=(125, 133, 144),
            path=(121, 192, 255), prompt=(126, 231, 135), cmd=(126, 231, 135), flag=(121, 192, 255), pkg=(210, 168, 255), str=(165, 214, 255),
            num=(255, 166, 87), ok=(86, 211, 100), err=(255, 123, 114), warn=(227, 179, 65), cursor=(230, 237, 243))
CC = dict(body=(24, 24, 27), orange=(217, 119, 87), text=(236, 236, 236), dim=(140, 140, 150), faint=(96, 96, 106), faint2=(124, 124, 134), rule=(70, 70, 78),
          ok=(78, 186, 101), userbg=(46, 46, 52), add_bg=(22, 66, 38), add_fg=(170, 240, 185), del_bg=(84, 28, 34), del_fg=(255, 180, 180),
          tool=(236, 236, 236))
LIGHTS = [(255, 95, 87), (254, 188, 46), (40, 200, 64)]


def _script(size):
    """hi/ja: JetBrains Mono and Inter have no Devanagari/Japanese glyphs (empty boxes) -> the renderer's script font."""
    for n in ("render", "__main__"):
        m = sys.modules.get(n)
        if getattr(m, "SCRIPT", "latin") != "latin": return m.script_font(size)


def mono(size, weight="Regular"):
    return _script(size) or _jb(size, weight)


def _jb(size, weight="Regular"):   # the bundled mono itself: prompt symbols (❯) are missing from the script fonts
    k = ("m", weight, int(size))
    if k not in _F:
        p = os.path.join(FONTS, f"JetBrainsMono-{weight}.ttf")
        _F[k] = ImageFont.truetype(p, int(size)) if os.path.exists(p) else ImageFont.load_default()
    return _F[k]


def sans(size, weight="SemiBold"):
    f = _script(size)
    if f: return f
    k = ("s", weight, int(size))
    if k not in _F:
        p = os.path.join(FONTS, "Inter.ttf")
        if os.path.exists(p):
            f = ImageFont.truetype(p, int(size))
            try: f.set_variation_by_name(weight)
            except Exception: pass
        else: f = ImageFont.load_default()
        _F[k] = f
    return _F[k]


def _mix(c, a, bg=(0, 0, 0)):
    return tuple(int(bg[i] + (c[i] - bg[i]) * a) for i in range(3))


def _tw(f, s): return f.getlength(s)


def _clip(f, s, maxw):
    if _tw(f, s) <= maxw: return s
    while s and _tw(f, s + "…") > maxw: s = s[:-1]
    return s + "…"


def _layer(img, box):
    """RGBA scratch layer the size of box (drawn with full alpha, composited with global alpha a)."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    return Image.new("RGBA", (max(1, x1 - x0), max(1, y1 - y0)), (0, 0, 0, 0)), (x0, y0)


def _composite(img, layer, xy, a, shadow=True):
    if a <= 0.01: return
    if a < .999:
        al = layer.getchannel("A").point(lambda v: int(v * a)); layer = layer.copy(); layer.putalpha(al)
    if shadow:
        sh = Image.new("RGBA", (layer.width + 80, layer.height + 80), (0, 0, 0, 0))
        m = layer.getchannel("A").point(lambda v: int(v * .55)); sh.paste((0, 0, 0, 255), (40, 52), m)
        sh = sh.filter(ImageFilter.GaussianBlur(18)); _paste(img, sh, (xy[0] - 40, xy[1] - 40))
    _paste(img, layer, xy)


def _paste(img, layer, xy):
    if img.mode == "RGBA": img.alpha_composite(layer, (int(xy[0]), int(xy[1])))
    else: img.paste(layer, (int(xy[0]), int(xy[1])), layer)


def _chrome(d, w, h, s, title, bar, body, border, title_col, bw=None):
    """macOS window: rounded body, title bar, traffic lights, centred title. Returns title-bar height. bw: border width override."""
    r = int(14 * s); hb = int(46 * s)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=body + (255,), outline=border + (255,), width=bw or max(1, int(1.5 * s)))
    d.rounded_rectangle((1, 1, w - 2, hb + r), r, fill=bar + (255,)); d.rectangle((1, hb, w - 2, hb + r), fill=body + (255,))
    d.line([(1, hb), (w - 2, hb)], fill=border + (255,), width=max(1, int(s)))
    rr = max(7 * s, 11.5) if s >= 1.2 else 7 * s   # long-form: lights >= 23 px (QC reads a smaller bright row as < 20 px text)
    for i, c in enumerate(LIGHTS):
        cx = 22 * s + i * 22 * s; cy = hb / 2; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c + (255,))
    if title:
        f = sans(int(17 * s), "Medium"); t = _clip(f, title, w - 200 * s); d.text(((w - _tw(f, t)) / 2, hb / 2), t, font=f, fill=title_col + (255,), anchor="lm")
    return hb


# ================= terminal =================
_TOK = re.compile(r'"[^"]*"|\'[^\']*\'|\s+|--?[\w-]+|@[\w.-]+/[\w.-]+(?:@[\w.]+)?|\d+(?:\.\d+)?|[^\s]+')


def _cmd_spans(cmd):
    """Syntax colours for one shell command: program, flags, scoped packages / URLs, strings, numbers, rest."""
    out = []; first = True
    for tok in _TOK.findall(cmd):
        if tok.isspace(): out.append((tok, TERM["text"])); continue
        if first: out.append((tok, TERM["cmd"])); first = False
        elif tok[0] in "\"'": out.append((tok, TERM["str"]))
        elif tok.startswith("-"): out.append((tok, TERM["flag"]))
        elif tok.startswith("@") or "://" in tok or tok.endswith((".py", ".js", ".json", ".md", ".txt")): out.append((tok, TERM["pkg"]))
        elif re.fullmatch(r"\d+(?:\.\d+)?", tok): out.append((tok, TERM["num"]))
        elif tok in ("|", "&&", ">", ">>", ";"): out.append((tok, TERM["dim"])); first = tok != ">" and tok != ">>"
        else: out.append((tok, TERM["text"]))
    return out


_PYKW = {"import", "as", "from", "def", "return", "print", "for", "in", "if", "len"}


def _py_spans(code):
    out = []
    for tok in re.findall(r'"[^"]*"|\'[^\']*\'|\d+(?:\.\d+)?|\w+|\s+|.', code):
        col = TERM["str"] if tok[:1] in "\"'" else (TERM["num"] if tok[:1].isdigit() else ((255, 123, 114) if tok in _PYKW else TERM["text"]))
        out.append((tok, col))
    return out


def _out_col(line):
    l = line.strip().lower()
    if l.startswith(("✓", "✔", "added", "success", "done", "ok ", "+ ")): return TERM["ok"]
    if l.startswith(("error", "npm err", "✗", "✘", "fatal", "traceback")) or " error" in l[:30]: return TERM["err"]
    if l.startswith(("warn", "npm warn", "⚠")): return TERM["warn"]
    if l.startswith("#"): return TERM["dim"]
    if re.match(r"^\d[\d,.]*\s*(tokens?|token)?$", l) or re.match(r"^\[[\d, ]+\]$", l): return TERM["num"]
    return TERM["dim"] if l.startswith(("(", "[", "…")) else (200, 208, 218)


def terminal(img, box, spec, p, a=1.0, reg=None, scale=None):
    """spec: {title, cwd ('~/my-app'), lines: [{"cmd": "..."} | {"out": "..."} | "$ cmd" | "plain output"], cols?}"""
    x0, y0, x1, y1 = box; w = x1 - x0
    rows = []
    for ln in spec.get("lines", []):
        if isinstance(ln, str): ln = {"cmd": ln[2:]} if ln.startswith("$ ") else {"out": ln}
        rows.append(ln)
    cwd = spec.get("cwd", "~/my-app"); prompt = f"{cwd} ❯ "
    s = scale or max(.6, min(1.6, w / 900))
    size = int(30 * s)
    longest = max([len(r.get("prompt", prompt)) + len(r.get("cmd", "")) if "cmd" in r else len(r.get("out", "")) for r in rows] + [20])
    while size > 14 and (longest * mono(size).getlength("M") > w - 70 * s): size -= 1
    f = mono(size); fb = mono(size, "Bold"); lh = int(size * 1.55); hb = int(46 * s)
    H = min(y1 - y0, hb + int(24 * s) + lh * (len(rows) + 1) + int(18 * s)); py0 = y0 + max(0, (y1 - y0 - H) / 2)
    layer, xy = _layer(img, (x0, py0, x1, py0 + H)); d = ImageDraw.Draw(layer); W_, H_ = layer.size
    _chrome(d, W_, H_, s, spec.get("title", "zsh — " + cwd.split("/")[-1]), TERM["bar"], TERM["body"], tuple(spec.get("_border", TERM["border"])), TERM["title"], spec.get("_bw"))
    # timeline: commands are typed (weight = chars), outputs pop in (weight 6 chars each), +8 chars pause after each command
    weights = [len(r["cmd"]) + 8 if "cmd" in r else 6 for r in rows]; tot = max(1, sum(weights)); budget = p * tot
    cx_ = 26 * s; y = hb + 22 * s; cur = None
    for i, r in enumerate(rows):
        if budget <= 0: break
        if "cmd" in r:
            n = int(min(len(r["cmd"]), budget)); budget -= weights[i]
            x = cx_
            if r.get("prompt"): d.text((x, y), r["prompt"], font=f, fill=TERM["dim"] + (255,)); x += _tw(f, r["prompt"])
            else:
                d.text((x, y), cwd, font=fb, fill=TERM["path"] + (255,)); x += _tw(fb, cwd)
                d.text((x, y), " ❯ ", font=_jb(fb.size, "Bold"), fill=TERM["prompt"] + (255,)); x += _tw(fb, " ❯ ")
            left = n
            for tok, col in (_py_spans(r["cmd"]) if r.get("prompt", "").startswith(">>>") else _cmd_spans(r["cmd"])):
                if left <= 0: break
                part = tok[:left]; left -= len(part)
                d.text((x, y), part, font=fb if col == TERM["cmd"] else f, fill=col + (255,)); x += _tw(f, part)
            if n < len(r["cmd"]) or budget <= 0: cur = (x + 2, y)
        else:
            budget -= weights[i]; txt = _clip(f, r["out"], W_ - 52 * s)
            d.text((cx_, y), txt, font=f, fill=_out_col(r["out"]) + (255,))
        if reg: reg(f"term:l{i}", (xy[0] + cx_, xy[1] + y, xy[0] + W_ - 26 * s, xy[1] + y + size), "term:win")
        y += lh
    if cur is None and y + lh <= H_:   # finished: fresh prompt (same kind as the last command) with the cursor
        lp = ([r.get("prompt") for r in rows if "cmd" in r] or [None])[-1]
        if lp: d.text((cx_, y), lp, font=f, fill=TERM["dim"] + (255,)); cur = (cx_ + _tw(f, lp), y)
        else:
            x = cx_; d.text((x, y), cwd, font=fb, fill=TERM["path"] + (255,)); x += _tw(fb, cwd); d.text((x, y), " ❯ ", font=_jb(fb.size, "Bold"), fill=TERM["prompt"] + (255,)); cur = (x + _tw(fb, " ❯ "), y)
    if cur:
        cw = f.getlength("M"); d.rectangle((cur[0], cur[1] + size * .08, cur[0] + cw, cur[1] + size * 1.12), fill=TERM["cursor"] + (220,))
    _composite(img, layer, xy, a)
    bb = (x0, py0, x1, py0 + H)
    if reg: reg("term:win", bb, None)
    return bb


# ================= Claude Code CLI =================
def _mascot(d, x, y, u, col):
    """Pixel mascot of the Claude Code welcome header (12x8 grid, u = pixel size)."""
    rows = ["..XXXXXXXX..", "..XXXXXXXX..", "XXX.XXXX.XXX", "XXXXXXXXXXXX", "..XXXXXXXX..", "..XXXXXXXX..", "..X.X..X.X..", "..X.X..X.X.."]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == "X": d.rectangle((x + i * u, y + j * u, x + (i + 1) * u - 1, y + (j + 1) * u - 1), fill=col + (255,))


def _dot(d, x, y, size, col):   # the record-dot bullet (U+23FA) drawn as a circle
    r = size * .26; cy = y + size * .58; d.ellipse((x + size * .1, cy - r, x + size * .1 + 2 * r, cy + r), fill=col + (255,))


def _elbow(d, x, y, size, col):  # tool-result elbow (U+23BF)
    w = max(2, int(size * .08)); d.line([(x + size * .25, y + size * .05), (x + size * .25, y + size * .6), (x + size * .8, y + size * .6)], fill=col + (255,), width=w)


def _star(d, cx, cy, r, col, rot=0.0):   # spinner star (U+273B)
    w = max(2, int(r * .32))
    for k in range(3):
        ang = rot + k * math.pi / 3; dx, dy = math.cos(ang) * r, math.sin(ang) * r
        d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=col + (255,), width=w)


def claude_code(img, box, spec, p, a=1.0, reg=None, scale=None):
    """spec: {prompt, model ('Sonnet 4.5 · Claude Pro'), version ('v2.0.0'), cwd ('/Users/you/my-app'),
              events: [{"say": text} | {"tool": "Read", "arg": "src/app.py", "result": "Read 42 lines", "diff": [[n, "-"|"+"|" ", "code"], ...]}],
              context_left: 12 (optional footer warning), thinking: "Thinking" (spinner label), title}
    Timeline over p: type prompt (0-.32) -> submit, spinner -> events one by one -> idle input with cursor."""
    x0, y0, x1, y1 = box; w = x1 - x0
    s = scale or max(.6, min(1.6, w / 900)); size = int(24 * s)
    f = mono(size); fb = mono(size, "Bold"); lh = int(size * 1.5); hb = int(46 * s); pad = 24 * s
    prompt = spec.get("prompt", ""); evs = spec.get("events", [])
    while size > 14:
        cols = (w - 2 * pad - 40 * s) / mono(size).getlength("M")
        if max([len(prompt) + 2] + [len(e.get("say", "")) / 2 + 2 for e in evs] + [len(e.get("tool", "") + e.get("arg", "")) + 4 for e in evs] + [len(dl[2]) + 10 for e in evs for dl in e.get("diff", [])]) <= cols: break
        size -= 1
    f = mono(size); fb = mono(size, "Bold"); lh = int(size * 1.5)
    layer, xy = _layer(img, (x0, y0, x1, y1)); d = ImageDraw.Draw(layer); W_, H_ = layer.size
    _chrome(d, W_, H_, s, spec.get("title", "claude — " + spec.get("cwd", "~/my-app").split("/")[-1]), (48, 48, 54), CC["body"], tuple(spec.get("_border", (70, 70, 78))), (124, 124, 134), spec.get("_bw"))
    tp = .32 if evs else .9; typed = prompt[:int(len(prompt) * min(1, p / tp))]; sent = p >= tp + .02 and bool(evs)
    ep = 0 if not sent else (p - tp - .02) / max(.01, .98 - tp - .02); nshow = min(len(evs), int(ep * (len(evs) + .6)))
    maxw = W_ - 2 * pad - 40 * s
    # ---- build transcript rows (kind, payload) ----
    rows = []
    if sent:
        rows.append(("user", prompt)); rows.append(("gap", None))
        for e in evs[:nshow]:
            if "tool" in e:
                rows.append(("tool", e)); rows.append(("result", e.get("result", "")))
                for dl in e.get("diff", []): rows.append(("diff", dl))
            else:
                line = ""; kind = "say"
                for wd in e["say"].split():
                    t_ = (line + " " + wd).strip()
                    if _tw(f, t_) > maxw - 2 * f.getlength("M") and line: rows.append((kind, line)); line = wd; kind = "saycont"   # wrapped lines: no bullet
                    else: line = t_
                if line: rows.append((kind, line))
            rows.append(("gap", None))
        if nshow < len(evs): rows.append(("spin", spec.get("thinking", "Thinking")))
    # ---- vertical budget: header (3 lines + mascot) | transcript | input box | footer ----
    head_h = int(8 * 7 * s * .9) + 26 * s; inp_h = lh + 22 * s; foot_h = lh
    avail = H_ - hb - 18 * s - inp_h - foot_h - 16 * s
    rh = lambda k: lh * (.5 if k == "gap" else (1.08 if k == "diff" else 1))
    show_head = sum(rh(k) for k, _ in rows) + head_h <= avail
    budget = avail - (head_h if show_head else 0)
    while rows and sum(rh(k) for k, _ in rows) > budget: rows.pop(0)
    y = hb + 18 * s
    if show_head:
        u = max(2, int(7 * s * .9)); _mascot(d, pad, y + 4 * s, u, CC["orange"]); tx = pad + 12 * u + 22 * s
        d.text((tx, y), "Claude Code", font=fb, fill=CC["text"] + (255,))
        if spec.get("version"): d.text((tx + _tw(fb, "Claude Code "), y), spec["version"], font=f, fill=CC["dim"] + (255,))
        if spec.get("model"): d.text((tx, y + lh), _clip(f, spec["model"], W_ - tx - pad), font=f, fill=CC["dim"] + (255,))
        d.text((tx, y + 2 * lh), _clip(f, spec.get("cwd", "/Users/you/my-app"), W_ - tx - pad), font=f, fill=CC["dim"] + (255,))
        if reg: reg("cc:head", (xy[0] + pad, xy[1] + y, xy[0] + W_ - pad, xy[1] + y + max(3 * lh, 8 * u + 4 * s)), "cc:win")
        y += head_h
    bx = pad
    for i, (k, v) in enumerate(rows):
        if k == "gap": y += lh * .5; continue
        if k == "user":
            d.rectangle((pad * .5, y - 4 * s, W_ - pad * .5, y + lh - 4 * s), fill=CC["userbg"] + (255,))
            d.text((bx, y), "> ", font=f, fill=CC["dim"] + (255,)); d.text((bx + _tw(f, "> "), y), _clip(f, v, maxw), font=f, fill=CC["dim"] + (255,))
        elif k in ("say", "saycont"):
            if k == "say": _dot(d, bx, y, size, CC["text"])
            d.text((bx + 2 * f.getlength("M"), y), v, font=f, fill=CC["text"] + (255,))
        elif k == "tool":
            _dot(d, bx, y, size, CC["ok"]); xx = bx + 2 * f.getlength("M")
            d.text((xx, y), v["tool"], font=fb, fill=CC["tool"] + (255,)); xx += _tw(fb, v["tool"])
            d.text((xx, y), "(" + _clip(f, v.get("arg", ""), maxw - (xx - bx) - 30 * s) + ")", font=f, fill=CC["text"] + (255,))
        elif k == "result":
            _elbow(d, bx + 2 * f.getlength("M"), y, size, CC["dim"]); d.text((bx + 5 * f.getlength("M"), y), _clip(f, v, maxw - 5 * f.getlength("M")), font=f, fill=CC["dim"] + (255,))
        elif k == "diff":
            n, sign, code = v; col_bg = CC["add_bg"] if sign == "+" else (CC["del_bg"] if sign == "-" else None); fg = CC["add_fg"] if sign == "+" else (CC["del_fg"] if sign == "-" else CC["dim"])
            xx = bx + 5 * f.getlength("M")
            if col_bg: d.rectangle((xx - 4 * s, y - 2 * s, W_ - pad, y + lh * 1.0), fill=col_bg + (255,))
            d.text((xx, y), f"{n:>4} {sign if sign != ' ' else ' '} ", font=f, fill=_mix(fg, .7) + (255,)); d.text((xx + 7 * f.getlength("M"), y), _clip(f, code, W_ - pad - xx - 7 * f.getlength("M") - 8 * s), font=f, fill=fg + (255,))
            y += lh * .08
        elif k == "spin":
            _star(d, bx + size * .45, y + size * .6, size * .42, CC["orange"], rot=p * 9); d.text((bx + 2 * f.getlength("M"), y), f"{v}… ", font=f, fill=CC["orange"] + (255,))
            d.text((bx + 2 * f.getlength("M") + _tw(f, f"{v}… "), y), "(esc to interrupt)", font=f, fill=CC["faint"] + (255,))
        if reg: reg(f"cc:r{i}", (xy[0] + pad * .5, xy[1] + y, xy[0] + W_ - pad * .5, xy[1] + y + size), "cc:win")
        y += lh
    # ---- input box (rules above/below like the real CLI) + footer ----
    iy = H_ - foot_h - inp_h - 10 * s
    d.line([(pad * .5, iy), (W_ - pad * .5, iy)], fill=CC["rule"] + (255,), width=max(1, int(1.5 * s))); d.line([(pad * .5, iy + inp_h), (W_ - pad * .5, iy + inp_h)], fill=CC["rule"] + (255,), width=max(1, int(1.5 * s)))
    ty = iy + (inp_h - size) / 2 - 2 * s; d.text((bx, ty), ">", font=f, fill=CC["text"] + (255,)); tx = bx + 2 * f.getlength("M")
    cur_txt = "" if sent else typed; d.text((tx, ty), _clip(f, cur_txt, maxw), font=f, fill=CC["text"] + (255,))
    cx = tx + _tw(f, _clip(f, cur_txt, maxw)); d.rectangle((cx, ty + size * .06, cx + f.getlength("M"), ty + size * 1.12), fill=(220, 220, 220, 230))
    if reg: reg("cc:input", (xy[0] + pad * .5, xy[1] + iy, xy[0] + W_ - pad * .5, xy[1] + iy + inp_h), "cc:win")
    fy = iy + inp_h + 8 * s; ff = mono(max(12, int(size * (.92 if s >= 1.2 else .8))))   # long-form: footer lines stay >= 20 px tall
    d.text((bx, fy), "? for shortcuts", font=ff, fill=CC["faint"] + (255,))
    if spec.get("context_left") is not None:
        msg = f"Context left until auto-compact: {spec['context_left']}%"; col = CC["orange"] if spec["context_left"] <= 20 else CC["faint2"]
        d.text((W_ - pad - _tw(ff, msg), fy), msg, font=ff, fill=col + (255,))
    _composite(img, layer, xy, a)
    if reg: reg("cc:win", (x0, y0, x1, y1), None)
    return (x0, y0, x1, y1)


# ================= real screenshot with Ken-Burns + highlight (long-form; Shorts keep kit.shot) =================
def shot(img, box, entry, im, p, a=1.0, reg=None, host=None):
    """Browser-framed screenshot: starts on the whole page, eases into focus_box, then the highlight box + label chip land."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; iw, ih = im.size; bar = 40
    ar = 16 / 9; ww = min(w, (h - bar) * ar); wh = ww / ar; cx0 = x0 + (w - ww) / 2; cy0 = y0 + (h - wh - bar) / 2
    layer, xy = _layer(img, (cx0, cy0, cx0 + ww, cy0 + wh + bar)); d = ImageDraw.Draw(layer); W_, H_ = layer.size
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 14, fill=(250, 250, 252, 255), outline=(200, 204, 212, 255), width=2)
    d.rounded_rectangle((1, 1, W_ - 2, bar + 14), 14, fill=(232, 234, 239, 255)); d.rectangle((1, bar, W_ - 2, bar + 14), fill=(250, 250, 252, 255))
    for i, c in enumerate(LIGHTS): d.ellipse((16 + i * 22, bar / 2 - 7, 30 + i * 22, bar / 2 + 7), fill=c + (255,))
    url = host or re.sub(r"^https?://", "", entry.get("source_url", "")); uf = sans(17, "Medium")
    d.rounded_rectangle((100, 7, W_ - 100, bar - 7), 9, fill=(255, 255, 255, 255)); d.text((W_ / 2, bar / 2), _clip(uf, url, W_ - 240), font=uf, fill=(80, 86, 98, 255), anchor="mm")
    # Ken-Burns: whole page -> focus box (ease in-out), then a slow continuing drift so the frame never freezes
    fb = entry.get("focus_box") or [0, 0, 1, 1]; e = lambda v: v * v * (3 - 2 * v); k = e(min(1, p / .6))
    hls = [h["box"] for h in entry.get("highlights", [])]
    if hls:   # zoom to the highlighted passage, not the wider focus box: page text must be readable on a phone
        hx, hy = min(b[0] for b in hls), min(b[1] for b in hls)
        fb = [hx, hy, max(b[0] + b[2] for b in hls) - hx, max(b[1] + b[3] for b in hls) - hy]
    # footer strip for the credit and label chips: chips never sit on top of page text
    cf = sans(26 if W_ > 900 else 17, "SemiBold"); ch_ = 46 if W_ > 900 else 32; strip = ch_ + 20   # long-form: credit text >= 20 px lines
    vh = int(wh) - strip; ar = int(ww) / vh
    full_w = min(iw, ih * ar); tgt_w = max(full_w / 2.0, min(full_w, max(fb[2] * iw * 1.1, fb[3] * ih * 1.5 * ar)))
    cw = math.exp(math.log(full_w) * (1 - k) + math.log(tgt_w) * k) * (1 - (.14 if w > 900 else .04) * max(0, p - .6)); ch = cw / ar   # long-form: a stronger drift after the highlight (each step a visible change)
    fcx, fcy = (fb[0] + fb[2] / 2) * iw, (fb[1] + fb[3] / 2) * ih
    cxi = iw / 2 * (1 - k) + fcx * k; cyi = ch / 2 * (1 - k) + fcy * k
    cxi = min(max(cxi, cw / 2), iw - cw / 2); cyi = min(max(cyi, ch / 2), ih - ch / 2); L, T = cxi - cw / 2, cyi - ch / 2
    view = im.convert("RGB").transform((int(ww), vh), Image.EXTENT, (L, T, L + cw, T + ch), Image.BICUBIC)
    m = Image.new("L", view.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, view.width - 1, view.height + 20), 12, fill=255); layer.paste(view, (0, bar), m)
    sc = ww / cw; ha = e(max(0, min(1, (p - .55) / .2)))
    cred = f"{entry.get('publisher', '')} · {re.sub(r'^https?://', '', entry.get('source_url', '')).split('/')[0]}".strip(" ·")
    fy = H_ - 10 - ch_; cw_ = _tw(cf, cred) + 22; right = W_ - 12; chips = []
    for j, hl in enumerate(entry.get("highlights", [])):
        bx0 = (hl["box"][0] * iw - L) * sc; by0 = (hl["box"][1] * ih - T) * sc + bar; bx1 = bx0 + hl["box"][2] * iw * sc; by1 = by0 + hl["box"][3] * ih * sc
        if ha <= 0 or bx1 < 0 or bx0 > W_ or by0 >= bar + vh: continue
        glow = Image.new("RGBA", layer.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.rounded_rectangle((bx0 - 8, by0 - 6, bx1 + 8, min(bar + vh, by1 + 6)), 10, outline=(250, 204, 21, int(230 * ha)), width=5); layer.alpha_composite(glow)
        if hl.get("label"): chips.append(hl["label"])
        if reg: reg(f"shot:hl{j}", (xy[0] + max(0, bx0 - 8), xy[1] + max(bar, by0 - 6), xy[0] + min(W_, bx1 + 8), xy[1] + min(bar + vh, by1 + 6)), "shot:win")
    lf = sans(26 if W_ > 900 else 17, "Bold"); room = right - (12 + cw_ + 12)
    for t in reversed(chips):
        t = _clip(lf, t, max(40, room - 26)); lw = _tw(lf, t) + 26
        if lw > room: break
        d.rounded_rectangle((right - lw, fy, right, fy + ch_), 8, fill=(250, 204, 21, int(255 * ha))); d.text((right - lw + 13, fy + ch_ / 2), t, font=lf, fill=(20, 20, 24, int(255 * ha)), anchor="lm")
        right -= lw + 8; room -= lw + 8
    d.rounded_rectangle((12, fy, 12 + cw_, fy + ch_), 8, fill=(14, 18, 30, 235)); d.text((23, fy + ch_ / 2), cred, font=cf, fill=(220, 226, 236, 255), anchor="lm")
    _composite(img, layer, xy, a)
    bb = (cx0, cy0, cx0 + ww, cy0 + wh + bar)
    if reg: reg("shot:win", bb, None)
    return bb


# ================= brand logos =================
def logo_row(img, box, ids, p, a=1.0, reg=None, label_col=(236, 240, 247), max_tile=None):
    """Real logos on neutral cards, centred row (wraps to 2 rows if needed), exact product name under each, staggered pop-in."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; n = max(1, len(ids)); gap = 0.22
    cols = n if n <= 4 else math.ceil(n / 2); rows = math.ceil(n / cols)
    tile = int(min(max_tile or 240, (w / cols) / (1 + gap), (h / rows) - 70)); lf = sans(max(18, int(tile * .2)), "SemiBold")
    gy = y0 + (h - rows * (tile + tile * .32 + 16)) / 2
    out = []
    for i, bid in enumerate(ids):
        r_, c_ = divmod(i, cols); nrow = min(cols, n - r_ * cols); rw = nrow * tile + (nrow - 1) * tile * gap
        x = x0 + (w - rw) / 2 + c_ * tile * (1 + gap); y = gy + r_ * (tile + tile * .32 + 30)
        k = max(0.0, min(1.0, (p * (n + 1.5) - i) / 1.5)); k = 1 - (1 - k) ** 3; aa = a * k
        if aa <= .01: continue
        sz = int(tile * (.86 + .14 * k)); t = LG.tile(bid, sz)
        if aa < .999: t = t.copy(); t.putalpha(t.getchannel("A").point(lambda v: int(v * aa)))
        _paste(img, t, (x + (tile - sz) / 2, y + (tile - sz) / 2 + (1 - k) * 18))
        d = ImageDraw.Draw(img); name = LG.registry()[bid]["name"]; ff = lf
        while _tw(ff, name) > tile * (1 + gap * .7) and ff.size > 14: ff = sans(ff.size - 1, "SemiBold")
        d.text((x + tile / 2, y + tile + 16), name, font=ff, fill=_mix(label_col, aa, img.getpixel((int(x + tile / 2), int(y + tile + 4)))[:3]), anchor="mt")
        if reg: reg(f"logo:{i}", (x, y, x + tile, y + tile), None); reg(f"logo:n{i}", (x + tile / 2 - _tw(ff, name) / 2, y + tile + 16, x + tile / 2 + _tw(ff, name) / 2, y + tile + 16 + ff.size * 1.25), None)
        out.append((x, y, x + tile, y + tile))
    return out


# ================= long-form adapter =================
def install_long(RL):
    """Register scene types in render_long.P: terminal | claudecode | shot | logos. Scene JSON:
    {"v":"terminal","title":"...","term":{lines...}}  {"v":"claudecode","title":"...","cc":{...}}  {"v":"shot","title":"...","shot":"id"}
    {"v":"logos","title":"...","brands":["chatgpt","claude","gemini"],"caption":"..."} (title optional, drawn like other long scenes)."""
    import json
    base = os.path.join(HERE, "..", "assets", "shots"); man = {}

    def area(c, sc, u):
        """Panel box under the title. sc['_html_text']: title/caption are drawn by the HyperFrames layer (hf_scenes/build.py), only reserve room."""
        html = sc.get("_html_text"); top = 240 if sc.get("title") else 150; bot = 870
        if not html: RL.title_of(c, sc, u)
        if sc.get("caption"):
            bot = 770   # camera zoom pushes the panel edge ~30 px outwards: keep it clear of the caption
            if not html: f = RL.font(40, True); c.text(sc["caption"], RL.W / 2, 820, f, RL.C["yellow"], RL.A(sc, u, 9, .6), "c", glow=False, name="cap")
        return (RL.MX + 60, top, RL.W - RL.MX - 60, bot)

    def reg_of(c):
        return lambda n, b, parent=None: c.reg(n, b, None)   # panel internals are self-laid-out; only the panel joins the collision check

    def s_terminal(c, sc, u):
        A = area(c, sc, u); x0, y0, x1, y1 = A; cx = (x0 + x1) / 2; w = min(x1 - x0, 1380)
        T = sc["term"]; rows = T.get("lines", []); n = len(rows) + 2; k = min(2.0, max(1.5, .9 * (y1 - y0) / (88 + 46.5 * n)), (y1 - y0) / (88 + 46.5 * n))   # mobile: >= 45 px type at 1080p   # short sessions get bigger type
        pr = T.get("cwd", "~/my-app") + " ❯ "; longest = max([len(r.get("prompt", pr)) + len(r["cmd"]) if "cmd" in r else len(r.get("out", "")) for r in rows if isinstance(r, dict)] + [20])
        k = min(k, max(1.3, (1680 - 70 * k) / (longest * mono(int(30 * k)).getlength("M")) * k))   # shrink before the panel's own fit loop would
        w = min(w, max(900, longest * mono(int(30 * k)).getlength("M") + 110 * k))                   # panel hugs the longest line: text mass stays centred
        hh = min(y1 - y0, int((88 + 46.5 * n) * k * 1.12)); ty0 = int(y0 + (y1 - y0 - hh) / 2)   # the panel hugs its lines (a few lines in a tall panel scored as an empty card)
        terminal(c.im, (cx - w / 2, ty0, cx + w / 2, ty0 + hh), dict(T, _border=(34, 211, 238), _bw=4), u, a=RL.ease(u * 4), scale=k); c.reg("term", (cx - w / 2, ty0, cx + w / 2, ty0 + hh))

    def s_claudecode(c, sc, u):
        A = area(c, sc, u); x0, y0, x1, y1 = A; cx = (x0 + x1) / 2; w = min(x1 - x0, 1380)
        ev = sc["cc"].get("events", []); nrows = 2 + sum(2 + len(e.get("diff", [])) if "tool" in e else 1 + len(e.get("say", "")) // 55 for e in ev)
        claude_code(c.im, (cx - w / 2, y0, cx + w / 2, y1), dict(sc["cc"], _border=(240, 140, 100), _bw=4), u, a=RL.ease(u * 4), scale=1.75 if nrows <= 6 else (1.55 if nrows <= 9 else 1.4))   # big type, but long sessions keep every step on screen; c.reg("cc", (cx - w / 2, y0, cx + w / 2, y1))

    def s_shot(c, sc, u):
        if not man: man.update({e["id"]: e for e in json.load(open(os.path.join(base, "manifest.json")))["shots"]})
        e = man[sc["shot"]]; im = Image.open(os.path.join(base, e["file"]))
        A = area(c, sc, u); bb = shot(c.im, A, e, im, u, a=RL.ease(u * 4)); c.reg("shot", bb)

    def s_logos(c, sc, u):
        A = area(c, sc, u); logo_row(c.im, A, sc["brands"], u, a=1.0, max_tile=230)
        c.reg("logos", A)

    RL.P.update(terminal=s_terminal, claudecode=s_claudecode, shot=s_shot, logos=s_logos)
    return RL.P
