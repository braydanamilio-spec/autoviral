---
id: review-ai-code
title: How to Review AI-Written Code Before You Trust It
description: Review AI-written code in a fixed order: scope, tests, dependencies, risky lines, then behaviour you run yourself. Includes a Python diff scanner.
order: 221
category: workflows
tags: code review|AI coding|testing
tagkeys: code-review|coding
flow: Check scope>Check tests>Check packages>Read lines>Run it
glance: Read first=changed file list|Red flag=a deleted test|Proof=you ran it
anchors: review AI generated code|how to review AI code|can I trust AI code|AI code review checklist
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Intermediate
value: A review order with stop conditions and a stdlib Python scanner that points at the diff lines to read first.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Your AI tool has just changed several files and reports that everything works. Before you trust it, **check five things in order: the scope of the change, the tests, new dependencies, the risky lines, and the behaviour when you run it yourself**. Stop and send it back as soon as one fails. Do not accept code you cannot explain.

This page is about judging a change. It does not depend on which tool wrote it. If you need an undo route first, set up a [Git checkpoint](@guide:git-for-ai-coding).

## The review checklist

- The changed files match the task, with no unexplained extras.
- No test was deleted, skipped or weakened.
- Every new dependency exists, is the one you meant, and is needed.
- No secrets, disabled security checks or silently swallowed errors.
- You can explain each changed line in your own words.
- You ran the tests and tried the feature, including a bad input.

The order is deliberate. The early checks are quick and can reject a change before you spend time reading it closely.

## 1. Check the scope

```bash
git status --short
git diff HEAD --stat
```

Untracked files are listed by `git status` but are not in `git diff`, as the [git diff manual](https://git-scm.com/docs/git-diff) implies by comparing only commits, the staging area and tracked files. Run `git add -N .` to make new files visible in the diff, and `git reset -q` when you have finished reading. The reset unstages everything and leaves your files alone. Do not skip it: while a new file is only marked this way, `git restore --staged --worktree` and `git reset --hard` delete it, and `git stash` fails. If the tool committed already, use `git diff <checkpoint>..HEAD --stat`.

Ask of each file: why did this need to change? A bug fix that also rewrites configuration, reformats a whole folder or edits a build script deserves a question. Large mixed changes are hard to review. Ask for the unrelated parts to be removed, or split into separate commits.

## 2. Check the tests before the code

Open the test changes first. [GitHub's guide to reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) warns specifically about tests that are removed or skipped to make a build pass. Watch also for an expected value changed to match wrong output, and for a mock that replaces the very thing under test.

[Google's reviewer guide](https://google.github.io/eng-practices/review/reviewer/looking-for.html) asks whether tests would actually fail if the code broke. You can check that directly: undo the fix, keep the new test, and run it. A test that still passes proves nothing about the fix.

Passing tests show only that the tested cases pass. If the same tool wrote both the code and the tests, they can share the same misunderstanding. Add at least one case of your own, taken from the requirement and not from the code.

## 3. Check every new dependency

Look at `requirements.txt`, `pyproject.toml`, `package.json` or their equivalent, and at new import lines. Generated code can name a package or function that does not exist. GitHub's guide also names slopsquatting, which it calls a theoretical attack using fake or malicious packages. The worry is that someone publishes a package under a name that models tend to invent.

Before installing, find the package on its official registry. Confirm the spelling, the project's source link, its maintenance and its licence. Existing is not enough, because a malicious package exists too. Ask whether the standard library or a package you already use would do.

## 4. Scan, then read the risky lines

The script below reads a diff and points to lines that deserve attention first. It uses only the standard library, runs offline and does not execute your code.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Save it as `diff_scan.py` and run `python3 diff_scan.py` with no arguments to scan the built-in sample:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Then run it on your own change, writing the diff outside the project:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

For removed lines the number refers to the old file; for added lines, the new one. A `dependency-file` entry uses 0 because it flags the whole file.

This is a pattern match, not a security tool. It misses logic errors, most secrets and many languages, and it can flag harmless lines. A changed assertion shows as `test-removed` even when the new one is fine. **An empty report does not mean the code is safe.** Delete the diff file afterwards if it may contain private data.

### Read what the scanner cannot judge

Now read the whole diff. For each piece of new logic, ask:

- What happens with empty, missing, very large or hostile input?
- Where does user input reach a database query, a shell command, a file path or a web page?
- Who is allowed to call this, and where is that checked?
- What happens when the network call or the file write fails halfway?
- Does it already exist elsewhere in the project?

Complexity is a finding too. Google's guide counts code that readers cannot understand quickly as too complex, and warns against building for needs you do not have yet. Ask for the simpler version.

## 5. Run it yourself

Run the tests in your own terminal. Then use the feature the way a user would: the normal case, an empty input, a wrong type and a repeated action. Use test data and test credentials, never production ones.

A message saying "all tests pass" is a claim. The output on your screen is the evidence. If the project has no tests, write down the steps you tried and their results, so you can repeat them after the next change. For features that call a model, a few fixed examples help, as in [LLM evals for beginners](@guide:llm-eval).

Running unknown code has its own risk. Read install scripts and new shell commands before running anything, and prefer an isolated environment without real secrets.

## When to reject instead of repair

Send the change back, or start again, when you cannot explain it, when it touches far more than the task, when tests were weakened without a reason, or when fixing it would take longer than rewriting it. Give a precise reason: "the negative amount test was removed, restore it and fix the function".

Match the effort to the risk. A throwaway script on copied data needs a lighter pass. Login, payments, permissions, data deletion and migrations need a person who knows that area. If you are not that person, say so and ask for one.

## Go deeper: a second reviewer

A fresh reviewer helps because it has not followed the reasoning that produced the code. The [Claude Code best practices](https://code.claude.com/docs/en/best-practices) describe reviewing a diff in a fresh subagent, and also warn that a reviewer asked to find problems will tend to find something. Ask it to report gaps that affect correctness, and verify each finding yourself.

A model reviewer can be wrong with confidence, for the reasons in [AI hallucinations](@guide:hallucination). It adds a pair of eyes; it does not carry responsibility. Comments or documents inside the code can also try to steer it, as described in [prompt injection](@guide:prompt-injection).

To choose between assistants, run [the same coding test](@guide:chatgpt-vs-claude-coding) on your own task. For session habits around planning and reading changes, keep the [Claude Code cheat sheet](@res:claude-code) nearby, and see the [first session project](@guide:claude-code) if the terminal workflow is new to you.

## FAQ

### Can I review AI code if I am a beginner?

You can check scope, deleted tests, new packages and behaviour. Ask the tool to explain lines, then confirm the explanation in official documentation. For security or money, get an experienced reviewer.

### Is it enough that the tests pass?

No. Tests cover only the cases written into them. Read what they assert, add your own case and try the feature by hand.

### Should the AI review its own code?

It can catch some mistakes, especially in a fresh session. Treat the result as suggestions. It does not replace your reading and your test run.

### How much code should I review at once?

Little enough to understand fully. If your attention drifts, ask for a smaller change. Several small commits are easier to check and to undo than one large one.
