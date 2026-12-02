-- AutoViral schema (Supabase Free). Metadata only; videos live in Google Drive.
create table if not exists channels (
  id text primary key, lang text not null, name text not null, yt_channel text, fb_page text, grabcast_account text
);
create table if not exists videos (
  id text primary key,
  lang text not null references channels(id),
  title text not null,
  stage text not null default 'idea' check (stage in ('idea','script','voice','render','review','scheduled','published','failed')),
  duration_s int, drive_file_id text, drive_link text,
  grabcast_post_id text, scheduled_at timestamptz, published_at timestamptz,
  script jsonb, chars_tts int default 0,
  created_at timestamptz default now(), updated_at timestamptz default now()
);
create index if not exists videos_stage_idx on videos(stage, scheduled_at);
create table if not exists activity (id bigserial primary key, at timestamptz default now(), msg text not null);

-- Row Level Security: only the signed-in owner may read/write.
alter table channels enable row level security;
alter table videos enable row level security;
alter table activity enable row level security;
create policy owner_all on channels for all using (auth.jwt() ->> 'email' = 'OWNER_EMAIL') with check (auth.jwt() ->> 'email' = 'OWNER_EMAIL');
create policy owner_all on videos for all using (auth.jwt() ->> 'email' = 'OWNER_EMAIL') with check (auth.jwt() ->> 'email' = 'OWNER_EMAIL');
create policy owner_all on activity for all using (auth.jwt() ->> 'email' = 'OWNER_EMAIL') with check (auth.jwt() ->> 'email' = 'OWNER_EMAIL');
