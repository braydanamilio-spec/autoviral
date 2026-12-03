"""Visual pacing for the 16:9 long-form renderer (owner rule 2026-12-03: no picture static > 3 s; a beat every 2-3 s; a hard cut every 4-8 s).

Per scene the planner produces, from the script-aligned word timestamps:
  rt    reveal time of each element (list items, flow nodes, title lines, compare rows...), placed on the spoken keyword:
        scene["beats"] = ["keyword for element 2", "keyword for element 3", ...] (element 1 shows at the scene start);
        missing / unmatched keywords -> auto keyword from the element's own text, else spread evenly over the narration
  cams  camera keyframes [(t, scale, cx, cy, jump)]: every gap > GAP s gets a beat on a word start (gentle zoom / pan / focus change),
        and a beat >= CUT_MIN s after the last cut becomes a hard cut (instant wide <-> close-up on the newest element).
The camera only moves the content zone (HUD, progress bar and subtitles stay fixed and readable).
"""
import math, re
from PIL import Image, ImageDraw, ImageFilter

GAP, CUT_MIN, MIN_SPACING, EASE_T = 2.7, 5.0, 0.8, 0.6
STOP = {"và", "là", "của", "có", "một", "các", "những", "được", "cho", "với", "không", "này", "đó", "the", "and", "for", "with", "that", "this",
        "que", "para", "com", "uma", "um", "der", "die", "das", "und", "les", "des", "une", "est", "pour", "avec", "bạn", "nó"}

def _n(w): return re.sub(r"[^\w%]", "", str(w).lower())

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
        _QL[k] = len(fit_wrap(probe, sc["text"], (92, 84, 76, 68, 60, 52), W - 2 * 200 - 120, 4)[1])
    return _QL[k]

def _match(kw, wt, after):
    """Start time of the first occurrence of keyword (phrase) at/after `after`."""
    ks = [_n(x) for x in str(kw).split() if _n(x)]
    if not ks: return None
    ws = [_n(w[0]) for w in wt]
    for i in range(len(ws) - len(ks) + 1):
        if wt[i][1] >= after and ws[i:i + len(ks)] == ks: return wt[i][1]
    for i in range(len(ws)):   # fallback: first keyword token alone
        if wt[i][1] >= after and ws[i] == ks[0]: return wt[i][1]
    return None

def _auto_kw(txt, wt, after):
    for tok in [_n(x) for x in str(txt).split()]:
        if len(tok) >= 3 and tok not in STOP and not tok.isdigit():
            t = _match(tok, wt, after)
            if t is not None: return t
    return None

def plan(sc, wt, dur, probe=None):
    """-> {'rt': [reveal times], 'beats': [(t, kind)]} ; kind in reveal|move|cut. wt = [(word, start, end)] (may be [])."""
    els = elements(sc, probe); n = len(els)
    end = (wt[-1][2] if wt else dur) - 0.4
    kws = sc.get("beats") or []; tx = texts(sc)
    rt = [0.0] * n
    if n:
        rt[0] = 0.0
        for i in range(1, n):
            after = (rt[i - 1] if rt[i - 1] is not None else 0) + MIN_SPACING
            t = _match(kws[i - 1], wt, after) if i - 1 < len(kws) and wt else None
            if t is None and wt and sc["v"] not in ("quote",): t = _auto_kw(tx[i] if i < len(tx) else "", wt, after)
            rt[i] = t if (t is not None and t < end) else None
        for i in range(n):   # unmatched: spread evenly between the known neighbours
            if rt[i] is None:
                a = max(k for k in range(i) if rt[k] is not None); b = next((k for k in range(i + 1, n) if rt[k] is not None), None)
                hi = rt[b] if b is not None else max(rt[a] + MIN_SPACING, end * 0.85)
                gap = [k for k in range(a + 1, (b if b is not None else n))]
                for j, k in enumerate(gap): rt[k] = rt[a] + (hi - rt[a]) * (j + 1) / (len(gap) + (1 if b is not None else 0))
        if sc["v"] == "compare":   # panel titles with their first row; rows of the same panel never closer than 0.8 s
            pass
    beats = sorted({round(t, 2) for t in rt[1:] if t > 0.3}); kinds = {t: "reveal" for t in beats}
    starts = [w[1] for w in wt] if wt else []
    pts = [0.0] + beats + [dur]; extra = []
    for a, b in zip(pts, pts[1:]):   # fill every gap > GAP with move beats on word starts
        k = math.ceil((b - a) / GAP) - 1
        for j in range(1, k + 1):
            t = a + (b - a) * j / (k + 1)
            if starts:
                near = min(starts, key=lambda s: abs(s - t))
                if abs(near - t) < 0.6 and a + 0.8 < near < b - 0.8: t = near
            extra.append(round(t, 2))
    for t in extra: kinds.setdefault(t, "move")
    out, last_cut = [], 0.0
    for t in sorted(kinds):
        k = kinds[t]
        if t - last_cut >= CUT_MIN and t < dur - 1.0: k = "cut"; last_cut = t
        out.append((t, k))
    return {"rt": rt, "beats": out, "els": els}

def camera(pl, lay, dur):
    """Keyframes [(t, s, cx, cy, jump)] from the beat plan and the settled layout (name -> bbox)."""
    box = {name: b for name, b, _, _ in lay}; RZ = (0, 112, 1920, 888)
    wide = (1.0, 960.0, 500.0)
    def close(name):
        b = box.get(name)
        if not b: return wide
        bw, bh = max(1, b[2] - b[0]), max(1, b[3] - b[1])
        s = max(1.12, min(1.45, 0.86 * 1800 / bw, 0.86 * (RZ[3] - RZ[1]) / bh))
        return (s, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    def newest(t): return max([i for i, r in enumerate(pl["rt"]) if r is not None and r <= t + 0.01] or [0])
    kf = [(0.0,) + wide + (True,)]; mode = "wide"; flip = 1
    for t, k in pl["beats"]:
        foc = pl["els"][newest(t)] if pl["els"] else None
        if k == "cut":
            mode = "close" if mode == "wide" else "wide"
            kf.append((t,) + (close(foc) if mode == "close" else wide) + (True,))
        elif mode == "close":
            kf.append((t,) + close(foc) + (False,))
        else:
            flip = -flip; kf.append((t, 1.0 + (0.035 if flip > 0 else 0.012), 960.0 + 24 * flip, 500.0 + 10 * flip, False))
    return kf

def cam_at(kf, t):
    cur = kf[0]
    for k in kf:
        if k[0] <= t: cur = k
    i = kf.index(cur); prev = kf[i - 1] if i else cur
    if cur[4] or i == 0: s, cx, cy = cur[1:4]
    else:
        e = min(1.0, (t - cur[0]) / EASE_T); e = e * e * (3 - 2 * e)
        s, cx, cy = (prev[j] + (cur[j] - prev[j]) * e for j in (1, 2, 3))
    s *= 1 + 0.004 * (t - cur[0])   # slow push-in: never a frozen frame
    return s, cx, cy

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
