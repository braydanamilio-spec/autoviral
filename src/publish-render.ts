import 'dotenv/config';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { uploadShort, type UploadOptions } from './publish/youtube.js';
import type { Script } from './types.js';

/**
 * Publish one rendered episode (render/<slug>.<lang>.json + out/<slug>.<lang>.mp4) to every channel that has a
 * YouTube refresh token. Default is PRIVATE (owner reviews in YouTube Studio / dashboard before going public).
 * Usage: npm run publish:yt -- tokens [private|unlisted] [publishAtISO]
 */
const ROOT = new URL('..', import.meta.url).pathname;
const rd = async (p: string) => JSON.parse(await readFile(ROOT + p, 'utf8'));

export async function publishEpisode(slug: string, privacy: 'private' | 'unlisted' = 'private', publishAt?: string) {
  const cfg = await rd('config/channels.json');
  const copy = await rd('brand/channels.copy.json');
  const results: Record<string, string> = {};
  for (const ch of cfg.channels as any[]) {
    const tokenEnv: string | undefined = ch.ytTokenEnv ?? `YT_REFRESH_TOKEN_${ch.id.toUpperCase().replace('-', '_')}`;
    const token = tokenEnv ? process.env[tokenEnv] : undefined;
    const mp4 = `${ROOT}out/${slug}.${ch.lang}.mp4`;
    const jsonPath = `render/${slug}.${ch.lang}.json`;
    if (!token || !existsSync(mp4) || !existsSync(ROOT + jsonPath)) { results[ch.id] = 'skipped (no token / video / script)'; continue; }
    const ep = await rd(jsonPath);
    const c = copy[ch.id] ?? {};
    const tags = String(c.keywords ?? '').split(',').map((s: string) => s.trim()).filter(Boolean).slice(0, 15);
    const disclosure: Record<string, string> = {
      'pt-BR': 'Narração gerada por IA, revisada por uma pessoa.', en: 'AI-generated narration, reviewed by a person.',
      de: 'KI-generierte Sprecherstimme, von einem Menschen geprüft.', fr: 'Voix générée par IA, relue par une personne.',
    };
    const script = {
      id: slug, lang: ch.lang, topic: slug, sources: [], title: ep.title,
      description: `${ep.title}\n\n${disclosure[ch.lang] ?? disclosure.en}\n\n${(c.bio ?? '')}`, tags,
    } as unknown as Script;
    const opts: UploadOptions = { privacy, ...(publishAt ? { publishAt } : {}), syntheticMedia: true };
    results[ch.id] = String(await uploadShort(mp4, script, token, opts));
  }
  return results;
}

if (process.argv[1]?.endsWith('publish-render.ts')) {
  const [slug = 'tokens', privacy = 'private', at] = process.argv.slice(2);
  publishEpisode(slug, privacy as 'private' | 'unlisted', at).then(r => console.log(r)).catch(e => { console.error(e.message); process.exit(1); });
}
