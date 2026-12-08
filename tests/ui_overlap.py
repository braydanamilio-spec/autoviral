#!/usr/bin/env python3
"""Site-wide UI overlap audit (Playwright, Chromium). For a sample of every page type in every language at 375/768/1440 px:
  overlap    visible text that intersects other visible text / icons / images / controls (not parent-child, not fixed overlays)
  clip       text cut off: overflow hidden/clip with scrollWidth/Height > client and no ellipsis / line-clamp
  hscroll    page wider than the viewport (lists the elements sticking out)
  tap        interactive target under 44 px whose box overlaps another interactive target
  focusclip  focus ring (outline / box-shadow) cut by an overflow-hidden ancestor
Writes out/ui-overlap/<shard>/report.json + annotated screenshots of pages with issues.
Fails (exit 1) on issues whose key is not in tests/ui_overlap_baseline.json; --update-baseline rewrites it.
  python3 tests/ui_overlap.py --base https://aistepguide.com --langs en,vi        # live site
  python3 tests/ui_overlap.py --dir site/public --langs all                       # built site (serves it on 127.0.0.1)
  python3 tests/ui_overlap.py --dir site/public --page /fr/apps/qr-code/ --trace  # ONE page (any path, all widths), with a Playwright trace
On failure writes out/ui-overlap/<shard>/failure.json: each new issue with page URL, width, selector, page coordinates (box: x, y, w, h),
the screenshot name, the trace file (with --trace) and the exact command to reproduce it locally.
"""
import argparse, functools, http.server, json, os, re, sys, threading
from playwright.sync_api import sync_playwright

LANGS = "en ar de es fr hi id it ja ko pt ru th tr vi".split()
WIDTHS = (375, 768, 1440)
BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui_overlap_baseline.json")

