#!/usr/bin/env node
/* Unit tests for the regex engine in site/apps/static/re-worker.js. Run: node site/apps/tests/test_regex.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const ctx = {}; vm.createContext(ctx); vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'static', 're-worker.js'), 'utf8'), ctx);
const R = ctx.RegexRun, J = (x) => JSON.parse(JSON.stringify(x)); let n = 0; const ok = (c, m) => { n++; assert.ok(c, m) };
let r = J(R.run('(\\d+)-(\\d+)', 'g', 'a 1-2 b 33-44', null)); ok(r.ok && r.matches.length === 2 && r.matches[1].i === 8 && r.matches[1].g[0] === '33' && r.matches[1].g[1] === '44');
r = J(R.run('a', '', 'aaa')); ok(r.matches.length === 1, 'no g: first match only');
r = J(R.run('A', 'gi', 'aA')); ok(r.matches.length === 2);
r = J(R.run('(?<y>\\d{4})-(?<m>\\d\\d)', 'g', '2026-12')); ok(r.matches[0].n.y === '2026' && r.matches[0].n.m === '12');
r = J(R.run('(a)|(b)', 'g', 'ab')); ok(r.matches[0].g[1] === null && r.matches[1].g[0] === null, 'unmatched groups are null');
r = J(R.run('', 'g', 'abc')); ok(r.matches.length === 4, 'empty pattern terminates: ' + r.matches.length);
r = J(R.run('x*', 'g', 'axb')); ok(r.matches.length >= 3, 'zero-length progress');
r = J(R.run('\\p{L}+', 'gu', 'Tiếng Việt 日本語')); ok(r.matches.length === 3);
r = J(R.run('(', 'g', 'x')); ok(r.error === 'syntax' && r.msg.length > 0 && !/^Invalid regular expression/.test(r.msg));
r = J(R.run('a', 'gq', 'a')); ok(r.ok, 'unknown flags are dropped');
r = J(R.run('(\\w+)@(\\w+)', 'g', 'me@home', '$2 at $1')); ok(r.replaced === 'home at me');
r = J(R.run('a', 'g', 'aaa', '')); ok(r.replaced === undefined, 'empty replacement field = no preview');
r = J(R.run('a', 'g', 'a', '$<nope>')); ok(r.ok);
r = J(R.run('a', 'g', 'a'.repeat(1500))); ok(r.matches.length === 1000 && r.more === true, 'match cap');
r = J(R.run('.', 'g', 'x'.repeat(R.MAXTEXT + 1))); ok(r.error === 'big');
r = J(R.run('a', 'y', 'aab')); ok(r.matches.length === 2, 'sticky');
r = J(R.run('(.)', 'g', 'a'.repeat(5000))); ok(r.matches.every((m) => m.s.length <= 200));
r = J(R.run('^b', 'gm', 'a\nb')); ok(r.matches.length === 1 && r.matches[0].i === 2);
console.log('regex ok (' + n + ' checks)');
