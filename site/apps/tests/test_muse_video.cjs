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
  const ctx = { console, atob, Intl, URLSearchParams, setTimeout, clearTimeout, JSON, Math, Promise, Array,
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

/* ---------- studio wave A: Gemini TTS, audio, cost, QC ---------- */
{
  const b = S.ttsBody('Hello there.', 'gemini-3.8-flash-tts', 'Puck', 'warm');
  ok('tts body: model', b.model === 'gemini-3.8-flash-tts');
  ok('tts body: user_input text', b.input[0].type === 'user_input' && b.input[0].content[0].type === 'text' && b.input[0].content[0].text === 'Hello there.');
  ok('tts body: style annotation', b.input[0].content[0].annotations[0].type === 'speech_metadata' && b.input[0].content[0].annotations[0].style === 'warm');
  ok('tts body: raw pcm 24 kHz', b.response_format.type === 'audio' && b.response_format.mime_type === 'audio/l16' && b.response_format.sample_rate === 24000);
  ok('tts body: single-speaker array', Array.isArray(b.generation_config.speech_config) && b.generation_config.speech_config[0].voice === 'Puck');
  ok('tts body: no style -> no annotations', !S.ttsBody('x').input[0].content[0].annotations);
  ok('tts body: voices 30', S.VOICES.length === 30 && S.VOICES.indexOf('Kore') >= 0);
  ok('tts reply: last audio block', S.ttsAudio({ steps: [{ type: 'thought', content: [] }, { type: 'model_output', content: [{ type: 'audio', data: 'AAA' }, { type: 'audio', data: 'BBB' }] }] }) === 'BBB');
  ok('tts reply: none', S.ttsAudio({ steps: [] }) === null);
  const f0 = S.pcm16(new Uint8Array([0x00, 0x40, 0x00, 0x80, 0xff, 0x7f]));
  near('pcm16: 0.5', f0[0], 0.5); near('pcm16: -1', f0[1], -1); near('pcm16: max', f0[2], 32767 / 32768);
  const sr = 24000, sine = new Float32Array(sr).map((_, i) => 0.5 * Math.sin(2 * Math.PI * 220 * i / sr));
  const back = S.pcm16(new Uint8Array(S.wav(sine)));
  ok('wav: roundtrip length', back.length === sine.length, back.length);
  near('wav: roundtrip sample', back[1234], sine[1234], 1e-4);
  near('pcm16: base64 path', S.pcm16(S.b64bytes(Buffer.from(new Uint8Array([0, 0x40])).toString('base64')))[0], 0.5);
  const L0 = S.level(sine);
  near('level: sine rms -9.03 dBFS', L0.rms, -9.03, 0.05); near('level: sine peak -6.02 dBFS', L0.peak, -6.02, 0.05);
  const nz = S.normalize(sine), L1 = S.level(nz);
  ok('normalize: rms -16 or peak capped at -1', Math.abs(L1.rms + 16) < 0.1 || L1.peak <= -0.99, JSON.stringify(L1));
  ok('normalize: peak never above -1 dBFS', L1.peak <= -0.99, L1.peak);
  const padded = new Float32Array(sr * 2); padded.set(sine.subarray(0, sr / 2), sr / 2);
  const tr = S.trimSil(padded, sr, 0.012, 0.06);
  ok('trimSil: silence trimmed to ~0.5 s + pads', Math.abs(tr.length / sr - 0.62) < 0.02, tr.length / sr);
  ok('trimSil: all silence -> empty', S.trimSil(new Float32Array(1000), sr).length === 0);
  const clips = [new Float32Array(sr * 2).fill(0.1), new Float32Array(sr * 3).fill(0.1)], mx = S.mixClips(clips, 0.12, sr);
  near('mix: measured = clip + gap', mx.measured[0], 2.12, 1e-6); near('mix: measured 2', mx.measured[1], 3.12, 1e-6);
  near('mix: speech end', mx.speech, S.LEAD + 5.24, 1e-6);
  ok('mix: clip 2 starts after clip 1 + gap', mx.f[Math.round((S.LEAD + 2.12) * sr) + 10] > 0 && mx.f[Math.round((S.LEAD + 2.05) * sr)] === 0);
  ok('mix: total = speech + TAIL', Math.abs(mx.f.length / sr - (mx.speech + S.TAIL)) < 0.001);
  /* measured TTS lengths drive the plan exactly (no global rescale) */
  const script = 'First scene says one thing. It adds a second sentence.\n\nSecond scene with more words in it.\n\nThird and last scene.';
  const base = S.plan(script, { lang: 'en' }), meas = base.scenes.map((s, i) => 1.5 + i), sum = meas.reduce((a, b) => a + b, 0);
  const P2 = S.plan(script, { lang: 'en', measured: meas, audioDur: S.LEAD + sum + 0.1 });
  let acc = S.LEAD, okStarts = true;
  P2.scenes.forEach((s, i) => { if (Math.abs(s.start - acc) > 1e-6) okStarts = false; acc += meas[i]; });
  ok('plan: measured TTS scene starts are cumulative', okStarts && P2.scenes.length === meas.length);
  near('plan: speech ends at the measured sum (+0.1 s tail pad)', P2.speech, S.LEAD + sum + 0.1, 1e-6);
  /* cost (prices verified 2026-12-03; doubled from 2027-01-01) */
  near('cost: tts 2026', S.ttsCost(400, 40, 'gemini-3.8-flash-tts', '2026-12-03'), (140 * 0.5 + 1000 * 9) / 1e6, 1e-12);
  near('cost: tts 2027', S.ttsCost(400, 40, 'gemini-3.8-flash-tts', '2027-01-01'), (140 * 1 + 1000 * 18) / 1e6, 1e-12);
  near('cost: lite 2026', S.ttsCost(0, 10, 'gemini-3.8-flash-lite-tts', '2026-12-31'), (40 * 0.5 + 250 * 6) / 1e6, 1e-12);
  near('cost: script gen', S.genCost('gemini-3.8-flash', '2026-12-03'), (1200 * 0.75 + 2500 * 3.75) / 1e6, 1e-12);
  ok('cost: unknown model -> null', S.ttsCost(1, 1, 'nope') === null);
  ok('cost: price source recorded', /aistudio\.google\.com\/docs\/pricing/.test(S.PRICE.src) && S.PRICE.verified === '2026-12-03');
  ok('contrast: white/black 21', Math.abs(S.contrast('#ffffff', '#000000') - 21) < 0.01);
  ok('contrast: faintest caption >= 4.5', S.capContrast() >= 4.5, S.capContrast());
  /* QC score */
  const PX = S.plan(JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/script-to-video-studio/meta.json'), 'utf8')).ui.en.ex_script, { lang: 'en' });
  const q0 = S.qc(PX, { timing: 'estimated', voice: false });
  ok('qc: no voice -> fix listed', q0.rows.some(r => r.key === 'q_novoice' && r.got === 0));
  ok('qc: estimated sync -> partial', q0.rows.some(r => r.key === 'q_sync_e' && r.got < r.w));
  ok('qc: score below 90 without voice', q0.score < 90, q0.score);
  const q1 = S.qc(PX, { timing: 'measured', voice: true, loud: { rms: -16, peak: -1.5 } });
  ok('qc: full marks with measured AI voice', q1.score === 100, q1.score + ' ' + JSON.stringify(q1.rows.filter(r => r.got < r.w)));
  const q2 = S.qc(PX, { timing: 'fit', voice: true, loud: { rms: -30, peak: -10 } });
  ok('qc: quiet upload flagged', q2.rows.some(r => r.key === 'q_loud_bad' && r.got === 0) && q2.score < q1.score);
  ok('qc: weights sum without loudness', S.qc(PX, {}).rows.reduce((a, r) => a + r.w, 0) === 90);
}

/* ---- wave A2: auto charts, [source:], ElevenLabs timestamps, word-level karaoke ---- */
{
  ok('locNum: vi decimal comma', S.locNum('2,5', 'vi') === 2.5);
  ok('locNum: vi thousands dot', S.locNum('1.000', 'vi') === 1000);
  ok('locNum: en thousands comma', S.locNum('1,200', 'en') === 1200);
  ok('locNum: en decimal', S.locNum('3.75', 'en') === 3.75);
  const c = S.autoVis('Claude scores 72%, GPT scores 68% and Gemini scores 70%.', 'en');
  ok('autoVis: chart from 3 percentages', c && c.type === 'chart' && c.items.length === 3 && c.auto === 1, JSON.stringify(c));
  ok('autoVis: labels are the words before', c && c.items[0].label === 'Claude scores' && c.items[1].raw === '68%');
  ok('autoVis: no invented source', c && c.source === '');
  const s1 = S.autoVis('Costs fell by 40% this year.', 'en');
  ok('autoVis: single % -> stat', s1 && s1.type === 'stat' && s1.value === '40%');
  ok('autoVis: plain numbers ignored', S.autoVis('There are 3 steps and 2 tips in 2026.', 'en') === null);
  ok('autoVis: model names ignored', S.autoVis('Claude 5.5 and GPT 6 launched.', 'en') === null);
  const v = S.autoVis('Gói A giá $2,5, gói B giá $4.', 'vi');
  ok('autoVis: vi currency chart', v && v.type === 'chart' && v.items[0].value === 2.5 && v.items[1].value === 4, JSON.stringify(v));
  const P1 = S.plan('Claude scores 72%, GPT scores 68%.\n[source: https://example.org/bench]', { lang: 'en' });
  ok('plan: auto chart with [source:]', P1.blocks[0].vis && P1.blocks[0].vis.type === 'chart' && P1.blocks[0].vis.source === 'https://example.org/bench');
  const P2 = S.plan('Claude scores 72%, GPT scores 68%.', { lang: 'en', autoVis: false });
  ok('plan: auto charts can be turned off', !P2.blocks[0].vis);
  ok('plan: [source:] line is not spoken', P1.scenes.every(s => s.words.every(w => !/source/.test(w.w))));
  ok('qc: unsourced auto chart is flagged', S.qc(S.plan('A is 10%, B is 20%.', { lang: 'en' }), {}).rows.some(r => r.key === 'q_nosrc'));
  /* ElevenLabs request + alignment */
  ok('elPath: with-timestamps, pcm 24 kHz', S.elPath('abc') === '/v1/text-to-speech/abc/with-timestamps?output_format=pcm_24000');
  const eb = S.elBody('Xin chào', 'eleven_flash_v2_5', 'vi');
  ok('elBody: text, model, language', eb.text === 'Xin chào' && eb.model_id === 'eleven_flash_v2_5' && eb.language_code === 'vi');
  ok('elCost: flash $0.04 per 1K chars', Math.abs(S.elCost(1000, 'eleven_flash_v2_5') - 0.04) < 1e-9 && Math.abs(S.elCost(500, 'eleven_v3') - 0.04) < 1e-9);
  ok('isEL', S.isEL('eleven_v3') && !S.isEL('gemini-3.8-flash-tts'));
  const ws = ['Hello', 'big', 'world.'], txt = ws.join(' ');
  const al = { characters: txt.split(''), character_start_times_seconds: txt.split('').map((_, i) => i * 0.1), character_end_times_seconds: txt.split('').map((_, i) => i * 0.1 + 0.1) };
  const sp = S.wordSpans(ws, ' ', al);
  ok('wordSpans: one span per word', sp && sp.length === 3);
  ok('wordSpans: exact char starts/ends', sp && Math.abs(sp[1][0] - 0.6) < 1e-9 && Math.abs(sp[1][1] - 0.9) < 1e-9 && Math.abs(sp[2][1] - 1.6) < 1e-9, JSON.stringify(sp));
  const sp2 = S.wordSpans(ws, ' ', { characters: (txt + '  ').split(''), character_start_times_seconds: (txt + '  ').split('').map((_, i) => i * 0.1), character_end_times_seconds: (txt + '  ').split('').map((_, i) => i * 0.1 + 0.1) });
  ok('wordSpans: mismatched alignment maps proportionally', sp2 && sp2.length === 3 && sp2[0][0] === 0 && sp2[2][1] > sp2[1][1]);
  ok('wordSpans: no alignment -> null', S.wordSpans(ws, ' ', null) === null);
  const f = new Float32Array(24000); f.fill(0.3, 12000);
  ok('trimHead: seconds trimmed before speech (with pad)', Math.abs(S.trimHead(f, 24000) - 0.44) < 0.001);
  /* word-level timing in the plan */
  const src = 'Hello big world.';
  const p0 = S.plan(src, { lang: 'en' });
  const P3 = S.plan(src, { lang: 'en', measured: [2], wordTimes: [[[0.1, 0.4], [0.5, 0.7], [0.9, 1.5]]] });
  ok('plan: word times placed from the timestamps', Math.abs(P3.scenes[0].words[1].t0 - (S.LEAD + 0.5)) < 1e-9 && Math.abs(P3.scenes[0].words[2].t1 - (S.LEAD + 1.5)) < 1e-9, JSON.stringify(P3.scenes[0].words.map(w => [w.t0, w.t1])));
  const P4 = S.plan(src, { lang: 'en', measured: [2], wordTimes: [[[0.1, 0.4]]] });
  ok('plan: wrong word count falls back to scaling', P4.scenes[0].words.length === p0.scenes[0].words.length && Math.abs(P4.scenes[0].words[0].t0 - S.LEAD) < 1e-9);
  const q = S.qc(P3, { timing: 'words', voice: true });
  ok('qc: word timestamps score full sync', q.rows.some(r => r.key === 'q_sync_w' && r.got === 15));
}

console.log((fail ? 'FAILED ' : 'ok ') + (n - fail) + '/' + n + ' checks');
process.exit(fail ? 1 : 0);
