#!/usr/bin/env python3
"""Second home for a passed render when Drive defers (429 d1-budget): the PRIVATE Hugging Face dataset of scripts/backup_media.py.
Usage: hf_store.py <lang> <slug> <file> [file ...]  ->  videos/<lang>/<slug>/<file>  (+ <dir of first file>/hf-links.json)
Env: HF_TOKEN, HF_BACKUP_REPO (the backup secrets). Refuses a repo that is not private. Exit 0 = stored, 1 = nothing stored."""
import hashlib, json, os, sys, time


def safe(e):
    return type(e).__name__ + ": " + str(e).replace(os.environ.get("HF_TOKEN", "\0"), "***")[:200]


def store(lang, slug, files, api=None, retries=3):
    """-> {name: {"repo", "path", "sha256"}}; raises RuntimeError when the repo is public or every try failed."""
    token, repo = os.environ.get("HF_TOKEN", "").strip(), os.environ.get("HF_BACKUP_REPO", "").strip()
    if not api:
        if not token or not repo: raise RuntimeError("HF_TOKEN / HF_BACKUP_REPO not set")
        from huggingface_hub import HfApi
        api = HfApi(token=token)
    if not api.repo_info(repo, repo_type="dataset").private: raise RuntimeError("backup repo is NOT private: refusing to upload")
    out = {}
    for f in files:
        name = os.path.basename(f); path = "videos/%s/%s/%s" % (lang, slug, name)
        sh = hashlib.sha256(open(f, "rb").read()).hexdigest()
        for i in range(retries):
            try:
                api.upload_file(path_or_fileobj=f, path_in_repo=path, repo_id=repo, repo_type="dataset", commit_message="render %s/%s" % (lang, slug))
                break
            except Exception as e:
                if i == retries - 1: raise RuntimeError("HF upload of %s failed: %s" % (name, safe(e)))
                time.sleep(20 * (i + 1))
        out[name] = {"repo": repo, "path": path, "sha256": sh}
    return out


def main():
    lang, slug, files = sys.argv[1], sys.argv[2], [f for f in sys.argv[3:] if os.path.isfile(f)]
    files = [f for f in files if f.endswith(".mp4")] or files
    if not files: print("::error title=HF store::nothing to store"); sys.exit(1)
    try: links = store(lang, slug, files)
    except Exception as e:
        print("::error title=HF store failed::" + str(e).replace("\n", " ")[:300]); sys.exit(1)
    json.dump(links, open(os.path.join(os.path.dirname(files[0]), "hf-links.json"), "w"), indent=1)
    msg = "- HF (private dataset): %d file(s) at videos/%s/%s" % (len(links), lang, slug); print(msg)
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s: open(s, "a").write(msg + "\n")


if __name__ == "__main__":
    main()
