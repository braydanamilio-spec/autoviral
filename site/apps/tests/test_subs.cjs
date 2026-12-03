#!/usr/bin/env node
/* Unit tests for the Subtitle Studio parser/writer (tools/subtitle-studio/tool.js). Run: node site/apps/tests/test_subs.cjs */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/subtitle-studio/tool.js'), 'utf8'), { module: mod, Math, String, Array, Object, isNaN, NaN });
const S = mod.exports.Subs;
let ok = 0, bad = 0;
function eq(a, b, name) { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FAIL', name, '\n  got ', JSON.stringify(a), '\n  want', JSON.stringify(b)); } }
const fx = (f) => fs.readFileSync(path.join(__dirname, 'fixtures', f), 'utf8');
const srt = fx('sample.srt'), c = S.parseSRT(srt);
eq(c.length, 3, 'srt cue count');
eq(c[0], { s: 1, e: 4.2, t: 'Xin chào, đây là phụ đề thử nghiệm.' }, 'srt first cue');
eq(S.toSRT(S.parseVTT(S.toVTT(c))), S.toSRT(c), 'srt -> vtt -> srt round trip');
eq(S.toSRT(S.parseASS(S.toASS(c))), S.toSRT(c), 'srt -> ass -> srt round trip');
eq(S.detect(S.toVTT(c)), 'vtt', 'detect vtt'); eq(S.detect(S.toASS(c)), 'ass', 'detect ass'); eq(S.detect(srt), 'srt', 'detect srt');
eq(S.ts(3725.5), '01:02:05,500', 'srt timestamp'); eq(S.ts(3725.5, 'vtt'), '01:02:05.500', 'vtt timestamp'); eq(S.ts(3725.5, 'ass'), '1:02:05.50', 'ass timestamp');
eq(S.sec('00:01.250'), 1.25, 'short vtt time'); eq(S.sec('1:02:05.5'), 3725.5, 'ass time');
eq(S.parseVTT('WEBVTT\n\nNOTE skip me\n\nid1\n00:00:01.000 --> 00:00:02.000 align:start\n<v Bob>Hi <00:00:01.500>there</v>\n').map(x => x.t), ['Hi there'], 'vtt id, settings, voice + timestamp tags');
eq(S.shift(c, 2, 1)[0].s, 3, 'shift +2 s'); eq(S.shift(c, -5, 1)[0].s, 0, 'shift clamps at 0');
eq(Math.round(S.shift(c, 0, 25 / 23.976)[2].e * 1000), Math.round(c[2].e * 25 / 23.976 * 1000), 'stretch fps');
const long = S.split(c, 42, 2);
eq(long.every(x => x.t.split('\n').length <= 2 && x.t.split('\n').every(l => l.length <= 42)), true, 'split: <= 2 lines x 42');
eq(long.length > c.length, true, 'split: long cue became several');
eq(long[long.length - 1].e, c[c.length - 1].e, 'split keeps end time');
const k = S.toASS(c, { karaoke: true });
eq(/\{\\kf\d+\}/.test(k), true, 'karaoke tags present');
const back = S.parseASS(k);
eq(back[0].w.map(w => w.t), c[0].t.split(/\s+/), 'karaoke words parse back');
eq(Math.abs(back[0].w[back[0].w.length - 1].e - c[0].e) < 0.05, true, 'karaoke durations add up to the cue');
const words = [{ s: 0, e: .4, t: ' Hello' }, { s: .45, e: .9, t: ' world.' }, { s: 2.5, e: 3, t: ' New' }, { s: 3.05, e: 3.5, t: ' sentence' }];
const w = S.fromWords(words);
eq(w.map(x => x.t), ['Hello world.', 'New sentence'], 'words -> cues (punctuation + pause)');
eq([w[0].s, w[0].e, w[1].s], [0, .9, 2.5], 'words -> cue times');
eq(S.parse(S.toASS(c), null).length, 3, 'auto-detect parse');
console.log((bad ? 'FAIL ' : 'ok ') + ok + '/' + (ok + bad) + ' checks'); process.exit(bad ? 1 : 0);
