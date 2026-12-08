"""New scene templates (9:16 and 16:9). install(R) returns {scene_type: painter}; R is the render module (helpers, theme colours,
zones are read at call time so set_theme()/set_format() take effect). Every painter registers its element boxes with R.reg()
so render.py --check can assert there are no overlaps / out-of-zone elements. Scene JSON schema: see docs/TEMPLATES.md."""
import math, re


def install(R):
    C, ease, mix, reg, wrap, font, tw, fit_font, text_c, box = R.C, R.ease, R.mix, R.reg, R.wrap, R.font, R.tw, R.fit_font, R.text_c, R.box
    COLS = ["cyan", "yellow", "green", "orange", "red"]

    def rect():
        x0, y0, x1, y1 = R.Z_CONTENT
        return x0, y0, x1, y1, x1 - x0, y1 - y0, R.W > R.H

    def lines_fit(d, text, size, maxw, maxh, k=1.22, minsize=20, mono=False):
        s = size
        if R.SCRIPT != "latin": k = max(k, 1.36)   # Devanagari / CJK ink is taller than Latin: more leading
        while True:
            f = font(s, True, mono); ls = wrap(d, text, f, maxw); lh = int(s * k)
            if (len(ls) * lh <= maxh and all(tw(d, l, f)[0] <= maxw for l in ls)) or s <= minsize: return f, ls, lh
            s -= 2

    def block(d, name, ls, f, lh, y, col, a=1.0, cx=None, x=None, parent=None, glow=False):
        bot = y
        for i, l in enumerate(ls):
            bb = text_c(d, l, y + i * lh, f, col, a, glow=glow, cx=cx if cx is not None else 0, x=x, name=f"{name}{i}", parent=parent); bot = max(bot, bb[3])
        return bot

    def clip(d, s, f, maxw):
        """Truncate with an ellipsis so a single line never exceeds maxw (last resort after font shrinking)."""
        if tw(d, s, f)[0] <= maxw: return s
        while len(s) > 1 and tw(d, s + "\u2026", f)[0] > maxw: s = s[:-1]
        return s.rstrip() + "\u2026"

    def text_r(d, s, xr, y, f, col, a, name, parent=None):
        return text_c(d, s, y, f, col, a, glow=False, x=xr - tw(d, s, f)[0], name=name, parent=parent)

    def panel(d, x0, y0, x1, y1, col, a=1.0, name=None, parent=None, r=18, ticks=False, fill=True):
        return box(d, x0, y0, x1, y1, col, a, fill=R.PANEL if fill else None, r=r, name=name, parent=parent, ticks=ticks)

    def centre_txt(d, s, cx, cy, f, col, a, name=None, parent=None):
        b = d.textbbox((0, 0), s, font=f)
        return text_c(d, s, cy - (b[1] + b[3]) / 2, f, col, a, glow=False, cx=cx, name=name, parent=parent)

    # ---------- icons (shape drawn, no emoji fonts) ----------
    def icon(d, kind, cx, cy, s, col, a=1.0):
        c = mix(col, a); w = max(3, int(s / 9))
        if kind == "bolt":
            d.polygon([(cx + s * .12, cy - s * .5), (cx - s * .3, cy + s * .06), (cx - .02 * s, cy + s * .06), (cx - s * .12, cy + s * .5), (cx + s * .3, cy - s * .06), (cx + .02 * s, cy - s * .06)], fill=c)
        elif kind == "dollar":
            d.ellipse((cx - s * .45, cy - s * .45, cx + s * .45, cy + s * .45), outline=c, width=w)
            f = font(int(s * .62)); b = d.textbbox((0, 0), "$", font=f); d.text((cx - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2), "$", font=f, fill=c)
        elif kind == "clock":
            d.ellipse((cx - s * .45, cy - s * .45, cx + s * .45, cy + s * .45), outline=c, width=w)
            d.line([(cx, cy), (cx, cy - s * .28)], fill=c, width=w); d.line([(cx, cy), (cx + s * .2, cy + s * .1)], fill=c, width=w)
        elif kind == "shield":
            pts = [(cx - s * .4, cy - s * .42), (cx + s * .4, cy - s * .42), (cx + s * .4, cy + s * .05), (cx, cy + s * .5), (cx - s * .4, cy + s * .05), (cx - s * .4, cy - s * .42)]
            d.line(pts, fill=c, width=w, joint="curve"); d.line([(cx - s * .17, cy), (cx - s * .04, cy + s * .14), (cx + s * .2, cy - s * .14)], fill=c, width=w)
        elif kind == "doc":
            d.rounded_rectangle((cx - s * .35, cy - s * .45, cx + s * .35, cy + s * .45), 6, outline=c, width=w)
            for k in range(3): d.line([(cx - s * .2, cy - s * .2 + k * s * .2), (cx + s * .2, cy - s * .2 + k * s * .2)], fill=c, width=max(2, w - 1))
        elif kind == "heart":
            d.ellipse((cx - s * .46, cy - s * .42, cx + .02 * s, cy + s * .06), fill=c); d.ellipse((cx - .02 * s, cy - s * .42, cx + s * .46, cy + s * .06), fill=c)
            d.polygon([(cx - s * .45, cy - s * .08), (cx + s * .45, cy - s * .08), (cx, cy + s * .46)], fill=c)
        elif kind == "chat":
            d.rounded_rectangle((cx - s * .46, cy - s * .38, cx + s * .46, cy + s * .2), 10, outline=c, width=w)
            d.polygon([(cx - s * .2, cy + s * .2), (cx - s * .3, cy + s * .44), (cx, cy + s * .2)], fill=c)
            for k in (-1, 0, 1): d.ellipse((cx + k * s * .2 - 4, cy - s * .1 - 4, cx + k * s * .2 + 4, cy - s * .1 + 4), fill=c)
        elif kind == "star":
            pts = []
            for k in range(10):
                r_ = s * .5 if k % 2 == 0 else s * .22; ang = -math.pi / 2 + k * math.pi / 5
                pts.append((cx + r_ * math.cos(ang), cy + r_ * math.sin(ang) + s * .03))
            d.polygon(pts, fill=c)
        elif kind == "gear":
            for k in range(8):
                ang = k * math.pi / 4; d.line([(cx + s * .3 * math.cos(ang), cy + s * .3 * math.sin(ang)), (cx + s * .48 * math.cos(ang), cy + s * .48 * math.sin(ang))], fill=c, width=w + 2)
            d.ellipse((cx - s * .32, cy - s * .32, cx + s * .32, cy + s * .32), outline=c, width=w); d.ellipse((cx - s * .1, cy - s * .1, cx + s * .1, cy + s * .1), fill=c)
        elif kind == "lock":
            d.rounded_rectangle((cx - s * .36, cy - s * .08, cx + s * .36, cy + s * .44), 8, outline=c, width=w)
            d.arc((cx - s * .24, cy - s * .48, cx + s * .24, cy + s * .08), 180, 360, fill=c, width=w)
        elif kind == "bell":
            d.arc((cx - s * .36, cy - s * .44, cx + s * .36, cy + s * .3), 180, 360, fill=c, width=w)
            d.line([(cx - s * .36, cy - s * .08), (cx - s * .42, cy + s * .3), (cx + s * .42, cy + s * .3), (cx + s * .36, cy - s * .08)], fill=c, width=w)
            d.ellipse((cx - 7, cy + s * .36, cx + 7, cy + s * .36 + 14), fill=c)
        elif kind == "check":
            d.line([(cx - s * .3, cy), (cx - s * .08, cy + s * .24), (cx + s * .34, cy - s * .24)], fill=c, width=w + 2)
        elif kind == "cross":
            d.line([(cx - s * .28, cy - s * .28), (cx + s * .28, cy + s * .28)], fill=c, width=w + 2); d.line([(cx - s * .28, cy + s * .28), (cx + s * .28, cy - s * .28)], fill=c, width=w + 2)
        elif kind == "arrow":
            d.line([(cx - s * .4, cy), (cx + s * .3, cy)], fill=c, width=w + 2); d.polygon([(cx + s * .46, cy), (cx + s * .16, cy - s * .22), (cx + s * .16, cy + s * .22)], fill=c)
        else:  # fallback: circle
            d.ellipse((cx - s * .4, cy - s * .4, cx + s * .4, cy + s * .4), outline=c, width=w)

    def arrow_poly(d, cx, cy, s, col, a, down=True):
        c = mix(col, a)
        if down: d.polygon([(cx - s, cy - s * .6), (cx + s, cy - s * .6), (cx, cy + s * .7)], fill=c)
        else: d.polygon([(cx - s * .6, cy - s), (cx - s * .6, cy + s), (cx + s * .7, cy)], fill=c)

    # ---------- 1. hookq : question hook ----------
    def hookq(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect()
        txt = sc.get("text") or " ".join(sc.get("lines", [])); r = 118 if land else 105
        if land: cx, cy = x0 + r + 30, (y0 + y1) / 2; tx0, tx1 = cx + r + 60, x1
        else: cx, cy = (x0 + x1) / 2, y0 + r + 22; tx0, tx1 = x0, x1
        pul = .5 + .5 * math.sin(t * 5)
        for rr, al in ((r + 4, .2), (r - 16, .35)): d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=mix(C["yellow"], al + .2 * pul), width=3)
        reg("hq:ring", (cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6))
        f = font(int(r * 1.5), True); b = d.textbbox((0, 0), "?", font=f)
        text_c(d, "?", cy - (b[1] + b[3]) / 2, f, C["yellow"], ease(t * 3), cx=cx, name="hq:mark", parent="hq:ring")
        maxh = ch - (2 * r + 70) if not land else ch - 20
        f, ls, lh = lines_fit(d, txt, 58 if not land else 66, tx1 - tx0 - 10, maxh)
        ty = (cy + r + 50) if not land else cy - len(ls) * lh / 2
        for i, l in enumerate(ls):
            a = ease((t - .2 - i * .22) * 3)
            text_c(d, l, ty + i * lh, f, C["white"] if i == 0 else C["yellow"], a, cx=(tx0 + tx1) / 2, x=None if not land else tx0, name=f"hq:t{i}")

    # ---------- 2. shock : giant word/number ----------
    def shock(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); cx = (x0 + x1) / 2
        word = sc.get("word") or sc.get("value"); sub = sc.get("sub") if sc.get("word") else sc.get("label")
        if sc.get("lines") and not word: sub = None
        col = C[sc.get("color", "red" if sc.get("word") else "yellow")]; a = ease(t * 4)
        cyc = y0 + ch * (.42 if sub else .5)
        for k in range(28):   # burst rays (decor, very faint, drawn first)
            ang = k * math.pi / 14 + t * .12; r0, r1 = ch * .16, ch * (.52 if land else .38)
            d.line([(cx + r0 * math.cos(ang), cyc + r0 * math.sin(ang)), (cx + r1 * math.cos(ang), cyc + r1 * math.sin(ang))], fill=mix(col, .10 * a), width=3)
        dx = int(7 * math.sin(t * 38) * max(0, 1 - t * 2.2))
        if word:
            size = 210 if land else 190
            while True:
                f = fit_font(d, word, size, cw - 60, True); h = tw(d, word, f)[1]
                if not sub or size <= 70: break
                hs = tw(d, sub, fit_font(d, sub, 38, cw - 120, True))[1]   # word ink + gap + sub chip must end inside the zone (tall CJK ink used to push the chip out)
                if cyc - h / 2 - 8 + d.textbbox((0, 0), word, font=f)[3] + 46 + hs + 36 <= y1: break
                size -= 10
            bottom = text_c(d, word, cyc - h / 2 - 8, f, col, min(1, a * 1.4), cx=cx + dx, name="shock:main")[3]
        else:
            f, ls, lh = lines_fit(d, " ".join(sc.get("lines", [])), 88 if land else 84, cw - 40 if land else cw * .56, ch * .62, k=1.3)   # 9:16: shorter lines, more of them (a full-width bold line reads as a card border to QC and fills less height)
            ty = cyc - len(ls) * lh / 2
            bottom = block(d, "shock:l", ls, f, lh, ty, col, min(1, a * 1.4), cx=cx + dx)
        if sub:
            sf = fit_font(d, sub, 38, cw - 120, True); w, h = tw(d, sub, sf); by = bottom + 46
            box(d, cx - w / 2 - 28, by, cx + w / 2 + 28, by + h + 36, C["yellow"], ease((t - .4) * 3), fill=C["yellow"], r=16, name="shock:subbox")
            text_c(d, sub, by + 14, sf, C["yellow"], ease((t - .4) * 3), glow=False, cx=cx, name="shock:sub", parent="shock:subbox")

    # ---------- shared: two panels ----------
    def two(land, gap=84):
        x0, y0, x1, y1, cw, ch, _ = rect()
        if land: w = (cw - gap) / 2; return (x0, y0, x0 + w, y1), (x1 - w, y0, x1, y1), ((x0 + x1) / 2, (y0 + y1) / 2)
        h = (ch - gap) / 2; return (x0, y0, x1, y0 + h), (x0, y1 - h, x1, y1), ((x0 + x1) / 2, (y0 + y1) / 2)

    def connector(d, kind, mid, t, land):
        cx, cy = mid; a = ease((t - .4) * 3); col = C["yellow"]
        d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=mix(R.PANEL, 1), outline=mix(col, a), width=4)
        if kind == "vs": centre_txt(d, "VS", cx, cy, font(26, True, True), col, a)
        else: arrow_poly(d, cx, cy, 15, col, a, down=not land)
        reg("conn", (cx - 34, cy - 34, cx + 34, cy + 34))

    def bullets(d, name, items, x, y, w, h, col, t, parent, t0=0.4):
        s = 32
        while True:
            f = font(s, True); lh = int(s * 1.22); rows = [wrap(d, it, f, w - 34) for it in items]
            tot = sum(len(r) * lh + 9 for r in rows)
            if (tot <= h and all(tw(d, l, f)[0] <= w - 34 for r in rows for l in r)) or s <= 16: break
            s -= 2
        yy = y
        for i, r in enumerate(rows):
            a = ease((t - t0 - i * .2) * 3)
            d.ellipse((x, yy + lh / 2 - 6, x + 12, yy + lh / 2 + 6), fill=mix(col, a))
            for j, l in enumerate(r): text_c(d, l, yy + j * lh, f, C["white"], a, glow=False, x=x + 30, name=f"{name}{i}.{j}", parent=parent)
            yy += len(r) * lh + 9

    # ---------- 3. versus ----------
    def versus(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); A, B, mid = two(land)
        for k, (rc, key) in enumerate(((A, "a"), (B, "b"))):
            spec = sc[key]; col = C[spec.get("color", "red" if k == 0 else "green")]; a = ease((t - k * .5) * 3); nm = f"vs:{key}"
            panel(d, *rc, col, a, name=nm, ticks=True)
            tf = fit_font(d, spec["title"], int(min(44, (rc[3] - rc[1]) * .17)), rc[2] - rc[0] - 60, True)
            text_c(d, spec["title"], rc[1] + 26, tf, col, a, cx=(rc[0] + rc[2]) / 2, name=f"{nm}:title", parent=nm)
            bullets(d, f"{nm}:i", spec["items"], rc[0] + 34, rc[1] + 26 + tw(d, spec["title"], tf)[1] + 34, rc[2] - rc[0] - 68, rc[3] - rc[1] - 108, col, t, nm, t0=.4 + k * .5)
        connector(d, "vs", mid, t, land)

    # ---------- 4. beforeafter / 5. mythfact (text panels) ----------
    def text_panels(d, sc, t, specs, conn, pre):
        x0, y0, x1, y1, cw, ch, land = rect(); A, B, mid = two(land)
        for k, (rc, spec) in enumerate(zip((A, B), specs)):
            col = C[spec["color"]]; a = ease((t - k * .6) * 3); nm = f"{pre}:{k}"
            panel(d, *rc, col, a, name=nm, ticks=True)
            tag = spec["tag"]; tf = font(24, True, True); tg_w, tg_h = tw(d, tag, tf)
            box(d, rc[0] + 28, rc[1] + 26, rc[0] + 28 + tg_w + 40, rc[1] + 26 + tg_h + 24, col, a, fill=col, r=14, name=f"{nm}:tagbox", parent=nm)
            text_c(d, tag, rc[1] + 38, tf, col, a, glow=False, x=rc[0] + 48, name=f"{nm}:tag", parent=f"{nm}:tagbox")
            icon(d, spec["icon"], rc[2] - 70, rc[1] + 60, 56, col, a)
            reg(f"{nm}:ic", (rc[2] - 98, rc[1] + 32, rc[2] - 42, rc[1] + 88), nm)
            top = rc[1] + 26 + tg_h + 24 + 30
            f, ls, lh = lines_fit(d, spec["text"], 44, rc[2] - rc[0] - 70, rc[3] - top - 28)
            ty = top + max(0, (rc[3] - top - 28 - len(ls) * lh) / 2)
            block(d, f"{nm}:t", ls, f, lh, ty, C["white"], a, x=rc[0] + 36, parent=nm)
        connector(d, conn, mid, t, land)

    def beforeafter(d, sc, t, dur):
        b, a_ = sc["before"], sc["after"]
        text_panels(d, sc, t, [dict(color="red", tag=b.get("label", "BEFORE"), text=b["text"], icon="cross"),
                               dict(color="green", tag=a_.get("label", "AFTER"), text=a_["text"], icon="check")], "arrow", "ba")

    def mythfact(d, sc, t, dur):
        text_panels(d, sc, t, [dict(color="red", tag=sc.get("myth_label", "MYTH"), text=sc["myth"], icon="cross"),
                               dict(color="green", tag=sc.get("fact_label", "FACT"), text=sc["fact"], icon="check")], "arrow", "mf")

    # ---------- 6. steps (also checklist / recap in 16:9) ----------
    def steps(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); items = sc["items"]; show = sc.get("show", len(items)); chk = sc.get("check"); ty = y0
        if sc.get("title"):
            tf = fit_font(d, sc["title"], 52 if not land else 42, cw - 20, True); text_c(d, sc["title"], y0, tf, C["yellow"], 1, cx=(x0 + x1) / 2, name="st:title")
            ty = y0 + tw(d, sc["title"], tf)[1] + 34
        cols = 2 if (land and len(items) > 3) else 1; per = math.ceil(len(items) / cols); colw = (cw - (cols - 1) * 30) / cols; avail = y1 - ty; size = 36
        while True:
            f = font(size, True); lh = int(size * 1.2); rows = [wrap(d, it, f, colw - 150) for it in items]
            hs = [max(74, 34 + lh * len(r)) for r in rows]; tot = max(sum(hs[c * per:(c + 1) * per]) + 20 * (per - 1) for c in range(cols))
            if tot <= avail or size <= 22: break
            size -= 2
        ys = [ty] * cols
        for i, r in enumerate(rows):
            c = i // per; x = x0 + c * (colw + 30); y = ys[c]; h = hs[i]; col = C[COLS[i % 4]] if not chk else C["green"]
            on = i < show; cur = i == show - 1
            a = ease(t * 4) if (cur and chk) else (ease((t - i * .18) * 3) if not chk and show >= len(items) else (1 if on else .25))
            if chk and not on: col = C["dim"]
            nm = f"st:row{i}"; box(d, x, y, x + colw, y + h, col, a, fill=col if not on or True else None, r=16, name=nm, ticks=cur and chk)
            bcx, bcy = x + 48, y + h / 2
            d.ellipse((bcx - 24, bcy - 24, bcx + 24, bcy + 24), outline=mix(col, a), width=3); reg(f"st:b{i}", (bcx - 24, bcy - 24, bcx + 24, bcy + 24), nm)
            if chk:
                if on: icon(d, "check", bcx, bcy, 30, col, a)
            else: centre_txt(d, str(i + 1), bcx, bcy, font(28, True, True), col, a, name=f"st:n{i}", parent=f"st:b{i}")
            block(d, f"st:t{i}.", r, f, lh, y + (h - len(r) * lh) / 2 + 2, C["white"], a, x=x + 100, parent=nm)
            ys[c] += h + 20

    # ---------- 7. code / terminal typing ----------
    def code(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); lines = sc["lines"]; size = 30
        while size > 18 and max(tw(d, l, R.code_font(size))[0] for l in lines) > cw - 70: size -= 2
        f = R.code_font(size); lines = [clip(d, l, f, cw - 70) for l in lines]; lh = int(size * 1.5); hh = 60; h = min(ch, hh + 30 + lh * len(lines) + 20)
        wy0 = y0; box(d, x0, wy0, x1, wy0 + h, C["green"], 1, fill=R.PANEL, r=16, name="cd:win", ticks=True)
        d.line([(x0 + 2, wy0 + hh), (x1 - 2, wy0 + hh)], fill=R.LINEC, width=2)
        for i, c in enumerate((C["red"], C["yellow"], C["green"])): d.ellipse((x0 + 26 + i * 30, wy0 + 20, x0 + 44 + i * 30, wy0 + 38), fill=mix(c, 1))
        reg("cd:dots", (x0 + 26, wy0 + 20, x0 + 104, wy0 + 38), "cd:win")
        tf = font(22, False, True); text_c(d, sc.get("title", "terminal"), wy0 + 18, tf, C["dim"], 1, glow=False, x=x0 + 130, name="cd:title", parent="cd:win")
        typed = int(max(0, t - .3) * 38); y = wy0 + hh + 24; used = 0
        for i, l in enumerate(lines):
            col = C["green"] if l[:1] in "$>" else (C["dim"] if l[:1] == "#" else C["white"]); n = max(0, min(len(l), typed - used)); used += len(l) + 4
            b = d.textbbox((0, 0), l, font=f)
            if n: d.text((x0 + 30 - b[0], y), l[:n], font=f, fill=mix(col, 1))
            reg(f"cd:l{i}", (x0 + 30, y + b[1], x0 + 30 + b[2] - b[0], y + b[3]), "cd:win")
            if 0 < n < len(l) or (i == len(lines) - 1 and n == len(l) and int(t * 2) % 2 == 0):
                cx_ = x0 + 30 + tw(d, l[:n], f)[0] + 4; d.rectangle((cx_, y + 2, cx_ + size * .55, y + size), fill=mix(C["green"], .8))
            y += lh

    # ---------- 8. race (ranked bars) ----------
    def race(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); items = sorted(sc["items"], key=lambda i: -i["value"]); n = len(items); mx = items[0]["value"] or 1; ty = y0
        if sc.get("title"):
            tf = fit_font(d, sc["title"], 46 if not land else 38, cw - 20, True); text_c(d, sc["title"], y0, tf, C["yellow"], 1, cx=(x0 + x1) / 2, name="rc:title"); ty = y0 + tw(d, sc["title"], tf)[1] + 40
        rowh = min(100, (y1 - ty) / n); unit = sc.get("unit", ""); e = ease(t * 1.1)
        for i, it in enumerate(items):
            col = C[COLS[i % 5]] if i else C["yellow"]; y = ty + i * rowh; a = ease((t - i * .12) * 3)
            vs = f"{it['value']:g}{unit}"; vf = font(30, True, True); vw = tw(d, vs, vf)[0]
            lf = fit_font(d, it["label"], 30, cw - vw - 60, True, minsize=22)
            text_c(d, clip(d, it["label"], lf, cw - vw - 40), y, lf, C["white"], a, glow=False, x=x0, name=f"rc:l{i}")
            shown = f"{it['value'] * e:,.0f}{unit}" if it["value"] >= 20 else f"{it['value'] * e:.1f}{unit}"
            text_c(d, shown if tw(d, shown, vf)[0] <= vw else vs, y, vf, col, a, glow=False, x=x1 - vw, name=f"rc:v{i}")
            by = y + 42; d.rounded_rectangle((x0, by, x1, by + 22), 11, outline=R.LINEC, width=2); reg(f"rc:tr{i}", (x0, by, x1, by + 22))
            wfill = max(0, (cw - 8) * it["value"] / mx * e)
            if wfill > 8: d.rounded_rectangle((x0 + 4, by + 4, x0 + 4 + wfill, by + 18), 7, fill=mix(col, .9 * a))

    # ---------- 9. quote ----------
    def quote(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); a = ease(t * 3)
        panel(d, x0, y0, x1, y1, C["cyan"], a, name="qt:card", r=24, ticks=True)
        d.rectangle((x0 + 26, y0 + 40, x0 + 34, y1 - 40), fill=mix(C["cyan"], a)); reg("qt:bar", (x0 + 26, y0 + 40, x0 + 34, y1 - 40), "qt:card")
        text_c(d, "“", y0 + 16, font(150 if not land else 120), C["yellow"], a, glow=False, x=x0 + 64, name="qt:mark", parent="qt:card")
        top = y0 + (160 if not land else 130); who = sc.get("who", ""); wh = 64 if who else 0
        f, ls, lh = lines_fit(d, sc["text"], 50 if not land else 46, cw - 150, y1 - top - wh - 50)
        ty = top + max(0, (y1 - top - wh - 50 - len(ls) * lh) / 2)
        for i, l in enumerate(ls): text_c(d, l, ty + i * lh, f, C["white"], ease((t - .2 - i * .15) * 3), glow=False, x=x0 + 64, name=f"qt:t{i}", parent="qt:card")
        if who:
            wf = fit_font(d, who, 30, cw - 150, True); text_c(d, "— " + who, y1 - 70, wf, C["cyan"], ease((t - .7) * 3), glow=False, x=x0 + 64, name="qt:who", parent="qt:card")

    # ---------- 10. timeline ----------
    def timeline(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); items = sc["items"]; n = len(items); show = sc.get("show", n)
        if land:
            cy = y0 + 160; d.line([(x0 + 20, cy), (x1 - 20, cy)], fill=R.LINEC, width=4); colw = cw / n
            for i, it in enumerate(items):
                col = C[COLS[i % 4]]; cx = x0 + colw * (i + .5); a = ease((t - i * .25) * 3) if show >= n else (1 if i < show else .25)
                d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=mix(col, a), outline=mix(C["white"], a), width=2); reg(f"tl:n{i}", (cx - 16, cy - 16, cx + 16, cy + 16))
                tf = fit_font(d, it["t"], 30, colw - 20, True, True); text_c(d, it["t"], cy - 80, tf, col, a, glow=False, cx=cx, name=f"tl:t{i}")
                f, ls, lh = lines_fit(d, it["label"], 30, colw - 24, y1 - cy - 60)
                block(d, f"tl:l{i}.", ls, f, lh, cy + 40, C["white"], a, cx=cx)
        else:
            lx = x0 + 44; size = 34
            while True:
                f = font(size, True); lh = int(size * 1.2); rows = [wrap(d, it["label"], f, cw - 130) for it in items]; hs = [44 + lh * len(r) + 26 for r in rows]
                if sum(hs) <= ch or size <= 22: break
                size -= 2
            tot = sum(hs); d.line([(lx, y0 + 20), (lx, y0 + tot - 30)], fill=R.LINEC, width=4)
            y = y0
            for i, it in enumerate(items):
                col = C[COLS[i % 4]]; a = ease((t - i * .25) * 3) if show >= n else (1 if i < show else .25)
                d.ellipse((lx - 15, y + 8, lx + 15, y + 38), fill=mix(col, a), outline=mix(C["white"], a), width=2); reg(f"tl:n{i}", (lx - 15, y + 8, lx + 15, y + 38))
                text_c(d, it["t"], y + 6, font(28, True, True), col, a, glow=False, x=lx + 44, name=f"tl:t{i}")
                block(d, f"tl:l{i}.", rows[i], f, lh, y + 46, C["white"], a, x=lx + 44); y += hs[i]

    # ---------- 11. flow diagram ----------
    def flow(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); nodes = [n if isinstance(n, str) else n["label"] for n in sc["nodes"]]; n = len(nodes); show = sc.get("show", n)
        ty = y0
        if sc.get("title"):
            tf = fit_font(d, sc["title"], 50 if not land else 40, cw - 20, True); text_c(d, sc["title"], y0, tf, C["yellow"], 1, cx=(x0 + x1) / 2, name="fl:title"); ty = y0 + tw(d, sc["title"], tf)[1] + 40
        if land:
            gap = 80; w = (cw - (n - 1) * gap) / n; h = min(170, y1 - ty - 20); cy = ty + (y1 - ty) / 2
            for i, lab in enumerate(nodes):
                col = C[COLS[i % 4]]; a = ease((t - i * .3) * 3) if show >= n else (1 if i < show else .3); x = x0 + i * (w + gap)
                panel(d, x, cy - h / 2, x + w, cy + h / 2, col, a, name=f"fl:n{i}", ticks=i == show - 1)
                f, ls, lh = lines_fit(d, lab, 34, w - 28, h - 24); block(d, f"fl:t{i}.", ls, f, lh, cy - len(ls) * lh / 2 + 2, C["white"], a, cx=x + w / 2, parent=f"fl:n{i}")
                if i < n - 1: arrow_poly(d, x + w + gap / 2, cy, 18, C["yellow"], ease((t - i * .3 - .15) * 3), down=False)
        else:
            gap = 56; h = min(104, (y1 - ty - (n - 1) * gap) / n); w = cw * .86
            for i, lab in enumerate(nodes):
                col = C[COLS[i % 4]]; a = ease((t - i * .3) * 3) if show >= n else (1 if i < show else .3); y = ty + i * (h + gap); xx = (x0 + x1) / 2 - w / 2
                panel(d, xx, y, xx + w, y + h, col, a, name=f"fl:n{i}", ticks=i == show - 1)
                f, ls, lh = lines_fit(d, lab, 36, w - 40, h - 20); block(d, f"fl:t{i}.", ls, f, lh, y + (h - len(ls) * lh) / 2 + 2, C["white"], a, cx=(x0 + x1) / 2, parent=f"fl:n{i}")
                if i < n - 1: arrow_poly(d, (x0 + x1) / 2, y + h + gap / 2, 18, C["yellow"], ease((t - i * .3 - .15) * 3), down=True)

    # ---------- 12. mascot ----------
    def robot(d, cx, ry, col, mood, a, t):
        c = mix(col, a); bob = 5 * math.sin(t * 3); ry += bob; w = 3
        d.line([(cx, ry + 30), (cx, ry + 8)], fill=c, width=w); d.ellipse((cx - 8, ry - 4, cx + 8, ry + 12), fill=mix(C["yellow"], a))
        d.rounded_rectangle((cx - 72, ry + 30, cx + 72, ry + 134), 22, fill=mix(R.PANEL, 1), outline=c, width=4)
        for k in (-1, 1):
            d.ellipse((cx + k * 30 - 14, ry + 62, cx + k * 30 + 14, ry + 90), fill=mix(C["white"], a)); d.ellipse((cx + k * 30 - 6 + (3 if mood == "think" else 0), ry + 69, cx + k * 30 + 6 + (3 if mood == "think" else 0), ry + 83), fill=mix(R.BG if False else (10, 10, 20), 1))
        if mood == "shock": d.ellipse((cx - 11, ry + 100, cx + 11, ry + 126), outline=c, width=4)
        elif mood == "think": d.line([(cx - 22, ry + 112), (cx + 22, ry + 108)], fill=c, width=4)
        else: d.arc((cx - 30, ry + 82, cx + 30, ry + 124), 20, 160, fill=c, width=4)
        d.rounded_rectangle((cx - 52, ry + 146, cx + 52, ry + 236), 16, fill=mix(R.PANEL, 1), outline=c, width=4)
        d.ellipse((cx - 14, ry + 174, cx + 14, ry + 202), fill=mix(C["green"], a))
        for k in (-1, 1): d.line([(cx + k * 52, ry + 164), (cx + k * 86, ry + 206)], fill=c, width=5)

    def mascot(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); mood = sc.get("mood", "happy"); a = ease(t * 3); col = C[sc.get("color", "cyan")]
        if land: rx, ry = x0 + 130, (y0 + y1) / 2 - 130; bx0, by0, bx1, by1 = x0 + 330, y0 + 20, x1, y1 - 20
        else: rx, ry = (x0 + x1) / 2, y0 + 10; bx0, by0, bx1, by1 = x0, y0 + 330, x1, min(y1, y0 + 330 + 420)
        robot(d, rx, ry, col, mood, a, t); reg("mc:robot", (rx - 100, ry - 8, rx + 100, ry + 246))
        panel(d, bx0, by0, bx1, by1, C["yellow"], ease((t - .3) * 3), name="mc:bubble", r=26)
        if land: d.polygon([(bx0 - 2, (by0 + by1) / 2 - 18), (bx0 - 30, (by0 + by1) / 2), (bx0 - 2, (by0 + by1) / 2 + 18)], fill=mix(C["yellow"], ease((t - .3) * 3)))
        else: d.polygon([(rx - 20, by0 + 2), (rx, by0 - 28), (rx + 20, by0 + 2)], fill=mix(C["yellow"], ease((t - .3) * 3)))
        f, ls, lh = lines_fit(d, sc["text"], 46, bx1 - bx0 - 70, by1 - by0 - 60)
        block(d, "mc:t", ls, f, lh, by0 + (by1 - by0 - len(ls) * lh) / 2, C["white"], ease((t - .5) * 3), x=bx0 + 35, parent="mc:bubble")

    # ---------- 13. cta ----------
    def cta(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); cx = (x0 + x1) / 2; a = ease(t * 3)
        tf = fit_font(d, sc["title"], 70 if not land else 64, cw - 20, True); th = tw(d, sc["title"], tf)[1]
        text_c(d, sc["title"], y0 + 10, tf, C["yellow"], 1, cx=cx, name="cta:title")
        ff = font(38, True); ls = wrap(d, sc["hint"], ff, cw - 190); h = 56 + 48 * len(ls); cy0 = y0 + th + 70
        panel(d, x0, cy0, x1, cy0 + h, C["cyan"], a, name="cta:card", r=20, ticks=True)
        d.polygon([(x0 + 40, cy0 + h / 2 - 22), (x0 + 40, cy0 + h / 2 + 22), (x0 + 78, cy0 + h / 2)], fill=mix(C["cyan"], a)); reg("cta:play", (x0 + 40, cy0 + h / 2 - 22, x0 + 78, cy0 + h / 2 + 22), "cta:card")
        block(d, "cta:h", ls, ff, 48, cy0 + 28, C["white"], a, x=x0 + 110, parent="cta:card")
        ty = cy0 + h + 56; kinds = sc.get("icons", ["heart", "chat", "bell"]); labs = sc.get("buttons", []); sz = 112; gap = 40; tot = len(kinds) * sz + (len(kinds) - 1) * gap
        for i, k in enumerate(kinds):
            xx = cx - tot / 2 + i * (sz + gap); aa = ease((t - .5 - i * .2) * 3); col = C[["red", "cyan", "yellow"][i % 3]]
            panel(d, xx, ty, xx + sz, ty + sz, col, aa, name=f"cta:i{i}", r=22); icon(d, k, xx + sz / 2, ty + sz / 2, 58, col, aa)
            if i < len(labs): text_c(d, labs[i], ty + sz + 16, fit_font(d, labs[i], 24, sz + gap - 8, True), col, aa, glow=False, cx=xx + sz / 2, name=f"cta:b{i}")

    # ---------- 14. donut ----------
    def donut(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); col = C[sc.get("color", "cyan")]; p = sc["pct"] / 100 * ease(t * 1.1)
        S = 360 if not land else min(400, ch - 10)
        if land: cx, cy = x0 + S / 2 + 30, (y0 + y1) / 2; lx0, lx1 = cx + S / 2 + 60, x1
        else: cx, cy = (x0 + x1) / 2, y0 + S / 2 + 10; lx0, lx1 = x0, x1
        bb = (cx - S / 2, cy - S / 2, cx + S / 2, cy + S / 2)
        d.arc(bb, 0, 360, fill=R.OFFC, width=38)
        if p > .005: d.arc(bb, -90, -90 + 360 * p, fill=mix(col, 1), width=38)
        reg("dn:ring", bb); centre_txt(d, f"{int(round(p * 100))}%", cx, cy, font(int(S * .24), True, True), col, 1, name="dn:val", parent="dn:ring")
        f, ls, lh = lines_fit(d, sc["label"], 46, lx1 - lx0 - 10, ch - S - 50 if not land else ch - 40)
        ty = cy + S / 2 + 44 if not land else cy - len(ls) * lh / 2
        block(d, "dn:l", ls, f, lh, ty, C["white"], ease((t - .3) * 3), cx=(lx0 + lx1) / 2, x=None if not land else lx0)

    # ---------- 15. gauge ----------
    def gauge(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); col = C[sc.get("color", "cyan")]; p = sc["pct"] / 100 * ease(t * 1.1); R_ = 270 if not land else 235
        cx, cy = (x0 + x1) / 2, y0 + R_ + 24; bb = (cx - R_, cy - R_, cx + R_, cy + R_)
        d.arc(bb, 180, 360, fill=R.OFFC, width=44); d.arc(bb, 180, 180 + 180 * max(.001, p), fill=mix(col, 1), width=44)
        ang = math.pi + math.pi * p; d.line([(cx, cy), (cx + (R_ - 40) * math.cos(ang), cy + (R_ - 40) * math.sin(ang))], fill=mix(C["white"], 1), width=6)
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=mix(C["white"], 1)); reg("gg:dial", (cx - R_, cy - R_, cx + R_, cy + 20))
        text_c(d, f"{int(round(p * 100))}%", cy + 48, font(76, True, True), col, 1, cx=cx, name="gg:val")
        lf, ls, lh = lines_fit(d, sc["label"], 44, cw - 20, y1 - (cy + 140))
        block(d, "gg:label", ls, lf, lh, cy + 140, C["white"], ease((t - .3) * 3), cx=cx)

    # ---------- 16. statgrid ----------
    def statgrid(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); items = sc["items"]; n = len(items); gap = 26
        if land: cols, rows = n, 1
        else: cols, rows = (1, n) if n <= 3 else (2, 2)
        cwid = (cw - (cols - 1) * gap) / cols; chh = min(300 if land else 230, (ch - (rows - 1) * gap) / rows)
        for i, it in enumerate(items):
            r, c = divmod(i, cols); col = C[COLS[i % 4]]; a = ease((t - i * .2) * 3); xx = x0 + c * (cwid + gap); yy = y0 + r * (chh + gap)
            nm = f"sg:c{i}"; panel(d, xx, yy, xx + cwid, yy + chh, col, a, name=nm, ticks=True)
            vf = fit_font(d, it["value"], 90, cwid - 40, True, True); vh = tw(d, it["value"], vf)[1]
            lf, ls, lh = lines_fit(d, it["label"], 28, cwid - 40, chh - vh - 70)
            top = yy + (chh - vh - 14 - len(ls) * lh) / 2
            text_c(d, it["value"], top - 6, vf, col, a, cx=xx + cwid / 2, name=f"sg:v{i}", parent=nm)
            block(d, f"sg:l{i}.", ls, lf, lh, top + vh + 14, C["white"], a, cx=xx + cwid / 2, parent=nm)

    # ---------- 17. counter (slot-machine digits) ----------
    def counter(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); s = sc["value"]; col = C[sc.get("color", "cyan")]; nd = sum(c.isdigit() for c in s); no = len(s) - nd
        w = min(100, (cw - 20 - 10 * (len(s) - 1)) / (nd + .55 * no)); parts = list(s); wid = lambda c: w if c.isdigit() else w * .55
        if R.SCRIPT != "latin":   # full-width / shaped scripts: a word stays one run and takes its measured width
            parts = re.findall(r"\d|\D+", s); wid = lambda c: w if c.isdigit() else max(w * .55, tw(d, c, font(int(w * .7), True, True))[0] * 1.08 + 8)
            while w > 30 and sum(map(wid, parts)) + 10 * (len(parts) - 1) > cw - 20: w -= 2
        h = w * 1.45; total = sum(map(wid, parts)) + 10 * (len(parts) - 1)
        x = (x0 + x1) / 2 - total / 2; ty = y0 + 20 if not land else y0 + 40
        for i, c in enumerate(parts):
            cw_ = wid(c); settled = t > .35 + i * .12
            if c.isdigit():
                ch_ = c if settled else str((int(c) + int(t * 24) + i) % 10)
                box(d, x, ty, x + cw_, ty + h, col, 1, fill=R.PANEL, r=12, name=f"ct:b{i}")
                text_c(d, ch_, ty + h / 2 - w * .5, font(int(w * .85), True, True), col, 1, glow=settled, cx=x + cw_ / 2, name=f"ct:d{i}", parent=f"ct:b{i}")
            else: text_c(d, c, ty + h / 2 - w * .42, font(int(w * .7), True, True), C["yellow"], 1, glow=False, cx=x + cw_ / 2, name=f"ct:s{i}")
            x += cw_ + 10
        lab = sc["label"]; lf = font(32, True); ls = wrap(d, lab, lf, cw - 160); hh = 36 + 40 * len(ls); ly = ty + h + 60; a = ease((t - .6) * 3)
        box(d, x0 + 30, ly, x1 - 30, ly + hh, C["yellow"], a, fill=C["yellow"], r=16, name="ct:labelbox")
        block(d, "ct:l", ls, lf, 40, ly + 18, C["yellow"], a, cx=(x0 + x1) / 2, parent="ct:labelbox")

    # ---------- 18. chat ----------
    def chat(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); msgs = sc["msgs"]; show = sc.get("show", len(msgs)); size = 34; bw = min(cw * .72, 760)
        while True:
            f = font(size, True); lh = int(size * (1.22 if R.SCRIPT == "latin" else 1.36)); ls_ = [wrap(d, m["text"], f, bw - 40) for m in msgs]; hs = [28 + lh * len(l) for l in ls_]
            if sum(hs) + 22 * (len(msgs) - 1) <= ch or size <= 22: break
            size -= 2
        y = y0
        for i, m in enumerate(msgs):
            user = m.get("who", "user") == "user"; col = C["cyan"] if user else C["green"]; a = ease((t - i * .35) * 3) if show >= len(msgs) else (1 if i < show else .25)
            wmax = max(tw(d, l, f)[0] for l in ls_[i]) + 40; xb = (x1 - 64 - wmax) if user else (x0 + 64)
            box(d, xb, y, xb + wmax, y + hs[i], col, a, fill=col, r=20, name=f"ch:b{i}")
            block(d, f"ch:t{i}.", ls_[i], f, lh, y + 14, C["white"], a, x=xb + 20, parent=f"ch:b{i}")
            ax = (x1 - 22) if user else (x0 + 22); ay = y + hs[i] - 22
            d.ellipse((ax - 20, ay - 20, ax + 20, ay + 20), outline=mix(col, a), width=3); reg(f"ch:a{i}", (ax - 20, ay - 20, ax + 20, ay + 20))
            y += hs[i] + 22

    # ---------- 19. table ----------
    def table(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); cols = sc["cols"]; rows = sc["rows"]; nc = len(cols); colw = cw / nc; ty = y0
        if sc.get("title"):
            tf = fit_font(d, sc["title"], 48 if not land else 40, cw - 20, True); text_c(d, sc["title"], y0, tf, C["yellow"], 1, cx=(x0 + x1) / 2, name="tb:title"); ty = y0 + tw(d, sc["title"], tf)[1] + 34
        size = 32
        while size > 18 and any(tw(d, str(c), font(size, True))[0] > colw - 28 for r in [cols] + rows for c in r): size -= 2
        f = font(size, True); cols = [clip(d, str(c), f, colw - 28) for c in cols]; rows = [[clip(d, str(c), f, colw - 28) for c in r] for r in rows]; rh = min(84, (y1 - ty - 70) / max(1, len(rows))); hh = 70; H_ = hh + rh * len(rows)
        panel(d, x0, ty, x1, ty + H_, C["cyan"], 1, name="tb:box", ticks=True)
        d.rounded_rectangle((x0 + 3, ty + 3, x1 - 3, ty + hh), 12, fill=mix(C["cyan"], .22))
        for c in range(1, nc): d.line([(x0 + c * colw, ty + 8), (x0 + c * colw, ty + H_ - 8)], fill=R.LINEC, width=2)
        for c, name_ in enumerate(cols): centre_txt(d, str(name_), x0 + (c + .5) * colw, ty + hh / 2, f, C["cyan"], 1, name=f"tb:h{c}", parent="tb:box")
        for r, row in enumerate(rows):
            yy = ty + hh + r * rh; a = ease((t - r * .2) * 3)
            if r: d.line([(x0 + 12, yy), (x1 - 12, yy)], fill=R.LINEC, width=2)
            for c, cell in enumerate(row): centre_txt(d, str(cell), x0 + (c + .5) * colw, yy + rh / 2, f, C["white"] if c else C["yellow"], a, name=f"tb:c{r}.{c}", parent="tb:box")

    # ---------- 20. tipcard ----------
    def tipcard(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); col = C[sc.get("color", "yellow")]; a = ease(t * 3); r = 70
        if land: bx, by = x0 + r + 20, (y0 + y1) / 2; tx0, tx1 = bx + r + 60, x1
        else: bx, by = (x0 + x1) / 2, y0 + r + 20; tx0, tx1 = x0, x1
        d.ellipse((bx - r, by - r, bx + r, by + r), fill=mix(col, .22 * a), outline=mix(col, a), width=5); reg("tp:badge", (bx - r, by - r, bx + r, by + r))
        centre_txt(d, str(sc["n"]), bx, by, font(84, True, True), col, a, name="tp:n", parent="tp:badge")
        tf = fit_font(d, sc["title"], 56 if not land else 60, tx1 - tx0 - 10, True)
        ty = (by + r + 50) if not land else y0 + 20; text_c(d, sc["title"], ty, tf, col, a, cx=(tx0 + tx1) / 2, x=None if not land else tx0, name="tp:title")
        cy0 = ty + tw(d, sc["title"], tf)[1] + 40; f, ls, lh = lines_fit(d, sc["text"], 38, tx1 - tx0 - 64, y1 - cy0 - 60)
        hh = 50 + lh * len(ls); panel(d, tx0, cy0, tx1, cy0 + hh, C["cyan"], ease((t - .3) * 3), name="tp:card", r=20)
        block(d, "tp:t", ls, f, lh, cy0 + 25, C["white"], ease((t - .4) * 3), x=tx0 + 32, parent="tp:card")

    # ---------- 21. chips (tokens) ----------
    def chips(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); words = sc["words"]; f = font(38, True, True); idf = font(18, False, True); ws = [tw(d, w, f)[0] + 40 for w in words]
        rows, cur, curw, gap = [], [], 0, 16
        for i, wd_ in enumerate(ws):
            if cur and curw + gap + 12 + wd_ > cw - 30: rows.append(cur); cur, curw = [], 0   # +12: spread animation
            cur.append(i); curw += wd_ + (gap + 12 if len(cur) > 1 else 0)
        if cur: rows.append(cur)
        cols = [C["cyan"], C["yellow"], C["green"], C["orange"], C["cyan"], C["yellow"]]; split = ease(t * 1.6); y = y0 + 40
        d.line([(x0 + 20, y0 + 6), (x1 - 20, y0 + 6)], fill=mix(C["dim"], .6), width=2); reg("ck:cut", (x0 + 20, y0 + 4, x1 - 20, y0 + 8))
        for r in rows:
            tot = sum(ws[i] for i in r) + gap * (len(r) - 1) + split * 12 * (len(r) - 1); x = (x0 + x1) / 2 - tot / 2
            for i in r:
                a = ease(t * 3 - i * .12); c = cols[i % 6]
                box(d, x, y, x + ws[i], y + 78, c, a, fill=c, r=14, name=f"ck:chip{i}")
                text_c(d, words[i], y + 20, f, C["white"], a, glow=False, x=x + 20, name=f"ck:w{i}", parent=f"ck:chip{i}")
                text_c(d, R.tokid(words[i]), y + 90, idf, c, a * .9, glow=False, cx=x + ws[i] / 2, name=f"ck:id{i}")
                x += ws[i] + gap + split * 12
            y += 78 + 14 + 26 + 30
        lab = sc.get("label") or "text → ?"; col = C["green"] if sc.get("label") else C["dim"]; lf = fit_font(d, lab, 60, cw - 140, True, True); lw, lh = tw(d, lab, lf)
        ry = y + 20; box(d, (x0 + x1) / 2 - lw / 2 - 30, ry, (x0 + x1) / 2 + lw / 2 + 30, ry + lh + 50, col, ease((t - .3) * 3) if sc.get("label") else .6, fill=col, r=20, name="ck:result")
        text_c(d, lab, ry + 20, lf, col, 1, glow=bool(sc.get("label")), cx=(x0 + x1) / 2, name="ck:rt", parent="ck:result")

    # ---------- 22. iconrow ----------
    def iconrow(d, sc, t, dur):
        x0, y0, x1, y1, cw, ch, land = rect(); items = sc["items"]; n = len(items); ty = y0
        if sc.get("title"):
            tf = fit_font(d, sc["title"], 52 if not land else 42, cw - 20, True); text_c(d, sc["title"], y0, tf, C["yellow"], 1, cx=(x0 + x1) / 2, name="ir:title"); ty = y0 + tw(d, sc["title"], tf)[1] + 40
        cols = 2 if (land and n > 3) else 1; per = math.ceil(n / cols); gap = 24; colw = (cw - (cols - 1) * 30) / cols; rh = min(130, (y1 - ty - (per - 1) * gap) / per)
        for i, it in enumerate(items):
            c, r = divmod(i, per); col = C[COLS[i % 4]]; a = ease((t - i * .2) * 3); xx = x0 + c * (colw + 30); yy = ty + r * (rh + gap); nm = f"ir:r{i}"
            panel(d, xx, yy, xx + colw, yy + rh, col, a, name=nm, r=20); ic = rh - 28
            d.rounded_rectangle((xx + 14, yy + 14, xx + 14 + ic, yy + 14 + ic), 16, fill=mix(col, .18 * a), outline=mix(col, a), width=2); reg(f"ir:i{i}", (xx + 14, yy + 14, xx + 14 + ic, yy + 14 + ic), nm)
            if it.get("brand"):
                from . import logos as LG
                t_ = LG.tile(it["brand"], int(ic)); 
                if a < .999: t_ = t_.copy(); t_.putalpha(t_.getchannel("A").point(lambda v: int(v * max(0, a))))
                d._image.paste(t_, (int(xx + 14), int(yy + 14 + R.YOFF)), t_)
            else: icon(d, it["icon"], xx + 14 + ic / 2, yy + 14 + ic / 2, ic * .62, col, a)
            f, ls, lh = lines_fit(d, it["label"], 36, colw - ic - 70, rh - 20); block(d, f"ir:t{i}.", ls, f, lh, yy + (rh - len(ls) * lh) / 2 + 2, C["white"], a, x=xx + ic + 40, parent=nm)

    R.icon, R.lines_fit, R.block, R.panel, R.centre_txt, R.clip, R.text_r = icon, lines_fit, block, panel, centre_txt, clip, text_r
    return {"hookq": hookq, "shock": shock, "versus": versus, "beforeafter": beforeafter, "mythfact": mythfact, "steps": steps, "code": code,
            "race": race, "quote": quote, "timeline": timeline, "flow": flow, "mascot": mascot, "cta": cta, "donut": donut, "gauge": gauge,
            "statgrid": statgrid, "counter": counter, "chat": chat, "table": table, "tipcard": tipcard, "chips": chips, "iconrow": iconrow}
