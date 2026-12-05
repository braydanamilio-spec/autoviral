#!/usr/bin/env node
/* Unit tests for the pure part of tools/screen-recorder/tool.js. Run: node site/apps/tests/test_screen-recorder.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/screen-recorder/tool.js'), 'utf8'), { module: mod });
const R = mod.exports.ScreenRec;
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
eq(R.pickMime('video', () => true, true), 'video/webm;codecs=vp9,opus', 'best video type');
eq(R.pickMime('video', () => true, false), 'video/webm;codecs=vp9', 'no audio codec without audio');
eq(R.pickMime('video', (m) => m.startsWith('video/mp4'), true), 'video/mp4;codecs=avc1.42E01E,mp4a.40.2', 'mp4 only');
eq(R.pickMime('video', (m) => m.startsWith('video/mp4'), false), 'video/mp4;codecs=avc1.42E01E', 'mp4 without audio');
eq(R.pickMime('audio', (m) => m === 'audio/mp4', true), 'audio/mp4', 'audio mp4');
eq(R.pickMime('audio', () => false), '', 'browser default');
eq([R.ext('video/webm;codecs=vp9', 'video'), R.ext('video/mp4', 'video'), R.ext('audio/mp4', 'audio'), R.ext('audio/ogg;codecs=opus', 'audio'), R.ext('', 'video')], ['webm', 'mp4', 'm4a', 'ogg', 'webm'], 'extensions');
eq([R.time(0), R.time(65999), R.time(3601000)], ['00:00', '01:05', '1:00:01'], 'timer');
eq(R.size(3840, 2160, 1920), { w: 1920, h: 1080 }, 'downscale');
eq(R.size(1365, 767, 1920), { w: 1366, h: 768 }, 'even sizes');
eq(R.size(0, 0), { w: 1280, h: 720 }, 'unknown size');
eq(R.contain(800, 800, 1600, 900), { x: 350, y: 0, w: 900, h: 900 }, 'letterbox');
const br = R.pip(1000, 500, 640, 480, 'br', 20, 'circle');
eq([br.x, br.y, br.w, br.h], [785, 285, 200, 200], 'bottom right circle');
eq([br.sx, br.sy, br.sw, br.sh], [80, 0, 480, 480], 'square centre crop');
const tl = R.pip(1000, 500, 640, 480, 'tl', 20, 'rect');
eq([tl.x, tl.y, tl.w, tl.h, tl.sw, tl.sh], [15, 15, 200, 150, 640, 480], 'top left rectangle keeps the camera shape');
const tall = R.pip(400, 200, 480, 640, 'tr', 50, 'rect');
eq(tall.y + tall.h <= 200 && tall.x + tall.w <= 400, true, 'portrait camera stays inside');
console.log(ok + ' passed, ' + bad + ' failed');
process.exit(bad ? 1 : 0);