AUDIT = r"""() => {
const W = innerWidth, out = [], seen = new Set();
const vis = el => { if (el.checkVisibility && !el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true, contentVisibilityAuto: true })) return false;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05 || e.hidden) return false; } return true; };
// visible part of a rect after every overflow-clipping ancestor (text scrolled/cut away inside a box is not "on top" of anything)
const clipOf = new Map(); const clipBox = (el, self) => { const ck = el; const m = self ? clipSelf : clipOf; if (m.has(ck)) return m.get(ck); let c = { l: -1e9, t: -1e9, r: 1e9, b: 1e9 };
    for (let e = self ? el : el.parentElement; e && e !== document.documentElement; e = e.parentElement) { const s = getComputedStyle(e); if (s.overflowX === 'visible' && s.overflowY === 'visible') continue;
      const q = e.getBoundingClientRect(); c = { l: Math.max(c.l, q.left), t: Math.max(c.t, q.top), r: Math.min(c.r, q.right), b: Math.min(c.b, q.bottom) }; }
    m.set(ck, c); return c; }; const clipSelf = new Map();
const clamp = (el, r, self) => { const c = clipBox(el, self); const l = Math.max(r.left, c.l), t = Math.max(r.top, c.t), rr = Math.min(r.right, c.r), b = Math.min(r.bottom, c.b);
    return { left: l, top: t, right: rr, bottom: b, width: rr - l, height: b - t }; };
// screen-reader-only / visually hidden (clip, clip-path, 1px box): never "on top" of anything
const hiddenSr = el => { for (let e = el, i = 0; e && e.nodeType === 1 && i < 4; e = e.parentElement, i++) { const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if ((s.clip && s.clip !== 'auto') || (s.clipPath && s.clipPath !== 'none' && /inset\(50%|inset\(100%|circle\(0/.test(s.clipPath)) || (s.position === 'absolute' && (r.width <= 2 || r.height <= 2))) return true; } return false; };
const fixed = el => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') return true; } return false; };
const srOnly = r => r.width <= 2 || r.height <= 2;
const sig = el => { const parts = []; for (let e = el, i = 0; e && e.nodeType === 1 && i < 3 && e !== document.body; e = e.parentElement, i++) {
    let s = e.tagName.toLowerCase(); const c = [...e.classList].filter(x => !/^(is-|js-|active|open|show)/.test(x)).slice(0, 2); if (c.length) s += '.' + c.join('.'); parts.unshift(s); } return parts.join('>'); };
const comp = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = [...(e.classList || [])].find(x => !/^(is-|js-|active|open|show|wrap|container|inner)/.test(x)); if (c) return c; } return el.tagName.toLowerCase(); };
const txt = el => (el.innerText || el.getAttribute('aria-label') || el.alt || '').trim().replace(/\s+/g, ' ').slice(0, 60);
const add = (type, el, other, extra) => { const k = type + '|' + sig(el) + '|' + (other ? sig(other) : ''); if (seen.has(k)) return; seen.add(k);
    const r = el.getBoundingClientRect(); out.push(Object.assign({ type, sel: sig(el), comp: comp(el), text: txt(el), other: other ? sig(other) : null, otherText: other ? txt(other) : null,
      box: [Math.round(r.left + scrollX), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)] }, extra || {})); };

// boxes: text line rects (per text node) + replaced/control elements
const boxes = [];
const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.nodeValue.trim() ? 1 : 2 });
const visCache = new Map(); const isVis = el => { if (!visCache.has(el)) visCache.set(el, vis(el) && !fixed(el) && !hiddenSr(el)); return visCache.get(el); };
for (let n; (n = tw.nextNode());) { const el = n.parentElement; if (!el || /^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|OPTION)$/.test(el.tagName) || !isVis(el)) continue;
  const s = getComputedStyle(el); if (s.color === 'rgba(0, 0, 0, 0)') continue;
  const rg = document.createRange(); rg.selectNodeContents(n);
  for (const r0 of rg.getClientRects()) { const r = clamp(el, r0, true); if (r.width > 2 && r.height > 2) boxes.push({ el, r, kind: 'text' }); } }
for (const el of document.body.querySelectorAll('img,svg,input,select,textarea,button,video,canvas,[role=img]')) {
  if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue; if (el.parentElement && el.parentElement.closest('svg')) continue;
  if (!isVis(el)) continue; const r = clamp(el, el.getBoundingClientRect()); if (r.width <= 2 || r.height <= 2) continue; boxes.push({ el, r, kind: 'box' }); }
boxes.sort((a, b) => a.r.top - b.r.top);
for (let i = 0; i < boxes.length; i++) { const a = boxes[i];
  for (let j = i + 1; j < boxes.length && boxes[j].r.top < a.r.bottom; j++) { const b = boxes[j];
    if (a.kind === 'box' && b.kind === 'box') continue; if (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const ix = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), iy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (ix <= 3 || iy <= Math.max(3, 0.3 * Math.min(a.r.height, b.r.height))) continue;
    // the shared area must really show both: the element on top at the centre must be one of the pair (not a third layer)
    const cx = Math.max(a.r.left, b.r.left) + ix / 2, cy = Math.max(a.r.top, b.r.top) + iy / 2;
    const top = (cx >= 0 && cy >= 0 && cx < W && cy < innerHeight) ? document.elementFromPoint(cx, cy) : null;
    if (top && !(a.el.contains(top) || b.el.contains(top) || top.contains(a.el) || top.contains(b.el))) continue;
    const t = a.kind === 'text' ? a : b, o = t === a ? b : a; add('overlap', t.el, o.el, { area: Math.round(ix * iy) }); } }

// clipped text
for (const el of document.body.querySelectorAll('*')) { if (!el.firstChild || !isVis(el)) continue;
  const s = getComputedStyle(el); const ox = s.overflowX, oy = s.overflowY; const r = el.getBoundingClientRect(); if (srOnly(r) || s.clip !== 'auto' && s.clip !== '') continue;
  if (![...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) continue;
  if ((ox === 'hidden' || ox === 'clip') && el.scrollWidth > el.clientWidth + 1 && s.textOverflow !== 'ellipsis') add('clip', el, null, { dir: 'x', over: el.scrollWidth - el.clientWidth });
  else if ((oy === 'hidden' || oy === 'clip') && el.scrollHeight > el.clientHeight + 2 && (s.webkitLineClamp === 'none' || !s.webkitLineClamp)) add('clip', el, null, { dir: 'y', over: el.scrollHeight - el.clientHeight }); }

// horizontal page overflow
const sw = document.documentElement.scrollWidth;
if (sw > W + 1) { const wide = [];
  // an element inside an overflow box (auto / scroll / hidden / clip) that itself fits the viewport is contained, not page overflow
  const contained = el => { for (let a = el.parentElement; a && a !== document.body && a !== document.documentElement; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if ((o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') && a.getBoundingClientRect().right <= W + 1) return true; } return false; };
  const all = [];
  for (const el of document.body.querySelectorAll('*')) { const r = el.getBoundingClientRect(); if (r.right > W + 1 && r.width > 0 && isVis(el)) { if (contained(el)) continue; all.push(el.tagName.toLowerCase() + '.' + String(el.className || '').slice(0, 24) + ':' + Math.round(r.right)); if (!(el.parentElement && el.parentElement.getBoundingClientRect().right > W + 1)) wide.push(el); } }
  wide.slice(0, 5).forEach(el => add('hscroll', el, null, { pageWidth: sw, right: Math.round(el.getBoundingClientRect().right) })); if (!wide.length) add('hscroll', document.body, null, { pageWidth: sw, beyond: all.slice(0, 8).join(' ') || ('none beyond the viewport; culprits(hide->scrollWidth)=' + (() => { const o = []; const sw0 = document.documentElement.scrollWidth; const spill = [...document.body.querySelectorAll('*')].filter(e => e.scrollWidth > e.clientWidth + 0.5 && getComputedStyle(e).overflowX === 'visible' && e.clientWidth > 0).slice(0, 5).map(e => e.tagName.toLowerCase() + '.' + String(e.className || '').slice(0, 24) + ' sw' + e.scrollWidth + '/cw' + e.clientWidth + ' "' + (e.textContent || '').trim().slice(0, 30) + '"').join(' | '); o.push('spill=' + (spill || 'none')); for (const e of [...document.body.querySelectorAll('*')].slice(0, 700)) { const d = e.style.display; e.style.display = 'none'; const sw1 = document.documentElement.scrollWidth; e.style.display = d; if (sw1 < sw0) o.push(e.tagName.toLowerCase() + '.' + String(e.className || '').slice(0, 24) + '[' + getComputedStyle(e).position + ']->' + sw1); } return o.slice(0, 8).join(' '); })() + '; document.body.scrollWidth=' + document.body.scrollWidth + ', html.clientWidth=' + document.documentElement.clientWidth + ', widest=' + [...document.body.querySelectorAll('*')].filter(e => !contained(e) && e.getBoundingClientRect().width > 0).map(e => [e.getBoundingClientRect().right.toFixed(1), e.tagName.toLowerCase() + '.' + String(e.className || '').slice(0, 20)]).sort((a, b) => b[0] - a[0]).slice(0, 6).map(x => x.join(':')).join(' ')) }); }

// small tap targets that overlap another target
const tg = [...document.body.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex="0"]')]
  .filter(el => isVis(el)).map(el => ({ el, r: el.getBoundingClientRect(), f: [...el.getClientRects()].filter(q => q.width > 0 && q.height > 0) })).filter(x => !srOnly(x.r));
// compare line fragments, not the union box: an inline link wrapped over two lines (CJK breaks mid-word) has a union box spanning both lines and
// the whole width, which "overlaps" a neighbour whose fragments do not touch it. Same thresholds, measured on what is actually drawn.
const hit = (p, q) => { const ix = Math.min(p.right, q.right) - Math.max(p.left, q.left), iy = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top); return ix > 4 && iy > Math.max(4, 0.3 * Math.min(p.height, q.height)); };
const inline = el => getComputedStyle(el).display === 'inline' && el.parentElement && [...el.parentElement.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim().length > 20);
for (let i = 0; i < tg.length; i++) { const a = tg[i]; if ((a.r.width >= 44 && a.r.height >= 44) || inline(a.el)) continue;
  for (let j = 0; j < tg.length; j++) { if (i === j) continue; const b = tg[j]; if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const fa = a.f.length ? a.f : [a.r], fb = b.f.length ? b.f : [b.r];
    if (fa.some(p => fb.some(q => hit(p, q)))) { add('tap', a.el, b.el, { size: [Math.round(a.r.width), Math.round(a.r.height)] }); break; } } }

// focus ring clipped by an overflow-hidden ancestor (first 80 targets)
for (const { el } of tg.slice(0, 80)) { try { el.focus({ preventScroll: true, focusVisible: true }); } catch (e) { continue; } if (document.activeElement !== el) continue;
  const s = getComputedStyle(el); const ow = s.outlineStyle !== 'none' ? Math.max(0, parseFloat(s.outlineWidth) + (parseFloat(s.outlineOffset) || 0)) : 0;
  const ring = Math.max(ow, s.boxShadow !== 'none' ? 2 : 0); if (!ring) continue; const r = el.getBoundingClientRect();
  for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const ps = getComputedStyle(p); if (ps.overflowX === 'visible' && ps.overflowY === 'visible') continue;
    const pr = p.getBoundingClientRect(); const bl = parseFloat(ps.borderLeftWidth) || 0, bt = parseFloat(ps.borderTopWidth) || 0;
    if (r.left - ring < pr.left + bl - 0.5 || r.top - ring < pr.top + bt - 0.5 || r.right + ring > pr.left + bl + p.clientWidth + 0.5 || r.bottom + ring > pr.top + bt + p.clientHeight + 0.5) { add('focusclip', el, p, { ring }); break; } } }
document.activeElement && document.activeElement.blur && document.activeElement.blur();
return out; }"""

