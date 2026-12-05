#!/usr/bin/env node
/* Unit tests for the pure part of tools/worksheet-maker/tool.js. Run: node site/apps/tests/test_worksheet-maker.cjs
   Writes real .docx files and reads them back with python3 (zipfile + XML parser) and, on macOS, textutil. */
'use strict';
const fs = require('fs'), os = require('os'), path = require('path'), vm = require('vm'), cp = require('child_process');
const dir = path.join(__dirname, '../tools/worksheet-maker');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(dir, 'tool.js'), 'utf8'), { module: mod, TextEncoder, Uint8Array, DataView });
const W = mod.exports.Worksheet;
let ok = 0, bad = 0;
function check(c, name, got) { if (c) ok++; else { bad++; console.log('FAIL', name, got === undefined ? '' : JSON.stringify(got)); } }
const eq = (a, b, name) => check(JSON.stringify(a) === JSON.stringify(b), name, a);

eq(Array.from(W.move([1, 2, 3], 0, 1)), [2, 1, 3], 'move down');
eq(Array.from(W.move([1, 2], 0, -1)), [1, 2], 'move past the start');
const d = W.dup([{ a: 1 }], 0); d[1].a = 2; eq(d.map((x) => x.a), [1, 2], 'duplicate is a copy');
eq(W.gaps('The [Sun] makes ［雲］.').answers.join('|'), 'Sun|雲', 'gaps');
eq(W.gaps('a [b] c').text, 'a __________ c', 'gap text');
eq(JSON.stringify(W.pairs('a = b = c\nd＝e\nf')), '[["a","b = c"],["d","e"],["f",""]]', 'pairs');
for (const list of [['a', 'b'], ['a', 'b', 'c'], ['1', '2', '3', '4', '5']]) {
  const o = Array.from(W.order(list));
  eq(o.slice().sort(), list.map((_, i) => i), 'order is a permutation');
  check(o.some((v, i) => v !== i), 'order differs', o);
  eq(o, Array.from(W.order(list)), 'order is stable');
}
eq(W.letter(0) + W.letter(25) + W.letter(26), 'AZAA', 'letters');
for (const x of [null, 5, [], {}, { v: 1 }, { v: 2, tool: 'worksheet-maker' }]) { let threw = false; try { W.normalize(x); } catch (e) { threw = true; } check(threw, 'rejects', x); }
const n = W.normalize({ v: 1, tool: 'worksheet-maker', title: 7, paper: 'a3', lesson: { steps: [{ min: '-4', text: {} }] }, blocks: [{ type: 'zzz', lines: 99 }, null], extra: 1 });
eq([n.title, n.paper, n.lesson.steps[0].min, n.lesson.steps[0].text, n.blocks[0].type, n.blocks[0].lines, n.blocks.length, 'extra' in n], ['7', 'a4', 0, '', 'short', 12, 2, false], 'normalize clamps');
check(W.isEmpty(W.blank()), 'blank is empty');
eq(W.fileName('a/b: "c"?', 'x'), 'a b c', 'file name'); eq(W.fileName(' .. ', 'x'), 'x', 'file name fallback');
eq(W.crc32(new TextEncoder().encode('123456789')).toString(16), 'cbf43926', 'crc32');

/* DOCX round trip with markup characters, every script family, a control character and a lone surrogate */
const nasty = 'A <b> & "q" \'s\' ]]> end';
const scripts = ['Tiếng Việt: nước bay hơi', 'مرحبا بالعالم', 'วัฏจักรของน้ำ', '水の循環と蒸発', '물의 순환', 'जल चक्र', 'Круговорот воды', 'Çalışma ğüşİ', '😀'];
const s = W.blank();
s.title = nasty; s.subject = scripts[0]; s.instructions = scripts.join('\n') + '\u0001\ud800\ttab'; s.key = 'page'; s.paper = 'letter';
s.lesson = { objectives: scripts[2] + '\n' + nasty, materials: '', steps: [{ min: 5, text: scripts[3] }, { min: 10, text: nasty }], assessment: scripts[5], homework: '' };
s.blocks = [W.block({ type: 'short', q: scripts[1], lines: 2, answer: 'ANS-SHORT' }), W.block({ type: 'mc', q: 'MC', options: 'x<1\ny&2', correct: 2 }), W.block({ type: 'tf', q: scripts[4], tf: 'false' }),
  W.block({ type: 'match', q: 'M', pairs: 'k1=v1\nk2=v2' }), W.block({ type: 'blank', q: 'Fill [SECRET] now' })];
