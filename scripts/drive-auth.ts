import 'dotenv/config';
import http from 'node:http';
import { google } from 'googleapis';

// One-time consent for Google Drive (drive.file). Prints a refresh token to paste into .env as GDRIVE_REFRESH_TOKEN.
const auth = new google.auth.OAuth2(process.env.GDRIVE_CLIENT_ID, process.env.GDRIVE_CLIENT_SECRET, 'http://localhost:53682');
const url = auth.generateAuthUrl({ access_type: 'offline', prompt: 'consent', scope: ['https://www.googleapis.com/auth/drive.file'] });
console.log('Open this URL while signed in to the Google account that owns the Drive:\n' + url);
http.createServer(async (req, res) => {
  const code = new URL(req.url!, 'http://localhost:53682').searchParams.get('code');
  if (!code) { res.end('no code'); return; }
  const { tokens } = await auth.getToken(code);
  res.end('Done — return to the terminal.');
  console.log('\nGDRIVE_REFRESH_TOKEN=' + tokens.refresh_token);
  process.exit(0);
}).listen(53682);
