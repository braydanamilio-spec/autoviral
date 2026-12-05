---
id: git-for-ai-coding
title: Git for AI Coding: Checkpoint and Undo Safely
description: Git basics for AI coding tools: commit a checkpoint before the agent runs, then undo edits, new files or bad commits with the right command.
order: 220
category: workflows
tags: git|AI coding|undo
tagkeys: git|coding
flow: Checkpoint>Let the tool work>Read the diff>Keep or undo>Verify
glance: Before the tool runs=commit on a branch|New files=restore leaves them|Never covered=ignored files
anchors: git for AI coding|undo AI code changes|git checkpoint before AI|git restore vs revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Beginner
value: An undo table by situation, plus a stdlib Python demo that proves each undo command in a temporary repository, including what it leaves behind.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To use an AI coding tool safely, **commit your working state before the tool touches it, work on a separate branch, read the diff, and then keep or undo**. For uncommitted edits to tracked files, use `git restore`. For new files, preview with `git clean -n`. For a commit you already made, use `git revert`. A commit is your checkpoint. Anything Git does not track is outside it.

This page covers Git only, so it applies to any tool that edits files in your folder. For a tool-specific walkthrough, see the [first Claude Code session](@guide:claude-code). For judging whether the changes are any good, read [how to review AI-written code](@guide:review-ai-code).

## Make a checkpoint before the tool runs

Run these in your project folder:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

The second `git status` matters. `git add -A` stages every change that is not ignored, so read the list before you commit. If you see a `.env` file, a key or a large data file, unstage it with `git restore --staged <file>` and add it to `.gitignore`. In a brand new repository with no commit yet, that unstage command has nothing to restore from, so use `git rm --cached <file>` instead. The guide on [storing API keys safely](@guide:api-key-safety) explains what to do if a key was already committed.

If there is nothing to commit, you already have a checkpoint: the latest commit. Note its short hash with `git log --oneline -1`. The new branch means your main line stays as it was while the tool experiments.

Keep requests small. One task per commit gives you many places to return to, instead of one large change that you must accept or reject as a whole.

## See what actually changed

```bash
git status --short
git diff HEAD
git diff --staged
```

According to the [git diff manual](https://git-scm.com/docs/git-diff), plain `git diff` compares your files with the staging area, `--staged` compares the staging area with the last commit, and `git diff HEAD` shows both together. None of them shows untracked files. A brand new file appears in `git status` but not in the diff. Run `git add -N <file>` to mark it, and its content shows up. **Then run `git restore --staged <file>` to remove the mark.** While the mark is there, Git treats the file as part of the staging area: `git restore --staged --worktree` and `git reset --hard` delete it from disk, and `git stash` fails.

Tools that run shell commands can also commit on their own. Check `git log --oneline` too. If the work is already committed on your branch, compare it with the checkpoint using `git diff <checkpoint>..HEAD`.

## Pick the undo that matches the damage

| Situation | Command | What it leaves behind |
| --- | --- | --- |
| One tracked file is wrong, not committed | `git restore --staged --worktree -- path` | Every other change |
| All tracked edits are wrong | `git restore --staged --worktree -- .` | Untracked and ignored files |
| New files you do not want | `git clean -nd`, then `git clean -fd` | Ignored files |
| Not sure yet, want a clean folder | `git stash push -u` | Ignored files |
| Bad commit, history should stay | `git revert <commit>` | Later commits |
| Need one file from an old commit | `git restore --source=<commit> -- path` | The staging area |
| Whole branch is a dead end | commit or stash, then `git switch -` | The branch, which you can revisit |

### Uncommitted edits

[`git restore`](https://git-scm.com/docs/git-restore) without options restores the working tree from the staging area. If the tool already staged its edits, that brings back the staged version, not your checkpoint. Adding `--staged --worktree` resets both from the last commit. A new file that was already staged is deleted by this command, because the last commit does not contain it. It overwrites your own uncommitted edits too, which is why the checkpoint comes first.

### New files

Restoring does not remove untracked files. [`git clean`](https://git-scm.com/docs/git-clean) does, permanently. Always run the dry run `git clean -nd` and read each name. Do not add `-x` casually: it also removes ignored files, which is often where local settings live.

### Park it instead of deleting

[`git stash push -u`](https://git-scm.com/docs/git-stash) saves tracked changes and untracked files, then cleans the folder. Bring them back with `git stash pop`. If the pop hits a conflict, Git keeps the stash entry, so nothing is dropped while you sort it out.

### Commits

[`git revert`](https://git-scm.com/docs/git-revert) records a new commit that reverses an earlier one. It needs a clean working tree. Because history is only added to, it is the right choice for work you already pushed.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) moves the branch back and overwrites tracked files. Uncommitted changes are lost. The manual also warns it may overwrite untracked files. Use it only when you have checked `git status` and mean it.

## Recover a commit you dropped

If you reset away a commit, look at the [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` means where HEAD was one move ago. After more moves, pick the right line from the list. The reflog is local to your clone and entries expire; the manual lists 30 days by default for unreachable entries and 90 for reachable ones. It helps with commits. It is not a backup for work you never committed.

## Prove it in a throwaway repository

Save this as `undo_demo.py`. It needs Python and the `git` program, uses only the standard library, works offline, and creates its own temporary folder that it deletes at the end. It ignores your global Git settings and never touches your project.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Run `python3 undo_demo.py`. A successful run prints:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Look at the last line. The script changed `.env` and no step brought the old value back, because Git never had it. If a setting file matters, copy it somewhere outside the project before a risky session.

## What a Git checkpoint does not cover

- Ignored files, such as `.env` or local databases listed in `.gitignore`.
- Anything outside the repository folder, including global configuration.
- Effects of commands: database changes, sent emails, deployed releases, installed packages.
- Commits already pushed, which others may have fetched.
- A leaked secret. Removing the file does not make the key safe again; revoke it.

For these, the defence comes earlier. Limit what the tool may run, and keep real credentials away from it. Text the tool reads can also try to steer it, which the page on [prompt injection](@guide:prompt-injection) explains. General habits are in [using AI safely](@guide:safety).

## Go deeper: built-in checkpoints and project rules

Some tools keep their own restore points. Claude Code's [checkpointing page](https://code.claude.com/docs/en/checkpointing) says `/rewind` restores files edited through its file editing tools. A file changed only by shell commands is not tracked, and the page states that checkpoints are not a replacement for version control. Other tools differ, so read their documentation before relying on an undo button.

You can also write your Git rules where the tool reads them, for example "do not commit or push without asking". The [CLAUDE.md setup guide](@guide:claude-md-project-setup) shows how for one tool. An instruction is not a lock, so still check `git log` afterwards. The [Claude Code cheat sheet](@res:claude-code) lists the session commands next to the Git habits.

## FAQ

### Do I need GitHub for this?

No. Every command here works in a local repository started with `git init`. A remote adds a copy elsewhere, which helps if your disk fails, but it only contains what you pushed.

### What is the difference between restore, revert and reset?

`restore` changes file contents. `revert` adds a new commit that cancels an earlier one. `reset` moves the branch pointer, and with `--hard` also overwrites your files.

### Should I let the AI tool run Git commands?

Reading commands such as `git status` and `git diff` are low risk. Think before allowing `commit`, and be strict with `push`, `reset` and `clean`, because their effects are harder or impossible to reverse.

### Can I undo changes if I forgot to make a checkpoint?

Partly. Tracked files can go back to the last commit, but that also discards your own uncommitted work in them. Run `git stash push -u` first so nothing is lost, then pick out what you need.
