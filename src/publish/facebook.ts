import { readFile } from 'node:fs/promises';

/** Publish a Reel to a Page via Graph API (3-step resumable flow). Needs pages_manage_posts + Page token. */
export async function uploadReel(file: string, description: string, pageId: string, token: string) {
  const g = 'https://graph.facebook.com/v21.0';
  const start = await (await fetch(`${g}/${pageId}/video_reels`, {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ upload_phase: 'start', access_token: token }),
  })).json() as any;
  const buf = await readFile(file);
  const up = await fetch(start.upload_url, {
    method: 'POST',
    headers: { Authorization: `OAuth ${token}`, offset: '0', file_size: String(buf.length) },
    body: buf,
  });
  if (!up.ok) throw new Error(`FB upload ${up.status}: ${await up.text()}`);
  const fin = await (await fetch(`${g}/${pageId}/video_reels`, {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ upload_phase: 'finish', video_id: start.video_id, video_state: 'PUBLISHED', description, access_token: token }),
  })).json();
  return fin;
}
