#!/usr/bin/env node
/* Unit tests for the pure part of tools/video-checker/tool.js. Run: node site/apps/tests/test_video-checker.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/video-checker/tool.js'), 'utf8'), { module: mod });
const V = mod.exports.VideoCheck;
let ok = 0, bad = 0;
function check(c, name, got) { if (c) ok++; else { bad++; console.log('FAIL', name, got === undefined ? '' : JSON.stringify(got)); } }
const near = (a, b, tol, name) => check(a !== null && Math.abs(a - b) <= tol, name, a);
const eq = (a, b, name) => check(JSON.stringify(a) === JSON.stringify(b), name, a);
const sine = (db, sec, f = 997) => Float32Array.from({ length: Math.round(48000 * sec) }, (_, i) => Math.pow(10, db / 20) * Math.sin(2 * Math.PI * f * i / 48000));
const join = (...a) => { const o = new Float32Array(a.reduce((s, x) => s + x.length, 0)); let p = 0; for (const x of a) { o.set(x, p); p += x.length; } return o; };
const quiet = (sec) => new Float32Array(48000 * sec);

// BS.1770: a 0 dBFS 997 Hz sine in one front channel reads -3.01 LKFS
near(V.meter([sine(0, 5)]).lufs, -3.01, 0.02, 'full scale mono');
near(V.meter([sine(0, 5), quiet(5)]).lufs, -3.01, 0.02, 'full scale left only');
near(V.meter([sine(0, 5), sine(0, 5)]).lufs, 0.0, 0.02, 'full scale stereo');
near(V.meter([sine(-23, 5), sine(-23, 5)]).lufs, -23.0, 0.02, '-23 dBFS stereo');
near(V.meter([sine(-20, 5)]).lufs, -23.01, 0.02, '-20 dBFS mono');
near(V.meter([sine(-20, 5)]).peak, -20, 0.01, 'sample peak');
// 5.1: LFE ignored, surrounds weighted 1.41
const z = quiet(5), s = sine(-20, 5);
eq(V.meter([z, z, z, s, z, z]).lufs, null, 'LFE excluded');
near(V.meter([z, z, z, z, s, z]).lufs, -23.01 + 10 * Math.log10(1.41), 0.02, 'surround weight');
// gates
near(V.meter([join(sine(-20, 10), quiet(10))]).lufs, -23.01, 0.1, 'absolute gate drops silence');
near(V.meter([join(sine(-20, 10), sine(-40, 10))]).lufs, -23.01, 0.1, 'relative gate drops quiet part');
eq(V.meter([quiet(2)]), { lufs: null, peak: null }, 'silence');
eq(V.meter([sine(-20, 0.3)]).lufs, null, 'shorter than one block');
eq(V.meter([sine(-80, 2)]).lufs, null, 'below absolute gate');
eq(V.meter([]), { lufs: null, peak: null }, 'no channels');

const px = (v, n = 1000) => new Uint8Array(n).fill(v);
check(V.isBlack(px(16)) && !V.isBlack(px(40)), 'black threshold');
check(V.same(px(100), px(100)) && !V.same(px(100), px(103)), 'same picture');
const moved = px(100, 14400); moved.fill(200, 0, 100);
check(!V.same(px(100, 14400), moved), 'small moving object is not frozen');
eq(Array.from(V.luma(new Uint8Array([255, 255, 255, 255, 0, 0, 0, 255]))), [255, 0], 'luma');
const smp = 'mmbbbmsssm'.split('').map((c, i) => ({ t: i * 0.5, black: c === 'b', same: c === 's' }));
const g = JSON.parse(JSON.stringify(V.segments(smp, 0.5, 5, 1)));
eq(g.black, [{ a: 1, b: 2.5 }], 'black segment');
eq(g.frozen, [{ a: 2.5, b: 4 }], 'frozen segment');
eq(JSON.parse(JSON.stringify(V.segments(smp, 0.5, 5, 2))), { black: [], frozen: [] }, 'minimum length');
const tail = [0, 1, 2].map((t) => ({ t, black: true, same: t > 0 }));
eq(JSON.parse(JSON.stringify(V.segments(tail, 1, 2.8, 1))), { black: [{ a: 0, b: 2.8 }], frozen: [] }, 'black to the end, not also frozen');
eq([V.step(60, 0.5), V.step(4800, 0.5)], [0.5, 2], 'long files sample less often');
eq([V.aspect(1920, 1080), V.aspect(1080, 1920), V.aspect(854, 480), V.aspect(1000, 500), V.aspect(0, 0)], ['16:9', '9:16', '16:9', '2:1', ''], 'aspect');
eq([V.time(0), V.time(65.44), V.time(59.99)], ['0:00.0', '1:05.4', '1:00.0'], 'time');
eq([V.guides('16').length, V.guides('9').length], [2, 1], 'guides');
console.log(ok + ' passed, ' + bad + ' failed');
process.exit(bad ? 1 : 0);
