#!/usr/bin/env node
/* Unit tests for the chunking core in site/apps/tools/text-chunker/tool.js. Run: node site/apps/tests/test_chunker.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const ctx = {}; vm.createContext(ctx); vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'tools', 'text-chunker', 'tool.js'), 'utf8'), ctx);
const C = ctx.Chunker, J = (x) => JSON.parse(JSON.stringify(x)); let n = 0; const ok = (c, m) => { n++; assert.ok(c, m) };
const est = (s) => Math.ceil(s.length / 4);
const check = (text, o) => {
  const r = J(C.split(text, o, est)); ok(r.ok, 'split failed');
  r.chunks.forEach((c, i) => { ok(text.slice(c.start, c.end) === c.text, 'chunk is a slice'); ok(c.tokens <= r.size, 'chunk ' + i + ' over size: ' + c.tokens + ' > ' + r.size);
    if (i) ok(c.start >= r.chunks[i - 1].start, 'order'); });
  // everything is covered: union of [start,end) is the whole text (minus pure-whitespace edges)
  let at = 0; r.chunks.forEach((c) => { ok(c.start <= at || !text.slice(at, c.start).trim(), 'gap before chunk at ' + c.start); at = Math.max(at, c.end) });
  ok(!text.slice(at).trim(), 'tail not covered'); return r;
};
const para = (i) => ('Sentence one of paragraph ' + i + '. Sentence two is here! And a third one? ').repeat(3).trim();
const doc = Array.from({ length: 12 }, (_, i) => para(i)).join('\n\n');
let r = check(doc, { size: 100, overlap: 0 }); ok(r.chunks.length > 3);
// without overlap chunks do not share text
for (let i = 1; i < r.chunks.length; i++) ok(r.chunks[i].start >= r.chunks[i - 1].end, 'no overlap expected');
r = check(doc, { size: 100, overlap: 30 }); let shared = 0; for (let i = 1; i < r.chunks.length; i++) if (r.chunks[i].start < r.chunks[i - 1].end) shared++; ok(shared > 0, 'overlap produced shared text');
check(doc, { size: 100, overlap: 30, mode: 'sentence' }); check(doc, { size: 40, overlap: 10, mode: 'fixed' });
r = check('short text', { size: 500 }); ok(r.chunks.length === 1 && r.chunks[0].text === 'short text');
ok(J(C.split('   \n ', { size: 50 }, est)).chunks.length === 0, 'blank = no chunks');
check('x'.repeat(10000), { size: 50 });                                  // no spaces at all
check('日本語の文章です。'.repeat(200), { size: 50, overlap: 5 });         // CJK sentences
check('a b c d e f g h i j '.repeat(200), { size: 10, overlap: 5 });
check('Line one\nLine two\nLine three\n\n\n\nLast one.', { size: 12 });
// clamps
r = J(C.split('hello world', { size: 1, overlap: 999 }, est)); ok(r.size === 10 && r.overlap === 5);
r = J(C.split('hello', { size: 99999, overlap: -4 }, est)); ok(r.size === 8000 && r.overlap === 0);
ok(C.split('x'.repeat(C.MAXCHARS + 1), {}, est).error === 'big');
// progress and speed on a big text
const big = doc.repeat(400); const t0 = Date.now(); r = check(big, { size: 500, overlap: 50 }); ok(Date.now() - t0 < 4000, 'slow: ' + (Date.now() - t0)); ok(r.chunks.length > 50);
// exports
const jl = C.jsonl(r.chunks.slice(0, 2)).trim().split('\n').map((l) => JSON.parse(l)); ok(jl.length === 2 && jl[0].id === 1 && typeof jl[1].text === 'string');
ok(C.joined([{ text: 'a  \n' }, { text: 'b' }]) === 'a\n\n---\n\nb\n');
// fuzz
let seed = 3; const rnd = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff; const toks = ['word', 'a', '.', '! ', '\n', '\n\n', '  ', 'longerword', '。', 'x'.repeat(60)];
for (let i = 0; i < 200; i++) { const t = Array.from({ length: Math.floor(rnd() * 60) }, () => toks[Math.floor(rnd() * toks.length)]).join(' '); check(t, { size: 10 + Math.floor(rnd() * 60), overlap: Math.floor(rnd() * 20), mode: ['paragraph', 'sentence', 'fixed'][i % 3] }) }
console.log('chunker ok (' + n + ' checks)');