const L = {}; for (const k of ['plan', 'sheet', 'subject', 'grade', 'teacher', 'date', 'name', 'objectives', 'materials', 'steps', 'time', 'min', 'activity', 'total', 'assessment', 'homework', 'key', 'true', 'false']) L[k] = 'L_' + k;
eq(W.total(s.lesson.steps), 15, 'total minutes');
const sheet = W.build(s, 'sheet', L), cut = sheet.findIndex((x) => x.brk);
check(cut > 0 && !JSON.stringify(sheet.slice(0, cut)).match(/ANS-SHORT|SECRET/), 'answers only after the page break');
const key = JSON.stringify(W.build(s, 'key', L));
check(/ANS-SHORT/.test(key) && /SECRET/.test(key) && /B\. y&2/.test(key) && /L_false/.test(key) && /1 → B,  2 → A/.test(key), 'key content', key);
s.key = ''; check(!W.build(s, 'sheet', L).some((x) => x.brk), 'no key page'); s.key = 'page';
const h = W.html(sheet, false);
check(!h.includes('<b>') && h.includes('&lt;b&gt;'), 'preview escapes');
eq(W.dirOf(Object.assign(W.blank(), { title: scripts[1] }), 'ltr'), 'rtl', 'rtl content');
eq(W.dirOf(Object.assign(W.blank(), { title: 'Water' }), 'rtl'), 'ltr', 'ltr content');
eq(W.dirOf(W.blank(), 'rtl'), 'rtl', 'page direction');

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ws-'));
const PY = `
import sys, zipfile, json, xml.etree.ElementTree as ET
z = zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
roots = {n: ET.fromstring(z.read(n)) for n in z.namelist()}
doc = roots['word/document.xml']
text = '\\n'.join(''.join((e.text or '') if e.tag == W+'t' else '\\t' if e.tag == W+'tab' else '\\n' if e.tag == W+'br' else '' for e in p.iter()) for p in doc.iter(W+'p'))
sz = doc.find('.//'+W+'pgSz')
print(json.dumps({'names': sorted(roots), 'text': text, 'w': sz.get(W+'w'), 'bidi': len(list(doc.iter(W+'bidi'))), 'bidiVisual': len(list(doc.iter(W+'bidiVisual'))), 'tables': len(list(doc.iter(W+'tbl')))}))
`;
function roundTrip(name, what, opts) {
  const file = path.join(tmp, name + '.docx');
  fs.writeFileSync(file, W.docx(W.build(s, what, L), opts));
  const r = JSON.parse(cp.execFileSync('python3', ['-I', '-c', PY, file]).toString());
  if (fs.existsSync('/usr/bin/textutil')) r.textutil = cp.execFileSync('/usr/bin/textutil', ['-convert', 'txt', '-stdout', file]).toString();
  return r;
}
for (const what of ['lesson', 'sheet', 'key']) {
  const r = roundTrip(what, what, { rtl: false, paper: s.paper, lang: 'en' });
  eq(r.names, ['[Content_Types].xml', '_rels/.rels', 'word/_rels/document.xml.rels', 'word/document.xml', 'word/styles.xml'], what + ' parts');
  eq([r.w, r.bidi], ['12240', 0], what + ' letter, ltr');
  const want = what === 'lesson' ? [nasty, scripts[2], scripts[3], scripts[5], 'L_total: 15'] : what === 'sheet' ? [nasty, ...scripts, 'x<1', 'y&2', 'ANS-SHORT'] : [nasty, 'ANS-SHORT', 'SECRET'];
  for (const w of want) {
    check(r.text.includes(w), what + ' text ' + w);
    if (r.textutil !== undefined) check(r.textutil.normalize('NFC').includes(w.normalize('NFC')), what + ' textutil ' + w, r.textutil.slice(0, 600));
  }
  check(!r.text.includes('\u0001'), what + ' control characters removed');
  if (what !== 'key') check(r.tables >= 1, what + ' table');
}
const rtl = roundTrip('rtl', 'sheet', { rtl: true, paper: 'a4', lang: 'ar' });
check(rtl.w === '11906' && rtl.bidi > 5 && rtl.bidiVisual === 1 && rtl.text.includes(scripts[1]), 'rtl A4', [rtl.w, rtl.bidi, rtl.bidiVisual]);
if (rtl.textutil !== undefined) check(rtl.textutil.includes(scripts[1]), 'rtl textutil');
console.log(fs.existsSync('/usr/bin/textutil') ? 'textutil checked' : 'textutil not available');
fs.rmSync(tmp, { recursive: true, force: true });

/* every language ships pairs and gaps that the parser understands */
const meta = JSON.parse(fs.readFileSync(path.join(dir, 'meta.json'), 'utf8'));
for (const l of ['en', 'vi']) {
  const u = meta.ui[l];
  eq(W.pairs(u.ex_pairs).filter((p) => p[1]).length, 3, l + ' pairs');
  eq(W.gaps(u.ex_blank).answers.length, 2, l + ' gaps');
}
const body = fs.readFileSync(path.join(dir, 'body.html'), 'utf8') + fs.readFileSync(path.join(dir, 'tool.js'), 'utf8');
check(!/\bAI\b/.test(body + JSON.stringify([meta.lang.en, meta.ui.en])), 'no AI wording');
console.log(ok + ' passed, ' + bad + ' failed');
process.exit(bad ? 1 : 0);
