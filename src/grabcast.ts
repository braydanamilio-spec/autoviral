import 'dotenv/config';
import { readFile, stat } from 'node:fs/promises';
import { randomUUID } from 'node:crypto';

/**
 * GrabCast client (same API as Lexkite's functions/api/_grabcast.js).
 * Auth: X-API-Key + X-Workspace. Hard rules (from the owner): posting/scheduling is the owner's call —
 * we only create DRAFTS unless GRABCAST_ALLOW_SCHEDULE=1 and the post was approved in our dashboard.
 * Limits: 60 req/min, 3000/day.
 */
const BASE = (process.env.GRABCAST_API_BASE ?? '').replace(/\/+$/, '');

async function gc(method: 'GET' | 'POST' | 'PATCH', path: string, body?: unknown, idem?: string) {
  if (!process.env.GRABCAST_API_KEY || !process.env.GRABCAST_WORKSPACE) throw new Error('GRABCAST_API_KEY / GRABCAST_WORKSPACE not set');
  const r = await fetch(`${BASE}/api/social/${path}`, {
    method,
    headers: {
      'X-API-Key': process.env.GRABCAST_API_KEY, 'X-Workspace': process.env.GRABCAST_WORKSPACE,
      Accept: 'application/json', ...(method !== 'GET' ? { 'Content-Type': 'application/json' } : {}),
      ...(idem ? { 'Idempotency-Key': idem } : {}),
    },
    body: method === 'GET' ? undefined : JSON.stringify(body ?? {}),
  });
  const text = await r.text();
  let data: any; try { data = JSON.parse(text); } catch { data = { raw: text.slice(0, 300) }; }
  if (!r.ok) throw new Error(`GrabCast ${method} ${path} → ${r.status} ${JSON.stringify(data).slice(0, 300)}`);
  return data;
}

export const listAccounts = () => gc('GET', 'accounts');

/** presigned upload → PUT bytes → complete. Returns media id. */
export async function uploadMedia(file: string, meta: { width: number; height: number; duration_ms: number; fps: number }) {
  const size = (await stat(file)).size;
  const slot = await gc('POST', 'media/upload-url', { filename: file.split('/').pop(), mime: 'video/mp4', bytes: size, ...meta }, randomUUID());
  const id = slot.media_id ?? slot.id; const url = slot.upload_url ?? slot.url;
  if (!id || !url) throw new Error('unexpected upload-url response keys: ' + Object.keys(slot).join(','));
  const put = await fetch(url, { method: 'PUT', headers: { 'Content-Type': 'video/mp4' }, body: await readFile(file) });
  if (!put.ok) throw new Error('PUT media failed ' + put.status);
  await gc('POST', `media/${id}/complete`, meta);
  return id as string;
}

export interface DraftOpts { accountIds: string[]; kind?: string; caption: string; title: string; mediaIds: string[]; scheduledAt?: string }

/** Creates a DRAFT post (never schedules). */
export async function createDraft(o: DraftOpts) {
  return gc('POST', 'posts', {
    targets: o.accountIds.map(account_id => ({ account_id, kind: o.kind ?? 'reel' })),
    caption: o.caption, title: o.title.slice(0, 100), media_ids: o.mediaIds, status: 'draft',
  }, randomUUID());
}

/** Only after human approval in dashboard AND explicit env opt-in. */
export async function schedule(postId: string, scheduledAt: string) {
  if (process.env.GRABCAST_ALLOW_SCHEDULE !== '1') throw new Error('scheduling disabled: set GRABCAST_ALLOW_SCHEDULE=1 after owner approval');
  return gc('POST', `posts/${postId}/schedule`, { scheduled_at: scheduledAt }, randomUUID());
}
