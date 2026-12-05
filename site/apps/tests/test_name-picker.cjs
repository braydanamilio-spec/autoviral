#!/usr/bin/env node
/* Unit tests for the pure part of tools/name-picker/tool.js. Run: node site/apps/tests/test_name-picker.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), { webcrypto } = require('crypto');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/name-picker/tool.js'), 'utf8'), { module: mod });
const N = mod.exports.NamePicker;
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
const rnd = (a) => webcrypto.getRandomValues(new Uint32Array(a.length)).forEach((v, i) => { a[i] = v; });
const seq = (values) => { let i = 0; return (a) => { a[0] = values[i++]; }; };
const idx = (n) => Array.from({ length: n }, (_, i) => i);
const sorted = (a) => Array.from(a).sort((x, y) => x - y);

/* randomness: 2^32 % 3 = 1, so exactly the top value is rejected */
eq(N.randInt(3, seq([4294967295, 5])), 2, 'rejects the biased tail');
eq(N.randInt(3, seq([4294967294])), 2, 'last accepted value');
eq(N.randInt(1, rnd), 0, 'n = 1');
let threw = 0; for (const n of [0, -1, 1.5, NaN]) try { N.randInt(n, rnd); } catch (e) { threw++; }
eq(threw, 4, 'bad n');
const hits = [0, 0, 0, 0, 0, 0];
for (let i = 0; i < 6000; i++) { const p = N.shuffle(['a', 'b', 'c'], rnd).join(''); hits[['abc', 'acb', 'bac', 'bca', 'cab', 'cba'].indexOf(p)]++; }
eq(hits.every((h) => h > 800 && h < 1200), true, 'all 6 orders about equally often ' + hits);
const src = idx(50); eq(sorted(N.shuffle(src, rnd)), idx(50), 'permutation'); eq(src, idx(50), 'input untouched');
eq(new Set(N.pick(idx(10), 10, false, rnd)).size, 10, 'no repeats');
eq(N.pick(idx(3), 9, false, rnd).length, 3, 'never more than the pool');
eq(N.pick([7], 4, true, rnd), [7, 7, 7, 7], 'repeats');
eq(N.pick([], 2, true, rnd), [], 'empty pool');

/* group sizes and constraints */
eq(N.sizes(12, 'count', 3), [4, 4, 4], 'sizes by count');
eq(N.sizes(11, 'count', 3), [4, 4, 3], 'balanced');
eq(N.sizes(11, 'size', 4), [4, 4, 3], 'by largest size');
eq([N.sizes(2, 'count', 3), N.sizes(0, 'count', 1), N.sizes(5, 'size', 0)], [null, null, null], 'invalid');
function valid(r, n, sizes, edges, name) {
  eq(r.status, 'ok', name + ' status'); if (r.status !== 'ok') return;
  eq(sorted(r.groups.flatMap((g) => Array.from(g))), idx(n), name + ' everyone once');
  eq(sorted(r.groups.map((g) => g.length)), sorted(sizes), name + ' sizes');
  eq(edges.every(([a, b]) => !r.groups.some((g) => g.includes(a) && g.includes(b))), true, name + ' pairs apart');
}
for (let i = 0; i < 50; i++) { const e = [[0, 1], [2, 3], [0, 2]], s = N.sizes(12, 'count', 3); valid(N.group(12, s, e, rnd), 12, s, e, 'small ' + i); }
/* tight: 8 clusters of mutually exclusive people, 5 groups of 8: plain shuffles essentially never succeed */
const tight = []; for (let c = 0; c < 8; c++) for (let a = 0; a < 5; a++) for (let b = a + 1; b < 5; b++) tight.push([c * 5 + a, c * 5 + b]);
const ts = N.sizes(40, 'count', 5); valid(N.group(40, ts, tight, rnd), 40, ts, tight, 'search');
const tri = N.group(6, [3, 3], [[0, 1], [1, 2], [0, 2]], rnd);
eq([tri.status, sorted(tri.clique)], ['impossible', [0, 1, 2]], 'triangle into two groups');
eq(N.group(5, [3, 2], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], rnd).status, 'impossible', 'odd ring: proved by exhaustive search');
/* no clique problem, but one person cannot share with anyone while groups hold three */
eq(N.group(6, [3, 3], [1, 2, 3, 4, 5].map((i) => [0, i]), rnd).status, 'impossible', 'impossible because of sizes');
eq(N.group(5, [3, 2], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], rnd, 1).status, 'unknown', 'search limit is not called impossible');
const P = N.parsePairs('Ann | bob\nAnn; Zed\nAnn, Ann\nonly\nLee, Kim | Ann', ['Ann', 'Bob', 'Lee, Kim', 'Ann']);
eq([P.edges, P.unknown, P.bad], [[[0, 1], [3, 1], [2, 0], [2, 3]], ['Zed'], ['Ann, Ann', 'only']], 'pairs, duplicates, commas in names');
eq(N.seats(['a', 'b', 'c'], 2), [['a', 'b'], ['c', '']], 'seats');

/* import and export */
eq(N.names('\ufeff Ann \r\n\r\nBob\rCy\n'), ['Ann', 'Bob', 'Cy'], 'lines');
const rows = N.parseCsv('\ufeffname;class\r\n"Lee; Kim";1\r\n"say ""hi""\nthere";2\r\n\r\n');
eq(rows, [['name', 'class'], ['Lee; Kim', '1'], ['say "hi"\nthere', '2']], 'csv');
eq(N.column(rows, 0, true), ['Lee; Kim', 'say "hi" there'], 'column');
eq([N.looksHeader(['Name']), N.looksHeader(['Ann'])], [true, false], 'header guess');
for (const s of ['=1+1', '+1', '-1', '@x', '  =x', '\tx', '＝x']) eq(N.cell(s).slice(0, 2), '"\'', 'formula guard ' + JSON.stringify(s));
eq(N.cell('Ann "A"'), '"Ann ""A"""', 'quotes');
const h = { group: 'Group', name: 'Name', row: 'Row', seat: 'Seat', num: '#' };
const res = { type: 'groups', title: 'Groups', groups: [{ title: 'Group 1', names: ['=SUM(A1)', 'Lee, Kim'] }, { title: 'Group 2', names: ['Bob "B"'] }] };
eq(N.parseCsv(N.toCsv(N.table(res, h)), ','), [['Group', 'Name'], ['Group 1', "'=SUM(A1)"], ['Group 1', 'Lee, Kim'], ['Group 2', 'Bob "B"']], 'csv export parses back');
eq(N.toTxt(res), 'Groups\n\nGroup 1\n- =SUM(A1)\n- Lee, Kim\n\nGroup 2\n- Bob "B"\n', 'txt groups');
eq(N.names(N.toTxt({ type: 'order', title: 'T', items: ['a', 'b'] })), ['T', '1. a', '2. b'], 'txt order');
const seat = { type: 'seats', title: 'S', rows: [['a', 'b'], ['c', '']] };
eq(N.table(seat, h), [['Row', 'Seat', 'Name'], [1, 1, 'a'], [1, 2, 'b'], [2, 1, 'c']], 'seat table');
eq(N.toTxt(seat), 'S\n\n1: a | b\n2: c | —\n', 'txt seats');
console.log(ok + ' passed, ' + bad + ' failed');
process.exit(bad ? 1 : 0);