SVG_AUDIT = r"""() => { const out = [], R = e => e.getBoundingClientRect(), V = R(document.documentElement);
  const ix = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left), iy = (a, b) => Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
  const texts = [...document.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => ({ t, r: R(t), s: t.textContent.trim().slice(0, 40) }));
  const rects = [...document.querySelectorAll('rect')].map(e => ({ e, r: R(e) })).filter(x => x.r.width < V.width * 0.95);
  const circles = [...document.querySelectorAll('circle')].map(e => ({ e, r: R(e) }));
  const box = r => [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)];
  for (const a of texts) { const cx = (a.r.left + a.r.right) / 2, cy = (a.r.top + a.r.bottom) / 2;
    if (a.r.left < V.left - 1 || a.r.right > V.right + 1 || a.r.top < V.top - 1 || a.r.bottom > V.bottom + 1) out.push({ type: 'svg-clip', text: a.s, box: box(a.r) });
    const b = rects.filter(x => cx >= x.r.left && cx <= x.r.right && cy >= x.r.top && cy <= x.r.bottom).sort((p, q) => p.r.width * p.r.height - q.r.width * q.r.height)[0];
    if (b && (a.r.left < b.r.left - 1 || a.r.right > b.r.right + 1)) out.push({ type: 'svg-overflow', text: a.s, by: Math.round(Math.max(b.r.left - a.r.left, a.r.right - b.r.right)), box: box(a.r) });
    for (const c of circles) { const inside = cx >= c.r.left && cx <= c.r.right && cy >= c.r.top && cy <= c.r.bottom;
      if (!inside && ix(a.r, c.r) > 1 && iy(a.r, c.r) > 1) { out.push({ type: 'svg-badge', text: a.s, box: box(a.r) }); break; } }
    for (const o of texts) if (o !== a && (o.t.compareDocumentPosition(a.t) & 4) && ix(a.r, o.r) > 2 && iy(a.r, o.r) > 2) out.push({ type: 'svg-overlap', text: a.s, other: o.s, box: box(a.r) }); }
  return out; }"""

