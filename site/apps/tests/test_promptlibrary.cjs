#!/usr/bin/env node
/* Unit tests for the store core in site/apps/tools/prompt-library/tool.js, plus a guard that its copy of the diff core equals prompt-diff's.
   Run: node site/apps/tests/test_promptlibrary.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const T = (t) => fs.readFileSync(path.join(__dirname, '..', 'tools', t, 'tool.js'), 'utf8');
const core = (s) => s.slice(s.indexOf('/*DIFFCORE*/'), s.indexOf('/*/DIFFCORE*/'));
assert.ok(core(T('prompt-diff')).length > 500, 'no core marker'); assert.strictEqual(core(T('prompt-library')), core(T('prompt-diff')), 'diff core copies differ: copy prompt-diff/tool.js DIFFCORE block into prompt-library');
const ctx = {}; vm.createContext(ctx); vm.runInContext(T('prompt-library'), ctx); const S = ctx.PromptStore, J = (x) => JSON.parse(JSON.stringify(x)); let n = 0;
const ok = (c, m) => { n++; assert.ok(c, m) };
let db = S.empty();
let r = S.save(db, null, { title: ' Report ', tags: 'A, b ,a;;C', text: 'v1 text' }, 100); ok(r.ok && r.n === 1 && db.items.length === 1);
const id = r.id; ok(JSON.stringify(J(db.items[0].tags)) === '["a","b","c"]', 'tags dedupe/lowercase');
r = S.save(db, id, { title: '', tags: 'x', text: 'v1 text' }, 200); ok(r.ok && !r.changed && r.n === 1 && db.items[0].updated === 200 && db.items[0].title === 'Report');
r = S.save(db, id, { title: '', tags: 'x', text: 'v2 text', note: 'n' }, 300); ok(r.changed && r.n === 2 && db.items[0].versions[1].note === 'n');
ok(S.save(db, null, { text: '   ' }, 1).error === 'empty'); ok(db.items.length === 1);
r = S.save(db, null, { text: 'First line\nsecond' }, 400); ok(db.items[0].title === 'First line', 'auto title');
ok(S.search(db, 'v2').length === 1 && S.search(db, 'REPORT x').length === 1 && S.search(db, 'nothing').length === 0);
ok(S.search(db, '', 'x').length === 1, 'tag filter'); ok(S.search(db, '')[0].id === db.items[0].id && db.items[0].updated === 400, 'newest first');
ok(S.allTags(db)[0] === 'x');
// versions are capped
for (let i = 0; i < 80; i++) S.save(db, id, { text: 'ver ' + i }, 1000 + i); ok(db.items.find((x) => x.id === id).versions.length === S.LIM.versions);
// export -> parse -> same; merge is idempotent
const txt = S.exportText(db), back = S.parse(txt); ok(back && back.items.length === 2);
const before = JSON.stringify(J(db)); const m1 = S.merge(db, S.parse(txt)); ok(m1.added === 0 && m1.versions === 0 && JSON.stringify(J(db)) === before, 'idempotent merge');
const other = S.empty(); S.merge(other, back); ok(other.items.length === 2);
// merge adds a changed version of a known id
const inc = S.parse(txt); inc.items.find((x) => x.id === id).versions.push({ t: 99999, text: 'brand new', note: '' }); const m2 = S.merge(db, inc); ok(m2.versions === 1 && m2.added === 0);
// hostile input
ok(S.parse('not json') === null && S.parse('{"items":1}') === null && S.parse(null) === null && S.parse('x'.repeat(S.LIM.file + 1)) === null);
const bad = S.parse(JSON.stringify({ items: [{ id: '../../x', title: '<img onerror=1>', tags: ['T'.repeat(100)], versions: [{ t: 'zz', text: 'ok\u0000' }, { text: 5 }, null], extra: 1 }, { versions: [] }, 3] }));
ok(bad.items.length === 1 && bad.items[0].id === 'x' && bad.items[0].versions.length === 1 && bad.items[0].versions[0].text === 'ok' && bad.items[0].tags[0].length === S.LIM.tag && !('extra' in bad.items[0]), JSON.stringify(bad));
ok(bad.items[0].title === '<img onerror=1>', 'text kept as text (the page uses textContent)');
// ids stay unique even when the file repeats them
const dup = S.parse(JSON.stringify({ items: [1, 2].map((i) => ({ id: 'same', title: 't' + i, versions: [{ t: i, text: 'a' + i }] })) })); ok(dup.items[0].id !== dup.items[1].id);
// remove, capacity
ok(S.remove(db, id) && !S.remove(db, id));
const full = S.empty(); for (let i = 0; i < S.LIM.prompts; i++) ok(S.save(full, null, { text: 'p' + i }, i).ok, 'fill'); ok(S.save(full, null, { text: 'one more' }, 1).error === 'full');
console.log('promptlibrary ok (' + n + ' checks)');
