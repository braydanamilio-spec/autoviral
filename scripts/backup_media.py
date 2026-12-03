#!/usr/bin/env python3
"""Nightly copy of what is not in git to a PRIVATE Hugging Face dataset. Incremental, checksummed,
never deletes. Logs are public: print counts and sizes only, never names, ids, rows or error bodies.
Env: HF_TOKEN, HF_BACKUP_REPO, GITHUB_TOKEN, GITHUB_REPOSITORY; optional FIREBASE_SA, SUPABASE_URL, SUPABASE_KEY."""
import gzip, hashlib, io, json, os, sys, tempfile, time, urllib.parse, urllib.request, zipfile

VIDEO_PREFIXES = ("videos-", "long-")     # Actions artifacts holding final videos (they expire after 14 days)
MAX_BATCH = 500 * 1024 * 1024             # upload in batches so the runner disk stays small


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def http(url, headers=None, data=None, dest=None):
    """GET/POST. Follows a redirect WITHOUT the Authorization header (signed download URLs)."""
    req = urllib.request.Request(url, data=data, headers=headers or {})
    try:
        r = urllib.request.build_opener(NoRedirect).open(req, timeout=120)
    except urllib.error.HTTPError as e:
        if e.code not in (301, 302, 303, 307, 308):
            raise
        r = urllib.request.urlopen(e.headers["Location"], timeout=300)
    with r:
        if not dest:
            return r.read()
        with open(dest, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    return None
                f.write(b)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class Store:
    def __init__(self):
        from huggingface_hub import HfApi
        from huggingface_hub.utils import disable_progress_bars
        disable_progress_bars()
        self.repo = os.environ["HF_BACKUP_REPO"].strip()
        self.api = HfApi(token=os.environ["HF_TOKEN"].strip())
        if not self.api.repo_info(self.repo, repo_type="dataset").private:
            sys.exit("backup repo is NOT private: refusing to upload")
        self.tmp = tempfile.mkdtemp()
        self.manifest = {"files": {}}
        if self.api.file_exists(self.repo, "manifest.json", repo_type="dataset"):
            self.manifest = json.load(open(self.fetch("manifest.json")))
        self.pending, self.size, self.uploaded, self.bytes = [], 0, 0, 0

    def fetch(self, path):
        return self.api.hf_hub_download(self.repo, path, repo_type="dataset", local_dir=tempfile.mkdtemp(dir=self.tmp))

    def have(self, path, version):
        return self.manifest["files"].get(path, {}).get("version") == version

    def add(self, path, local, version=None):
        digest, size = sha256(local), os.path.getsize(local)
        old = self.manifest["files"].get(path, {})
        entry = {"sha256": digest, "size": size, "version": version, "saved_at": int(time.time())}
        if old.get("sha256") == digest:
            old["version"] = version
            os.remove(local)
            return
        self.pending.append((path, local, entry))
        self.size += size
        if self.size >= MAX_BATCH or len(self.pending) >= 100:
            self.flush()

    def flush(self):
        from huggingface_hub import CommitOperationAdd
        if not self.pending:
            return
        self.api.create_commit(self.repo, [CommitOperationAdd(p, l) for p, l, _ in self.pending],
                               commit_message="backup batch", repo_type="dataset")
        for path, local, entry in self.pending:
            self.manifest["files"][path] = entry
            self.uploaded += 1
            self.bytes += entry["size"]
            os.remove(local)
        self.pending, self.size = [], 0

    def temp(self):
        fd, path = tempfile.mkstemp(dir=self.tmp)
        os.close(fd)
        return path

    def finish(self, sources, fresh):
        """completed_at only moves on a fully successful run, so the drill sees failures as staleness."""
        self.flush()
        self.manifest["sources"] = sources
        if fresh:
            self.manifest["completed_at"] = int(time.time())
        path = self.temp()
        json.dump(self.manifest, open(path, "w"), indent=1)
        self.api.upload_file(path_or_fileobj=path, path_in_repo="manifest.json", repo_id=self.repo, repo_type="dataset")


def gh_pages(url, key=None):
    head = {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"}
    page = 1
    while True:
        d = json.loads(http("%s%sper_page=100&page=%d" % (url, "&" if "?" in url else "?", page), head))
        items = d[key] if key else d
        yield from items
        if len(items) < 100:
            return
        page += 1


def releases(store):
    api = "https://api.github.com/repos/" + os.environ["GITHUB_REPOSITORY"]
    for rel in gh_pages(api + "/releases"):
        for a in gh_pages("%s/releases/%d/assets" % (api, rel["id"])):
            path = "releases/%s/%s" % (rel["tag_name"], a["name"])
            version = "%d:%s" % (a["id"], a["updated_at"])
            if store.have(path, version):
                continue
            tmp = store.temp()
            http(a["url"], {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/octet-stream"}, dest=tmp)
            store.add(path, tmp, version)


def videos(store):
    api = "https://api.github.com/repos/" + os.environ["GITHUB_REPOSITORY"]
    for a in gh_pages(api + "/actions/artifacts", "artifacts"):
        if a["expired"] or not a["name"].startswith(VIDEO_PREFIXES):
            continue
        path = "videos/%s/%s-%d.zip" % (a["created_at"][:7], a["name"], a["id"])
        if store.have(path, str(a["id"])):
            continue
        tmp = store.temp()
        http(a["archive_download_url"], {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]}, dest=tmp)
        zipfile.ZipFile(tmp).close()      # must be a readable zip
        store.add(path, tmp, str(a["id"]))


def firestore(store):
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    info = json.loads(os.environ["FIREBASE_SA"])
    s = AuthorizedSession(service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/datastore"]))
    root = "https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents" % info["project_id"]
    docs = []

    def paged(method, url, key, params):
        token = None
        while True:
            q = dict(params, **({"pageToken": token} if token else {}))
            r = s.request(method, url, timeout=120, **({"json": q} if method == "POST" else {"params": q}))
            r.raise_for_status()
            d = r.json()
            yield from d.get(key, [])
            token = d.get("nextPageToken")
            if not token:
                return

    def walk(parent):
        for cid in paged("POST", parent + ":listCollectionIds", "collectionIds", {"pageSize": 100}):
            for doc in paged("GET", "%s/%s" % (parent, urllib.parse.quote(cid)), "documents", {"pageSize": 300, "showMissing": "true"}):
                if "createTime" in doc:
                    docs.append(doc)
                walk("https://firestore.googleapis.com/v1/" + urllib.parse.quote(doc["name"], safe="/()"))

    walk(root)
    dump(store, "db/firestore.jsonl.gz", docs)


def supabase(store):
    base, key = os.environ["SUPABASE_URL"].rstrip("/"), os.environ["SUPABASE_KEY"]
    head = {"apikey": key, "Authorization": "Bearer " + key}
    rows = []
    for table in ("channels", "videos", "activity"):     # supabase/schema.sql
        start = 0
        while True:
            batch = json.loads(http("%s/rest/v1/%s?select=*&limit=1000&offset=%d" % (base, table, start), head))
            rows += [{"table": table, "row": r} for r in batch]
            if len(batch) < 1000:
                break
            start += 1000
    dump(store, "db/supabase.jsonl.gz", rows)


def dump(store, path, rows):
    """One gzip JSON-lines file per database; every night is kept in the dataset's git history."""
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as z:
        for row in rows:
            z.write((json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n").encode())
    tmp = store.temp()
    open(tmp, "wb").write(buf.getvalue())
    store.add(path, tmp)
    print("%s: %d records" % (path, len(rows)))


def safe_error(e):
    code = getattr(e, "code", None) or getattr(getattr(e, "response", None), "status_code", None)
    return type(e).__name__ + (" HTTP %s" % code if code else "")


def main():
    store, sources, failed = Store(), {}, False
    jobs = [("releases", releases, True), ("videos", videos, True),
            ("firestore", firestore, bool(os.environ.get("FIREBASE_SA"))),
            ("supabase", supabase, bool(os.environ.get("SUPABASE_URL") and os.environ.get("SUPABASE_KEY")))]
    for name, fn, enabled in jobs:
        if not enabled:
            sources[name] = "skipped"
            print("::warning::%s: skipped (secret not set)" % name)
            continue
        try:
            fn(store)
            store.flush()
            sources[name] = "ok"
        except Exception as e:   # error bodies may hold private data: class + status only
            sources[name], failed = "failed", True
            store.pending, store.size = [], 0
            print("::error::%s: %s" % (name, safe_error(e)))
    print("uploaded %d files, %.1f MB; %d tracked" % (store.uploaded, store.bytes / 1e6, len(store.manifest["files"])))
    store.finish(sources, fresh=not failed)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        sys.exit("backup failed: " + safe_error(e))
