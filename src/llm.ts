import 'dotenv/config';

export type Tier = 'opus' | 'sonnet' | 'haiku';
const MODELS: Record<Tier, string> = {
  opus: 'claude-opus-5-5',     // strategy, viral scripts, policy review
  sonnet: 'claude-sonnet-5-5', // translate, scene JSON, code-ish work
  haiku: 'claude-haiku-5-5',   // metadata, tags, cheap formatting
};

export async function ask(tier: Tier, system: string, user: string, maxTokens = 4096): Promise<string> {
  const res = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'x-api-key': process.env.ANTHROPIC_API_KEY ?? '',
      'anthropic-version': '2023-06-01',
      'content-type': 'application/json',
    },
    body: JSON.stringify({
      model: MODELS[tier],
      max_tokens: maxTokens,
      // cache the long, stable style guide to save tokens
      system: [{ type: 'text', text: system, cache_control: { type: 'ephemeral' } }],
      messages: [{ role: 'user', content: user }],
    }),
  });
  if (!res.ok) throw new Error(`Anthropic ${res.status}: ${await res.text()}`);
  const j: any = await res.json();
  return j.content.map((c: any) => c.text ?? '').join('');
}

export async function askJSON<T>(tier: Tier, system: string, user: string, maxTokens = 6000): Promise<T> {
  const raw = await ask(tier, system + '\nReturn ONLY valid JSON, no markdown fences.', user, maxTokens);
  return JSON.parse(raw.replace(/^```json\s*|```$/g, '').trim()) as T;
}
