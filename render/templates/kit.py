"""Illustration kit: topic-accurate animated visuals (laptop+terminal, code editor, memory bar, token grid, tokenizer, bits, neural net,
CPU/GPU, icon flows, bars, equations, cache hit/miss, agent loop). Used through ONE scene type:  {"v":"vis","visual":{"kind":...,params},
"caption":"BIG KEY PHRASE","headline":["optional","hook lines"],"say":...,"sub":"with *highlighted* words"}.
Other template names (donut, gauge, counter, versus, chat, steps, ...) are also valid visual kinds (they get the same area + caption).
Every element is registered with R.reg() so render.py --check covers it. install(R) -> {"vis": painter}."""
import json, math, os, re
from urllib.parse import urlparse
from PIL import Image, ImageDraw
from . import logos as LG, uikit as UK

KEYWORDS = {"def", "return", "import", "from", "class", "for", "in", "if", "else", "elif", "await", "async", "const", "let", "function", "print", "True",
            "False", "None", "while", "try", "with", "as", "new", "model", "prompt", "claude", "messages", "client"}
DELEGATE = ["donut", "gauge", "counter", "race", "versus", "statgrid", "timeline", "flow", "chat", "table", "mascot", "quote", "tipcard", "beforeafter",
            "mythfact", "steps", "code", "shock", "iconrow", "chips", "hookq", "cta"]


