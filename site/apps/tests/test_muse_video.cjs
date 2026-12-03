#!/usr/bin/env node
/* Tests for the Muse tools and the Script -> Video Studio core (pure functions, no browser).
   Run: node site/apps/tests/test_muse_video.cjs   (exit 1 on failure; no dependencies) */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.join(__dirname, '..');
let fail = 0, n = 0;
function ok(name, cond, extra) { n++; if (!cond) { fail++; console.log('FAIL ' + name + (extra ? ' :: ' + extra : '')); } }
function near(name, got, want, tol) { ok(name, Math.abs(got - want) <= (tol == null ? 1e-9 : tol), 'got ' + got + ' want ' + want); }
function load(files) {
  const store = {};
  const ctx = { console, Intl, URLSearchParams, setTimeout, clearTimeout, JSON, Math, Promise, Array,
    location: { pathname: '/apps/test/', search: '', hash: '', href: 'https://example.test/apps/test/' }, history: { replaceState() {} },
    localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); } }, navigator: {},
    document: { documentElement: { lang: 'en' }, getElementById: () => null, querySelector: () => null, querySelectorAll: () => [], addEventListener() {} } };
  ctx.window = ctx; vm.createContext(ctx);
  files.forEach(f => vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx));
  return ctx;
}
const C = load(['static/apps.js', 'tools/script-to-video-studio/tool.js', 'tools/muse-api-request-builder/tool.js']);
const S = C.SVS, R = C.MRB, K = C.AppKit;
const meta = t => JSON.parse(fs.readFileSync(path.join(ROOT, 'tools', t, 'meta.json'), 'utf8'));
const measure = s => s.length * 34;   // ~64 px bold glyphs

/* ---------- studio: parser ---------- */
const src = '# Chap one\n[icon: rocket]\nHello world. Second sentence here!\n\n[chart: Alpha=1,048,576; Beta=2.5; Bad | tokens | example.org]\nChart text.\n\n[code: bash]\necho hi\n\nls -la\n[/code]\nCode text.\n\n[stat: 73% | of people | src]\n\n# Chap two\nLast line.';
const B = S.parse(src);
ok('parse: 5 blocks', B.length === 5, B.length);
ok('parse: chapter + chapStart', B[0].chap === 'Chap one' && B[0].chapStart && !B[1].chapStart && B[4].chap === 'Chap two' && B[4].chapStart);
ok('parse: icon', B[0].icon === 'rocket');
ok('parse: chart items (thousands separator, bad item dropped)', B[1].vis.items.length === 2 && B[1].vis.items[0].value === 1048576 && B[1].vis.items[1].value === 2.5);
ok('parse: chart unit + source', B[1].vis.unit === 'tokens' && B[1].vis.source === 'example.org');
ok('parse: code keeps blank lines inside [code]', B[2].vis.lines.length === 3 && B[2].vis.lines[1] === '');
ok('parse: stat without narration is kept', B[3].vis.type === 'stat' && B[3].text.length === 0);

