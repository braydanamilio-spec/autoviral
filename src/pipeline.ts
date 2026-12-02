import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { askJSON } from './llm.js';
import type { Idea, Script } from './types.js';

const style = () => readFile(new URL('../prompts/style.md', import.meta.url), 'utf8');

export async function genIdeas(n = 10): Promise<Idea[]> {
  return askJSON<Idea[]>('opus', await style(),
    `Propose ${n} video ideas for a Brazilian-Portuguese AI-tools channel. Mix: 70% 'tool' (practical tips for Claude Code, Antigravity, NotebookLM, n8n, ElevenLabs, Gemini...) and 30% 'news' (verified recent US/EU AI events; include source URLs). JSON array of {topic, angle, kind, sources}.`);
}

export async function genScript(idea: Idea): Promise<Script> {
  const s = await askJSON<Script>('opus', await style(),
    `Write the master script in pt-BR for: ${JSON.stringify(idea)}. Follow the schema in types: id (slug), lang "pt-BR", topic, sources, title (<=70 chars), description (with "Voz gerada por IA" line + sources), tags, hook, interrupt, steps[], midQuestion, recap, cliffhanger.`, 8000);
  return s;
}

export async function localize(master: Script, lang: string): Promise<Script> {
  if (lang === master.lang) return master;
  // Sonnet: adapt (not literal translate) — keep numbers, change idioms/examples for locale
  return askJSON<Script>('sonnet', await style(),
    `Localize this script to ${lang}. Adapt idioms and examples to the locale, keep structure and scene visuals identical, set lang="${lang}". Input:\n${JSON.stringify(master)}`, 8000);
}

export async function save(s: Script) {
  await mkdir('out', { recursive: true });
  await writeFile(`out/${s.id}.${s.lang}.json`, JSON.stringify(s, null, 2));
}
