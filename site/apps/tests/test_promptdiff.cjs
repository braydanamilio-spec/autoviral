#!/usr/bin/env node
/* Unit tests for the diff core in site/apps/tools/prompt-diff/tool.js. Run: node site/apps/tests/test_promptdiff.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const ctx = {}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'tools', 'prompt-diff', 'tool.js'), 'utf8'), ctx);
const D = ctx.PromptDiff; let n = 0;
const rebuild = (ops, side) => ops.filter((o) => o.t === '=' || o.t === side).map((o) => o.s).join('');
function check(a, b, o) {
  n++; const r = D.diff(a, b, o); assert.ok(r.ok, 'diff failed');
  if (!(o && (o.ci || o.ws))) { assert.strictEqual(rebuild(r.ops, '-'), a, 'old side lost text'); assert.strictEqual(rebuild(r.ops, '+'), b, 'new side lost text') }
  return r;
}
let r = check('a b c', 'a b c'); assert.strictEqual(r.stat.changed, false); n++;
r = check('You are a bot. Be polite.', 'You are a helpful bot. Be polite.'); assert.strictEqual(JSON.stringify(r.ops.filter((o) => o.t !== '=').map((o) => o.t + o.s)), '["+helpful "]'); n++;
r = check('one two three', 'one three'); assert.strictEqual(r.stat.del, 1); assert.strictEqual(r.stat.add, 0); n++;
check('', 'new text'); check('old', ''); check('', '');
check('a\nb\nc\n', 'a\nx\nc\n', { mode: 'line' });
check('kitten', 'sitting', { mode: 'char' });
check('Tiếng Việt có dấu 😀 ok', 'Tiếng Việt không dấu 😀 ok');
check('x'.repeat(10) + ' ' + 'y', 'z ' + 'w'.repeat(10));            // nothing in common
r = D.diff('Hello World', 'hello   world', { ci: true, ws: true }); assert.strictEqual(r.stat.changed, false); n++;
r = D.diff('Hello', 'hello'); assert.strictEqual(r.stat.changed, true); n++;
// removal comes before addition inside a change
r = check('the cat sat', 'the dog sat'); const k = r.ops.map((o) => o.t).join(''); assert.ok(/-\+/.test(k), k); n++;
// large inputs stay fast and exact
const big1 = Array.from({ length: 8000 }, (_, i) => 'w' + (i % 97)).join(' '), big2 = big1.replace('w5 ', 'zz w5 ').replace('w80', 'q');
const t0 = Date.now(); check(big1, big2); assert.ok(Date.now() - t0 < 3000, 'too slow'); n++;
// too big is refused, not frozen
assert.strictEqual(D.diff('a'.repeat(D.MAX + 1), 'b').error, 'big'); n++;
// unified text
const u = D.unified(D.diff('a\nb\n', 'a\nc\n', { mode: 'line' }).ops, 'A', 'B'); assert.strictEqual(u, '--- A\n+++ B\n a\n-b\n+c\n'); n++;
// random round-trip fuzz
let seed = 7; const rnd = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
const words = ['a', 'b', 'c', 'dd', 'e', '\n', ' ', 'ff'];
for (let i = 0; i < 300; i++) { const mk = () => Array.from({ length: Math.floor(rnd() * 30) }, () => words[Math.floor(rnd() * words.length)]).join(' '); check(mk(), mk(), { mode: ['word', 'line', 'char'][i % 3] }) }
console.log('promptdiff ok (' + n + ' checks)');
