#!/usr/bin/env python3
"""Store final videos on the SHARED Lexkite Drive pool (same Google Drive accounts / OAuth client as Lexkite, scope drive.file, no new app).
Usage: drive_upload.py <lang> <slug> <file> [file ...]  ->  Drive: Lexkite Library/AutoViral/<lang>/<slug>/<file>  (1 copy, class 'render')
Talks to https://lexkite.com/api/drive with the HMAC op set the Lexkite CI already uses (upload_session -> PUT bytes to Google's resumable session -> complete).
Env: LEXKITE_DRIVE_CLI_KEY (GitHub secret; never printed). Missing key -> skip softly (exit 0) and say so in the step summary. Same sha256 is de-duplicated server-side."""
import hashlib, hmac, json, mimetypes, os, sys, time, urllib.error, urllib.request

API = os.environ.get("LEXKITE_API_BASE", "https://lexkite.com").rstrip("/") + "/api/drive"

def note(msg):
    print(msg); f = os.environ.get("GITHUB_STEP_SUMMARY")
    if f:
        try: open(f, "a").write(msg + "\n")
        except OSError: pass

def api(key, op, **body):
    text = json.dumps({"op": op, **{k: v for k, v in body.items() if v is not None}}); ts = str(int(time.time()))
    sig = hmac.new(key.encode(), (ts + "." + hashlib.sha256(text.encode()).hexdigest()).encode(), hashlib.sha256).hexdigest()
    for i in range(5):
        r = urllib.request.Request(API, data=text.encode(), method="POST", headers={"Content-Type": "application/json", "X-Drive-Ts": ts, "X-Drive-Sig": sig, "User-Agent": "autoviral-ci"})
        try: return json.load(urllib.request.urlopen(r, timeout=120))
        except urllib.error.HTTPError as e:
            j = {}
            try: j = json.loads(e.read().decode() or "{}")
            except Exception: pass
            if e.code == 429 and i < 4 and not any(x in str(j.get("error", "")) for x in ("quota-guard", "d1-budget")): time.sleep(15 * (i + 1)); continue
            sys.exit(f"Drive {op} -> {e.code} {j.get('error', '')}")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def put(url, path, mime):
    if not url.startswith("https://www.googleapis.com/upload/"): sys.exit("Drive returned an unexpected upload URL")
    with open(path, "rb") as fh:
        r = urllib.request.Request(url, data=fh, method="PUT", headers={"Content-Type": mime, "Content-Length": str(os.path.getsize(path))})
        try: return json.load(urllib.request.urlopen(r, timeout=3600))["id"]
        except urllib.error.HTTPError as e: sys.exit(f"Google upload -> {e.code}")

def main():
    lang, slug, files = sys.argv[1], sys.argv[2], [f for f in sys.argv[3:] if os.path.isfile(f)]
    key = os.environ.get("LEXKITE_DRIVE_CLI_KEY", "")
    if len(key) < 24: return note(f"- Drive: SKIPPED ({lang}/{slug}) - secret LEXKITE_DRIVE_CLI_KEY missing (run scripts/drive-setup.sh once)")
    if not files: return note(f"- Drive: nothing to store for {lang}/{slug}")
    folder = f"AutoViral/{lang}/{slug}"; links = {}
    for f in files:
        name, mime, sh, size = os.path.basename(f), mimetypes.guess_type(f)[0] or "application/octet-stream", sha256(f), os.path.getsize(f)
        s = api(key, "upload_session", name=name, mime=mime, size=size, sha256=sh, folder=folder, cls="render", replicas=1, run=os.environ.get("GITHUB_RUN_ID"))
        if s.get("done"): fid, how = s["file_id"], "already there"
        else:
            ss = (s.get("sessions") or [{"drive_id": s["drive_id"], "upload_url": s["upload_url"]}])[0]
            fid = put(ss["upload_url"], f, mime); api(key, "complete", drive_id=ss["drive_id"], file_id=fid, sha256=sh); how = "uploaded"
        links[name] = {"file_id": fid, "folder": "Lexkite Library/" + folder}; note(f"- Drive: Lexkite Library/{folder}/{name} ({size >> 20} MB, {how})")
    json.dump(links, open(os.path.join(os.path.dirname(files[0]), "drive-links.json"), "w"), indent=1)
main()