/* ---------- studio: plan invariants on every language example + stress ---------- */
function invariants(label, P) {
  let prevEnd = null, wordsOk = true, scenesOk = true;
  P.scenes.forEach(s => {
    if (prevEnd != null && Math.abs(s.start - prevEnd) > 1e-6) scenesOk = false; prevEnd = s.end;
    s.words.forEach((w, i) => { if (!(w.t1 > w.t0) || (i && w.t0 < s.words[i - 1].t1 - 1e-6)) wordsOk = false; });
  });
  ok(label + ': scenes contiguous', scenesOk);
  ok(label + ': word times increase', wordsOk);
  ok(label + ': max gap between beats <= 3 s', P.maxGap <= 3.0001, P.maxGap);
  ok(label + ': no scene longer than 8 s', P.scenes.every(s => s.end - s.start <= 8.0001 || !s.words.length), P.scenes.map(s => (s.end - s.start).toFixed(1)).join(','));
  ok(label + ': total = last scene end', Math.abs(P.total - P.scenes[P.scenes.length - 1].end) < 1e-6);
  const cs = []; P.scenes.forEach(s => cs.push(...S.cues(s.words, P.lang, measure, 860)));
  ok(label + ': captions <= 2 lines, each fits', cs.every(c => c.lines.length <= 2 && c.lines.every(l => l.length === 1 || measure(l.map(w => w.w).join(' ')) <= 860)));
  const nw = P.scenes.reduce((a, s) => a + s.words.length, 0), nc = cs.reduce((a, c) => a + c.lines.reduce((b, l) => b + l.length, 0), 0);
  ok(label + ': every word captioned once', nw === nc, nw + ' vs ' + nc);
  const srt = S.srt(cs, P.lang);
  ok(label + ': SRT numbering + arrows', (srt.match(/ --> /g) || []).length === cs.length && /^1\n\d\d:\d\d:\d\d,\d{3} --> /.test(srt));
  return cs;
}
const sv = meta('script-to-video-studio');
['en', 'vi'].forEach(l => {
  const P = S.plan(sv.ui[l].ex_script, { lang: l });
  invariants('example ' + l, P);
  ok('example ' + l + ': has chart, code and stat', ['chart', 'code', 'stat'].every(t => P.blocks.some(b => b.vis && b.vis.type === t)));
  ok('example ' + l + ': every chart/stat has a source', P.blocks.every(b => !b.vis || b.vis.type === 'code' || b.vis.source));
  const tp = S.plan(sv.ui[l].tpl.split('{topic}').join('AI agents'), { lang: l });
  invariants('template ' + l, tp);
});
const long = Array.from({ length: 40 }, (_, i) => 'Sentence number ' + i + ' explains one idea about tokens, context windows and prompt caching in plain words.').join(' ');
invariants('stress 40 sentences', S.plan(long, { lang: 'en' }));
invariants('single long sentence', S.plan(Array.from({ length: 80 }, (_, i) => 'word' + i).join(' ') + '.', { lang: 'en' }));
invariants('ja (no spaces)', S.plan('これはテストです。コンテキストウィンドウはとても大きいです。トークンの数を数えましょう。', { lang: 'ja' }));
invariants('speed 1.3', S.plan(sv.ui.en.ex_script, { lang: 'en', speed: 1.3 }));

/* timing: speed and audio fitting */
const p1 = S.plan(sv.ui.en.ex_script, { lang: 'en' }), p2 = S.plan(sv.ui.en.ex_script, { lang: 'en', speed: 1.25 });
ok('faster speed -> shorter video', p2.total < p1.total);
const pa = S.plan(sv.ui.en.ex_script, { lang: 'en', audioDur: 50 });
near('fit to audio: speech ends at audio end', pa.speech, 50, 1e-6);
near('fit to audio: total = audio + tail', pa.total, 50.8, 1e-6);
invariants('fit to audio 50 s', pa);
const nsc = p1.scenes.length, meas = p1.scenes.map(() => 3);
const pm = S.plan(sv.ui.en.ex_script, { lang: 'en', measured: meas });
near('measured scene durations', pm.scenes[1].end - pm.scenes[1].start, 3, 1e-6);
ok('measured ignored when scene count differs', S.plan(sv.ui.en.ex_script, { lang: 'en', measured: [1, 2] }).scenes[1].end - S.plan(sv.ui.en.ex_script, { lang: 'en', measured: [1, 2] }).scenes[1].start !== 2 || nsc === 2);

/* fmtT + SRT format */
ok('fmtT ms', S.fmtT(3723.4567, 1) === '01:02:03,457');
ok('fmtT rounding to 1000 ms', S.fmtT(1.9996, 1) === '00:00:02,000');