def install(R):
    C, ease, mix, reg, wrap, font, tw, fit_font, text_c, box = R.C, R.ease, R.mix, R.reg, R.wrap, R.font, R.tw, R.fit_font, R.text_c, R.box

    def col(name, default="cyan"):
        return C.get(name, C[default]) if isinstance(name, str) else (name or C[default])

    def fmt(v):
        return f"{v:,.0f}" if abs(v) >= 100 else (f"{v:.1f}".rstrip("0").rstrip(".") if v != int(v) else str(int(v)))

    def P():
        return R.PANEL

    def glyph(d, kind, cx, cy, s, c, a=1.0):
        k = mix(c, a); w = max(3, int(s / 10))
        if kind == "server":
            for i in range(3):
                y = cy - s * .42 + i * s * .3
                d.rounded_rectangle((cx - s * .45, y, cx + s * .45, y + s * .24), 6, outline=k, width=w)
                d.ellipse((cx + s * .28, y + s * .08, cx + s * .38, y + s * .18), fill=k); d.line([(cx - s * .36, y + s * .12), (cx - s * .12, y + s * .12)], fill=k, width=w)
        elif kind == "db":
            for yy in (-.34, .0, .34):
                d.ellipse((cx - s * .4, cy + yy * s - s * .1, cx + s * .4, cy + yy * s + s * .1), outline=k, width=w)
            d.line([(cx - s * .4, cy - s * .34), (cx - s * .4, cy + s * .34)], fill=k, width=w); d.line([(cx + s * .4, cy - s * .34), (cx + s * .4, cy + s * .34)], fill=k, width=w)
        elif kind == "cloud":
            d.ellipse((cx - s * .46, cy - s * .08, cx - s * .1, cy + s * .26), outline=k, width=w); d.ellipse((cx - s * .24, cy - s * .36, cx + s * .2, cy + s * .1), outline=k, width=w)
            d.ellipse((cx + s * .02, cy - s * .16, cx + s * .46, cy + s * .26), outline=k, width=w); d.line([(cx - s * .28, cy + s * .26), (cx + s * .26, cy + s * .26)], fill=mix(R.PANEL, 1), width=w + 1)
            d.line([(cx - s * .28, cy + s * .26), (cx + s * .26, cy + s * .26)], fill=k, width=w)
        elif kind == "file":
            d.polygon([(cx - s * .32, cy - s * .44), (cx + s * .12, cy - s * .44), (cx + s * .32, cy - s * .24), (cx + s * .32, cy + s * .44), (cx - s * .32, cy + s * .44)], outline=k, width=w)
            for i in range(3): d.line([(cx - s * .18, cy - s * .06 + i * s * .16), (cx + s * .18, cy - s * .06 + i * s * .16)], fill=k, width=max(2, w - 1))
        elif kind == "folder":
            d.polygon([(cx - s * .46, cy - s * .3), (cx - s * .1, cy - s * .3), (cx, cy - s * .18), (cx + s * .46, cy - s * .18), (cx + s * .46, cy + s * .36), (cx - s * .46, cy + s * .36)], outline=k, width=w)
        elif kind == "api":
            f = font(int(s * .8), True, True); b = d.textbbox((0, 0), "{ }", font=f); d.text((cx - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2), "{ }", font=f, fill=k)
        elif kind == "user":
            d.ellipse((cx - s * .17, cy - s * .42, cx + s * .17, cy - s * .08), outline=k, width=w); d.arc((cx - s * .36, cy - s * .02, cx + s * .36, cy + s * .7), 180, 360, fill=k, width=w)
        elif kind == "chip":
            d.rectangle((cx - s * .3, cy - s * .3, cx + s * .3, cy + s * .3), outline=k, width=w); d.rectangle((cx - s * .14, cy - s * .14, cx + s * .14, cy + s * .14), fill=k)
            for i in (-1, 0, 1):
                d.line([(cx + i * s * .16, cy - s * .3), (cx + i * s * .16, cy - s * .46)], fill=k, width=w); d.line([(cx + i * s * .16, cy + s * .3), (cx + i * s * .16, cy + s * .46)], fill=k, width=w)
                d.line([(cx - s * .3, cy + i * s * .16), (cx - s * .46, cy + i * s * .16)], fill=k, width=w); d.line([(cx + s * .3, cy + i * s * .16), (cx + s * .46, cy + i * s * .16)], fill=k, width=w)
        elif kind == "gpu":
            d.rounded_rectangle((cx - s * .5, cy - s * .26, cx + s * .5, cy + s * .26), 6, outline=k, width=w)
            for sx in (-.22, .22): d.ellipse((cx + sx * s - s * .15, cy - s * .15, cx + sx * s + s * .15, cy + s * .15), outline=k, width=max(2, w - 1)); d.ellipse((cx + sx * s - 3, cy - 3, cx + sx * s + 3, cy + 3), fill=k)
        elif kind == "ram":
            d.rectangle((cx - s * .5, cy - s * .2, cx + s * .5, cy + s * .2), outline=k, width=w)
            for i in range(4): d.rectangle((cx - s * .38 + i * s * .2, cy - s * .1, cx - s * .26 + i * s * .2, cy + s * .1), fill=k)
        elif kind == "key":
            d.ellipse((cx - s * .44, cy - s * .16, cx - s * .12, cy + s * .16), outline=k, width=w); d.line([(cx - s * .12, cy), (cx + s * .44, cy)], fill=k, width=w)
            d.line([(cx + s * .3, cy), (cx + s * .3, cy + s * .16)], fill=k, width=w); d.line([(cx + s * .42, cy), (cx + s * .42, cy + s * .12)], fill=k, width=w)
        elif kind == "agent":
            d.rounded_rectangle((cx - s * .34, cy - s * .26, cx + s * .34, cy + s * .3), 10, outline=k, width=w); d.line([(cx, cy - s * .26), (cx, cy - s * .42)], fill=k, width=w); d.ellipse((cx - 5, cy - s * .48, cx + 5, cy - s * .38), fill=k)
            for sx in (-1, 1): d.ellipse((cx + sx * s * .14 - 6, cy - 6, cx + sx * s * .14 + 6, cy + 6), fill=k)
        elif kind == "tokens":
            for i, cc in enumerate((C["cyan"], C["yellow"], C["green"])):
                x = cx - s * .46 + i * s * .34; d.rounded_rectangle((x, cy - s * .16, x + s * .28, cy + s * .16), 5, outline=mix(cc, a), width=max(2, w - 1))
        elif kind == "brain":
            d.ellipse((cx - s * .44, cy - s * .34, cx + .02 * s, cy + s * .3), outline=k, width=w); d.ellipse((cx - .02 * s, cy - s * .34, cx + s * .44, cy + s * .3), outline=k, width=w)
            d.line([(cx, cy - s * .3), (cx, cy + s * .28)], fill=k, width=max(2, w - 1))
        else:
            R.icon(d, kind, cx, cy, s, c, a)

    def tile_icon(d, kind, cx, cy, s, c, a, name=None, parent=None, brand=None):
        if brand: paste_tile(d, brand, cx - s / 2, cy - s / 2, int(s), a)
        else:
            d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), 18, fill=mix(P(), 1), outline=mix(c, a), width=3)
            glyph(d, kind, cx, cy, s * .62, c, a)
        if name: reg(name, (cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), parent)

    def arrow(d, x0, y0, x1, y1, c, a=1.0, w=4):
        k = mix(c, a); d.line([(x0, y0), (x1, y1)], fill=k, width=w); ang = math.atan2(y1 - y0, x1 - x0); L = 14
        d.polygon([(x1, y1), (x1 - L * math.cos(ang - .45), y1 - L * math.sin(ang - .45)), (x1 - L * math.cos(ang + .45), y1 - L * math.sin(ang + .45))], fill=k)

    def tag(d, s, x, y, c, a, name, parent=None, size=20, filled=False):
        f = font(size, True, True); w, h = tw(d, s, f); bb = (x, y, x + w + 24, y + h + 16)
        box(d, *bb, c, a, fill=c if filled else None, r=10, wd=2, name=name, parent=parent)
        text_c(d, s, y + 6, f, c, a, glow=False, x=x + 12, name=name + ":t", parent=name); return bb

    # ================= laptop + terminal =================
    def laptop(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; cx = (x0 + x1) / 2
        sw = min(w - 70, (h - 26) / .62); need = 60 + (34 if V.get('title') else 0) + (len(V.get('lines', [])) * 54) + (70 if V.get('progress') is not None else 0); sh = min(sw * .62, max(sw * .42, need)); sx0 = cx - sw / 2; sy0 = y0 + (h - sh - 26) / 2; sx1, sy1 = sx0 + sw, sy0 + sh
        st = V.get("status", "loading"); c = {"ok": C["green"], "error": C["red"], "loading": C["cyan"]}[st]
        box(d, sx0, sy0, sx1, sy1, c, 1, fill=P(), r=18, name="lp:screen", ticks=True)
        d.polygon([(sx0 - 24, sy1 + 10), (sx1 + 24, sy1 + 10), (sx1 + 6, sy1 + 24), (sx0 - 6, sy1 + 24)], outline=mix(c, .8), width=3); reg("lp:base", (sx0 - 24, sy1 + 10, sx1 + 24, sy1 + 24))
        lines = V.get("lines", []); size = 34
        while size > 16 and max([tw(d, l, R.code_font(size))[0] for l in lines] + [0]) > sw - 150: size -= 2
        f = R.code_font(size); lh = int(size * 1.55); typed = int(max(0, t - .2) * 70); used = 0; y = sy0 + 26
        ttl = V.get("title")
        if ttl:
            text_c(d, ttl, y - 2, font(18, True, True), C["dim"], 1, glow=False, x=sx0 + 28, name="lp:title", parent="lp:screen"); y += 34
        for i, l in enumerate(lines):
            col_ = C["green"] if l[:1] in "$>" else (C["red"] if l[:1] == "!" or l.lower().startswith(("error", "killed", "out of")) else (C["dim"] if l[:1] == "#" else C["white"]))
            n = max(0, min(len(l), typed - used)); used += len(l) + 5; l = R.clip(d, l, f, sw - 150); n = min(n, len(l)); b = d.textbbox((0, 0), l, font=f)
            if n: d.text((sx0 + 28 - b[0], y), l[:n], font=f, fill=mix(col_, 1))
            reg(f"lp:l{i}", (sx0 + 28, y + b[1], sx0 + 28 + b[2] - b[0], y + b[3]), "lp:screen")
            if 0 < n < len(l): d.rectangle((sx0 + 28 + tw(d, l[:n], f)[0] + 3, y + 2, sx0 + 28 + tw(d, l[:n], f)[0] + 3 + size * .5, y + size), fill=mix(C["green"], .8))
            y += lh
        if V.get("progress") is not None:
            p = V["progress"] / 100 * ease(t * 1.0); by = sy1 - 56; d.rounded_rectangle((sx0 + 28, by, sx1 - 28, by + 22), 10, outline=mix(c, 1), width=3); reg("lp:bar", (sx0 + 28, by, sx1 - 28, by + 22), "lp:screen")
            if p > .01: d.rounded_rectangle((sx0 + 32, by + 4, sx0 + 32 + (sw - 64) * p, by + 18), 7, fill=mix(c, .9))
        icon_ = {"ok": "check", "error": "cross", "loading": None}[st]
        if icon_: R.icon(d, icon_, sx1 - 40, sy0 + 38, 30, c, ease((t - .6) * 3)); reg("lp:badge", (sx1 - 62, sy0 + 16, sx1 - 18, sy0 + 60), "lp:screen")

    # ================= code editor with syntax highlight =================
    def code_tokens(line):
        return re.findall(r"#.*$|//.*$|\"[^\"]*\"|'[^']*'|\b\d+\.?\d*\b|\b[A-Za-z_]\w*\b|\s+|.", line)

    def editor(d, V, t, A):
        x0, y0, x1, y1 = A; lines = V["lines"]; w = x1 - x0; size = 28
        while size > 22 and max(tw(d, l, R.code_font(size))[0] for l in lines) > w - 110: size -= 2
        f = R.code_font(size); lh = int(size * 1.6); hh = 60; H_ = min(y1 - y0, hh + 28 + lh * len(lines) + 20); wy0 = y0 + max(0, (y1 - y0 - H_) / 2)
        box(d, x0, wy0, x1, wy0 + H_, C["cyan"], 1, fill=P(), r=16, name="ed:win", ticks=True)
        d.line([(x0 + 2, wy0 + hh), (x1 - 2, wy0 + hh)], fill=R.LINEC, width=2)
        for i, c in enumerate((C["red"], C["yellow"], C["green"])): d.ellipse((x0 + 24 + i * 28, wy0 + 21, x0 + 40 + i * 28, wy0 + 37), fill=mix(c, 1))
        reg("ed:dots", (x0 + 24, wy0 + 21, x0 + 92, wy0 + 37), "ed:win")
        text_c(d, V.get("file", "main.py"), wy0 + 18, font(20, True, True), C["dim"], 1, glow=False, x=x0 + 116, name="ed:file", parent="ed:win")
        y = wy0 + hh + 18; typed = int(max(0, t - .2) * 90); used = 0; gx = x0 + 26; tx = x0 + 74; hl = V.get("hl")
        for i, l in enumerate(lines):
            l = R.clip(d, l, f, w - 110)
            if hl == i: d.rounded_rectangle((x0 + 10, y - 3, x1 - 10, y + lh - 8), 6, fill=mix(C["yellow"], .16))
            text_c(d, f"{i + 1}", y, R.code_font(max(14, size - 6)), C["dim"], 1, glow=False, x=gx, name=f"ed:n{i}", parent="ed:win")
            n = max(0, min(len(l), typed - used)); used += len(l) + 3; xx = tx; b = d.textbbox((0, 0), l, font=f); pos = 0
            for tok in code_tokens(l):
                if pos >= n: break
                seg = tok[:n - pos]; pos += len(tok)
                cc = C["dim"] if tok[:1] in "#/" and (tok.startswith("#") or tok.startswith("//")) else C["green"] if tok[:1] in "\"'" else C["orange"] if tok[:1].isdigit() else C["yellow"] if tok in KEYWORDS else C["white"]
                d.text((xx, y), seg, font=f, fill=mix(cc, 1)); xx += f.getlength(seg)
            reg(f"ed:l{i}", (tx, y + b[1], tx + b[2] - b[0], y + b[3]), "ed:win"); y += lh

    # ================= memory / context bars =================
    def legend(d, segs, x0, y, w, name, parent, a=1.0, size=22):
        f = font(size, True); x = x0; rowh = size + 20; y0 = y; items = []
        for i, s in enumerate(segs):
            lab = f"{s['label']}" + (f" {fmt(s['value'])}" if s.get("show_value") else ""); ww = tw(d, lab, f)[0] + 34
            if x + ww > x0 + w and x > x0: x = x0; y += rowh
            c = col(s.get("color", "cyan")); d.ellipse((x, y + size * .3, x + 14, y + size * .3 + 14), fill=mix(c, a))
            text_c(d, lab, y, f, C["white"], a, glow=False, x=x + 24, name=f"{name}{i}", parent=parent); x += ww + 14
        return y + rowh

    def membar(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; total = V["total"]; segs = V["segments"]; unit = V.get("unit", ""); e = min(1.0, ease(t * 1.1))
        used = sum(s["value"] for s in segs); over = used > total
        pc = C["red"] if over else C["cyan"]; nm = "mb:panel"; H_ = min(y1 - y0, 460); py0 = y0 + (y1 - y0 - H_) / 2
        box(d, x0, py0, x1, py0 + H_, pc, 1, fill=P(), r=22, name=nm, ticks=True)
        vf = font(24, True, True); full = f"{fmt(used)} / {fmt(total)}{unit}"; vw = tw(d, full, vf)[0]; lf_ = font(24, True, True)
        text_c(d, R.clip(d, V.get("label", "MEMORY"), lf_, w - 60 - vw - 30), py0 + 24, lf_, pc, 1, glow=False, x=x0 + 30, name="mb:label", parent=nm)
        val = f"{fmt(used * e)} / {fmt(total)}{unit}"; val = val if tw(d, val, vf)[0] <= vw else full
        text_c(d, val, py0 + 24, vf, C["red"] if over else C["white"], 1, glow=False, x=x1 - 30 - vw, name="mb:val", parent=nm)
        bx0, bx1, by0, by1 = x0 + 30, x1 - 30, py0 + 96, py0 + 96 + 100
        d.rounded_rectangle((bx0, by0, bx1, by1), 18, outline=mix(pc, 1), width=3); reg("mb:track", (bx0, by0, bx1, by1), nm)
        cur = 0.0; bw = bx1 - bx0 - 12
        for s in segs:
            v = s["value"] * e; a_ = cur / total; b_ = min(1.0, (cur + v) / total)
            if b_ > a_ + .002: d.rounded_rectangle((bx0 + 6 + bw * a_, by0 + 6, bx0 + 6 + bw * b_, by1 - 6), 10, fill=mix(col(s.get("color", "cyan")), .92))
            cur += v
        if over and e > .9:
            for k in range(0, int(bw * .12), 14): d.line([(bx1 - 10 - k, by0 + 8), (bx1 - 10 - k - 16, by1 - 8)], fill=mix(C["red"], .9), width=4)
        for pct in (0, 50, 100):
            xx = bx0 + 6 + bw * pct / 100; d.line([(xx, by1 + 6), (xx, by1 + 16)], fill=mix(C["dim"], 1), width=2)
            text_c(d, f"{pct}%", by1 + 20, font(18, False, True), C["dim"], 1, glow=False, cx=min(max(xx, bx0 + 20), bx1 - 20), name=f"mb:t{pct}", parent=nm)
        legend(d, segs, x0 + 30, by1 + 66, w - 60, "mb:lg", nm, size=26)

    def ctxgrid(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; cols_ = V.get("cols", 10 if w < 800 else 20); n = V.get("cells", 60); rows_ = math.ceil(n / cols_)
        segs = V["segments"]; drop = V.get("drop", 0); gap = 8; cs = min((w - 50 - (cols_ - 1) * gap) / cols_, (h - 150 - (rows_ - 1) * gap) / rows_, 70)
        gw, gh = cols_ * cs + (cols_ - 1) * gap, rows_ * cs + (rows_ - 1) * gap; pw, ph = gw + 50, gh + 100 + 54
        px0 = (x0 + x1) / 2 - pw / 2; py0 = y0 + max(0, (h - ph) / 2); nm = "cg:panel"
        box(d, px0, py0, px0 + pw, py0 + ph, C["cyan"], 1, fill=P(), r=22, name=nm, ticks=True)
        text_c(d, V.get("label", "CONTEXT WINDOW"), py0 + 20, font(26, True, True), C["cyan"], 1, glow=False, x=px0 + 26, name="cg:label", parent=nm)
        owners = []
        for s in segs: owners += [s.get("color", "cyan")] * s["count"]
        owners += [None] * (n - len(owners)); owners = owners[:n]; shown = int(len(owners) * ease(t * .9)) if V.get("animate", True) else n
        gx, gy = px0 + 25, py0 + 70; fade = ease((t - .8) * 1.5)
        for i in range(n):
            r_, c_ = divmod(i, cols_); x = gx + c_ * (cs + gap); y = gy + r_ * (cs + gap); o = owners[i]
            if o is None or i >= shown: d.rounded_rectangle((x, y, x + cs, y + cs), 8, outline=R.LINEC, width=2)
            elif i < drop:
                k = 1 - fade * .85; d.rounded_rectangle((x, y, x + cs, y + cs), 8, fill=mix(col(o), .35 * k), outline=mix(C["red"], k) if fade > .2 else mix(col(o), 1), width=2)
            else: d.rounded_rectangle((x, y, x + cs, y + cs), 8, fill=mix(col(o), .55), outline=mix(col(o), 1), width=2)
        reg("cg:grid", (gx, gy, gx + gw, gy + gh), nm)
        ly = gy + gh + 18
        if drop and fade > .3: text_c(d, V.get("drop_label", "FORGOTTEN"), py0 + 20, font(24, True, True), C["red"], fade, glow=False, x=px0 + pw - 26 - tw(d, V.get("drop_label", "FORGOTTEN"), font(24, True, True))[0], name="cg:drop", parent=nm)
        legend(d, segs, px0 + 26, ly, pw - 52, "cg:lg", nm, size=21)

    # ================= tokenizer =================
    def tokenize(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; h = y1 - y0; land = w > h * 1.3; cx = (x0 + x1) / 2; pieces = V["pieces"]; text = V.get("text") or " ".join(pieces)
        tmax = (w * .6 if land else w) - 70; tf = fit_font(d, text, 38 if land else 40, tmax, True, True, 20); text = R.clip(d, text, tf, tmax); th = tw(d, text, tf)[1]
        cy = y0 + 4; bx1 = (x0 + 20 + w * .6) if land else x1 - 20; tcx = ((x0 + 20) + bx1) / 2
        box(d, x0 + 20, cy, bx1, cy + th + 40, C["white"], 1, fill=P(), r=16, name="tk:text")
        text_c(d, text, cy + 18, tf, C["white"], 1, glow=False, cx=tcx, name="tk:tt", parent="tk:text")
        ay = cy + th + 40 + 12; arrow(d, tcx, ay, tcx, ay + 36, C["yellow"], ease((t - .3) * 3)); text_c(d, V.get("tool", "TOKENIZER"), ay + 8, font(18, True, True), C["yellow"], ease((t - .3) * 3), glow=False, x=tcx + 24, name="tk:tool")
        for s_ in (1.0, .88, .78, .68):   # shrink the chip rows until text card + chips + count badge fit the area
            f = font(int((32 if land else 34) * s_), True, True); idf = font(max(12, int(18 * s_)), False, True); ws = [tw(d, p, f)[0] + int(36 * s_) for p in pieces]; gap = 14; rows = [[]]; rw = 0
            for i, wd_ in enumerate(ws):
                if rows[-1] and rw + gap + wd_ > w - 50: rows.append([]); rw = 0
                rows[-1].append(i); rw += wd_ + (gap if len(rows[-1]) > 1 else 0)
            chh = int((58 if land else 66) * s_); pitch = chh + int((10 + 22 + (12 if land else 22)) * s_)
            if (ay + 36 + 16 - y0) + len(rows) * pitch + (0 if land else int(80 * s_)) <= h: break
        y = ay + 36 + 16; cols_ = [C["cyan"], C["yellow"], C["green"], C["orange"], C["cyan"], C["yellow"]]; shown = int(len(pieces) * ease(t * .9) + .999) if V.get("animate", True) else len(pieces)
        for r in rows:
            tot = sum(ws[i] for i in r) + gap * (len(r) - 1); x = cx - tot / 2
            for i in r:
                a = 1 if i < shown else 0; c = cols_[i % 6]
                if a:
                    box(d, x, y, x + ws[i], y + chh, c, a, fill=c, r=14, name=f"tk:c{i}")
                    text_c(d, pieces[i], y + (chh - f.size) / 2 - 2, f, C["white"], a, glow=False, x=x + int(18 * s_), name=f"tk:w{i}", parent=f"tk:c{i}")
                    text_c(d, R.tokid(pieces[i]), y + chh + 8, idf, c, a * .9, glow=False, cx=x + ws[i] / 2, name=f"tk:id{i}")
                x += ws[i] + gap
            y += pitch
        if V.get("count", True):
            lab = V.get("count_label", f"= {len(pieces)} TOKENS"); cwid = (x1 - 20 - (bx1 + 20)) if land else w - 80; lf = fit_font(d, lab, 40 if land else 46, cwid - 56, True, True, 18); lab = R.clip(d, lab, lf, cwid - 56); lw_, lh_ = tw(d, lab, lf)
            if land: ccx, cyy = (bx1 + 20 + x1 - 20) / 2, cy + (th + 40 - lh_ - 36) / 2
            else: ccx, cyy = cx, y + 6
            a = ease((t - 1.0) * 3); box(d, ccx - lw_ / 2 - 28, cyy, ccx + lw_ / 2 + 28, cyy + lh_ + 36, C["green"], a, fill=C["green"], r=18, name="tk:count", ticks=True)
            text_c(d, lab, cyy + 14, lf, C["green"], a, cx=ccx, name="tk:ct", parent="tk:count")

    # ================= bits =================
    def bits(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; land = w > h * 1.3; tok = V.get("token", "arti"); tid = V.get("id", 5699); bs = V.get("bits", "0001011001000011"); n = len(bs)
        f = font(40 if land else 44, True, True); tw_, th_ = tw(d, tok, f); idf = font(54 if land else 70, True, True); idt = f"#{tid}"; gap = 8
        if land:
            per = 8; cs = min(46, (w * .42 - (per - 1) * gap) / per); rows_ = math.ceil(n / per); gw = per * cs + (per - 1) * gap; gh = rows_ * cs + (rows_ - 1) * gap
            cy = y0 + (h - 40) / 2; tx = x0 + 10; box(d, tx, cy - th_ / 2 - 20, tx + tw_ + 50, cy + th_ / 2 + 20, C["cyan"], 1, fill=C["cyan"], r=16, name="bt:tok")
            text_c(d, tok, cy - th_ / 2 - 2, f, C["white"], 1, glow=False, x=tx + 25, name="bt:tt", parent="bt:tok")
            a1 = tx + tw_ + 50 + 14; iw = tw(d, idt, idf)[0]; ix = a1 + 60 + 20
            arrow(d, a1, cy, a1 + 52, cy, C["yellow"], ease((t - .3) * 3)); text_c(d, idt, cy - tw(d, idt, idf)[1] / 2 - 8, idf, C["yellow"], ease((t - .4) * 3), x=ix, name="bt:id")
            a2 = ix + iw + 14; arrow(d, a2, cy, a2 + 52, cy, C["yellow"], ease((t - .8) * 3)); gx = x1 - gw - 10; gy = cy - gh / 2
            lab = R.clip(d, V.get("label", f"{n} bits = {n // 8} bytes"), font(26, True, True), x1 - x0 - 20); text_c(d, lab, gy + gh + 22, font(26, True, True), C["green"], ease((t - 1.4) * 3), cx=min(max(gx + gw / 2, x0 + tw(d, lab, font(26, True, True))[0] / 2 + 4), x1 - tw(d, lab, font(26, True, True))[0] / 2 - 4), name="bt:label")
        else:
            kk = min(1.0, max(.6, (h - 10) / 600)); f = font(int(44 * kk), True, True); tw_, th_ = tw(d, tok, f); idf = font(int(70 * kk), True, True)   # scale the vertical stack to the available height
            cx = (x0 + x1) / 2; yy = y0 + 8
            box(d, cx - tw_ / 2 - 30, yy, cx + tw_ / 2 + 30, yy + th_ + 40, C["cyan"], 1, fill=C["cyan"], r=16, name="bt:tok"); text_c(d, tok, yy + 18, f, C["white"], 1, glow=False, cx=cx, name="bt:tt", parent="bt:tok")
            yy += th_ + 40 + 14; arrow(d, cx, yy, cx, yy + int(42 * kk), C["yellow"], ease((t - .3) * 3)); yy += int(56 * kk)
            text_c(d, idt, yy, idf, C["yellow"], ease((t - .4) * 3), cx=cx, name="bt:id"); yy += tw(d, idt, idf)[1] + 40
            arrow(d, cx, yy, cx, yy + int(42 * kk), C["yellow"], ease((t - .8) * 3)); yy += int(56 * kk)
            per = 8; cs = min(int(56 * kk), (w - 60 - (per - 1) * gap) / per); rows_ = math.ceil(n / per); gw = per * cs + (per - 1) * gap; gh = rows_ * cs + (rows_ - 1) * gap; gx = cx - gw / 2; gy = yy
            lab = R.clip(d, V.get("label", f"{n} bits = {n // 8} bytes"), font(30, True, True), w - 20); text_c(d, lab, gy + gh + 16, font(30, True, True), C["green"], ease((t - 1.4) * 3), cx=cx, name="bt:label")
        for i, ch in enumerate(bs):
            r_, c_ = divmod(i, per); x = gx + c_ * (cs + gap); y = gy + r_ * (cs + gap); on = ch == "1"; k = 1 if i < int(n * ease((t - .9) * 1.1)) else 0
            d.rounded_rectangle((x, y, x + cs, y + cs), 8, fill=mix(C["green"] if on else C["dim"], .5 * k + .05), outline=mix(C["green"] if on else C["dim"], k * .9 + .1), width=2)
            if k: text_c(d, ch, y + cs / 2 - cs * .3, font(int(cs * .6), True, True), C["white"], 1, glow=False, cx=x + cs / 2, name=f"bt:b{i}", parent="bt:grid")
        reg("bt:grid", (gx, gy, gx + gw, gy + gh))

    # ================= neural network =================
    def network(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; layers = V.get("layers", [3, 5, 5, 2]); L = len(layers); ph = (t * V.get("speed", 1.6)) % (L + 1); ny0, ny1 = y0 + 20, y1 - 80
        pos = []
        for i, n in enumerate(layers):
            xs = x0 + 50 + (w - 100) * i / (L - 1); col_ = [(xs, ny0 + (ny1 - ny0) * (j + .5) / n) for j in range(n)]; pos.append(col_)
        for i in range(L - 1):
            for a_ in pos[i]:
                for b_ in pos[i + 1]:
                    act = 1 - min(1, abs(ph - (i + .5)) / 1.0); d.line([a_, b_], fill=mix(C["cyan"], .12 + .55 * act), width=2)
        for i, colp in enumerate(pos):
            act = 1 - min(1, abs(ph - i) / .9); c = C["yellow"] if i == 0 else (C["green"] if i == L - 1 else C["cyan"])
            for (x, y) in colp: d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=mix(c, .25 + .7 * act), outline=mix(c, .9), width=3)
            reg(f"nn:l{i}", (colp[0][0] - 17, colp[0][1] - 17, colp[-1][0] + 17, colp[-1][1] + 17))
        fl = font(24, True, True)
        third = (w - 40) / 3; ly = ny1 + 26
        text_c(d, R.clip(d, V.get("in", "TOKENS IN"), fl, third), ly, fl, C["yellow"], 1, glow=False, x=x0 + 20, name="nn:in"); text_r(d, R.clip(d, V.get("out", "NEXT TOKEN"), fl, third), x1 - 20, ly, fl, C["green"], 1, "nn:out")
        hid = V.get("hidden", "HIDDEN LAYERS")
        if hid: hf_ = font(20, False, True); text_c(d, R.clip(d, hid, hf_, third - 20), ly + 3, hf_, C["dim"], 1, glow=False, cx=(x0 + x1) / 2, name="nn:hid")

    def text_r(d, s, xr, y, f, c, a, name, parent=None):
        return text_c(d, s, y, f, c, a, glow=False, x=xr - tw(d, s, f)[0], name=name, parent=parent)

    # ================= CPU vs GPU =================
    def cpugpu(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; land = w > h; gap = 30
        specs = [V.get("a", dict(name="CPU", cores=8, color="orange", note="few strong cores")), V.get("b", dict(name="GPU", cores=2000, color="green", note="thousands of tiny cores"))]
        cw_, ch_ = ((w - gap) / 2, h) if land else (w, (h - gap) / 2)
        for k, sp in enumerate(specs):
            px0 = x0 + (k * (cw_ + gap) if land else 0); py0 = y0 + (0 if land else k * (ch_ + gap)); c = col(sp.get("color", "cyan")); a = ease((t - k * .4) * 3); nm = f"cg{k}"
            box(d, px0, py0, px0 + cw_, py0 + ch_, c, a, fill=P(), r=20, name=nm, ticks=True)
            text_c(d, sp["name"], py0 + 18, font(40, True, True), c, a, glow=False, x=px0 + 28, name=f"{nm}:n", parent=nm)
            cs = f"{sp['cores']:,} cores"; narrow = cw_ < 420
            if narrow: text_c(d, cs, py0 + 62, font(24, True, True), C["white"], a, glow=False, x=px0 + 28, name=f"{nm}:c", parent=nm)
            else: text_r(d, cs, px0 + cw_ - 28, py0 + 24, font(28, True, True), C["white"], a, f"{nm}:c", nm)
            gx0, gy0, gx1, gy1 = px0 + 30, py0 + (116 if narrow else 84), px0 + cw_ - 30, py0 + ch_ - 70; cores = sp["cores"]; side = max(2, min(cores, 400)); cols_ = max(1, int(math.sqrt(side * (gx1 - gx0) / max(1, gy1 - gy0))))
            rows_ = math.ceil(side / cols_); cell = min((gx1 - gx0) / cols_, (gy1 - gy0) / rows_) * .78; sp_ = min((gx1 - gx0) / cols_, (gy1 - gy0) / rows_)
            ox = (gx0 + gx1) / 2 - cols_ * sp_ / 2; oy = (gy0 + gy1) / 2 - rows_ * sp_ / 2; lit = int(side * ease(t * .9))
            for i in range(side):
                r_, c_ = divmod(i, cols_); x = ox + c_ * sp_ + (sp_ - cell) / 2; y = oy + r_ * sp_ + (sp_ - cell) / 2
                d.rectangle((x, y, x + cell, y + cell), fill=mix(c, .85 if i < lit else .12))
            reg(f"{nm}:cores", (ox, oy, ox + cols_ * sp_, oy + rows_ * sp_), nm)
            text_c(d, R.clip(d, sp.get("note", ""), font(24, True), cw_ - 40), py0 + ch_ - 54, font(24, True), C["white"], a, glow=False, cx=px0 + cw_ / 2, name=f"{nm}:note", parent=nm)

    # ================= icon flow =================
    def flowicons(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; nodes = V["nodes"]; n = len(nodes); land = w > h * 1.3; ph = (t * 1.3) % n
        if land:
            ins = 90; ww_ = w - 2 * ins; sz = min(110, (ww_ - (n - 1) * 70) / n); gap = (ww_ - n * sz) / max(1, n - 1); cy = y0 + h / 2 - 20
            for i, nd in enumerate(nodes):
                cx = x0 + ins + sz / 2 + i * (sz + gap); c = col(nd.get("color", ["cyan", "yellow", "green", "orange", "red"][i % 5])); a = ease((t - i * .25) * 3)
                tile_icon(d, nd.get("icon", "gear"), cx, cy, sz, c, a, name=f"fi:n{i}", brand=nd.get("brand"))
                lf_ = fit_font(d, nd["label"], 26, sz + gap - 10, True, minsize=16); text_c(d, R.clip(d, nd["label"], lf_, sz + gap - 10), cy + sz / 2 + 16, lf_, C["white"], a, glow=False, cx=cx, name=f"fi:l{i}")
                if i < n - 1: arrow(d, cx + sz / 2 + 12, cy, cx + sz / 2 + gap - 12, cy, C["yellow"], a, 4)
            px = x0 + ins + sz / 2 + ph * (sz + gap); d.ellipse((px - 7, cy - 7 - sz / 2 - 24, px + 7, cy + 7 - sz / 2 - 24), fill=mix(C["yellow"], 1))
        else:
            sz = min(120, (h - (n - 1) * 54) / n); gap = (h - n * sz) / max(1, n - 1) if n > 1 else 0; cx = x0 + sz / 2 + 60
            for i, nd in enumerate(nodes):
                cy = y0 + sz / 2 + i * (sz + gap); c = col(nd.get("color", ["cyan", "yellow", "green", "orange", "red"][i % 5])); a = ease((t - i * .25) * 3)
                tile_icon(d, nd.get("icon", "gear"), cx, cy, sz, c, a, name=f"fi:n{i}", brand=nd.get("brand"))
                lf, ls, lh = R.lines_fit(d, nd["label"], 38, x1 - (cx + sz / 2 + 30), sz)
                R.block(d, f"fi:l{i}.", ls, lf, lh, cy - len(ls) * lh / 2 + 2, C["white"], a, x=cx + sz / 2 + 30)
                if i < n - 1: arrow(d, cx, cy + sz / 2 + 8, cx, cy + sz / 2 + gap - 8, C["yellow"], a, 4)
            pass

    # ================= bars (A vs B with big numbers, optional limit / log) =================
    def bars(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; items = V["items"]; n = len(items); unit = V.get("unit", ""); logs = V.get("log", False); mx = max(i["value"] for i in items); e = min(1.0, ease(t * 1.1))
        sc = (lambda v: math.log10(v + 1) / math.log10(mx + 1)) if logs else (lambda v: v / mx)
        lim = V.get("limit"); rowh = min(150, (y1 - y0 - (56 if lim else 10)) / n); top = y0 + (56 if lim else 0) + max(0, ((y1 - y0 - (56 if lim else 0)) - rowh * n) / 2)
        for i, it in enumerate(items):
            y = top + i * rowh; c = col(it.get("color", ["cyan", "yellow", "green", "orange"][i % 4])); a = ease((t - i * .18) * 3)
            lf = fit_font(d, it["label"], 30, w * .55, True, minsize=18); text_c(d, R.clip(d, it["label"], lf, w * .55), y, lf, C["white"], a, glow=False, x=x0, name=f"br:l{i}")
            vs = it.get("text") or f"{fmt(it['value'])}{unit}"; vf = font(34, True, True); vw = tw(d, vs, vf)[0]; shown = vs if it.get("text") else f"{fmt(it['value'] * e)}{unit}"
            text_c(d, shown if tw(d, shown, vf)[0] <= vw else vs, y - 2, vf, c, a, glow=False, x=x1 - vw, name=f"br:v{i}")
            by = y + 50; bh = min(34, rowh - 70); d.rounded_rectangle((x0, by, x1, by + bh), bh // 2, outline=R.LINEC, width=2); reg(f"br:t{i}", (x0, by, x1, by + bh))
            wf = max(0, (w - 8) * sc(it["value"]) * e)
            if wf > bh: d.rounded_rectangle((x0 + 4, by + 4, x0 + 4 + wf, by + bh - 4), bh // 2 - 3, fill=mix(c, .92 * a))
            if it.get("note") and rowh >= 96: text_c(d, it["note"], by + bh + 6, font(20, False, True), C["dim"], a, glow=False, x=x0, name=f"br:n{i}")
        if lim:
            lx = x0 + 4 + (w - 8) * sc(lim["value"]); d.line([(lx, top - 14), (lx, top + rowh * n - 20)], fill=mix(C["red"], .9), width=3)
            tag(d, lim.get("label", "LIMIT"), min(max(lx - 60, x0), x1 - 170), top - 50, C["red"], 1, "br:lim", size=18)

    # ================= equation =================
    def equation(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; terms = [{"t": x} if isinstance(x, str) else x for x in V["terms"]]; size = V.get("size", 66)
        OPS = set("×÷+-=≈→*/")
        while True:
            f = font(size, True, True); items = []
            for k in terms:
                isop = k["t"] in OPS; ww = tw(d, k["t"], f)[0] + (0 if isop else 44); items.append((k, isop, ww))
            rows, cur, cw = [], [], 0
            for it in items:
                if cur and cw + 18 + it[2] > w - 20: rows.append(cur); cur, cw = [], 0
                cur.append(it); cw += it[2] + (18 if len(cur) > 1 else 0)
            if cur: rows.append(cur)
            if (len(rows) <= 3 and len(rows) * (size + 92) <= (y1 - y0) and max(sum(i[2] for i in r) + 18 * (len(r) - 1) for r in rows) <= w - 20) or size <= 26: break
            size -= 4
        rh = size + 92; top = y0 + max(0, ((y1 - y0) - rh * len(rows)) / 2); idx = 0
        for r, row in enumerate(rows):
            tot = sum(i[2] for i in row) + 18 * (len(row) - 1); x = (x0 + x1) / 2 - tot / 2; y = top + r * rh
            for (k, isop, ww) in row:
                a = ease((t - idx * .32) * 3); last = idx == len(terms) - 1; c = col(k.get("c", "yellow" if last else ("dim" if isop else "cyan")))
                if isop: text_c(d, k["t"], y + 20, f, C["dim"] if k["t"] != "=" else C["white"], a, glow=False, x=x, name=f"eq:o{idx}")
                else:
                    box(d, x, y, x + ww, y + size + 40, c, a, fill=c, r=16, name=f"eq:b{idx}", ticks=last)
                    text_c(d, k["t"], y + 18, f, C["white"] if not last else c, a, glow=last, x=x + 22, name=f"eq:t{idx}", parent=f"eq:b{idx}")
                    if k.get("s"): text_c(d, k["s"], y + size + 50, font(20, True), C["dim"], a, glow=False, cx=x + ww / 2, name=f"eq:s{idx}")
                x += ww + 18; idx += 1

    # ================= cache hit / miss ledger =================
    def cache(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; rows = V["rows"]; n = len(rows); unit = V.get("unit", "$"); rh = min(96, (y1 - y0 - 110) / n); top = y0 + 4; saved = 0
        for i, r in enumerate(rows):
            y = top + i * (rh + 10); hit = r.get("hit", False); c = C["green"] if hit else C["red"]; a = ease((t - i * .3) * 3); nm = f"ca:r{i}"
            box(d, x0, y, x1, y1 if False else y + rh, c, a, fill=c, r=16, name=nm)
            text_c(d, R.clip(d, r["label"], font(28, True), w - 330), y + rh / 2 - 17, font(28, True), C["white"], a, glow=False, x=x0 + 24, name=f"ca:l{i}", parent=nm)
            tg = "HIT" if hit else "MISS"; f = font(22, True, True); tgw = tw(d, tg, f)[0] + 28; tx = x1 - 190 - tgw
            d.rounded_rectangle((tx, y + rh / 2 - 20, tx + tgw, y + rh / 2 + 20), 10, fill=mix(c, .9 * a)); text_c(d, tg, y + rh / 2 - 13, f, C["white"] if False else (10, 10, 20), a, glow=False, cx=tx + tgw / 2, name=f"ca:g{i}", parent=nm)
            text_r(d, f"{unit}{r['cost']}", x1 - 24, y + rh / 2 - 17, font(30, True, True), c, a, f"ca:c{i}", nm)
            if hit: saved += r.get("saved", 0) * (a > .5)
        if V.get("saved"):
            ty = top + n * (rh + 10) + 6; lab = f"{V.get('saved_label', 'SAVED')}: {V['saved']}"; lf = fit_font(d, lab, 40, w - 60, True, True)
            box(d, x0 + 20, ty, x1 - 20, ty + 76, C["green"], ease((t - n * .3) * 3), fill=C["green"], r=18, name="ca:total", ticks=True)
            text_c(d, lab, ty + 18, lf, C["green"], ease((t - n * .3) * 3), cx=(x0 + x1) / 2, name="ca:tt", parent="ca:total")

    # ================= agent loop =================
    def agent_loop(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; nodes = V.get("nodes", ["THINK", "ACT", "OBSERVE", "ANSWER"]); n = len(nodes); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        bw, bh = min(190, w * .3), 74; rx, ry = (w - bw) / 2 - 6, (h - bh) / 2 - 10; ph = (t * V.get("speed", 1.0)) % n
        pts = [(cx + rx * math.sin(2 * math.pi * i / n), cy - ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
        for i in range(n):
            a_, b_ = pts[i], pts[(i + 1) % n]; m = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2); dx, dy = (b_[0] - a_[0]), (b_[1] - a_[1]); ln = math.hypot(dx, dy) or 1
            sx, sy = a_[0] + dx * (.5 * bw / max(abs(dx), 1) if abs(dx) > abs(dy) else .5 * bh / max(abs(dy), 1)) * 1.15, a_[1] + dy * (.5 * bw / max(abs(dx), 1) if abs(dx) > abs(dy) else .5 * bh / max(abs(dy), 1)) * 1.15
            arrow(d, a_[0] + dx * .32, a_[1] + dy * .32, a_[0] + dx * .68, a_[1] + dy * .68, C["yellow"], .35 + .65 * (1 - min(1, abs(ph - i - .5))), 4)
        for i, nm_ in enumerate(nodes):
            x, y = pts[i]; act = 1 - min(1, min(abs(ph - i), abs(ph - i + n), abs(ph - i - n)) / .8); c = [C["cyan"], C["yellow"], C["green"], C["orange"], C["red"]][i % 5]
            nm = f"al:n{i}"; box(d, x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2, c, .45 + .55 * act, fill=c, r=18, name=nm, ticks=act > .6)
            nf = fit_font(d, nm_, 30, bw - 24, True, True, 16); text_c(d, R.clip(d, nm_, nf, bw - 24), y - 17, nf, C["white"], .55 + .45 * act, glow=False, cx=x, name=f"al:t{i}", parent=nm)
        text_c(d, V.get("center", "LOOP"), cy - 20, font(36, True, True), C["dim"], 1, glow=False, cx=cx, name="al:c")

    # ================= brand logos =================
    def paste_tile(d, bid, x, y, px, a=1.0):
        t = LG.tile(bid, px)
        if a < .999: t = t.copy(); t.putalpha(t.getchannel("A").point(lambda v: int(v * max(0, a))))
        d._image.paste(t, (int(x), int(y)), t)

    def brand_ids(sc):
        """explicit scene["brand"] (list of registry ids, [] = none) else auto-detect product names in the spoken/caption text"""
        if "brand" in sc: return list(sc["brand"])
        txt = " ".join(str(sc.get(k, "")) for k in ("say", "sub", "caption")) + " " + " ".join(sc.get("headline", []))
        return LG.detect(txt)

    def brand_strip(d, ids, x0, y, x1, t):
        ids = ids[:4]; f = font(28, True); ts = 60; gap = 14
        wf = lambda: [ts + 14 + tw(d, LG.registry()[b]["name"], f)[0] + 30 for b in ids]; ws = wf()
        while sum(ws) + gap * (len(ws) - 1) > x1 - x0 - 6 and (f.size > 16 or ts > 40): f = font(max(16, f.size - 2), True); ts = max(40, ts - 2); ws = wf()
        names = sum(ws) + gap * (len(ws) - 1) <= x1 - x0 - 6
        if not names: ws = [ts + 16 for _ in ids]   # logo-only chips when the names do not fit
        x = (x0 + x1) / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, b in enumerate(ids):
            a = ease((t - .15 - i * .12) * 3); nm = f"brand:{i}"; box(d, x, y, x + ws[i], y + ts + 12, LG_color(b), a, fill=P(), r=18, wd=2, name=nm)
            paste_tile(d, b, x + 8, y + 6, ts, a); reg(f"{nm}:logo", (x + 8, y + 6, x + 8 + ts, y + 6 + ts), nm)
            if names: text_c(d, LG.registry()[b]["name"], y + 6 + (ts - f.size) / 2 - 2, f, C["white"], a, glow=False, x=x + 8 + ts + 14, name=f"{nm}:name", parent=nm)
            x += ws[i] + gap

    def LG_color(b):
        c = LG.brand_color(b); return c if LG.lum(c) > .12 else C["dim"]

    def brands(d, V, t, A):
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; items = [it if isinstance(it, dict) else dict(id=it) for it in V["items"]]; n = len(items)
        land = w > h * 1.3; cols_ = n if (n <= 3 or land) else 2; rows_ = math.ceil(n / cols_); gap = 28
        cell_w = (w - 8 - (cols_ - 1) * gap) / cols_; ts = int(min(190, cell_w - 10, (h - (rows_ - 1) * gap) / rows_ - 56)); ts = max(70, ts); cell_w = min(cell_w, ts + 20); tot_w = cols_ * cell_w + (cols_ - 1) * gap; gx0 = (x0 + x1) / 2 - tot_w / 2; tot_h = rows_ * (ts + 52) + (rows_ - 1) * gap; gy0 = y0 + max(0, (h - tot_h) / 2)
        for i, it in enumerate(items):
            r_, c_ = divmod(i, cols_); cx = gx0 + c_ * (cell_w + gap) + cell_w / 2; y = gy0 + r_ * (ts + 52 + gap); a = ease((t - i * .18) * 3); nm = f"bd:{i}"
            paste_tile(d, it["id"], cx - ts / 2, y, ts, a); reg(nm, (cx - ts / 2, y, cx + ts / 2, y + ts))
            lab = it.get("label") or LG.registry()[it["id"]]["name"]; lf = fit_font(d, lab, 32, cell_w + gap - 6, True, minsize=16)
            text_c(d, R.clip(d, lab, lf, cell_w + gap - 6), y + ts + 12, lf, C["white"], a, glow=False, cx=cx, name=f"bd:n{i}")

    # ================= generic assistant chat UI (not a copy of any vendor UI) =================
    def chatui(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; msgs = V["msgs"]; bid = V.get("brand"); title = V.get("title") or (LG.registry()[bid]["name"] if bid else "AI assistant"); size = 30
        hh = 76; ih = 70; avail = (y1 - y0) - hh - ih - 40
        ml = 2 if w > (y1 - y0) * 1.3 else 3
        while True:
            f = font(size, True); lh = int(size * 1.22); rows = [wrap(d, m["text"], f, w * .74 - 40) for m in msgs]
            rows = [r[:ml - 1] + [R.clip(d, " ".join(r[ml - 1:]), f, w * .74 - 40)] if len(r) > ml else r for r in rows]; hs = [28 + lh * len(r) for r in rows]
            if sum(hs) + 18 * (len(msgs) - 1) <= avail: break
            if size <= 18:
                if ml > 1: ml -= 1; size = 24; continue
                break
            size -= 2
        H_ = min(y1 - y0, hh + 20 + sum(hs) + 18 * (len(msgs) - 1) + 20 + ih); wy0 = y0 + max(0, (y1 - y0 - H_) / 2)
        box(d, x0, wy0, x1, wy0 + H_, C["cyan"], 1, fill=P(), r=22, name="ui:win", ticks=True)
        d.line([(x0 + 2, wy0 + hh), (x1 - 2, wy0 + hh)], fill=R.LINEC, width=2)
        if bid: paste_tile(d, bid, x0 + 18, wy0 + 12, 52); reg("ui:logo", (x0 + 18, wy0 + 12, x0 + 70, wy0 + 64), "ui:win"); tx = x0 + 84
        else: glyph(d, "agent", x0 + 44, wy0 + 38, 44, C["cyan"], 1); reg("ui:logo", (x0 + 20, wy0 + 14, x0 + 68, wy0 + 62), "ui:win"); tx = x0 + 84
        text_c(d, title, wy0 + 22, font(28, True), C["white"], 1, glow=False, x=tx, name="ui:title", parent="ui:win")
        y = wy0 + hh + 20
        for i, m in enumerate(msgs):
            user = m.get("who", "user") == "user"; a = ease((t - .2 - i * .45) * 3); c = C["cyan"] if user else C["green"]; bw = max(tw(d, l, f)[0] for l in rows[i]) + 40
            bx = (x1 - 24 - bw) if user else (x0 + 24); box(d, bx, y, bx + bw, y + hs[i], c, a, fill=c, r=20, name=f"ui:b{i}", parent="ui:win")
            R.block(d, f"ui:t{i}.", rows[i], f, lh, y + 14, C["white"], a, x=bx + 20, parent=f"ui:b{i}"); y += hs[i] + 18
        iy = wy0 + H_ - ih + 8; box(d, x0 + 20, iy, x1 - 20, iy + ih - 24, C["dim"], 1, fill=None, r=24, wd=2, name="ui:input", parent="ui:win")
        text_c(d, V.get("placeholder", "Message..."), iy + 14, font(24, False), C["dim"], 1, glow=False, x=x0 + 44, name="ui:ph", parent="ui:input")
        d.ellipse((x1 - 70, iy + 3, x1 - 30, iy + 43), fill=mix(C["cyan"], .9)); arrow(d, x1 - 62, iy + 23, x1 - 38, iy + 23, (10, 14, 26), 1, 4); reg("ui:send", (x1 - 70, iy + 3, x1 - 30, iy + 43), "ui:input")

    # ================= generic CLI coding-agent terminal =================
    def cli_agent(d, V, t, A):
        x0, y0, x1, y1 = A; w = x1 - x0; bid = V.get("brand"); steps = V.get("steps", []); prompt = V.get("prompt", ""); size = 28
        while size > 18 and max([tw(d, "\u25cf " + sx, R.code_font(size))[0] for sx in steps] + [tw(d, "> " + prompt, R.code_font(size))[0]]) > w - 90: size -= 2
        f = R.code_font(size); prompt = R.clip(d, prompt, f, w - 90 - tw(d, "> ", f)[0]); steps = [R.clip(d, sx, f, w - 90 - tw(d, "\u25cf ", f)[0]) for sx in steps]; lh = int(size * 1.7); hh = 62; H_ = min(y1 - y0, hh + 30 + (lh + 26) + lh * len(steps) + 30); wy0 = y0 + max(0, (y1 - y0 - H_) / 2)
        box(d, x0, wy0, x1, wy0 + H_, C["green"], 1, fill=P(), r=16, name="cl:win", ticks=True); d.line([(x0 + 2, wy0 + hh), (x1 - 2, wy0 + hh)], fill=R.LINEC, width=2)
        for i, c in enumerate((C["red"], C["yellow"], C["green"])): d.ellipse((x0 + 24 + i * 28, wy0 + 22, x0 + 40 + i * 28, wy0 + 38), fill=mix(c, 1))
        reg("cl:dots", (x0 + 24, wy0 + 22, x0 + 92, wy0 + 38), "cl:win"); tx = x0 + 116
        if bid: paste_tile(d, bid, tx, wy0 + 10, 42); reg("cl:logo", (tx, wy0 + 10, tx + 42, wy0 + 52), "cl:win"); tx += 54
        text_c(d, V.get("title") or (LG.registry()[bid]["name"] if bid else "terminal"), wy0 + 18, font(22, True, True), C["dim"], 1, glow=False, x=tx, name="cl:title", parent="cl:win")
        py = wy0 + hh + 22; box(d, x0 + 20, py, x1 - 20, py + lh + 16, C["cyan"], 1, fill=None, r=12, wd=2, name="cl:prompt", parent="cl:win")
        typed = int(max(0, t - .2) * 60); txt = "> " + prompt; text_c(d, txt[:typed] if typed < len(txt) else txt, py + 8, f, C["white"], 1, glow=False, x=x0 + 40, name="cl:pt", parent="cl:prompt")
        y = py + lh + 16 + 22; used = len(txt) + 8
        for i, sx in enumerate(steps):
            done = t > .6 + i * .55; a = ease((t - .5 - i * .55) * 4); mark = "\u2713" if (done and t > 1.0 + i * .55) else "\u25cf"; c = C["green"] if mark == "\u2713" else C["yellow"]
            if a > 0: d.text((x0 + 40, y), mark, font=f, fill=mix(c, a)); d.text((x0 + 40 + tw(d, mark + " ", f)[0], y), sx, font=f, fill=mix(C["white"], a))
            reg(f"cl:s{i}", (x0 + 40, y, x0 + 40 + tw(d, mark + " " + sx, f)[0], y + size), "cl:win"); y += lh

    # ================= real screenshots (assets/shots + manifest.json; see docs/SHOTS.md) =================
    _shots = {}; _warned = set()

    def shot_entry(sid):
        if "m" not in _shots:
            base = os.path.join(os.path.dirname(os.path.abspath(R.__file__)), "assets", "shots")
            _shots["base"] = base; _shots["m"] = {e["id"]: e for e in json.load(open(os.path.join(base, "manifest.json")))["shots"]}
        e = _shots["m"][sid]; path = os.path.join(_shots["base"], e["file"])
        if not os.path.exists(path): raise FileNotFoundError(path)
        if sid not in _shots: _shots[sid] = Image.open(path).convert("RGBA")
        return e, _shots[sid]

    def shot(d, V, t, A):
        e, im = shot_entry(V["id"]); iw, ih = im.size; x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; land = w > h
        vp = e.get("viewport") or {}; frame = V.get("frame") or e.get("frame") or ("phone" if vp.get("w") == 390 else ("none" if e.get("method") == "terminal" else "browser"))
        bar = 30 if frame == "browser" else 0; bez = 12 if frame == "phone" else 0; sh_pad = 14
        if frame == "phone": ar = iw / ih
        else: ar = 16 / 9 if land else (1.15 if iw / ih > 1.15 else iw / ih)
        if land: wh = h - bar - 2 * bez - 2 * sh_pad; ww = min(wh * ar, w - 2 * bez - 2 * sh_pad); wh = ww / ar
        else:
            ww = min(w, 640) - 2 * bez - 2 * sh_pad; wh = ww / ar
            if wh + bar + 2 * bez + 2 * sh_pad > h: wh = h - bar - 2 * bez - 2 * sh_pad; ww = wh * ar
        ww, wh = int(ww), int(wh); cw_, ch_ = ww + 2 * bez, wh + bar + 2 * bez; cx0 = (x0 + x1) / 2 - cw_ / 2; cy0 = y0 + max(0, (h - ch_) / 2); wx, wy = cx0 + bez, cy0 + bar + bez
        # card: shadow + border (+ browser bar / phone notch)
        d.rounded_rectangle((cx0 + 8, cy0 + 12, cx0 + cw_ + 8, cy0 + ch_ + 12), 16, fill=mix((0, 0, 0), .55))
        box(d, cx0, cy0, cx0 + cw_, cy0 + ch_, C["cyan"], 1, fill=P(), r=16, name="sh:card")
        if frame == "browser":
            for i, c in enumerate((C["red"], C["yellow"], C["green"])): d.ellipse((cx0 + 14 + i * 20, cy0 + 9, cx0 + 26 + i * 20, cy0 + 21), fill=mix(c, 1))
            reg("sh:dots", (cx0 + 14, cy0 + 9, cx0 + 66, cy0 + 21), "sh:card"); host = urlparse(e.get("source_url", "")).netloc
            hf = font(16, False, True); text_c(d, R.clip(d, host, hf, cw_ - 130), cy0 + 6, hf, C["dim"], 1, glow=False, x=cx0 + 84, name="sh:host", parent="sh:card")
        elif frame == "phone": d.rounded_rectangle((cx0 + cw_ / 2 - 30, cy0 + 3, cx0 + cw_ / 2 + 30, cy0 + 9), 3, fill=mix(C["dim"], 1))
        # Ken-Burns: full image (contained in the window) -> crop around focus_box
        fb = V.get("focus_box") or e.get("focus_box") or [0, 0, 1, 1]; full_w = max(iw, ih * ar); full_h = full_w / ar
        tw_ = max(fb[2] * iw * 1.2, fb[3] * ih * 1.2 * ar); zoom = V.get("zoom")
        crop_w = full_w / zoom if zoom else tw_; crop_w = max(full_w / 2.2, min(full_w, crop_w)); derived = full_w / crop_w
        crop_h = crop_w / ar; fcx, fcy = (fb[0] + fb[2] / 2) * iw, (fb[1] + fb[3] / 2) * ih
        tcx = min(max(fcx, crop_w / 2), iw - crop_w / 2) if crop_w <= iw else iw / 2; tcy = min(max(fcy, crop_h / 2), ih - crop_h / 2) if crop_h <= ih else ih / 2
        p = 1.0 if (not zoom and derived < 1.3) else max(0.0, min(1.0, ease(t / 1.7)))
        cw_i = math.exp(math.log(full_w) * (1 - p) + math.log(crop_w) * p) if not (not zoom and derived < 1.3) else crop_w
        u = max(0.0, t - 1.9); dz = 1 + min(0.12, 0.02 * u)   # after the focus move the page keeps drifting in, with a soft push every ~2.4 s: a screenshot held still > 3.5 s is a frozen frame (QC pacing)
        for k in range(1, 6):
            v = (u - 2.4 * k + 1.2) / 0.3
            if -1 < v < 1: dz *= 1 + 0.035 * (0.5 + 0.5 * math.cos(v * math.pi))
        cw_i = cw_i / dz
        cx_i = iw / 2 * (1 - p) + tcx * p; cy_i = ih / 2 * (1 - p) + tcy * p; ch_i = cw_i / ar
        L, T = cx_i - cw_i / 2, cy_i - ch_i / 2
        tr = im.transform((ww, wh), Image.EXTENT, (L, T, L + cw_i, T + ch_i), Image.BICUBIC); canvas = Image.new("RGB", (ww, wh), P()); canvas.paste(tr, (0, 0), tr)
        cd = ImageDraw.Draw(canvas); sc_ = ww / cw_i; ha = max(0.0, min(1.0, ease((t - .45) * 2.5))) if p > .05 or (not zoom and derived < 1.3) else 0.0; lab_y = []
        for k, hl in enumerate(e.get("highlights", [])):
            bx = (hl["box"][0] * iw - L) * sc_; by = (hl["box"][1] * ih - T) * sc_; bw = hl["box"][2] * iw * sc_; bh = hl["box"][3] * ih * sc_
            bx0, by0, bx1, by1 = max(2, bx), max(2, by), min(ww - 3, bx + bw), min(wh - 3, by + bh)
            if ha > 0 and bx1 > bx0 + 6 and by1 > by0 + 6:
                cd.rounded_rectangle((bx0 - 3, by0 - 3, bx1 + 3, by1 + 3), 8, outline=mix(C["yellow"], .35 * ha), width=7); cd.rounded_rectangle((bx0, by0, bx1, by1), 6, outline=mix(C["yellow"], ha), width=3)
                if hl.get("label"):
                    lf = font(18, True); lw, lh_ = tw(cd, hl["label"], lf); chw, chh = lw + 20, lh_ + 14
                    cxl = min(max(bx0, 6), ww - chw - 6); cyl = by0 - chh - 6 if by0 - chh - 6 > 6 else by1 + 6
                    cyl = min(cyl, wh - chh - 44)
                    for yy in lab_y:   # keep label chips of several highlights apart
                        if abs(yy - cyl) < chh + 4: cyl = yy + chh + 6
                    cyl = min(cyl, wh - chh - 44); lab_y.append(cyl)
                    cd.rounded_rectangle((cxl, cyl, cxl + chw, cyl + chh), 10, fill=mix(C["yellow"], .95 * ha)); cd.text((cxl + 10 - cd.textbbox((0, 0), hl["label"], font=lf)[0], cyl + 6), hl["label"], font=lf, fill=(20, 20, 24))
                    reg(f"sh:hl{k}", (wx + cxl, wy + cyl, wx + cxl + chw, wy + cyl + chh), "sh:image")
        # source credit chip (required)
        cred = f"{e.get('publisher', '')} - {urlparse(e.get('source_url', '')).netloc}".strip(" -"); sf = font(15, True); sw = tw(cd, cred, sf)[0] + 20
        if sw > ww - 20: cred = R.clip(d, cred, sf, ww - 40); sw = tw(cd, cred, sf)[0] + 20
        cd.rounded_rectangle((8, wh - 32, 8 + sw, wh - 8), 8, fill=(14, 18, 30), outline=(60, 70, 96)); cd.text((18 - cd.textbbox((0, 0), cred, font=sf)[0], wh - 29), cred, font=sf, fill=(190, 200, 220))
        reg("sh:credit", (wx + 8, wy + wh - 32, wx + 8 + sw, wy + wh - 8), "sh:image")
        mask = Image.new("L", (ww, wh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, ww - 1, wh - 1), 10, fill=255)
        d._image.paste(canvas, (int(wx), int(wy + R.YOFF)), mask)
        reg("sh:image", (wx, wy, wx + ww, wy + wh), "sh:card")

    def sources(d, V, t, A):
        """End-of-video source chips: items [{"shot": id} | {"label","publisher","host","date"}] (shot items read the manifest: title, publisher, host, capture date)."""
        x0, y0, x1, y1 = A; w, h = x1 - x0, y1 - y0; rows = []
        for it in V["items"]:
            if it.get("shot"):
                e, _ = shot_entry(it["shot"]); u = e.get("source_url", ""); rows.append((e.get("source_title", e["id"]), re.sub(r"^https?://", "", u), f"{e.get('publisher', '')} - verified {e.get('captured_at', '')}"))
            else: rows.append((it["label"], it.get("url") or it.get("host", ""), f"{it.get('publisher', '')} - verified {it.get('date', '')}".strip(" -")))
        ttl = V.get("title", "SOURCES"); text_c(d, ttl, y0, font(30, True, True), C["dim"], 1, glow=False, cx=(x0 + x1) / 2, name="src:title"); top = y0 + 56
        rh = min(130, (y1 - top - 14 * (len(rows) - 1)) / len(rows))
        for i, (a_, b_, c_) in enumerate(rows):
            y = top + i * (rh + 14); aa = ease((t - i * .25) * 3); nm = f"src:r{i}"; box(d, x0, y, x1, y + rh, C["cyan"], aa, fill=P(), r=16, name=nm)
            glyph(d, "doc", x0 + 52, y + rh / 2, 52, C["cyan"], aa); reg(f"src:i{i}", (x0 + 26, y + rh / 2 - 26, x0 + 78, y + rh / 2 + 26), nm); tx = x0 + 100; mw = x1 - tx - 20
            f1 = font(26, True); f2 = font(20, False, True)
            text_c(d, R.clip(d, a_, f1, mw), y + rh / 2 - 38, f1, C["white"], aa, glow=False, x=tx, name=f"src:a{i}", parent=nm)
            text_c(d, R.clip(d, b_, f2, mw), y + rh / 2 - 2, f2, C["dim"], aa, glow=False, x=tx, name=f"src:b{i}", parent=nm)
            if c_ and rh >= 96: text_c(d, R.clip(d, c_, f2, mw), y + rh / 2 + 24, f2, C["green"], aa, glow=False, x=tx, name=f"src:c{i}", parent=nm)

    # ================= faithful product UI (templates/uikit.py) =================
    def _ui(fn):
        """Wrap a uikit painter: scene time -> reveal progress (done by ~75% of the scene, so the last beat holds the finished state),
        YOFF centring shift, collision registry."""
        def run(d, V, t, A):
            dur = V.get("_dur", 4.0); p = max(0.0, min(1.0, t / max(1.4, .75 * dur))); yo = R.YOFF
            box_ = (A[0], A[1] + yo, A[2], A[3] + yo)
            if R.FORMAT == "9:16" and fn is UK.claude_code:   # a tall terminal holding three lines is a mostly-empty card (QC): size the window to its finished transcript
                f_ = UK.mono(24); cols = max(10, (A[2] - A[0] - 88) / f_.getlength("M")); evs = V.get("events", [])
                n = 2 + sum((2 + len(e.get("diff", [])) + .5) if "tool" in e else (math.ceil(len(e.get("say", "")) / cols) + .5) for e in evs)
                hh = min(A[3] - A[1], int(46 + 18 + 76 + n * 36 + 58 + 36 + 60)); cy = (A[1] + A[3]) / 2
                box_ = (A[0], cy - hh / 2 + yo, A[2], cy + hh / 2 + yo)
            rg = lambda n, b, parent=None: reg(n, (b[0], b[1] - yo, b[2], b[3] - yo), None) if parent is None else None
            fn(d._image, box_, {k: v for k, v in V.items() if not k.startswith("_")}, p, a=ease(t * 3), reg=rg, scale=1.0 if R.FORMAT == "9:16" else None)
        return run

    def logos_kind(d, V, t, A):
        yo = R.YOFF; p = max(0.0, min(1.0, t / 1.6)); n = len(V["items"]); h = min(A[3] - A[1], 330 if n <= 4 else 560)
        cy = (A[1] + A[3]) / 2; ids = [it if isinstance(it, str) else it["id"] for it in V["items"]]
        UK.logo_row(d._image, (A[0], cy - h / 2 + yo, A[2], cy + h / 2 + yo), ids, p, label_col=C["white"], max_tile=200)
        reg("logos:row", (A[0], cy - h / 2, A[2], cy + h / 2))

    _voff = {}
    KINDS = {"laptop": laptop, "editor": editor, "membar": membar, "ctxgrid": ctxgrid, "tokenize": tokenize, "bits": bits, "network": network, "cpugpu": cpugpu,
             "flowicons": flowicons, "shot": shot, "sources": sources, "brands": brands, "chatui": chatui, "cli_agent": cli_agent, "bars": bars, "equation": equation, "cache": cache, "agent_loop": agent_loop,
             "terminal": _ui(UK.terminal), "claudecode": _ui(UK.claude_code), "logos": logos_kind}

    # ================= the one scene type =================
    def vis(d, sc, t, dur):
        V = None
        if sc.get("shot"):   # real screenshot; unknown id / missing file -> fall back to `visual` (or a plain card) + warning
            try: shot_entry(sc["shot"]["id"]); V = dict(sc["shot"]); kind = "shot"
            except Exception as ex:
                if str(ex) not in _warned: _warned.add(str(ex)); print(f"WARNING: shot {sc['shot'].get('id')!r} unavailable ({ex!r}); using fallback visual")
        if V is None:
            if sc.get("visual"): V = dict(sc["visual"]); kind = V.pop("kind")
            else: V = dict(value="\u2026", color="cyan"); kind = "shock"
            if kind in ("terminal", "claudecode"): V["_dur"] = round(dur, 2)
        x0, y0, x1, y1 = R.Z_CONTENT; w = x1 - x0; land = w > (y1 - y0)
        top, bottom = y0, y1; head = sc.get("headline"); cap = sc.get("caption") or (sc.get("shot") or {}).get("caption"); tone = col(sc.get("tone", "yellow"), "yellow")
        if head:
            hs = 56 if not land else 46; hf = font(hs, True); ls = []
            for h_ in head: ls += wrap(d, h_, hf, w - 20)
            lh = int(hs * 1.2); bot = top
            if ls: top += max(0, -int(d.textbbox((0, 0), ls[0], font=hf)[1]))   # Linux Devanagari ink rises above the line origin: keep it inside the zone
            for i, l in enumerate(ls): bot = max(bot, text_c(d, l, top + i * lh, hf, C["white"] if i == 0 else C["yellow"], ease((t - i * .25) * 3), x=None, cx=(x0 + x1) / 2, name=f"head:l{i}")[3])
            top = bot + 26
        if cap:
            cs = 40 if not land else 34; cf = font(cs, True, True); cl = wrap(d, cap, cf, w - 110)[:2]
            while len(cl) > 1 and cs > 26 and any(tw(d, l, font(cs, True, True))[0] > w - 110 for l in cl): cs -= 2
            cf = font(cs, True, True); ch_ = 36 + int(cs * 1.25) * len(cl); cy0 = y1 - ch_ - (4 if land else 16); bottom = cy0 - 24; a = ease((t - .35) * 3)
            box(d, x0 + 30, cy0, x1 - 30, cy0 + ch_, tone, a, fill=tone, r=18, name="cap:box", ticks=True)
            R.block(d, "cap:t", cl, cf, int(cs * 1.25), cy0 + 18, tone, a, cx=(x0 + x1) / 2, parent="cap:box", glow=True)
        shown_in_visual = set(re.findall(r'"(?:brand|id)": "([a-z0-9-]+)"', json.dumps(sc.get("visual", {})))); bids = [b for b in brand_ids(sc) if b not in shown_in_visual] if kind not in ("brands", "logos", "claudecode") else []
        if bids: brand_strip(d, bids, x0, top, x1, t); top += 84
        A = (x0, top, x1, bottom)
        if kind in KINDS: run = lambda dd, tt: KINDS[kind](dd, V, tt, A)
        elif kind in DELEGATE:
            def run(dd, tt):
                old = R.Z_CONTENT; R.Z_CONTENT = A
                try: R.P[kind](dd, dict(V, v=kind, step=sc.get("step", 0)), tt, dur)
                finally: R.Z_CONTENT = old
        else: raise ValueError(f"unknown visual kind: {kind}")
        key = (R.FORMAT, R.FACE, kind, json.dumps(V, sort_keys=True), A)
        if key not in _voff:   # dry run on a scratch image to centre the illustration between headline and caption
            im = R.Image.new("RGB", (R.W, R.H)); n0 = len(R.LAY); R.YOFF = 0; run(R.OD(R.ImageDraw.Draw(im)), 3.0)
            new = [b for (nm, b, p, z) in R.LAY[n0:] if p is None]; del R.LAY[n0:]
            off = (A[1] + A[3]) / 2 - (min(b[1] for b in new) + max(b[3] for b in new)) / 2 if new else 0
            _voff[key] = int(max(A[1] - min(b[1] for b in new), min(off, A[3] - max(b[3] for b in new)))) if new else 0
        R.YOFF = _voff[key]
        try: run(d, t)
        finally: R.YOFF = 0

    return {"vis": vis}, sorted(list(KINDS) + DELEGATE)
