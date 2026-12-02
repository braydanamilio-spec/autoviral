import 'dotenv/config';
import http from 'node:http';
import { google } from 'googleapis';

// One-time OAuth loopback flow for ONE YouTube channel.
// Usage: npm run yt:auth -- PT_BR     (prints YT_REFRESH_TOKEN_PT_BR=... to paste into .env)
// At the account picker choose the Google account/brand channel that will own the uploads.
const lang = (process.argv[2] ?? 'PT_BR').toUpperCase().replace('-', '_');
const PORT = 53683;
const REDIRECT = `http://127.0.0.1:${PORT}`;

if (!process.env.YT_CLIENT_ID || !process.env.YT_CLIENT_SECRET) {
  console.error('Set YT_CLIENT_ID and YT_CLIENT_SECRET in .env first (docs/YOUTUBE-SETUP.md).');
  process.exit(1);
}

const auth = new google.auth.OAuth2(process.env.YT_CLIENT_ID, process.env.YT_CLIENT_SECRET, REDIRECT);
const url = auth.generateAuthUrl({
  access_type: 'offline',
  prompt: 'consent select_account',
  scope: [
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube.readonly',
  ],
});
console.log(`Open this URL in a browser, sign in as the channel owner, and approve:\n\n${url}\n`);

const server = http.createServer(async (req, res) => {
  const u = new URL(req.url ?? '/', REDIRECT);
  const err = u.searchParams.get('error');
  const code = u.searchParams.get('code');
  if (err) { res.end(`Error: ${err}`); console.error('Consent failed:', err); process.exit(1); }
  if (!code) { res.end('no code'); return; }
  try {
    const { tokens } = await auth.getToken(code);
    if (!tokens.refresh_token) throw new Error('No refresh_token returned. Revoke the app at myaccount.google.com/permissions and retry.');
    auth.setCredentials(tokens);
    const yt = google.youtube({ version: 'v3', auth });
    const ch = await yt.channels.list({ part: ['snippet'], mine: true });
    const title = ch.data.items?.[0]?.snippet?.title ?? '(unknown channel)';
    res.end('Done - return to the terminal.');
    console.log(`Authorized channel: ${title}`);
    console.log(`\nAdd to .env:\nYT_REFRESH_TOKEN_${lang}=${tokens.refresh_token}`);
    server.close();
    process.exit(0);
  } catch (e) {
    res.end('Failed - see terminal.');
    console.error(e);
    process.exit(1);
  }
});
server.listen(PORT, '127.0.0.1');
