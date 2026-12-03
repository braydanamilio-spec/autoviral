#!/usr/bin/env node
/* Unit tests for the cost math in site/apps/static/apps.js (AppKit.calc, eff, estimate).
   Run: node site/apps/tests/test_calc.cjs   (exit 1 on failure; no dependencies) */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const HERE = __dirname, ROOT = path.join(HERE, '..');
// minimal browser stubs: apps.js only touches these at load time
const store = {};
const ctx = {
  console, Intl, URLSearchParams, setTimeout, clearTimeout, JSON, Math, Promise,
  location: { pathname: '/apps/test/', search: '', hash: '', href: 'https://example.test/apps/test/' },
  history: { replaceState() {} },
  localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); } },
  navigator: {},
  document: {
    documentElement: { lang: 'en' },
    getElementById: () => null, querySelector: () => null, querySelectorAll: () => [],
    addEventListener() {},
  },
};
ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(ROOT, 'static', 'apps.js'), 'utf8'), ctx);
const K = ctx.AppKit;

let fail = 0, n = 0;
function near(name, got, want, tol) {
  n++;
  tol = tol == null ? 1e-9 : tol;
  if (!(Math.abs(got - want) <= tol)) { fail++; console.log('FAIL ' + name + ': got ' + got + ' want ' + want); }
}
function ok(name, cond) { n++; if (!cond) { fail++; console.log('FAIL ' + name); } }

// 1. plain cost: 1,000 in at $2/M + 500 out at $10/M = $0.007
const m1 = { in: 2, out: 10 };
near('cost total', K.calc.cost(m1, 1000, 500, 1).total, 0.007);
near('cost x requests', K.calc.cost(m1, 1000, 500, 10).total, 0.07);

// 2. long-context tier switches price above the threshold
const mL = { in: 1, out: 2, long: { over: 100, in: 2, out: 4 } };
near('long tier below', K.eff(mL, 100).in, 1);
near('long tier above', K.eff(mL, 101).in, 2);
near('long tier cost', K.calc.cost(mL, 150, 0, 1).total, 150 / 1e6 * 2);

// 3. scheduled price change applies from its date
const mS = { in: 1, out: 1, sched: { from: '2027-01-01', in: 2 } };
near('sched before', K.eff(mS, 0, '2026-12-31').in, 1);
near('sched on/after', K.eff(mS, 0, '2027-01-01').in, 2);

// 4. caching: 11 calls, 10k prefix, 100% hit -> 1 write + 10 reads
const mC = { in: 2, out: 10, cr: 0.2, cw: 2.5, cw1: 4 };
let c = K.calc.cache(mC, { pre: 10000, dyn: 0, out: 0, N: 11, h: 1, ttl: '5', hrs: 0 });
near('cache W', c.W, 1); near('cache R', c.R, 10);
near('cache yes', c.yes, 0.01 * (2.5 + 10 * 0.2));
near('cache no', c.no, 11 * 0.01 * 2);
c = K.calc.cache(mC, { pre: 10000, dyn: 0, out: 0, N: 11, h: 1, ttl: '60', hrs: 0 });
near('cache 1h write price', c.wr, 4);
c = K.calc.cache(mC, { pre: 10000, dyn: 0, out: 0, N: 11, h: 0, ttl: '5', hrs: 0 });
near('cache 0% hit = all writes', c.W, 11);
// provider without a write premium: write = input price
near('cache no cw -> input price', K.calc.cache({ in: 1, out: 1, cr: 0.1 }, { pre: 1e6, dyn: 0, out: 0, N: 1, h: 1, ttl: '5' }).wr, 1);

// 5. agent loop: inputs 1000, 2000, 3000 tokens; 500 out each
const mA = { in: 1, out: 2, cr: 0.1, cw: 1.25 };
let a = K.calc.agent(mA, { sys: 1000, task: 0, steps: 3, tool: 500, out: 500, cache: false });
near('agent no-cache', a.total, 0.006 + 0.003);
near('agent tokens in', a.tin, 6000);
near('agent last context', a.last, 3500);
a = K.calc.agent(mA, { sys: 1000, task: 0, steps: 3, tool: 500, out: 500, cache: true, h: 1 });
near('agent cached', a.total, 0.00225 + 0.00235 + 0.00245, 1e-12);
ok('agent cached cheaper', a.yes < a.no);

// 6. token estimate heuristic (documented rules)
near('estimate Hello world', K.estimate('Hello world'), 4);
near('estimate digits', K.estimate('123456'), 2);
near('estimate CJK', K.estimate('你好世界'), 4);
near('estimate empty', K.estimate(''), 0);

// 6b. visualizer pieces add up to the estimate; softmax sums to 1
['Hello world', 'Xin chào thế giới, mình là AI!', 'price 12345 USD 🚀', '你好 world', 'antidisestablishmentarianism'].forEach(t => {
  const ps = K.pieces(t); near('pieces sum ' + t, ps.reduce((a, p) => a + p.n, 0), K.estimate(t));
  ok('pieces text ' + t, ps.map(p => p.t).join('') === t.replace(/\s+/g, ''));
});
const sm = K.softmax([2, 1, 0], 1); near('softmax sum', sm.reduce((a, b) => a + b, 0), 1, 1e-12); ok('softmax order', sm[0] > sm[1] && sm[1] > sm[2]);
near('softmax T=0 greedy', K.softmax([2, 1, 0], 0)[0], 1);
ok('softmax high T flatter', K.softmax([2, 1, 0], 2)[0] < sm[0]);

// 7. every model in the data file prices to a finite, positive number
const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'models.json'), 'utf8'));
D.models.forEach(m => {
  const t = K.calc.cost(m, 10000, 1000, 1).total;
  ok('model ' + m.id + ' finite', isFinite(t) && t > 0);
  const cc = K.calc.cache(m, { pre: 20000, dyn: 500, out: 300, N: 100, h: 0.9, ttl: '5', hrs: 1 });
  ok('model ' + m.id + ' cache finite', isFinite(cc.yes) && isFinite(cc.no));
});

console.log((fail ? 'FAILED ' : 'ok ') + (n - fail) + '/' + n + ' checks');
process.exit(fail ? 1 : 0);
