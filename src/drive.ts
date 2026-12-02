import 'dotenv/config';
import { createReadStream } from 'node:fs';
import { google } from 'googleapis';

/**
 * Google Drive storage for finished videos (OAuth refresh token → auto-refreshing access token).
 * One-time consent: `npm run drive:auth` (scope drive.file = only files this app creates).
 */
export function driveClient() {
  const a = new google.auth.OAuth2(process.env.GDRIVE_CLIENT_ID, process.env.GDRIVE_CLIENT_SECRET, 'http://localhost:53682');
  a.setCredentials({ refresh_token: process.env.GDRIVE_REFRESH_TOKEN });
  return google.drive({ version: 'v3', auth: a });
}

async function folder(d: ReturnType<typeof driveClient>, name: string, parent?: string) {
  const q = `name='${name.replace(/'/g, "\\'")}' and mimeType='application/vnd.google-apps.folder' and trashed=false` + (parent ? ` and '${parent}' in parents` : '');
  const f = await d.files.list({ q, fields: 'files(id)', spaces: 'drive' });
  if (f.data.files?.[0]?.id) return f.data.files[0].id!;
  const c = await d.files.create({ requestBody: { name, mimeType: 'application/vnd.google-apps.folder', parents: parent ? [parent] : undefined }, fields: 'id' });
  return c.data.id!;
}

/** Drive layout: AutoViral/<lang>/<yyyy-mm>/<file>. Returns {id, link}. */
export async function saveVideo(file: string, lang: string) {
  const d = driveClient();
  const root = await folder(d, process.env.GDRIVE_ROOT_FOLDER ?? 'AutoViral');
  const l = await folder(d, lang, root);
  const m = await folder(d, new Date().toISOString().slice(0, 7), l);
  const r = await d.files.create({
    requestBody: { name: file.split('/').pop(), parents: [m] },
    media: { mimeType: 'video/mp4', body: createReadStream(file) }, fields: 'id,webViewLink',
  });
  return { id: r.data.id!, link: r.data.webViewLink! };
}
