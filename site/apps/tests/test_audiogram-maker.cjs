#!/usr/bin/env node
/* Unit tests for the Audiogram Maker pure logic. Run: node site/apps/tests/test_audiogram-maker.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/audiogram-maker/tool.js'), 'utf8'), { module: mod, Intl });
const G = mod.exports.Audiogram;
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
const yes = (c, n) => eq(!!c, true, n);
eq(G.parse('﻿1\r\n00:00:01,000 --> 00:00:02,500\r\n<i>Hello</i>\r\nworld\r\n'), [{ s: 1, e: 2.5, t: 'Hello world' }], 'srt');
eq(G.parse('WEBVTT\n\nNOTE a --> b\n\n00:01.000 --> 00:02.000 align:start\nHi &amp; bye'), [{ s: 1, e: 2, t: 'Hi & bye' }], 'vtt');
eq(G.parse('nothing'), [], 'garbage');
const cues = [{ s: 0, e: 1.5, t: 'a b' }, { s: 2, e: 3, t: 'c' }];
eq(G.parse(G.srt(cues)), cues, 'round trip');
const w = G.timing({ s: 1, e: 4, t: 'a abcd' });
eq([w[0].s, w[1].e], [1, 4], 'timing spans the cue'); yes(Math.abs(w[0].e - (1 + 6 / 7)) < 1e-9, 'share by length');
eq(G.cueAt(cues, 2.5, 0).cue.t, 'c', 'cue'); eq(G.cueAt(cues, .5, 1), null, 'offset delays'); eq(G.cueAt(cues, .5, -2).cue.t, 'c', 'offset advances');
eq(G.wrap(G.tokens('aa bb cc'), (s) => s.length, 5), [[0, 1], [2]], 'wrap');
eq(G.size('9:16', 720), { w: 720, h: 1280 }, '9:16'); eq(G.size('1:1', 1080), { w: 1080, h: 1080 }, '1:1'); eq(G.size('16:9', 1080), { w: 1920, h: 1080 }, '16:9');
eq(Array.from(G.mono([new Float32Array([1, 0]), new Float32Array([0, 1])])), [.5, .5], 'mono mix');
eq(G.peaks(new Float32Array([0, .25, -.5, .1]), 2), [.5, 1], 'peaks normalised');
eq(G.peaks(new Float32Array(4), 2), [0, 0], 'silence');
const rate = 22050, sine = new Float32Array(rate);
for (let i = 0; i < rate; i++) sine[i] = Math.sin(2 * Math.PI * 1000 * i / rate);
const b = Array.from(G.bands(sine, rate, .5, 40)), top = b.indexOf(Math.max(...b)), at = 60 * Math.pow(8000 / 60, top / 40);
yes(at > 800 && at < 1200, '1 kHz sine peaks near 1 kHz, got ' + at); yes(b[39] < .2, 'quiet far from the tone');
yes(Array.from(G.bands(new Float32Array(100), rate, 0, 8)).every((v) => v === 0), 'silence gives empty bars');
const wav = G.wav(new Float32Array([0, 1, -1, 2]), 8000), dv = new DataView(wav.buffer);
eq([wav.length, String.fromCharCode(...wav.slice(0, 4)), dv.getUint32(24, true), dv.getInt16(46, true), dv.getInt16(50, true)], [52, 'RIFF', 8000, 32767, 32767], 'wav header and clipping');
const demo = G.demo(8000, 4);
eq(demo.length, 32000, 'demo length'); yes(Math.max(...demo) > .1 && Math.max(...demo.map(Math.abs)) <= 1, 'demo audible, no clipping');
eq(G.name('My Talk.MP3', '9:16'), 'my-talk-audiogram-9x16', 'name');
eq([G.ink('#ffffff'), G.ink('#101a33')], ['#000000', '#ffffff'], 'contrast ink');
eq(G.fmt(59.96), '1:00.0', 'time');
console.log((bad ? 'FAIL ' : 'ok ') + ok + '/' + (ok + bad) + ' checks'); process.exit(bad ? 1 : 0);
