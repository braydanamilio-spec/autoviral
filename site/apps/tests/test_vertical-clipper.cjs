#!/usr/bin/env node
/* Unit tests for the Vertical Clipper pure logic. Run: node site/apps/tests/test_vertical-clipper.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/vertical-clipper/tool.js'), 'utf8'), { module: mod, Intl });
const C = mod.exports.Clipper;
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
const near = (a, b, n) => eq(Math.abs(a - b) < 1e-6, true, n + ' (' + a + ' vs ' + b + ')');
eq(C.parse('﻿1\r\n00:00:01,000 --> 00:00:02,500\r\n<i>Hello</i>\r\nworld\r\n'), [{ s: 1, e: 2.5, t: 'Hello world' }], 'srt with BOM, CRLF, tags');
eq(C.parse('WEBVTT\n\nNOTE a --> b\n\nid\n00:01.000 --> 00:02.000 align:start\nHi &amp; bye'), [{ s: 1, e: 2, t: 'Hi & bye' }], 'vtt');
eq(C.parse('not subtitles'), [], 'garbage');
eq(C.parse('00:00:03,000 --> 00:00:02,000\nx'), [], 'end before start dropped');
const cues = [{ s: 0, e: 1.5, t: 'a b' }, { s: 2, e: 3, t: 'c' }];
eq(C.parse(C.srt(cues)), cues, 'srt round trip');
const w = C.timing({ s: 1, e: 4, t: 'a abcd' });
eq(w.map((x) => x.t), ['a', 'abcd'], 'words'); eq(w[0].s, 1, 'first starts with cue'); eq(w[1].e, 4, 'last ends with cue'); near(w[0].e, 1 + 3 * 2 / 7, 'length share');
eq(C.tokens('xin chào').map((x) => x.sp), [false, true], 'space flags');
eq(C.tokens('これは字幕です').map((x) => x.t).join(''), 'これは字幕です', 'unspaced text keeps every character');
eq(C.cueAt(cues, 10.5, 10, 0).cue.t, 'a b', 'time relative to clip start');
eq(C.cueAt(cues, 10.5, 10, 1), null, 'positive offset delays');
eq(C.cueAt(cues, 10.5, 10, -2).cue.t, 'c', 'negative offset advances');
eq(C.crop(1920, 1080, 9, 16, 1, 50, 50), { x: 656.25, y: 0, w: 607.5, h: 1080 }, 'centre crop');
eq(C.crop(1920, 1080, 9, 16, 1, 0, 0).x, 0, 'left'); near(C.crop(1920, 1080, 9, 16, 1, 100, 0).x, 1312.5, 'right');
eq(C.crop(1920, 1080, 9, 16, 2, 50, 100).y, 540, 'zoom 2 bottom');
eq(C.crop(500, 2000, 9, 16, 1, 50, 50).w, 500, 'very tall source');
eq(C.fit(1920, 1080, 1080, 1920), { x: 0, y: 656.25, w: 1080, h: 607.5 }, 'fit');
eq(C.range(-1, 99, 10), { s: 0, e: 10 }, 'range clamps'); eq(C.range(5, 5.1, 10), null, 'too short'); eq(C.range(NaN, 2, 10), null, 'nan');
eq(C.wrap(C.tokens('aa bb cc'), (s) => s.length, 5), [[0, 1], [2]], 'wrap');
eq(C.fmt(59.96), '1:00.0', 'time rounding');
eq(C.name('My Video.MP4', 2), 'my-video-clip2-9x16', 'file name');
console.log((bad ? 'FAIL ' : 'ok ') + ok + '/' + (ok + bad) + ' checks'); process.exit(bad ? 1 : 0);