MARK = """issues => { const c = {overlap:'#e11d48', clip:'#f59e0b', hscroll:'#7c3aed', tap:'#0891b2', focusclip:'#16a34a'};
  issues.forEach((it, i) => { const d = document.createElement('div'); const [x, y, w, h] = it.box;
    d.style.cssText = `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;outline:3px solid ${c[it.type]};z-index:2147483647;pointer-events:none`;
    d.innerHTML = `<span style="position:absolute;top:-16px;left:0;background:${c[it.type]};color:#fff;font:11px/14px monospace;padding:0 3px">${i + 1} ${it.type}</span>`;
    document.body.appendChild(d); }); }"""


def pages_for(root_dir, lang):
    """sample paths for one language: home, guides hub + 1 guide, resources hub + 1 detail, apps hub + 1 tool, news, admin login (en)."""
    pre = "" if lang == "en" else "/" + lang
    def first_child(rel):
        if not root_dir: return None
        d = os.path.join(root_dir, rel.strip("/"))
        kids = sorted(k for k in os.listdir(d) if os.path.isfile(os.path.join(d, k, "index.html"))) if os.path.isdir(d) else []
        return "%s/%s/" % (rel.rstrip("/"), kids[0]) if kids else None
    p = [("home", pre + "/"), ("guides", pre + "/guides/"), ("resources", pre + "/resources/"), ("tools", pre + "/apps/"), ("tool", pre + "/apps/ai-token-counter/"), ("news", pre + "/news/")]
    g, r = first_child(pre + "/guides/"), first_child(pre + "/resources/")
    p.append(("guide", g or (pre + "/guides/ai-agents-explained/" if lang == "en" else None)))
    p.append(("resource", r))
    if lang == "en": p.append(("admin-login", "/admin/"))   # the real sign-in screen; /admin/login.html is only a meta-refresh to it
    return [(k, v) for k, v in p if v and (not root_dir or os.path.exists(os.path.join(root_dir, v.strip("/"), "index.html")) or os.path.exists(os.path.join(root_dir, v.strip("/"))))]


