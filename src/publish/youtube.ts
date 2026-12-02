import 'dotenv/config';
import { createReadStream } from 'node:fs';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { dirname } from 'node:path';
import { google } from 'googleapis';
import type { Script } from '../types.js';

export type Privacy = 'private' | 'unlisted' | 'public';

export interface UploadOptions {
  /** Default 'private'. Forced private by YouTube until publishAt when that is set. */
  privacy?: Privacy;
  /** Scheduled publish time (Date or ISO 8601), must be in the future. */
  publishAt?: Date | string;
  /** Daily upload cap; videos.insert costs ~1600 of the 10000 default units/day. */
  maxPerDay?: number;
  /** AI-disclosure label (YouTube policy). Default true. */
  syntheticMedia?: boolean;
}

const QUOTA_FILE = 'out/yt-quota.json';
const UNITS_PER_UPLOAD = 1600;
const DAILY_UNITS = 10000;
const DEFAULT_MAX_PER_DAY = 5; // 5 * 1600 = 8000 < 10000

interface QuotaLog { date: string; uploads: { at: string; videoId: string; lang: string }[]; unitsUsed: number }

// YouTube quota resets at midnight Pacific time.
function quotaDay(): string {
  return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(new Date());
}

async function readQuota(): Promise<QuotaLog> {
  const today = quotaDay();
  try {
    const q = JSON.parse(await readFile(QUOTA_FILE, 'utf8')) as QuotaLog;
    if (q.date === today) return q;
  } catch { /* missing or corrupt -> fresh */ }
  return { date: today, uploads: [], unitsUsed: 0 };
}

async function writeQuota(q: QuotaLog): Promise<void> {
  await mkdir(dirname(QUOTA_FILE), { recursive: true });
  await writeFile(QUOTA_FILE, JSON.stringify(q, null, 2));
}

function shortsTitle(title: string): string {
  const tag = ' #Shorts';
  const base = title.replace(/\s*#shorts\b/gi, '').trim();
  return base.slice(0, 100 - tag.length).trimEnd() + tag;
}

function shortsDescription(desc: string): string {
  const d = desc.trim();
  return /#shorts\b/i.test(d) ? d : `${d}\n\n#Shorts`;
}

export async function uploadShort(
  file: string,
  s: Script,
  refreshToken: string,
  privacyOrOpts: Privacy | UploadOptions = 'private',
): Promise<string | null | undefined> {
  const opts: UploadOptions = typeof privacyOrOpts === 'string' ? { privacy: privacyOrOpts } : privacyOrOpts;
  const maxPerDay = opts.maxPerDay ?? DEFAULT_MAX_PER_DAY;

  if (!refreshToken) throw new Error('YouTube: missing refresh token (run `npm run yt:auth`, see docs/YOUTUBE-SETUP.md)');
  if (!process.env.YT_CLIENT_ID || !process.env.YT_CLIENT_SECRET) throw new Error('YouTube: YT_CLIENT_ID / YT_CLIENT_SECRET not set in .env');

  // Quota guard: refuse before spending any API units.
  const quota = await readQuota();
  if (quota.uploads.length >= maxPerDay || quota.unitsUsed + UNITS_PER_UPLOAD > DAILY_UNITS) {
    throw new Error(`YouTube quota guard: ${quota.uploads.length}/${maxPerDay} uploads logged for ${quota.date} (${quota.unitsUsed}/${DAILY_UNITS} units). Retry after midnight Pacific.`);
  }

  let publishAt: string | undefined;
  if (opts.publishAt) {
    const t = new Date(opts.publishAt);
    if (Number.isNaN(t.getTime())) throw new Error(`YouTube: invalid publishAt ${String(opts.publishAt)}`);
    if (t.getTime() <= Date.now() + 60_000) throw new Error('YouTube: publishAt must be in the future');
    publishAt = t.toISOString();
  }

  const auth = new google.auth.OAuth2(process.env.YT_CLIENT_ID, process.env.YT_CLIENT_SECRET);
  auth.setCredentials({ refresh_token: refreshToken });
  const yt = google.youtube({ version: 'v3', auth });
  const baseLang = s.lang.split('-')[0];

  // googleapis streams media bodies with uploadType=resumable on videos.insert.
  const res = await yt.videos.insert({
    part: ['snippet', 'status'],
    notifySubscribers: false,
    requestBody: {
      snippet: {
        title: shortsTitle(s.title),
        description: shortsDescription(s.description),
        tags: s.tags,
        categoryId: '28', // Science & Technology
        defaultLanguage: baseLang,
        defaultAudioLanguage: baseLang,
      },
      status: {
        // With publishAt YouTube requires privacyStatus=private; it flips to public at that time.
        privacyStatus: publishAt ? 'private' : (opts.privacy ?? 'private'),
        ...(publishAt ? { publishAt } : {}),
        selfDeclaredMadeForKids: false,
        // AI-disclosure ("altered or synthetic content") label required by YouTube policy.
        containsSyntheticMedia: opts.syntheticMedia ?? true,
      },
    },
    media: { body: createReadStream(file) },
  });

  const id = res.data.id;
  quota.uploads.push({ at: new Date().toISOString(), videoId: id ?? '', lang: s.lang });
  quota.unitsUsed += UNITS_PER_UPLOAD;
  await writeQuota(quota);
  return id;
}
