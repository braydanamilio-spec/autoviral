import { readFile, writeFile } from 'node:fs/promises';
import { genIdeas, genScript, localize, save } from './pipeline.js';
import { voiceAll } from './tts.js';
import { uploadShort } from './publish/youtube.js';
import { uploadReel } from './publish/facebook.js';
import type { Script } from './types.js';

const cfg = JSON.parse(await readFile(new URL('../config/channels.json', import.meta.url), 'utf8'));
const [cmd, arg] = process.argv.slice(2);

if (cmd === 'ideas') {
  const ideas = await genIdeas(10);
  await writeFile('out/ideas.json', JSON.stringify(ideas, null, 2));
  console.log(`${ideas.length} ideas → out/ideas.json`);
}

if (cmd === 'make') {            // make <ideaIndex>: script → localize all → voice
  const ideas = JSON.parse(await readFile('out/ideas.json', 'utf8'));
  const master = await genScript(ideas[Number(arg ?? 0)]);
  for (const ch of cfg.channels) {
    const s = await localize(master, ch.lang);
    await save(s);
    const voice = process.env[ch.voiceEnv];
    if (voice) await voiceAll(s, voice, `out/audio/${s.id}.${s.lang}`);
    else console.warn(`skip TTS ${ch.id}: ${ch.voiceEnv} not set`);
  }
  // TODO T4: render with Remotion → out/<id>.<lang>.mp4
}

if (cmd === 'publish') {         // publish <id>: only after human review on dashboard
  for (const ch of cfg.channels) {
    const s: Script = JSON.parse(await readFile(`out/${arg}.${ch.lang}.json`, 'utf8'));
    const mp4 = `out/${s.id}.${s.lang}.mp4`;
    const yt = ch.ytTokenEnv && process.env[ch.ytTokenEnv];
    if (yt) console.log(ch.id, 'YT', await uploadShort(mp4, s, yt, 'private'));
    const page = ch.fbPageEnv && process.env[ch.fbPageEnv];
    if (page) console.log(ch.id, 'FB', await uploadReel(mp4, s.description, page, process.env[ch.fbTokenEnv]!));
  }
}
