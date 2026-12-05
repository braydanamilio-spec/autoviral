/* Site QA: checks that run INSIDE a page (Playwright page.evaluate, or jsdom for the i18n/shell part).
   window.__siteQa({ lang, expectLang, expectDir, url, layout, allow, shell }) -> [{ k: kind, m: message }]
   Kinds: overflow, offscreen, tap, clip, i18n-en, i18n-vi, i18n-key, i18n-script, lang, dir, canonical, hreflang, shell, font, token.
   Pure DOM, no dependencies; keep it ES2018 so jsdom and old WebKit run it. */
(function (root) {
  var EN = 'the and of to is are was were be been for with that this these those from your you it its not can will would should have has had which what when where how why there their they them our we an by or if into than then also just more most only about after before because while each other some such very'.split(' ');
  /* stopwords of each Latin-script language: an English word that is also common there does not count as English */
  var OWN = {
    de: 'der die das und ist nicht mit für von zu den dem des ein eine einen auf auch sich wie im in es an bei oder wenn kann sie wir ihr aus nach über noch nur so dass als werden wird sind war',
    fr: 'le la les et est des une un du en pour que qui dans pas sur par avec au aux ce cette vous nous il elle ou plus son ses sont être peut',
    es: 'el la los las y es de que en un una para por con no se lo su sus como más al del o este esta son ser puede',
    it: 'il la le e di che è un una per con non si da in del della dei al come più sono o questo questa può',
    pt: 'o a os as e é de que em um uma para por com não se do da dos das como mais ao no na ou este esta são ser pode você',
    id: 'dan yang di ini itu untuk dengan dari ke tidak ada akan pada adalah atau juga dalam bisa anda kami mereka',
    tr: 've bir bu da de için ile ne çok daha gibi olarak ya veya ama en o her',
    vi: 'và của là có không cho với các những được trong này một để khi bạn người từ đến',
  };
  var VI_RE = /[ơưđăạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i;
  var SCRIPT = { ja: /[぀-ヿ一-鿿]/, ko: /[가-힯]/, ar: /[؀-ۿ]/, hi: /[ऀ-ॿ]/, th: /[฀-๿]/, ru: /[Ѐ-ӿ]/ };
  var KEY_RE = /^(?:[a-z][a-z0-9]*_)*[a-z][a-z0-9]*(?:\.[a-z][a-z0-9_]*){2,}$|\{\{\s*[a-z_.]+\s*\}\}|^(?:undefined|null|NaN|\[object Object\])$/;
  var SKIP = 'script,style,noscript,template,code,pre,kbd,samp,var,svg,math,textarea,[translate=no],.notranslate,[aria-hidden=true],.sr-skip';

  function words(t) { return t.toLowerCase().match(/[\p{L}][\p{L}'’-]*/gu) || []; }
  function langOf(el, page) { var c = el.closest('[lang]'); return c ? c.getAttribute('lang').toLowerCase().split('-')[0] : page; }

  function i18n(o, out) {
    var page = o.lang, allow = (o.allow || []).map(function (s) { return s.toLowerCase(); });
    var own = new Set((OWN[page] || '').split(' ')), en = EN.filter(function (w) { return !own.has(w); });
    var enSet = new Set(en), seen = new Set();
    var walker = document.createTreeWalker(document.body, 4 /* SHOW_TEXT */);
    var texts = [document.title], nodes = [null];
    for (var n = walker.nextNode(); n; n = walker.nextNode()) { texts.push(n.nodeValue); nodes.push(n.parentElement); }
    ['placeholder', 'aria-label', 'title', 'alt'].forEach(function (a) {
      document.querySelectorAll('[' + a + ']').forEach(function (e) { texts.push(e.getAttribute(a)); nodes.push(e); });
    });
    for (var i = 0; i < texts.length; i++) {
      var t = (texts[i] || '').replace(/\s+/g, ' ').trim(), el = nodes[i];
      if (!t || seen.has(t)) continue; seen.add(t);
      if (el && (el.closest(SKIP) || (o.layout && el.closest('body') && !visible(el)))) continue;
      var l = el ? langOf(el, page) : page; if (l !== page) continue;
      if (el && el.closest('a[href^="http"]:not([href*="aistepguide.com"]), cite, blockquote[cite]')) continue;   /* titles of cited sources stay in their own language */   /* marked as another language on purpose (language menu, quotes) */
      if (allow.some(function (a) { return t.toLowerCase() === a; })) continue;
      var where = el ? path(el) : 'title';
      if (KEY_RE.test(t) && !/\.(com|org|net|io|ai|dev|app|co|md|txt|json|js|mjs|css|html|py|yml|yaml|xml|png|jpg|svg|pdf)$/.test(t)) { out.push({ k: 'i18n-key', m: 'raw key/placeholder "' + t.slice(0, 60) + '" at ' + where }); continue; }
      var w = words(t);
      if (page !== 'vi' && w.filter(function (x) { return VI_RE.test(x); }).length >= 2) { out.push({ k: 'i18n-vi', m: 'Vietnamese on a ' + page + ' page: "' + t.slice(0, 70) + '" at ' + where }); continue; }
      if (page !== 'en' && w.length >= 5) {
        var hits = w.filter(function (x) { return enSet.has(x); }), mine = w.filter(function (x) { return own.has(x); }).length;
        var distinct = new Set(hits).size;
        var nonLatin = SCRIPT[page] && SCRIPT[page].test(t);
        if (distinct >= 2 && hits.length / w.length >= 0.25 && hits.length > mine && !nonLatin) out.push({ k: 'i18n-en', m: 'English on a ' + page + ' page: "' + t.slice(0, 70) + '" at ' + where });
      }
      if (page === 'en' && el && SCRIPT && Object.keys(SCRIPT).some(function (s) { return SCRIPT[s].test(t); }) && w.length >= 2)
        out.push({ k: 'i18n-script', m: 'non-English script on an en page: "' + t.slice(0, 50) + '" at ' + where });
    }
  }

  function meta(o, out) {
    var h = document.documentElement, hl = (h.getAttribute('lang') || '');
    if (hl !== o.expectLang) out.push({ k: 'lang', m: '<html lang="' + hl + '"> expected "' + o.expectLang + '"' });
    var dir = (h.getAttribute('dir') || 'ltr').toLowerCase();
    if (dir !== o.expectDir) out.push({ k: 'dir', m: 'dir="' + dir + '" expected "' + o.expectDir + '"' });
    if (o.indexable) {
      var c = document.querySelector('link[rel=canonical]'), href = c && c.getAttribute('href');
      if (!href) out.push({ k: 'canonical', m: 'no canonical' });
      else if (href.replace(/[?#].*$/, '') !== o.url.replace(/[?#].*$/, '')) out.push({ k: 'canonical', m: 'canonical ' + href + ' != ' + o.url });
      var alts = document.querySelectorAll('head link[rel=alternate][hreflang]');
      if (!alts.length) out.push({ k: 'hreflang-none', m: 'no hreflang links (fine only if the page exists in one language)' });
      else {
        var self = [].filter.call(alts, function (a) { return a.getAttribute('hreflang') === o.expectLang; })[0];
        if (!self) out.push({ k: 'hreflang', m: 'no hreflang="' + o.expectLang + '" self link' });
        else if (self.getAttribute('href') !== o.url) out.push({ k: 'hreflang', m: 'hreflang ' + o.expectLang + ' -> ' + self.getAttribute('href') + ' != ' + o.url });
        if (![].some.call(alts, function (a) { return a.getAttribute('hreflang') === 'x-default'; })) out.push({ k: 'hreflang', m: 'no x-default' });
      }
    }
  }

  function shell(o, out) {
    var s = o.shell || {};
    (s.require || ['header.site', 'footer.site', '.themebtn', 'details.langsel', 'nav.main']).forEach(function (q) {
      if (!document.querySelector(q)) out.push({ k: 'shell', m: 'missing shared shell part ' + q });
    });
    var css = [].map.call(document.querySelectorAll('link[rel=stylesheet]'), function (l) { return l.getAttribute('href'); });
    if (!css.some(function (h) { return /^\/assets\/site-[0-9a-f]+\.css$/.test(h) || /^\/apps\/assets\/apps\.css\?v=/.test(h); })) out.push({ k: 'shell', m: 'site stylesheet not linked (have: ' + css.join(', ') + ')' });
  }

  /* ---------- layout (real browser only) ---------- */
  function visible(e) {
    if (!e.getClientRects().length) return false;
    var s = getComputedStyle(e);
    if (s.visibility === 'hidden' || +s.opacity === 0) return false;
    for (var p = e; p && p !== document.body; p = p.parentElement) if (p.hidden || getComputedStyle(p).display === 'none') return false;
    return true;
  }
  function path(e) {
    var p = [];
    for (; e && e.nodeType === 1 && p.length < 4; e = e.parentElement) p.unshift(e.tagName.toLowerCase() + (e.id ? '#' + e.id : e.classList && e.classList.length ? '.' + [].slice.call(e.classList, 0, 2).join('.') : ''));
    return p.join('>');
  }
  function scroller(e) {   /* inside a horizontally scrollable box (tables, code, chip rows) */
    for (var p = e.parentElement; p && p !== document.body; p = p.parentElement) { var x = getComputedStyle(p).overflowX; if (x === 'auto' || x === 'scroll') return true; }
    return false;
  }
  function srOnly(e) {
    for (var p = e; p && p !== document.body; p = p.parentElement) {
      var r = p.getBoundingClientRect(), s = getComputedStyle(p);
      if ((r.width <= 1 && r.height <= 1) || s.clip === 'rect(0px, 0px, 0px, 0px)' || /inset\(50%\)/.test(s.clipPath)) return true;
      if (s.position === 'fixed' && (r.bottom < 0 || r.right < 0)) return true;   /* skip link parked off-screen */
    }
    return false;
  }
  function inDialogClosed(e) { var d = e.closest('dialog'); return d && !d.open; }
  function inClosedDetails(e) { var d = e.parentElement && e.parentElement.closest('details'); while (d) { if (!d.open && !e.closest('summary')) return true; d = d.parentElement && d.parentElement.closest('details'); } return false; }

  function layout(o, out) {
    var W = document.documentElement.clientWidth, over = document.documentElement.scrollWidth - W;
    if (over > 1) out.push({ k: 'overflow', m: 'page scrolls sideways by ' + over + 'px at ' + innerWidth + 'px' });
    /* home marquee only (.mqv): its track is wider than the screen by design and clipped; exempt only while the clipping box itself fits the screen */
    var marquee = function (e, W) { var m = e.parentElement && e.parentElement.closest('.mqv'); if (!m || getComputedStyle(m).overflowX !== 'hidden') return false; var b = m.getBoundingClientRect(); return b.left >= -1 && b.right <= W + 1; };
    var all = document.body.querySelectorAll('*'), offs = 0;
    for (var i = 0; i < all.length && offs < 5; i++) {
      var e = all[i];
      if (e.matches('a.skip') || e.closest(SKIP) || inDialogClosed(e) || inClosedDetails(e)) continue;   /* skip link is parked off-screen until focused */
      var r = e.getBoundingClientRect();
      if (!r.width || !r.height) continue;
      if ((r.right > W + 1 || r.left < -1) && visible(e) && !scroller(e) && !marquee(e, W) && !srOnly(e) && getComputedStyle(e).position !== 'fixed') {
        offs++; out.push({ k: 'offscreen', m: path(e) + ' spans ' + Math.round(r.left) + '..' + Math.round(r.right) + ' of ' + W + 'px' });
      }
    }
    /* tap targets: WCAG 2.5.8 (24 x 24 or 24px spacing); inline links inside a sentence are exempt */
    var T = [].filter.call(document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=link],[tabindex="0"]'), function (e) {
      return visible(e) && !srOnly(e) && !inDialogClosed(e) && !inClosedDetails(e) && !e.closest(SKIP.replace('textarea,', '').replace('svg,', ''));
    });
    var rects = T.map(function (e) { return e.getBoundingClientRect(); }), bad = 0;
    T.forEach(function (e, i) {
      var r = rects[i];
      if (r.width >= 24 && r.height >= 24) return;
      if (e.tagName === 'A' && inlineInText(e)) return;
      var cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      var clash = rects.some(function (q, j) {
        if (j === i || T[j].contains(e) || e.contains(T[j])) return false;
        var dx = Math.max(q.left - cx, 0, cx - q.right), dy = Math.max(q.top - cy, 0, cy - q.bottom);
        return Math.hypot(dx, dy) < 12;
      });
      if (clash && bad++ < 6) out.push({ k: 'tap', m: path(e) + ' "' + (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 30) + '" ' + Math.round(r.width) + 'x' + Math.round(r.height) + 'px, too close to another target' });
    });
    /* clipped text: content cut off by overflow:hidden without an ellipsis + tooltip */
    var clipN = 0;
    for (var k = 0; k < all.length && clipN < 5; k++) {
      var c = all[k];
      if (c.closest(SKIP) || !c.firstChild || inDialogClosed(c) || inClosedDetails(c)) continue;
      var s = getComputedStyle(c);
      if (s.overflowX !== 'hidden' && s.overflowY !== 'hidden' && s.overflow !== 'clip') continue;
      if (!visible(c) || srOnly(c)) continue;
      var hasText = [].some.call(c.childNodes, function (n) { return n.nodeType === 3 && n.nodeValue.trim(); });
      if (!hasText) continue;
      var cutX = c.scrollWidth > c.clientWidth + 2 && s.textOverflow !== 'ellipsis';
      var cutY = c.scrollHeight > c.clientHeight + 2 && !/-webkit-box/.test(s.display) && s.webkitLineClamp === 'none';
      if ((cutX || cutY) && !c.title) { clipN++; out.push({ k: 'clip', m: path(c) + ' text cut off (' + c.scrollWidth + 'x' + c.scrollHeight + ' in ' + c.clientWidth + 'x' + c.clientHeight + ')' }); }
    }
  }
  function inlineInText(a) {
    var p = a.parentElement; if (!p) return false;
    if (!/^(P|LI|TD|DD|SPAN|EM|STRONG|SMALL|BLOCKQUOTE|FIGCAPTION|LABEL)$/.test(p.tagName)) return false;
    return [].some.call(p.childNodes, function (n) { return n.nodeType === 3 && n.nodeValue.trim().length > 2; });
  }

  /* design tokens: colours of buttons, links, headings and body text must come from the site's custom properties */
  function tokens(o, out) {
    var rs = getComputedStyle(document.documentElement), set = new Set(), probe = document.createElement('i');
    document.body.appendChild(probe);
    for (var i = 0; i < rs.length; i++) {
      var p = rs[i]; if (p.indexOf('--') !== 0) continue;
      probe.style.color = ''; probe.style.color = 'var(' + p + ')';
      var c = getComputedStyle(probe).color; if (c) set.add(rgb(c));
    }
    probe.remove();
    (o.extraColors || []).forEach(function (c) { set.add(c); });
    var bad = new Map();
    document.querySelectorAll('main .btn, main button, main a[href], main h1, main h2, main h3, main p, header.site a, footer.site a').forEach(function (e) {
      if (!visible(e) || e.closest(SKIP)) return;
      var s = getComputedStyle(e);
      [['color', s.color], ['background', s.backgroundColor]].forEach(function (x) {
        var c = rgb(x[1]); if (!c || /,0$/.test(c) || c === 'transparent' || set.has(c) || near(c, set)) return;
        var key = x[0] + ' ' + c; if (!bad.has(key)) bad.set(key, path(e));
      });
    });
    var n = 0; bad.forEach(function (where, key) { if (n++ < 6) out.push({ k: 'token', m: 'off-token ' + key + ' at ' + where }); });
    var bodyFont = getComputedStyle(document.body).fontFamily;
    if (o.font && bodyFont.split(',')[0].replace(/["']/g, '').trim() !== o.font) out.push({ k: 'font', m: 'body font "' + bodyFont + '" != site font "' + o.font + '"' });
    document.querySelectorAll('main button, main .btn, main input, main select').forEach(function (e) {
      var f = getComputedStyle(e).fontFamily.split(',')[0].replace(/["']/g, '').trim();
      if (o.font && visible(e) && !e.closest(SKIP) && f !== o.font && !/mono|code/i.test(f) && n++ < 10) out.push({ k: 'font', m: path(e) + ' font "' + f + '"' });
    });
  }
  function rgb(c) {   /* normalise to "r,g,b,a" with alpha rounded so tokens with transparency still match */
    var m = (c || '').match(/[\d.]+/g); if (!m || m.length < 3) return '';
    if (/^color\(srgb/.test(c)) m = m.map(function (v, i) { return i < 3 ? v * 255 : v; });   /* color-mix() computes to color(srgb 0..1) */
    return [Math.round(m[0]), Math.round(m[1]), Math.round(m[2]), m.length > 3 ? Math.round(m[3] * 100) / 100 : 1].join(',');
  }
  function near(c, set) {   /* anti-aliasing / color-mix rounding: within 3 per channel of a token */
    var a = c.split(',').map(Number);
    for (var t of set) { var b = t.split(',').map(Number); if (Math.abs(a[0] - b[0]) <= 3 && Math.abs(a[1] - b[1]) <= 3 && Math.abs(a[2] - b[2]) <= 3) return true; }
    return false;
  }

  root.__siteQa = function (o) {
    var out = [];
    meta(o, out);
    if (o.checkShell !== false) shell(o, out);
    i18n(o, out);
    if (o.layout) { layout(o, out); if (o.tokens) tokens(o, out); }
    return out;
  };
})(typeof window !== 'undefined' ? window : globalThis);
