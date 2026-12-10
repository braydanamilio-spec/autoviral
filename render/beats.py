"""Visual pacing for the 16:9 long-form renderer (owner rule: no picture static > 3 s, a visual beat every 2-3 s, ~20-30 beats/min).

Beats live INSIDE a scene (no extra cuts; scene boundaries are the cuts), placed on the spoken keyword (word timestamps):
  reveal  the last third of a list (n >= 3) appears when its keyword is spoken (scene opens >= 2/3 full, never an empty card)
  focus   an accent plate + glow moves to the element being talked about
  fill    any gap > GAP s gets a focus move to the next element (or a gentle whole-frame zoom step when the scene has one element)
scene["beats"] = ["keyword for element 2", "keyword for element 3", ...]; missing keywords come from the element's own text.
HUD, progress bar and subtitles are drawn after the zoom and never move.
"""
import math, re
import langs
from PIL import Image, ImageDraw, ImageFilter

GAP, MIN_GAP, EASE_T = 3.1, 2.5, 0.25
import os as _os; DBG = _os.environ.get('GUARD_DEBUG') == '1'
STOP = {"và", "là", "của", "có", "một", "các", "những", "được", "cho", "với", "không", "này", "đó", "the", "and", "for", "with", "that", "this",
        "que", "para", "com", "uma", "um", "der", "die", "das", "und", "les", "des", "une", "est", "pour", "avec", "bạn", "nó"}

def _n(w): return re.sub(r"[^\w%\u0900-\u097f]", "", str(w).lower())

def elements(sc, probe=None):
    """Focus names (layout registry) of the revealable elements, in reveal order."""
    v = sc["v"]
    if v == "title": return [f"t{i}" for i in range(len(sc["lines"]))] + (["tag"] if sc.get("tag") else [])
    if v == "stat": return ["card", "labelbox"]
    if v == "flow": return [f"n{i}" for i in range(len(sc["nodes"]))] + (["cap0"] if sc.get("caption") else [])
    if v == "points": return [f"row{i}" for i in range(len(sc["items"]))]
    if v == "compare": return ["p0"] + ["p0"] * len(sc["left"]["items"]) + ["p1"] + ["p1"] * len(sc["right"]["items"])
    if v == "meter": return ["panel"] + (["cap0"] if sc.get("caption") else [])
    if v == "quote": return ["card"] + [f"q{j}" for j in range(quote_lines(sc, probe))]
    return []

def texts(sc):
    """Text of each element (for automatic keywords)."""
    v = sc["v"]
    if v == "title": return list(sc["lines"]) + ([sc["tag"]] if sc.get("tag") else [])
    if v == "stat": return [sc["value"], sc["label"]]
    if v == "flow": return list(sc["nodes"]) + ([sc["caption"]] if sc.get("caption") else [])
    if v == "points": return list(sc["items"])
    if v == "compare": return [sc["left"]["title"]] + sc["left"]["items"] + [sc["right"]["title"]] + sc["right"]["items"]
    if v == "meter": return [sc["label"], sc.get("caption", "")]
    if v == "quote": return [sc.get("tag", "")] + [sc["text"]] * 8
    return []

_QL = {}
def quote_lines(sc, probe):
    k = sc["text"]
    if k not in _QL:
        if probe is None: return 3
        from render_long import fit_wrap, W
        from render_long import QUOTE_SIZES
        _QL[k] = len(fit_wrap(probe, sc["text"], QUOTE_SIZES, W - 2 * 200 - 120, 4)[1])
    return _QL[k]

def _match(kw, wt, after):
    """Start time of the first occurrence of keyword (phrase) at/after `after`."""
    ks = [_n(x) for x in langs.split(str(kw)) if _n(x)]
    if not ks: return None
    ws = [_n(w[0]) for w in wt]
    for i in range(len(ws) - len(ks) + 1):
        if wt[i][1] >= after and ws[i:i + len(ks)] == ks: return wt[i][1]
    for i in range(len(ws)):   # fallback: first keyword token alone
        if wt[i][1] >= after and ws[i] == ks[0]: return wt[i][1]
    return None

