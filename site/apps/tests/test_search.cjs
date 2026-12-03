#!/usr/bin/env node
/* Unit tests for AppKit.search (palette + dashboard ranking). Run: node site/apps/tests/test_search.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const ctx = { console, Intl, URLSearchParams, setTimeout, clearTimeout, JSON, Math, Promise, String,
  location: { pathname: '/apps/', search: '', hash: '', href: 'https://example.test/apps/' }, history: { replaceState() {} },
  localStorage: { getItem: () => null, setItem() {} }, navigator: {},
  document: { documentElement: { lang: 'vi' }, getElementById: () => null, querySelector: () => null, querySelectorAll: () => [], addEventListener() {} } };
ctx.window = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'static', 'apps.js'), 'utf8'), ctx);
const S = ctx.AppKit.search;
const tools = [
  ['Đếm token AI & tính chi phí API', 'ai-token-counter', 'Dán văn bản, xem số token ước tính AI Token Counter & API Cost Calculator'],
  ['So sánh giá mô hình AI', 'ai-model-price-compare', 'Bảng giá Claude, GPT, Gemini AI Model Price Compare'],
  ['Kiểm tra cửa sổ ngữ cảnh', 'context-window-checker', 'Tài liệu có vừa không Context Window Checker'],
  ['Trình tạo prompt AI', 'prompt-builder', 'Vai trò, nhiệm vụ, định dạng Prompt Builder'],
].map(t => ({ id: t[1], p: S.prep(t[0], t[1], t[2]) }));
let n = 0, fail = 0;
function top(q, want) { n++; const r = tools.map(t => [t.id, S.score(t.p, q)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
  if (!r.length || r[0][0] !== want) { fail++; console.log('FAIL "' + q + '": got ' + JSON.stringify(r) + ' want ' + want); } }
function none(q) { n++; const r = tools.filter(t => S.score(t.p, q) > 0); if (r.length) { fail++; console.log('FAIL "' + q + '" should match nothing: ' + r.map(t => t.id)); } }
top('dem token', 'ai-token-counter');          // accents stripped
top('đếm', 'ai-token-counter');
top('tokne', 'ai-token-counter');              // swapped letters = 1 typo
top('so sanh gia', 'ai-model-price-compare');
top('preis', 'ai-model-price-compare');        // German synonym → English concept
top('cheapest', 'ai-model-price-compare');
top('ngu canh', 'context-window-checker');
top('promt', 'prompt-builder');                // typo + synonym
top('prompt builder', 'prompt-builder');
none('zzzz qqqq');
console.log(fail ? fail + ' / ' + n + ' FAILED' : 'ok ' + n + '/' + n + ' checks'); process.exit(fail ? 1 : 0);
