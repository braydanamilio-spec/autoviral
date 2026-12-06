---
id: api-key-safety
title: How to Store API Keys Safely and Handle a Leak
description: Store API keys safely: environment variables, .env files, Git checks, rotation and leak response, with a stdlib Python scanner you can run today.
order: 211
category: workflows
tags: API keys|security|Git
tagkeys: api-keys|ai-security
flow: Keep keys out of code>Ignore .env>Scan files and history>Limit the key>Rotate or revoke
glance: Leaked key=revoke first|.gitignore=untracked files only|Share=names, never values
anchors: store API keys safely|API key leak|.env file git|rotate API key
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Beginner
value: A stdlib scanner that never prints matched values, a tested Git sequence for a tracked .env, and a leak runbook.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

You are about to push a project and you notice an API key sitting in the code. To store API keys safely, **keep them out of source code, read them from the environment or a secrets manager, never commit the file that holds them, and give each key as little power as possible**. If a key has already reached a commit, a chat or a screenshot, revoke it first. Cleaning up comes second.

An API key works like a password for a program. Whoever holds it can act as you, within that key's permissions. That can mean charges on your account or access to your data.

## Choose where the key lives

| Where | Reasonable for | Main weakness |
| --- | --- | --- |
| Typed into source code | Nothing | Travels with every copy and commit |
| Environment variable | Local scripts, simple services | Visible to the process and its children |
| `.env` file, ignored by Git | One developer's machine | A plain text file on disk |
| Secrets manager | Teams and production | More setup and its own access rules |

Environment variables are a step up from hardcoding, not a vault. The [OWASP cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) warns that they can be exposed through process listings, child processes, logs and crash dumps. For production, it is worth using a dedicated secrets manager.

## Use an environment variable

In bash or zsh, this reads the key without showing it and without putting its value in your command history:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Paste the key after the first line, then press Enter. The variable lasts for that shell session. In PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` does the same job, but your history may keep the line.

In Python, read it and stop early if it is missing:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python captures `os.environ` when the interpreter starts, as the [os documentation](https://docs.python.org/3/library/os.html) explains. A variable you set in another window later will not appear in a program that is already running.

Do not print the key to check it. Print whether it exists.

## Use a .env file without committing it

A `.env` file is a list of `NAME=value` lines. Python's standard library does not load it for you. In a POSIX shell you can load a simple file like this:

```bash
set -a
. ./.env
set +a
```

The shell runs that file as code, so only load a file you wrote or fully checked. Quote values that contain spaces or shell symbols.

Then protect it before your first commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

Commit a `.env.example` with names and fake values only, such as `DEMO_API_KEY=YOUR_KEY_HERE`. Teammates learn which variables they need, and no secret travels.

### The trap: a file Git already tracks

The [gitignore documentation](https://git-scm.com/docs/gitignore) says that files already tracked are not affected. Adding `.env` to `.gitignore` afterwards changes nothing. Check and fix it like this:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

We ran this in a throwaway repository with a fake key. The first check printed nothing, because the file was tracked. After `git rm --cached`, the second check printed the matching rule. The log still showed the old commit. **Removing the file from tracking does not remove it from history.** Commit the removal, and treat any key in that history as leaked if the repository was ever shared. Warn teammates first: when they pull that commit, Git can delete their own copy of `.env`, so they should back it up.

## Scan your files before you push

This script uses only the standard library. It looks for common key shapes and reports the file, line and kind. It never prints the matched text. Save it outside your project as `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Run it with no arguments to test it on temporary files with an obviously fake key:

```bash
python3 keyscan.py
```

This is the output of our run:

```text
app.py:2: prefixed key
self-test passed
```

Then point it at a project:

```bash
python3 keyscan.py path/to/project
```

Exit code 1 means there are lines to review. Expect both false alarms and misses. The script knows only a few shapes, skips large files, and deliberately skips real `.env` files. It reads the working folder, not Git history. If you save the script inside the scanned folder, it will flag its own fake test key.

To search history for a particular string, Git offers `-S`, which finds commits that changed how often that string appears:

```bash
git log --all --oneline -S"sk-FAKE"
```

Search for a short, non-secret prefix. Typing a whole real key into a command stores it in your shell history.

## If a key leaked, follow this order

- **Revoke or rotate it** in the provider's dashboard. [GitHub's guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) puts this before any history cleanup.
- **Create a new key** with only the permissions you need, and update the places that use it.
- **Check usage and logs** for requests you did not make. Contact the provider if you find any.
- **Remove the secret** from current files, logs, tickets and chat messages.
- **Decide about history.** Rewriting it is disruptive and optional once the old key is dead.
- **Add a guard** so the same path cannot leak again.

For history rewriting, GitHub documents the separate `git-filter-repo` tool. Read the whole page before running it. Commit hashes change, and an old clone can push the data back. Copies may also survive in forks, clones and cached views. Deleting a file or a commit is therefore never a substitute for revoking the key.

## Plan rotation before you need it

Rotation means replacing a key on purpose. A calm routine looks like this: create the new key, deploy it, confirm that requests succeed, then revoke the old one. If you suspect a leak, skip the overlap and revoke at once, even if something breaks.

Write down for each key: its name, which service uses it, who owns it and where it is stored. Never write down the value. Then pick a review date that fits the risk. OWASP advises matching rotation frequency to the key's privilege and exposure.

## Go deeper

**Narrow the blast radius.** Use one key per project and per person. Set spending limits where the provider offers them, and check whether a limit blocks requests or only sends an alert. [OpenAI's advice](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) also covers expiry dates and IP allowlists.

**Keep keys off the client.** Anything shipped to a browser or mobile app can be extracted. Put your own server between the app and the provider.

**Let the platform watch too.** GitHub says [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) covers the full history of public repositories at no cost. [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) can block a push that contains a supported secret type. It does not recognise every secret, and a block can be bypassed.

**Mind AI tools.** A coding assistant may read files in your project. In [Claude Code](@guide:claude-code), a deny rule can block reading `.env`; see also [CLAUDE.md project setup](@guide:claude-md-project-setup) and the [Claude Code cheat sheet](@res:claude-code). A rule limits that tool's reads, not every program you let it run. For tool servers, our page on [MCP config errors](@guide:mcp-config-errors) shows how to share a config without sharing values. Content an agent reads can carry hostile instructions, so read about [prompt injection](@guide:prompt-injection) too.

## When this advice does not apply

This page suits individuals and small teams. Regulated or large organisations usually have mandatory secret storage, rotation and incident reporting rules. Follow those, and tell your security team about a leak quickly. Our scanner is a teaching tool, not a replacement for a maintained scanner. For broader habits, see [using AI safely](@guide:safety) and the [safe AI use checklist](@res:safety).

## Frequently asked questions

### Is a private repository a safe place for a key?

No. Collaborators, integrations and local clones all get a copy. A repository can also become public later.

### I deleted the commit right away. Do I still need to rotate?

Yes. You cannot know who copied it in between. Revoking is the step that makes the copy useless.

### Is encrypting the .env file enough?

It helps with a lost disk or a shared folder. The program still needs the plain value, and the decryption key needs a safe home too.

### May I send a key to a colleague in chat?

Avoid it. Give each person their own key, or share through a secrets manager that records access.

### What should a log show?

The name of the variable and whether it was present. Never the value, and be careful with full request headers.
