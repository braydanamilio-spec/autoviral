/* Runs inside a page (after its JS): returns [{k, s}] = text in the wrong language. Used by lang_mix.mjs.
   Opt out for intentional foreign text: translate="no", data-lang-ok, or a lang="xx" attribute. */
window.__langMix = function (doc) {
  doc = doc || document;
  var lang = (doc.documentElement.lang || 'en').slice(0, 2);
  var VI = /[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹơưđ]/i;
  var STRONG = /\b(the|your|you|and|with|this|are|is|for|from|how|what|when)\b/gi;
  var NATIVE = /[Ѐ-ӿ؀-ۿऀ-ॿ฀-๿぀-ヿ一-鿿가-힯]/;
  var SKIP = 'script,style,code,pre,svg,noscript,select[id$=lang],[hreflang],[translate=no],[data-lang-ok],[lang]:not(html),a[href^="http"]:not([href*="aistepguide.com"]),[hidden]';
  var out = [], seen = {};
  /* where a finding is (failure bundle only; not part of the rule): short CSS path + page box [x, y, w, h] */
  function where(el) {
    if (!el || !el.getBoundingClientRect) return {};
    var path = [], e = el;
    for (var i = 0; e && e.nodeType === 1 && e !== doc.body && i < 4; i++, e = e.parentElement)
      path.unshift(e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList && e.classList.length ? '.' + [].slice.call(e.classList, 0, 2).join('.') : ''));
    var r = el.getBoundingClientRect();
    return { sel: path.join(' > '), box: [Math.round(r.left + scrollX), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)] };
  }
  function test(k, s, el) {
    s = String(s || '').replace(/Tiếng Việt/g, '').replace(/https?:\/\/\S+/g, '').trim();
    if (!s) return;
    var bad = null;
    if (lang !== 'vi' && VI.test(s)) bad = 'vi';
    else if (lang !== 'en') {
      /* quoted titles / UI names of other products are allowed inside a translated sentence */
      s.replace(/"[^"]*"|“[^”]*”|«[^»]*»|「[^」]*」/g, ' ').split(/\n|(?<=[.!?。])\s+/).forEach(function (p) {
        if (NATIVE.test(p)) return;
        var w = p.match(/[A-Za-z']{2,}/g) || [], st = p.match(STRONG) || [];
        if (w.length >= 4 && st.length >= 2 && st.length / w.length > 0.15) bad = 'en';
      });
    }
    if (bad && !seen[k + s]) { seen[k + s] = 1; var w = where(el); out.push({ why: bad, k: k, s: s.slice(0, 120), sel: w.sel, box: w.box }); }
  }
  function skipped(el) { return !!(el && el.closest && el.closest(SKIP)); }
  test('title', doc.title);
  doc.querySelectorAll('meta[name=description],meta[property="og:title"],meta[property="og:description"]').forEach(function (m) { test('meta', m.content); });
  var tw = doc.createTreeWalker(doc.body, 4), n;
  while ((n = tw.nextNode())) if (!skipped(n.parentElement)) test('text', n.nodeValue, n.parentElement);
  doc.body.querySelectorAll('[alt],[title],[placeholder],[aria-label],textarea,input[type=text],input:not([type])').forEach(function (el) {
    if (el.closest('[translate=no],[data-lang-ok],[hreflang],[lang]:not(html),svg,a[href^="http"]')) return;
    ['alt', 'title', 'placeholder', 'aria-label'].forEach(function (a) { if (el.hasAttribute(a)) test(a, el.getAttribute(a), el); });
    if (el.tagName === 'TEXTAREA' || el.tagName === 'INPUT') test('value', el.value, el);
  });
  return out;
};
/* strings with two or more lower-case words, to compare a translated app page with the English one */
window.__langSegs = function () {
  var SKIP = 'script,style,code,pre,svg,noscript,[hreflang],[translate=no],[data-lang-ok],[lang]:not(html),a[href^="http"]:not([href*="aistepguide.com"]),[hidden]';
  var set = {}, tw = document.createTreeWalker(document.body, 4), n;
  function add(v) { v = String(v || '').trim(); if ((v.match(/(?<![\w./_-])[a-z]{3,}(?![\w./_-])/g) || []).length >= 2) set[v] = 1; }
  while ((n = tw.nextNode())) if (!n.parentElement.closest(SKIP)) add(n.nodeValue);
  document.querySelectorAll('[placeholder],[aria-label],[title],[alt],textarea,input[type=text]').forEach(function (e) {
    if (e.closest('[hreflang],[translate=no],[data-lang-ok],svg')) return;
    ['placeholder', 'aria-label', 'title', 'alt'].forEach(function (a) { add(e.getAttribute(a)); }); add(e.value);
  });
  return Object.keys(set);
};