def _auto_kw(txt, wt, after):
    for tok in [_n(x) for x in langs.split(str(txt))]:
        if len(tok) >= 3 and tok not in STOP and not tok.isdigit():
            t = _match(tok, wt, after)
            if t is not None: return t
    return None

def plan(sc, wt, dur, probe=None):
    """-> {'rt': reveal times, 'ev': [(t, kind, element)], 'els': focus names}. kind: reveal | focus | zoom.
    Scenes open (nearly) full: only the last third of the elements (n >= 3) whose keyword is spoken >= 3 s in is held back and revealed
    on that word. Every element mentioned later gets a focus beat (highlight moves to it). Gaps > GAP are filled with a gentle zoom step.
    Beats are >= MIN_GAP apart, so a minute carries ~20-30 of them; no in-scene hard cuts."""
    els = elements(sc, probe); n = len(els); end = (wt[-1][2] if wt else dur) - 0.3
    kws = sc.get("beats") or []; tx = texts(sc); kt = [None] * n
    after = 0.0
    for i in range(1, n):
        t = _match(kws[i - 1], wt, after) if (i - 1 < len(kws) and wt) else None
        if t is None and wt and sc["v"] != "quote": t = _auto_kw(tx[i] if i < len(tx) else "", wt, after)
        if t is not None and t < end: kt[i] = t; after = t + 0.3
    short_quote = sc["v"] == "quote" and (n - 1 < 3 or langs.has_cjk(sc.get("text")))   # a 1-2 line quote (any script): holding a line back left the card one line full for most of the scene (QC sparse + lopsided, runs 48233981410 / 48217939726)
    rt = [None] * n; hold = set(range(n - max(0, n // 3), n)) if n >= 3 and not short_quote else set()
    for i in range(n):
        rt[i] = kt[i] if (i in hold and kt[i] is not None and kt[i] >= 3.0) else 0.0
    cand = sorted([(kt[i], i) for i in range(1, n) if kt[i] is not None and kt[i] >= 1.2])
    ev, last = [], 0.0
    for t, i in cand:   # beats >= MIN_GAP apart; a held-back reveal is never dropped, it moves to the next free slot
        if t - last >= MIN_GAP: ev.append((t, "reveal" if rt[i] else "focus", els[i])); last = t
        elif rt[i]:
            t2 = last + MIN_GAP
            if t2 < end: ev.append((t2, "reveal", els[i])); last = t2; rt[i] = t2
            else: rt[i] = 0.0
    starts = [w[1] for w in wt] if wt else []
    pts = [0.0] + [e[0] for e in ev] + [dur]; z = 0
    for a, b in zip(pts, pts[1:]):   # fill gaps > GAP with zoom steps on word starts
        k = math.ceil((b - a) / GAP) - 1
        for j in range(1, k + 1):
            t = a + (b - a) * j / (k + 1)
            if starts:
                near = min(starts, key=lambda x: abs(x - t))
                if a + MIN_GAP * 0.8 < near < b - MIN_GAP * 0.8: t = near
            ev.append((round(t, 2), "fill", None))
    ev.sort(key=lambda x: x[0])
    # a quote card is never the focus itself when it has lines: the whole-card plate flashed the card yellow, which reads as a hard cut, so one
    # scene was sampled as 3-4 'consecutive scenes with the same layout'; the highlight walks the lines (or zooms when there is one line)
    els_f = [None if (sc["v"] == "quote" and x == "card" and n > 1) else x for x in els]
    uniq = [x for x in dict.fromkeys(e for e, r in zip(els_f, rt) if not r) if x]   # elements visible from the start
    cur = None; out = []
    for t, k, e in ev:   # fillers: move the highlight to the next visible element (local change = one clean beat); zoom only if nothing to cycle
        if k == "fill":
            vis = [x for x in list(dict.fromkeys(e2 for e2, r in zip(els_f, rt) if not r or r <= t)) if x and x != cur]
            if vis: k, e = "focus", vis[0] if cur not in uniq else (uniq + [x for x in vis if x not in uniq])[(uniq.index(cur) + 1) % len(uniq)] if uniq else vis[0]
            else: k = "zoom"
            if e == cur: k = "zoom"
        if k == "focus" and e == cur:   # same element again = no visible change: move on to the next visible element instead
            vis = [x for x in dict.fromkeys(e2 for e2, r in zip(els_f, rt) if not r or r <= t) if x]
            nxt = [x for x in vis[vis.index(cur) + 1:] + vis[:vis.index(cur)] if x != cur] if cur in vis else [x for x in vis if x != cur]
            if nxt: e = nxt[0]
            else: k = "zoom"
        if k in ("focus", "reveal"): cur = e
        out.append((t, k, e))
    ev = out
    return {"rt": rt, "ev": ev, "els": els}

def state(pl, t):
    """-> (focus element name or None, focus strength 0..1, zoom scale)."""
    foc, fs, zs, zi = None, 0.0, 1.0, 0
    for tt, k, e in pl["ev"]:
        if tt > t: break
        if k in ("focus", "reveal") and e: foc = e; fs = 1.0
        if k == "zoom": zi += 1; zt = tt
    if zi:
        target = 1.045 if zi % 2 else 1.0; prev = 1.0 if zi % 2 else 1.045
        e_ = min(1.0, (t - zt) / EASE_T); e_ = e_ * e_ * (3 - 2 * e_); zs = prev + (target - prev) * e_
    return foc, fs, zs

def highlight(c, name, k, col, bg, dim_k=0.35):
    """Spotlight the focused element: the rest of the content zone dims toward the background (40%), the element keeps full
    brightness on a faint accent plate with an accent outline. Drawn before the zoom; k = 0..1 fade."""
    b = next((bb for nm, bb, _, _ in c.lay if nm == name), None)
    if not b or k <= 0.01: return
    x0, y0, x1, y1 = max(0, int(b[0]) - 16), max(120, int(b[1]) - 12), min(1920, int(b[2]) + 16), min(890, int(b[3]) + 12)
    keep = c.im.crop((x0, y0, x1, y1))
    zone = (60, 120, 1860, 890); dim = Image.blend(c.im.crop(zone), bg.crop(zone), dim_k * k); c.im.paste(dim, zone[:2])
    c.im.paste(Image.blend(keep, Image.new("RGB", keep.size, col), 0.24 * k), (x0, y0))
    d = ImageDraw.Draw(c.im)
    d.rounded_rectangle((x0 - 3, y0 - 3, x1 + 3, y1 + 3), 18, outline=tuple(int(v * 0.35 * k) for v in col), width=7)
    d.rounded_rectangle((x0, y0, x1, y1), 16, outline=tuple(int(v * k) for v in col), width=3)

_MASK = {}
def _zoom(img, s, cx, cy):
    W_, H_ = img.size; ww, wh = W_ / s, H_ / s
    x0 = min(max(0, cx - ww / 2), W_ - ww); y0 = min(max(0, cy - wh / 2), H_ - wh)
    return img.crop((int(x0), int(y0), int(x0 + ww), int(y0 + wh))).resize((W_, H_), Image.BILINEAR)

def apply(im, s, cx, cy, bg):
    """Camera on the whole frame (background moves with the content, so no visible seam); the HUD band (y < 112), the subtitle band
    (y > 888) and the side gutters are refilled from the equally-zoomed empty background with a feathered edge, so zoomed content never
    slides under the HUD, the subtitles or into the safe-area gutters."""
    if s < 1.001 and abs(cx - 960) < 0.5 and abs(cy - 500) < 0.5: return im
    z = _zoom(im, s, cx, cy); zb = _zoom(bg, s, cx, cy)
    if "m" not in _MASK:
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((74, 126, im.size[0] - 74, 874), fill=255)
        _MASK["m"] = m.filter(ImageFilter.GaussianBlur(10))
    zb.paste(z, (0, 0), _MASK["m"]); im.paste(zb)
    return im


class PaceGuard:
    """Safety net for frames we do not draw ourselves (HF_VIDEO): watches the content zone with the same proxy as qc_post.pacing
    (crop y90-880 x90-1830, 96x44 grey, pixel change > 24, beat when >= 6% changed vs the last beat) and, when nothing has changed
    for HOLD s, takes a camera step: an INSTANT centred pull-back (punch-out) to another scale level. Instant, because an eased step
    is seen by the 8 fps QC proxy as two half-steps that can each stay under 6% (run 47039757948: stills up to 5.9 s). The level is
    chosen so the predicted change is >= 10%. Pulling back only moves content inward (never into the gutters); HUD/subtitles stay put."""
    HOLD, NAT, MIN_STEP = 2.4, 0.075, 0.10   # NAT: change vs QC's anchor needed to reset the timer (QC counts 6%)
    LEVELS = (1.0, 0.95, 0.91)
    def __init__(self): self.anchor = None; self.last = 0.0; self.s = 1.0; self.events = []; self.k = -1; self.cand = None
    @staticmethod
    def proxy(im): return im.crop((90, 90, 1830, 880)).convert("L").resize((96, 44), Image.BOX).tobytes()
    def _changed(self, a, b): return sum(1 for x, y in zip(a, b) if abs(x - y) > 24) / float(len(a))
    def _render(self, im, s): return apply_hf(im, s) if s < 0.999 else im
    def frame(self, im, t, scene_left):
        """im: base frame (no subtitles). Returns the frame to show."""
        out = self._render(im, self.s); px = self.proxy(out)
        k = int(t * 8 + 1e-6); sample = k != self.k; self.k = k   # QC looks at the video at 8 fps: judge natural change on the same grid
        ch = None if self.anchor is None else (self._changed(self.anchor, px) if sample else 0.0)
        keep = ch is None
        if sample and not keep:   # only a change that is still there on the next sample counts: HF flashes (~every 2.4 s) reset the timer but QC missed them
            keep = ch >= 0.06 and self.cand is not None and self._changed(self.cand, px) < 0.06
            self.cand = px if ch >= 0.06 and not keep else None
        if keep:   # QC counts a beat here and moves its anchor: always follow it
            self.anchor = px
            if ch is None or ch >= self.NAT:   # only a clear change resets the timer (a marginal one may not survive encoding)
                if DBG and ch is not None: print('  guard reset t=%.2f s=%.3f' % (t, self.s))
                self.last = t
        if t - self.last >= self.HOLD and scene_left > 0.9:   # still too long: instant camera step to the level that changes most (>= 10%)
            best = None
            for lv in sorted((x for x in self.LEVELS if x != self.s), key=lambda x: abs(x - self.s)):
                o2 = self._render(im, lv); p2 = self.proxy(o2); ch = self._changed(self.anchor, p2)
                if best is None or ch > best[0]: best = (ch, lv, o2, p2)
                if ch >= self.MIN_STEP: break
            if DBG: print('  guard step t=%.2f changed=%.3f level=%.2f left=%.1f' % (t, best[0], best[1], scene_left))
            _, self.s, out, px = best; self.anchor = px; self.last = t; self.events.append(t)
        return out

_HMASK = {}
def apply_hf(im, s, cx=960, cy=505):
    """Pull back a finished frame (HUD/progress baked in) by s < 1 around the content centre. Only the band y 118-892 of the shrunk
    picture is used (below the HUD rule, above the subtitles); outside it, and in the ring the shrink frees, the original frame
    (empty background there) shows."""
    W_, H_ = im.size; w, h = int(W_ * s), int(H_ * s)
    sm = im.resize((w, h), Image.BILINEAR); x0, y0 = int(cx - cx * s), int(cy - cy * s)
    if "m" not in _HMASK:
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((0, 118, W_, 892), fill=255); _HMASK["m"] = m.filter(ImageFilter.GaussianBlur(3))
    lay = im.copy(); lay.paste(sm, (x0, y0))
    o = im.copy(); o.paste(lay, (0, 0), _HMASK["m"]); return o