def svg_pass(pg, base, root, out, rep, shots):
    """every generated diagram (img/fig, img/hero): badge circles / labels overlapping text, labels spilling out of their box or the canvas."""
    files = sorted("/img/%s/%s" % (d, f) for d in ("fig", "hero") if os.path.isdir(os.path.join(root, "img", d)) for f in os.listdir(os.path.join(root, "img", d)) if f.endswith(".svg"))   # img/hero is not built any more
    if not any(f.startswith("/img/fig/") for f in files): raise SystemExit("::error title=ui-overlap::no diagram SVGs in the built site (img/fig)")
    for path in files:
        try:
            pg.goto(base + path, wait_until="load", timeout=30000); issues = pg.evaluate(SVG_AUDIT)
        except Exception as e:
            rep["pages"].append({"url": path, "error": str(e)[:200]}); continue
        lang = os.path.basename(path).split("-")[0]
        for it in issues:
            it.update(kind="diagram", lang=lang, w=0, url=path, sel=os.path.dirname(path) + "/*", comp="diagram-" + path.split("/")[2], other=it.get("other"))
            it["key"] = "%s|diagram|%s|%s|%s" % (it["type"], os.path.basename(path), it["text"], it.get("other") or ""); rep["issues"].append(it)
        if issues and shots:
            pg.evaluate("""b => b.forEach(([x, y, w, h]) => { const r = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
              Object.entries({ x, y, width: w, height: h, fill: 'none', stroke: '#e11d48', 'stroke-width': 3 }).forEach(([k, v]) => r.setAttribute(k, v)); document.documentElement.appendChild(r); })""", [i["box"] for i in issues])
            pg.screenshot(path=os.path.join(out, "svg-" + os.path.basename(path).replace(".svg", ".png")))
        rep["pages"].append({"url": path, "kind": "diagram", "issues": len(issues)})
    print("diagrams: %d files, %d issues" % (len(files), sum(1 for i in rep["issues"] if i["kind"] == "diagram")), flush=True)


def watchdog(where, seconds=120):
    """page.evaluate has no timeout: name the page that hung (public annotation) and exit 124 so CI retries the shard once."""
    def fire():
        print("::warning title=ui-overlap hung::no result after %ds on %s" % (seconds, where), flush=True)
        os._exit(124)
    t = threading.Timer(seconds, fire); t.daemon = True; t.start()
    return t


