#!/usr/bin/env node
/* Freshness: the shared helper in static/apps.js (age, warning, own-values override) and check_data.py (needs python3).
   Run: node site/apps/tests/test_freshness.cjs   (exit 1 on failure; no dependencies) */
'use strict';
const fs = require('fs'), os = require('os'), path = require('path'), vm = require('vm'), cp = require('child_process');
const ROOT = path.join(__dirname, '..');
let fail = 0, n = 0;
function ok(name, cond, extra) { n++; if (!cond) { fail++; console.log('FAIL ' + name + (extra ? ' :: ' + extra : '')); } }

const store = {};
const ctx = { console, Intl, URLSearchParams, setTimeout, clearTimeout, JSON, Math, Promise,
  location: { pathname: '/apps/test/', search: '', hash: '', href: 'https://example.test/apps/test/' }, history: { replaceState() {} },
  localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } }, navigator: {},
  document: { documentElement: { lang: 'en' }, getElementById: () => null, querySelector: () => null, querySelectorAll: () => [], addEventListener() {} } };
ctx.window = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(ROOT, 'static', 'apps.js'), 'utf8'), ctx);
const K = ctx.AppKit;

const day = 864e5, iso = d => new Date(Date.now() - d * day).toISOString().slice(0, 10);
ok('age', K.age('2026-01-01', Date.parse('2026-04-01')) === 90 && K.age(null) === null);
ok('no warning on a recent date', !/freshold/.test(K.freshHtml({ date: iso(30), src: [['https://a.test/', 'A']] })));
ok('warning past 90 days', /freshold/.test(K.freshHtml({ date: iso(120), src: [] })));
ok('source link shown, missing source and date said', /href="https:\/\/a\.test\/"/.test(K.freshHtml({ date: iso(1), src: [['https://a.test/', 'A']] })) && /fr_nosrc/.test(K.freshHtml({ date: null, src: [[null]] })) && /fr_nodate/.test(K.freshHtml({ date: null })));
ok('oldest: one missing date -> unknown', K.oldest(['2026-02-01', '2026-01-01']) === '2026-01-01' && K.oldest(['2026-01-01', null]) === null);

const m = { id: 'x', in: 2, out: 10, ctx: 1000, long: { over: 10, in: 4, out: 20 } };
K.ov.apply([m]);
K.ov.set('x', 'in', '7'); K.ov.set('x', 'ctx', '5000');
ok('override applies', m.in === 7 && m.ctx === 5000 && m.ovr === true);
ok('override is flat, other long-tier fields stay', K.eff(m, 100).in === 7 && K.eff(m, 100).out === 20);
ok('override stored', JSON.parse(store['apps:ov']).x.in === 7);
K.ov.set('x', 'ctx', '0'); ok('zero context rejected', m.ctx === 1000);
K.ov.reset('x');
ok('reset restores published values', m.in === 2 && m.long.in === 4 && m.ovr === false && !('apps:ov' in store));

const py = args => cp.execFileSync('python3', [path.join(ROOT, 'check_data.py')].concat(args), { encoding: 'utf8' });
const models = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'models.json'), 'utf8'));
const after = d => new Date(Date.parse(models.updated) + d * day).toISOString().slice(0, 10);
const fresh = py(['--today', after(1)]);
ok('check_data: no hard warning when recent', !/STALE>90d/.test(fresh), fresh);
const old = py(['--today', after(200)]);
fs.readdirSync(path.join(ROOT, 'data')).filter(f => f.endsWith('.json'))
  .forEach(f => ok('check_data: 90-day line for ' + f, old.includes('STALE>90d ' + f + ' ')));
ok('check_data: --max-age wording kept for CI', /verified \d+ days ago \(limit 14\)/.test(py(['--today', after(20), '--max-age', '14'])));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'fr-'));
fs.cpSync(path.join(ROOT, 'data'), tmp, { recursive: true });
const pl = JSON.parse(fs.readFileSync(path.join(tmp, 'platform-limits.json'), 'utf8'));
pl.limits[0].verified = null;
fs.writeFileSync(path.join(tmp, 'platform-limits.json'), JSON.stringify(pl));
ok('check_data: unrecorded date reported', /UNVERIFIED platform-limits\.json/.test(py(['--data-dir', tmp])));
fs.writeFileSync(path.join(tmp, 'new.json'), '{"x":1}');
let code = 0; try { py(['--data-dir', tmp]); } catch (e) { code = e.status; }
ok('check_data: a data file without any date is an error', code === 1);
fs.rmSync(tmp, { recursive: true, force: true });

console.log(fail ? `FAIL ${fail}/${n}` : `ok ${n} checks`);
process.exit(fail ? 1 : 0);
