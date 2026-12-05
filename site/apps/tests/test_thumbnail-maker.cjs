#!/usr/bin/env node
/* Unit tests for the Thumbnail Maker layout logic (tools/thumbnail-maker/tool.js). Run: node site/apps/tests/test_thumbnail-maker.cjs */
'use strict';
const fs = require('fs'), path = require('path');
const mod = { exports: {} };
new Function('module', fs.readFileSync(path.join(__dirname, '../tools/thumbnail-maker/tool.js'), 'utf8'))(mod);
const T = mod.exports.Thumb;
T.LIMIT = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/platform-limits.json'), 'utf8')).limits[0].target_bytes;
if (T.LIMIT !== 2000000) throw new Error('small-file target changed: ' + T.LIMIT);
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
const len = (s) => Array.from(s).length, seg = new Intl.Segmenter(undefined, { granularity: 'word' });
eq(T.wrap('one two three', 7, len).lines, ['one two', 'three'], 'wrap on spaces');
eq(T.wrap('a\nb', 9, len).lines, ['a', 'b'], 'explicit newline');
eq(T.wrap('Tie\u0302\u0301ng Vie\u0323\u0302t', 5, len).lines, ['Ti\u1EBFng', 'Vi\u1EC7t'], 'Vietnamese is composed (NFC)');
eq(T.wrap('日本語です。次', 3, len).lines.join(''), '日本語です。次', 'CJK keeps every character');
eq(T.wrap('日本語。', 3, len).lines, ['日本', '語。'], 'no line starts with a full stop');
const th = 'สวัสดีชาวโลก';
eq(T.wrap(th, 6, len, seg).lines.join(''), th, 'Thai with segmenter keeps text');
eq(T.wrap(th, 6, len, seg).lines.length > 1, true, 'Thai with segmenter wraps');
eq(T.tokens(th, null).map((k) => k.t).join(''), th, 'Thai fallback keeps text');
eq(T.tokens(th, null).some((k) => /^[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]/.test(k.t)), false, 'Thai fallback never splits off a mark');
eq(T.wrap('abcdefgh', 3, len, null, false), { lines: ['abcdefgh'], over: true }, 'long word is reported, not cut');
eq(T.wrap('abcdefgh', 3, len, null, true).lines, ['abc', 'def', 'gh'], 'long word cut only on request');
const m = (s, n) => len(s) * n * 0.5;
const f = T.fit('hello wide world', 300, 200, 100, 10, 1.25, m);
eq(f.fits && f.size > 10 && f.lines.length * f.size * 1.25 <= 200 && f.lines.every((l) => m(l, f.size) <= 300), true, 'fit stays inside the box');
eq(T.fit('x'.repeat(100), 100, 20, 50, 10, 1.25, m).fits, false, 'impossible fit is flagged');
eq(T.dir('123 مرحبا world'), 'rtl', 'Arabic first -> rtl'); eq(T.dir('Hi مرحبا'), 'ltr', 'Latin first -> ltr'); eq(T.dir('שלום'), 'rtl', 'Hebrew rtl');
eq(T.cover(100, 100, 200, 100, 1, 0.5, 0.5), { x: 0, y: -50, w: 200, h: 200 }, 'cover centre');
eq(T.cover(200, 100, 100, 100, 2, 1, 0), { x: -300, y: 0, w: 400, h: 200 }, 'cover zoom + position');
for (const mode of ['yt', 'short']) for (const p of ['left', 'band', 'centre', 'panel', 'number']) {
  const l = T.preset(p, mode).layers;
  eq(l.some((x) => x.role === 'title') && l.some((x) => x.role === 'sub') && l.every((x) => x.x - x.w / 2 >= -1e-9 && x.x + x.w / 2 <= 1 + 1e-9 && x.y - x.h / 2 >= -1e-9 && x.y + x.h / 2 <= 1 + 1e-9), true, 'preset inside canvas ' + p + ' ' + mode);
}
(async () => {
  const r = await T.under((q) => ({ size: q * 3e6 }), T.LIMIT);
  eq([r.q, r.blob.size < T.LIMIT], [0.64, true], 'highest quality under 2 MB');
  eq(await T.under(() => ({ size: 5e6 }), T.LIMIT), null, 'never under -> null');
  console.log((bad ? 'FAIL ' : 'ok ') + ok + '/' + (ok + bad) + ' checks'); process.exit(bad ? 1 : 0);
})();
