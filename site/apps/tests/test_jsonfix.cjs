#!/usr/bin/env node
/* Unit tests for the repair core in site/apps/tools/llm-json-fixer/tool.js.
   Run: node site/apps/tests/test_jsonfix.cjs   (exit 1 on failure; no dependencies) */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const dir = path.join(__dirname, '..', 'tools', 'llm-json-fixer');
const ctx = {}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(dir, 'tool.js'), 'utf8'), ctx);
const J = ctx.JsonFix;
let n = 0;
const codes = (r) => Array.from(r.fixes, (f) => f.code);
function fixed(src, want, ...need) {
  n++;
  const r = J.repair(src);
  assert.ok(r.ok, src + ' -> ' + JSON.stringify(r.error));
  assert.deepStrictEqual(JSON.parse(r.min), want, src);
  assert.deepStrictEqual(JSON.parse(r.pretty), want, src);
  for (const c of need) assert.ok(codes(r).includes(c), src + ' lacks ' + c + ': ' + codes(r));
  return r;
}
function bad(src, code, line, col) {
  n++;
  const r = J.repair(src);
  assert.strictEqual(r.ok, false, src + ' -> ' + r.min);
  assert.strictEqual(r.error.code, code, src);
  if (line) assert.deepStrictEqual([r.error.line, r.error.col], [line, col], src);
}

// valid JSON: same meaning, no fixes
for (const v of [{ a: [1, -2.5e-3, true, false, null, {}, []], 'k "q"': 'x\n\t\\ é 😀 // not a comment, True ```json', __proto: 1 }, [], 'just a string', 42, null]) {
  for (const src of [JSON.stringify(v), JSON.stringify(v, null, 4)]) assert.strictEqual(fixed(src, v).fixes.length, 0, src);
}
// number and string tokens are copied as written
const big = '{"id":9007199254740993,"d":0.1000000000000000000001,"e":1E400,"z":-0,"s":"\\u00e9\\/"}';
assert.strictEqual(J.repair(big).min, big);
assert.ok(J.repair('{id: 12345678901234567890,}').min.includes('12345678901234567890'));

fixed('Sure! Here it is:\n```json\n{"a":1}\n```\nHope that helps.', { a: 1 }, 'fence', 'prose');
fixed('The result [see below] is {"a":[1,2]} ok', { a: [1, 2] }, 'prose', 'after');
fixed('{"a":1,"b":[2,],}', { a: 1, b: [2] }, 'trailing');
fixed('{"a":1\n"b":["x" "y"] "c":[{}{}]}', { a: 1, b: ['x', 'y'], c: [{}, {}] }, 'missing_comma');
fixed("{'a': 'it\\'s \"x\"'}", { a: 'it\'s "x"' }, 'squote');
fixed('{a: 1, $b-c: 2}', { a: 1, '$b-c': 2 }, 'unquoted');
fixed('{// c\n"a":1, /* d */ "b":2 # e\n}', { a: 1, b: 2 }, 'comment');
fixed('[True, False, None]', [true, false, null], 'python');
fixed('[NaN, undefined, -Infinity]', [null, null, null], 'nonjson');
fixed('[+1, .5, 2.]', [1, 0.5, 2], 'number');
fixed('["a\nb", "C:\\path"]', ['a\nb', 'C:\\path'], 'control', 'escape');
// truncation
fixed('{"a":{"b":["one","tw', { a: { b: ['one', 'tw'] } }, 'cut_string', 'cut_array', 'cut_object');
fixed('```json\n{"a":1,"b":', { a: 1 }, 'cut_drop', 'fence');
fixed('{"a":1,"lon', { a: 1 }, 'cut_drop');
fixed('{"a":tru', { a: true }, 'cut_literal');
fixed('[1, 2.', [1, 2], 'number');
fixed('[1, 2e', [1, 2], 'cut_number');
fixed('[1, -', [1], 'cut_drop');
fixed('["x\\u00', ['x'], 'cut_string');
fixed('[123', [123], 'cut_check');
fixed('{"a":1,"a":2}', { a: 2 }, 'duplicate');

// refuses to guess, with positions
bad('{"a": hello}', 'word', 1, 7);
bad('{\n  "a": 1,\n  "b" 2\n}', 'colon', 3, 7);
bad('[1, 2}', 'mismatch', 1, 6);
bad('{"a":"say "hi" now"}', 'comma', 1, 12);
bad('[007]', 'word', 1, 2);
bad('Text:\n```\n{"a": oops}\n```', 'word', 3, 7);
bad('{"big": {"ok": 1}, "x": oops}', 'word');          // never returns just the inner object
bad('[1] then {"a": 1, "b": oops, "c": 3}', 'word');
bad('no json here', 'nojson');
bad('', 'nojson');
bad('['.repeat(J.DEPTH + 1), 'deep');
bad('"' + 'x'.repeat(J.MAX) + '"', 'big');

// every message key exists in both languages
const meta = JSON.parse(fs.readFileSync(path.join(dir, 'meta.json'), 'utf8'));
const src = fs.readFileSync(path.join(dir, 'tool.js'), 'utf8');
const fx = [...src.matchAll(/(?:fix\(|code:)'(\w+)'/g)].map((m) => m[1]);
const er = [...src.matchAll(/Fail\('(\w+)'|error:\{code:'(\w+)'/g)].map((m) => m[1] || m[2]);
const other = ['python', 'nonjson', 'cut_object', 'cut_array'];
for (const l of ['en', 'vi']) {
  for (const k of [...fx.filter((c) => !er.includes(c)), ...other]) assert.ok(meta.ui[l]['fx_' + k], l + ' fx_' + k);
  for (const k of er) assert.ok(meta.ui[l]['er_' + k], l + ' er_' + k);
}
console.log('test_jsonfix: ' + n + ' cases ok');
