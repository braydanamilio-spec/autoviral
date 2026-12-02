#!/usr/bin/env python3
"""Store final videos on Google Drive (scope drive.file, stdlib only).
Usage: drive_upload.py <lang> <slug> <file> [file ...]  ->  Drive: <GDRIVE_ROOT_FOLDER|AutoViral>/<lang>/<slug>/<file>
Env: GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN. Missing secrets -> skip softly (exit 0) and say so in the step summary.
Same-name file in the folder is replaced (keep only the final). Writes drive-links.json beside the first file. Never prints secrets."""
import json, mimetypes, os, sys, urllib.parse, urllib.request, urllib.error

def note(msg):
    print(msg); f = os.environ.get("GITHUB_STEP_SUMMARY")
    if f: open(f, "a").write(msg + "\n")

def call(url, tok=None, data=None, method=None, headers=None):
    h = dict(headers or {}); 
    if tok: h["Authorization"] = "Bearer " + tok
    r = urllib.request.Request(url, data=data, method=method, headers=h)
    try: return json.load(urllib.request.urlopen(r, timeout=300))
    except urllib.error.HTTPError as e: sys.exit(f"Drive API {e.code}: {e.read().decode()[:300]}")

def q(s): return s.replace("\\", "\\\\").replace("'", "\\'")

def folder(tok, name, parent):
    qs = f"name='{q(name)}' and mimeType='application/vnd.google-apps.folder' and trashed=false" + (f" and '{parent}' in parents" if parent else "")
    r = call("https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode({"q": qs, "fields": "files(id)", "pageSize": 1}), tok)
    if r["files"]: return r["files"][0]["id"]
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder"}
    if parent: meta["parents"] = [parent]
    return call("https://www.googleapis.com/drive/v3/files?fields=id", tok, json.dumps(meta).encode(), "POST", {"Content-Type": "application/json"})["id"]

def put(tok, path, parent):
    name = os.path.basename(path); mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    r = call("https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode({"q": f"name='{q(name)}' and '{parent}' in parents and trashed=false", "fields": "files(id)"}), tok)
    meta = {"name": name} if r["files"] else {"name": name, "parents": [parent]}
    fid = r["files"][0]["id"] if r["files"] else None
    url = ("https://www.googleapis.com/upload/drive/v3/files" + (f"/{fid}" if fid else "") + "?uploadType=resumable&fields=id,webViewLink")
    req = urllib.request.Request(url, data=json.dumps(meta).encode(), method="PATCH" if fid else "POST",
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "X-Upload-Content-Type": mime, "X-Upload-Content-Length": str(os.path.getsize(path))})
    loc = urllib.request.urlopen(req, timeout=60).headers["Location"]
    with open(path, "rb") as fh:
        req = urllib.request.Request(loc, data=fh, method="PUT", headers={"Content-Type": mime, "Content-Length": str(os.path.getsize(path))})
        try: return json.load(urllib.request.urlopen(req, timeout=1800))
        except urllib.error.HTTPError as e: sys.exit(f"Drive upload {e.code}: {e.read().decode()[:300]}")

def main():
    lang, slug, files = sys.argv[1], sys.argv[2], [f for f in sys.argv[3:] if os.path.isfile(f)]
    e = os.environ; need = ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")
    if not all(e.get(k) for k in need): return note(f"- Drive: SKIPPED ({lang}/{slug}) - secrets missing: " + ", ".join(k for k in need if not e.get(k)) + " (run scripts/drive-setup.sh once)")
    if not files: return note(f"- Drive: nothing to store for {lang}/{slug}")
    b = urllib.parse.urlencode({"client_id": e["GDRIVE_CLIENT_ID"], "client_secret": e["GDRIVE_CLIENT_SECRET"], "refresh_token": e["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    try: tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=b), timeout=30))["access_token"]
    except urllib.error.HTTPError as x:
        body = x.read().decode()
        sys.exit("Drive token refresh failed: " + ("OAuth client disabled (Google Cloud project suspended)" if "disabled_client" in body else "invalid_grant - refresh token expired/revoked, rerun scripts/drive-setup.sh" if "invalid_grant" in body else body[:200]))
    parent = None
    for part in [e.get("GDRIVE_ROOT_FOLDER") or "AutoViral", lang, slug]: parent = folder(tok, part, parent)
    links = {}
    for f in files:
        r = put(tok, f, parent); links[os.path.basename(f)] = r.get("webViewLink"); note(f"- Drive: {lang}/{slug}/{os.path.basename(f)} -> {r.get('webViewLink')}")
    json.dump(links, open(os.path.join(os.path.dirname(files[0]), "drive-links.json"), "w"), indent=1)
main()
