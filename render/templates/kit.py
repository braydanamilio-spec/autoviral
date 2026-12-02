"""Illustration kit: topic-accurate animated visuals (laptop+terminal, code editor, memory bar, token grid, tokenizer, bits, neural net,
CPU/GPU, icon flows, bars, equations, cache hit/miss, agent loop). Used through ONE scene type:  {"v":"vis","visual":{"kind":...,params},
"caption":"BIG KEY PHRASE","headline":["optional","hook lines"],"say":...,"sub":"with *highlighted* words"}.
Other template names (donut, gauge, counter, versus, chat, steps, ...) are also valid visual kinds (they get the same area + caption).
Every element is registered with R.reg() so render.py --check covers it. install(R) -> {"vis": painter}."""
import json, math, re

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

    def tile_icon(d, kind, cx, cy, s, c, a, name=None, parent=None):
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
        f = font(32 if land else 34, True, True); idf = font(18, False, True); ws = [tw(d, p, f)[0] + 36 for p in pieces]; gap = 14; rows = [[]]; rw = 0
        for i, wd_ in enumerate(ws):
            if rows[-1] and rw + gap + wd_ > w - 50: rows.append([]); rw = 0
            rows[-1].append(i); rw += wd_ + (gap if len(rows[-1]) > 1 else 0)
        y = ay + 36 + 16; cols_ = [C["cyan"], C["yellow"], C["green"], C["orange"], C["cyan"], C["yellow"]]; shown = int(len(pieces) * ease(t * .9) + .999) if V.get("animate", True) else len(pieces)
        chh = 58 if land else 66; pitch = chh + 10 + 22 + (12 if land else 22)
        for r in rows:
            tot = sum(ws[i] for i in r) + gap * (len(r) - 1); x = cx - tot / 2
            for i in r:
                a = 1 if i < shown else 0; c = cols_[i % 6]
                if a:
                    box(d, x, y, x + ws[i], y + chh, c, a, fill=c, r=14, name=f"tk:c{i}")
                    text_c(d, pieces[i], y + (chh - 34) / 2 - 2, f, C["white"], a, glow=False, x=x + 18, name=f"tk:w{i}", parent=f"tk:c{i}")
                    text_c(d, R.tokid(pieces[i]), y + chh + 10, idf, c, a * .9, glow=False, cx=x + ws[i] / 2, name=f"tk:id{i}")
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
            cx = (x0 + x1) / 2; yy = y0 + 8
            box(d, cx - tw_ / 2 - 30, yy, cx + tw_ / 2 + 30, yy + th_ + 40, C["cyan"], 1, fill=C["cyan"], r=16, name="bt:tok"); text_c(d, tok, yy + 18, f, C["white"], 1, glow=False, cx=cx, name="bt:tt", parent="bt:tok")
            yy += th_ + 40 + 14; arrow(d, cx, yy, cx, yy + 42, C["yellow"], ease((t - .3) * 3)); yy += 56
            text_c(d, idt, yy, idf, C["yellow"], ease((t - .4) * 3), cx=cx, name="bt:id"); yy += tw(d, idt, idf)[1] + 40
            arrow(d, cx, yy, cx, yy + 42, C["yellow"], ease((t - .8) * 3)); yy += 56
            per = 8; cs = min(56, (w - 60 - (per - 1) * gap) / per); rows_ = math.ceil(n / per); gw = per * cs + (per - 1) * gap; gh = rows_ * cs + (rows_ - 1) * gap; gx = cx - gw / 2; gy = yy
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
            cs = f"{sp['cores']:,} cores"; text_r(d, cs, px0 + cw_ - 28, py0 + 24, font(28, True, True), C["white"], a, f"{nm}:c", nm)
            gx0, gy0, gx1, gy1 = px0 + 30, py0 + 84, px0 + cw_ - 30, py0 + ch_ - 70; cores = sp["cores"]; side = max(2, min(cores, 400)); cols_ = max(1, int(math.sqrt(side * (gx1 - gx0) / max(1, gy1 - gy0))))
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
                tile_icon(d, nd["icon"], cx, cy, sz, c, a, name=f"fi:n{i}")
                lf_ = fit_font(d, nd["label"], 26, sz + gap - 10, True, minsize=16); text_c(d, R.clip(d, nd["label"], lf_, sz + gap - 10), cy + sz / 2 + 16, lf_, C["white"], a, glow=False, cx=cx, name=f"fi:l{i}")
                if i < n - 1: arrow(d, cx + sz / 2 + 12, cy, cx + sz / 2 + gap - 12, cy, C["yellow"], a, 4)
            px = x0 + ins + sz / 2 + ph * (sz + gap); d.ellipse((px - 7, cy - 7 - sz / 2 - 24, px + 7, cy + 7 - sz / 2 - 24), fill=mix(C["yellow"], 1))
        else:
            sz = min(120, (h - (n - 1) * 54) / n); gap = (h - n * sz) / max(1, n - 1) if n > 1 else 0; cx = x0 + sz / 2 + 60
            for i, nd in enumerate(nodes):
                cy = y0 + sz / 2 + i * (sz + gap); c = col(nd.get("color", ["cyan", "yellow", "green", "orange", "red"][i % 5])); a = ease((t - i * .25) * 3)
                tile_icon(d, nd["icon"], cx, cy, sz, c, a, name=f"fi:n{i}")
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

    _voff = {}
    KINDS = {"laptop": laptop, "editor": editor, "membar": membar, "ctxgrid": ctxgrid, "tokenize": tokenize, "bits": bits, "network": network, "cpugpu": cpugpu,
             "flowicons": flowicons, "bars": bars, "equation": equation, "cache": cache, "agent_loop": agent_loop}

    # ================= the one scene type =================
    def vis(d, sc, t, dur):
        V = dict(sc["visual"]); kind = V.pop("kind"); x0, y0, x1, y1 = R.Z_CONTENT; w = x1 - x0; land = w > (y1 - y0)
        top, bottom = y0, y1; head = sc.get("headline"); cap = sc.get("caption"); tone = col(sc.get("tone", "yellow"), "yellow")
        if head:
            hs = 56 if not land else 46; hf = font(hs, True); ls = []
            for h_ in head: ls += wrap(d, h_, hf, w - 20)
            lh = int(hs * 1.2); bot = top
            for i, l in enumerate(ls): bot = max(bot, text_c(d, l, top + i * lh, hf, C["white"] if i == 0 else C["yellow"], ease((t - i * .25) * 3), x=None, cx=(x0 + x1) / 2, name=f"head:l{i}")[3])
            top = bot + 26
        if cap:
            cs = 40 if not land else 34; cf = font(cs, True, True); cl = wrap(d, cap, cf, w - 110)[:2]
            while len(cl) > 1 and cs > 26 and any(tw(d, l, font(cs, True, True))[0] > w - 110 for l in cl): cs -= 2
            cf = font(cs, True, True); ch_ = 36 + int(cs * 1.25) * len(cl); cy0 = y1 - ch_ - 4; bottom = cy0 - 24; a = ease((t - .35) * 3)
            box(d, x0 + 30, cy0, x1 - 30, cy0 + ch_, tone, a, fill=tone, r=18, name="cap:box", ticks=True)
            R.block(d, "cap:t", cl, cf, int(cs * 1.25), cy0 + 18, tone, a, cx=(x0 + x1) / 2, parent="cap:box", glow=True)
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
