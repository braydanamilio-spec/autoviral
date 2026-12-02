import 'dotenv/config';
import { writeFile, mkdir } from 'node:fs/promises';
import type { Script, Scene } from './types.js';

export function scenesOf(s: Script): Scene[] {
  return [s.hook, s.interrupt, ...s.steps.flatMap(x => x.scenes), s.midQuestion, s.recap, s.cliffhanger];
}

export async function tts(text: string, voiceId: string): Promise<Buffer> {
  const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}?output_format=mp3_44100_128`, {
    method: 'POST',
    headers: { 'xi-api-key': process.env.ELEVENLABS_API_KEY ?? '', 'content-type': 'application/json' },
    body: JSON.stringify({
      text,
      model_id: 'eleven_multilingual_v2',
      voice_settings: { stability: 0.4, similarity_boost: 0.8, style: 0.35, use_speaker_boost: true },
    }),
  });
  if (!r.ok) throw new Error(`ElevenLabs ${r.status}: ${await r.text()}`);
  return Buffer.from(await r.arrayBuffer());
}

/** One mp3 per scene → renderer uses each file's duration to time the scene. */
export async function voiceAll(s: Script, voiceId: string, dir: string) {
  await mkdir(dir, { recursive: true });
  const scenes = scenesOf(s);
  for (let i = 0; i < scenes.length; i++) {
    await writeFile(`${dir}/${String(i).padStart(3, '0')}.mp3`, await tts(scenes[i].narration, voiceId));
  }
  return scenes.length;
}