def key(it, kind, lang, w):
    return "%s|%s|%s|%s|%s|%s" % (it["type"], kind, lang, w, it["sel"], it.get("other") or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base"); ap.add_argument("--dir"); ap.add_argument("--langs", default="all"); ap.add_argument("--widths", default=",".join(map(str, WIDTHS)))
    ap.add_argument("--out", default="out/ui-overlap"); ap.add_argument("--update-baseline", action="store_true"); ap.add_argument("--no-shots", action="store_true"); ap.add_argument("--svgs", action="store_true", help="audit every generated diagram SVG instead of pages")
    ap.add_argument("--page", help="audit only this path (e.g. /fr/apps/qr-code/); its language comes from the path"); ap.add_argument("--trace", action="store_true", help="save a Playwright trace per width (trace-<w>.zip; open with: npx playwright show-trace)")
    a = ap.parse_args()
    langs = [] if a.svgs else LANGS if a.langs == "all" else a.langs.split(",")
    if a.page:
        a.page = "/" + a.page.strip().lstrip("/"); seg = a.page.strip("/").split("/")[0]
        langs = [seg if seg in LANGS and seg != "en" else "en"]
    widths = [int(x) for x in a.widths.split(",")]
    shard = "diagrams" if a.svgs else "-".join(langs) if len(langs) < 4 else "all"
    out = os.path.join(a.out, shard); os.makedirs(out, exist_ok=True)
    base = (a.base or "").rstrip("/")
    if a.dir:
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.abspath(a.dir)); h.log_message = lambda *x: None
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:%d" % srv.server_address[1]
    root = a.dir or ("site/public" if os.path.isdir("site/public") else None)   # path discovery (live runs use the local build to pick sample pages)
    rep = {"base": a.base or "local", "pages": [], "issues": []}
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        if a.svgs:
            pg = br.new_page(viewport={"width": 1440, "height": 900}); svg_pass(pg, base, root, out, rep, not a.no_shots); widths = []
        for w in widths:
            ctx = br.new_context(viewport={"width": w, "height": 900}, device_scale_factor=1, reduced_motion="reduce")
            if a.trace: ctx.tracing.start(screenshots=True, snapshots=True)
            pg = ctx.new_page()
            for lang in langs:
                for kind, path in ([("page", a.page)] if a.page else pages_for(root, lang)):
                    url = base + path
                    dog = watchdog("%s @%d" % (path, w))
                    try:
                        resp = pg.goto(url, wait_until="load", timeout=45000)
                        if resp and resp.status >= 400: rep["pages"].append({"url": path, "w": w, "status": resp.status}); continue
                        # settle: web fonts, lazy images (scroll through the page), then back to the top
                        pg.evaluate("async () => { await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 20000))]); const h = document.documentElement.scrollHeight; for (let y = 0; y < h; y += 800) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); await new Promise(r => setTimeout(r, 300)); }")
                        pg.add_style_tag(content="*,*::before,*::after{animation:none!important;transition:none!important}")
                        issues = pg.evaluate(AUDIT)
                    except Exception as e:
                        rep["pages"].append({"url": path, "w": w, "error": str(e)[:200]}); continue
                    finally:
                        dog.cancel()
                    for it in issues:
                        it.update(kind=kind, lang=lang, w=w, url=path, key=key(it, kind, lang, w)); rep["issues"].append(it)
                    shot = None
                    if issues and not a.no_shots:
                        shot = "%s-%s-%d.jpg" % (lang, kind, w)
                        pg.evaluate(MARK, issues); pg.screenshot(path=os.path.join(out, shot), full_page=True, type="jpeg", quality=55)
                    rep["pages"].append({"url": path, "kind": kind, "lang": lang, "w": w, "issues": len(issues), "shot": shot})
                    print("%-5s %-11s %4d %3d issues  %s" % (lang, kind, w, len(issues), path), flush=True)
            if a.trace: ctx.tracing.stop(path=os.path.join(out, "trace-%d.zip" % w))
            ctx.close()
        br.close()
    base_keys = set(json.load(open(BASELINE))) if os.path.exists(BASELINE) else set()
    new = [i for i in rep["issues"] if i["key"] not in base_keys]
    rep["new"] = len(new)
    unaudited = [p for p in rep["pages"] if p.get("error") or (p.get("status") or 0) >= 400]   # a page that was not audited is not a pass
    groups = {}
    for i in rep["issues"]: groups.setdefault((i["type"], i["comp"]), []).append(i)
    rep["by_component"] = sorted(({"type": t, "comp": c, "count": len(v), "pages": sorted({x["kind"] for x in v}), "langs": sorted({x["lang"] for x in v}),
                                   "widths": sorted({x["w"] for x in v}), "example": {k: v[0].get(k) for k in ("url", "w", "sel", "text", "other", "otherText")}}
                                  for (t, c), v in groups.items()), key=lambda g: -g["count"])
    json.dump(rep, open(os.path.join(out, "report.json"), "w"), ensure_ascii=False, indent=1)
    print("\n%d issues (%d new vs baseline) on %d page loads. Top components:" % (len(rep["issues"]), len(new), len(rep["pages"])))
    for g in rep["by_component"][:15]:
        print("  %-9s %-28s %4d  %s @%s  e.g. %s" % (g["type"], g["comp"][:28], g["count"], ",".join(g["pages"]), ",".join(map(str, g["widths"])), g["example"]["url"]))
    if (new or unaudited) and not a.update_baseline:   # failure bundle: everything needed to reproduce one finding without re-running CI
        shots = {(p.get("url"), p.get("w")): p.get("shot") for p in rep["pages"]}
        def cmd(url):
            return "python3 tests/ui_overlap.py --dir site/public --page %s --trace" % url if url and not url.endswith(".svg") else "python3 tests/ui_overlap.py --dir site/public --svgs"
        json.dump({"shard": shard, "new": [dict({k: i.get(k) for k in ("type", "url", "w", "sel", "text", "other", "otherText", "box", "pageWidth", "right", "beyond", "key")},
                                                  shot=shots.get((i.get("url"), i.get("w"))), repro=cmd(i.get("url"))) for i in new],
                   "unaudited": unaudited, "traces": sorted(f for f in os.listdir(out) if f.startswith("trace-")),
                   "note": "box = [x, y, width, height] in page CSS px at that width; screenshots mark every issue; baseline: tests/ui_overlap_baseline.json"},
                  open(os.path.join(out, "failure.json"), "w"), ensure_ascii=False, indent=1)
        for i in new[:3]: print("repro: " + cmd(i.get("url")))
    if a.update_baseline:
        keys = sorted(base_keys | {i["key"] for i in rep["issues"]}); json.dump(keys, open(BASELINE, "w"), indent=0); print("baseline: %d keys" % len(keys)); return 0
    if new:
        for i in new[:10]:
            print("::error title=ui-overlap %s (%s %s %spx)::%s '%s' vs %s '%s'%s" % (i["type"], i["lang"], i["kind"], i["w"], i["sel"], i["text"][:40], i.get("other"), (i.get("otherText") or "")[:40],
                  (" [page %s px, right %s, beyond: %s]" % (i.get("pageWidth"), i.get("right"), i.get("beyond", ""))) if i["type"] == "hscroll" else ""))
        keys = sorted({i["key"] for i in new})   # one annotation with every new key (readable via the public check-run API; paste into the baseline once triaged)
        print("::warning title=ui-overlap new keys (%d)::%s" % (len(keys), "%0A".join(k.replace("%", "%25").replace("\n", " ") for k in keys)[:60000]))
        return 1
    for p in unaudited[:10]:
        print("::error title=ui-overlap page not audited::%s @%s %s" % (p["url"], p.get("w", "-"), str(p.get("error") or "HTTP %s" % p.get("status")).replace("\n", " ")))
    return 1 if unaudited else 0


if __name__ == "__main__":
    sys.exit(main())