/* icons + checks + AI JSON */
ok('icon keyword en', S.pickIcon('How much does it cost?', 0) === 'dollar-sign');
ok('icon keyword vi', S.pickIcon('Bảo mật dữ liệu', 0) === 'database' || S.pickIcon('Bảo mật dữ liệu', 0) === 'lock');
ok('all keyword icons exist', ['bot', 'brain', 'code', 'dollar-sign', 'chart-column', 'layers', 'sparkles', 'lightbulb', 'rocket', 'scale'].every(k => S.IC[k]));
const chk = S.checks(S.plan('[chart: A=1 | u | ]\nNo source here.', { lang: 'en' }), {});
ok('check flags chart without source', chk.some(c => c[1] === 'c_src' && c[0] === 'warn'));
const js = '```json\n{"title":"T","scenes":[{"chapter":"Intro","text":"Hi.","visual":{"type":"stat","value":"42%","label":"x","source":"s.org"}},{"text":"Bye.","visual":{"type":"code","lang":"py","code":"print(1)"}},{"text":"Z.","visual":{"type":"icon","icon":"not-an-icon"}}]}\n```';
const mk = S.fromJSON(js);
ok('fromJSON: fenced JSON, chapter, stat, code', /# Intro/.test(mk) && /\[stat: 42% \| x \| s\.org\]/.test(mk) && /\[code: py\]\nprint\(1\)\n\[\/code\]/.test(mk));
ok('fromJSON: unknown icon dropped', !/not-an-icon/.test(mk));
ok('fromJSON round-trips through parse', S.parse(mk).length === 3);
ok('aiPrompt asks for sources and JSON', /source/i.test(S.aiPrompt('x', 'English', 60)) && /JSON only/.test(S.aiPrompt('x', 'English', 60)));

/* ---------- Muse data ---------- */
const MJ = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/muse-model-compare/muse.json'), 'utf8'));
ok('muse.json verified date', /^\d{4}-\d{2}-\d{2}$/.test(MJ.verified));
MJ.models.forEach(m => {
  ok('muse model ' + m.id + ' has source', /^https:\/\//.test(m.src));
  if (m.api) ok('muse model ' + m.id + ' has prices + price source', m.in > 0 && m.out > 0 && /^https:\/\/dev\.meta\.ai\//.test(m.psrc));
  if (m.open) ok('muse model ' + m.id + ' has licence + weights', m.lic && /^https:\/\//.test(m.lic_url) && /huggingface\.co\/meta-models\//.test(m.weights));
  ok('muse model ' + m.id + ' context', m.ctx > 0);
});
ok('Muse Video is listed as not released', MJ.family.some(f => f.k === 'video' && f.st === 'preview'));
ok('Muse Code is a product, not a priced model', MJ.family.some(f => f.k === 'code' && f.st === 'product') && !MJ.models.some(m => /code/.test(m.id)));
['muse-model-compare', 'muse-api-request-builder'].forEach(t => {
  const b = fs.readFileSync(path.join(ROOT, 'tools', t, 'body.html'), 'utf8'), m = b.match(/<script id="data-muse" type="application\/json">([\s\S]*?)<\/script>/);
  ok(t + ': embedded muse.json is current (run tools/muse-model-compare/embed.py)', m && JSON.stringify(JSON.parse(m[1].replace(/<\\\//g, '</'))) === JSON.stringify(MJ));
});
/* cost math shared with the other tools */
const contrib = MJ.models.find(m => m.id === 'muse-spark-1.3-contributor'), ember = MJ.models.find(m => m.id === 'muse-ember-1.0');
near('contributor: 3000 in + 500 out x 30000 req = $12', K.calc.cost(contrib, 3000, 500, 30000).total, 12, 1e-9);
near('ember long tier above 200K input', K.calc.cost(ember, 250000, 1000, 1).total, 250000 / 1e6 * 0.30 + 1000 / 1e6 * 1.50, 1e-12);
near('ember normal tier at 200K', K.calc.cost(ember, 200000, 1000, 1).total, 0.2 * 0.10 + 0.001 * 0.50, 1e-12);

/* ---------- request builder ---------- */
const base = { model: 'muse-spark-1.3', sys: 'Be brief.', usr: 'Hi', max: '1024', temp: '', effort: 'high', stream: false };
const rb = R.body(Object.assign({}, base, { proto: 'responses' }));
ok('responses: instructions/input/max_output_tokens/reasoning.effort', rb.instructions === 'Be brief.' && rb.input === 'Hi' && rb.max_output_tokens === 1024 && rb.reasoning.effort === 'high' && !('temperature' in rb));
const cb = R.body(Object.assign({}, base, { proto: 'chat' }));
ok('chat: developer message + max_completion_tokens + reasoning_effort', cb.messages[0].role === 'developer' && cb.max_completion_tokens === 1024 && cb.reasoning_effort === 'high' && !('max_tokens' in cb) && !('max_output_tokens' in cb));
const mb = R.body(Object.assign({}, base, { proto: 'messages', temp: '1.7' }));
ok('messages: required max_tokens, system string, adaptive thinking, clamped temperature', mb.max_tokens === 1024 && mb.system === 'Be brief.' && mb.thinking.type === 'adaptive' && mb.output_config.effort === 'high' && mb.temperature === 1);
ok('messages: max_tokens defaults when empty', R.body(Object.assign({}, base, { proto: 'messages', max: '' })).max_tokens === 1024);
ok('messages effort list has no max/minimal', R.EFF.messages.indexOf('max') < 0 && R.EFF.messages.indexOf('minimal') < 0);
const w = R.warns(Object.assign({}, base, { proto: 'responses', max: '8', model: 'muse-spark-1.3-contributor', effort: 'max' })).map(x => x[0]);
ok('warns: min 16, contributor data use, contributor max effort', ['w_min16', 'w_contrib', 'w_contrib_max'].every(k => w.indexOf(k) >= 0));
['responses', 'chat', 'messages'].forEach(p => {
  const o = Object.assign({}, base, { proto: p, sys: "It's \"quoted\"", stream: true });
  const curl = R.code(o, 'curl', 'https://api.meta.ai/v1');
  ok(p + ': curl URL + Bearer auth (no x-api-key)', curl.indexOf('https://api.meta.ai/v1' + R.PATH[p]) > 0 && /Authorization: Bearer \$MODEL_API_KEY/.test(curl) && !/x-api-key/.test(curl));
  const payload = curl.slice(curl.indexOf("-d '") + 4, -1).replace(/'\\''/g, "'");
  let parsed = null; try { parsed = JSON.parse(payload); } catch (e) {}
  ok(p + ': curl payload is valid JSON after shell unquoting', parsed && parsed.model === 'muse-spark-1.3');
  const py = R.code(o, 'py', 'https://api.meta.ai/v1');
  ok(p + ': python uses True, env key, stream', /True/.test(py) && !/\btrue\b/.test(py) && /os\.environ\['MODEL_API_KEY'\]/.test(py) && /iter_lines/.test(py));
  const nd = R.code(o, 'node', 'https://api.meta.ai/v1');
  ok(p + ': node uses process.env and streams', /process\.env\.MODEL_API_KEY/.test(nd) && /res\.body/.test(nd));
});

/* ---------- i18n: EN and VI have the same keys and placeholders ---------- */
['script-to-video-studio', 'muse-model-compare', 'muse-api-request-builder'].forEach(t => {
  const m = meta(t), PH = /\{[a-z0-9_]+\}/g;
  ok(t + ': ui keys en == vi', JSON.stringify(Object.keys(m.ui.en).sort()) === JSON.stringify(Object.keys(m.ui.vi).sort()));
  Object.keys(m.ui.en).forEach(k => ok(t + ': placeholders ' + k, JSON.stringify((m.ui.en[k].match(PH) || []).sort()) === JSON.stringify((m.ui.vi[k].match(PH) || []).sort())));
  ['en', 'vi'].forEach(l => { ok(t + ' ' + l + ': title <= 60', m.lang[l].title.length <= 60); ok(t + ' ' + l + ': desc <= 155', m.lang[l].desc.length <= 155, m.lang[l].desc.length); });
  const body = fs.readFileSync(path.join(ROOT, 'tools', t, 'body.html'), 'utf8'), used = (body.match(/\{\{(\w+)\}\}/g) || []).map(x => x.slice(2, -2));
  const common = JSON.parse(fs.readFileSync(path.join(ROOT, 'i18n/en.json'), 'utf8'));
  ok(t + ': every {{key}} in body.html has an EN string', used.every(k => k === 'h1' || k in m.ui.en || k in common), used.filter(k => k !== 'h1' && !(k in m.ui.en) && !(k in common)).join(','));
  const js = fs.readFileSync(path.join(ROOT, 'tools', t, 'tool.js'), 'utf8'), tk = [...js.matchAll(/\bT\('([a-z0-9_]+)'[,)]/g)].map(x => x[1]);
  ok(t + ': every T(key) in tool.js has an EN string', tk.every(k => k in m.ui.en || k in common), tk.filter(k => !(k in m.ui.en) && !(k in common)).join(','));
});

console.log((fail ? 'FAILED ' : 'ok ') + (n - fail) + '/' + n + ' checks');
process.exit(fail ? 1 : 0);
