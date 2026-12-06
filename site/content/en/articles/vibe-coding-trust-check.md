---
id: vibe-coding-checklist
title: Vibe Coding: A Trust Check Before You Run the Code
seo_title: Vibe Coding Checklist: Score AI Code Before You Run It
description: Vibe coding is fast, but trust is a separate step. A 6-point check and a stdlib Python script that scores a snippet for tests, secrets and imports.
order: 246
category: workflows
tags: vibe coding|AI coding|testing
tagkeys: vibe-coding|coding|ai-testing
flow: Paste the snippet>Score it offline>Fix every STOP>Check each import>Run in a sandbox
glance: Vibe coding=not reading the code|Script reads=tests, secrets, imports|STOP=do not run
anchors: vibe coding checklist|is vibe coding safe|vibe coding tutorial|check AI generated code before running
sources: Simon Willison: Not all AI-assisted programming is vibe coding|https://simonwillison.net/2025/Mar/19/vibe-coding/;;Spracklen et al.: package hallucinations by code LLMs (arXiv 2406.10279)|https://arxiv.org/abs/2406.10279;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub Docs: About secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;Python docs: ast module|https://docs.python.org/3/library/ast.html;;Python docs: sys.stdlib_module_names|https://docs.python.org/3/library/sys.html#sys.stdlib_module_names
related: review-ai-code, git-for-ai-coding, claude-code-best-practices, api-key-safety, python-venv, claude-code
level: Beginner
value: A stdlib Python scorer that reads a pasted snippet without running it (tests, hard-coded secrets, non-stdlib imports, risky calls), real output from four samples, and a reasoned view on where the score misleads.
format: experiment
opening: quote-from-docs
date: 2027-03-17
publish_at: 2027-03-17T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

In February 2025 Andrej Karpathy named a new habit: you "forget that the code even exists" and let the AI drive. Simon Willison, who [quotes that post](https://simonwillison.net/2025/Mar/19/vibe-coding/), gives the plain version: building software with a model **without reviewing the code it writes**. That is vibe coding. It is fun, and for small things it works. The risky moment is not the writing. It is the second you paste the result into a real project and press run.

This guide gives you a short check for that second, plus a Python script that scores a snippet **without running it**. It takes about two minutes per snippet. It will not make the code safe. It tells you whether you have earned the right to run it yet.

## Vibe coding or AI-assisted coding?

The difference is not the tool. It is what you do afterwards. Willison draws the line clearly: if you review the code, test it and can explain it, the model's part is "immaterial". That is normal software work. If you accept code you have not read, you are vibe coding.

Vibe coding is fine when the stakes are low; Willison's advice is to keep it to low-stakes projects. He also lists the ways it bites: leaked API keys, private data leaving your machine, and usage bills with no limit. Our view: keep vibe coding, but put a gate between "the chat produced it" and "it runs on my machine with my keys". This article is that gate for a single snippet. For a change that touches many files, use the diff-based [review order for AI-written code](@guide:review-ai-code) instead.

## The six-point trust check

Ask these before you run anything a chat gave you. The script below answers the first five automatically, so you only think hard about the last one.

| # | Question | Why it matters | Script check |
| --- | --- | --- | --- |
| 1 | Does it even parse? | A long answer can stop mid-line, and it may still look complete | `ast.parse` fails, score 0 |
| 2 | Is there any test or assert? | Without one, "it works" means "it ran once" | No `test_` function and no `assert` |
| 3 | Is a secret written into the code? | A key in code can end up in Git history, logs and shared screens | Named like key/token/password with a literal string, or a known key format |
| 4 | Which imports are not in the standard library? | Each one is a package you must install and trust | Compared with `sys.stdlib_module_names` |
| 5 | Does it run code, switch off checks or hide errors? | These lines turn a small bug into a big one | `eval`, `exec`, `os.system`, `pickle.load`, `shell=True`, `verify=False`, `except: pass` |
| 6 | Can I explain every line? | The script cannot judge logic or intent | You do this one |

## The scorer

Save this as `snippet_score.py`. It uses only the standard library and never executes the snippet. It parses it into a syntax tree with Python's `ast` module and looks at the shape.

```python
import ast
import re
import sys

SECRET_NAME = re.compile(r"(?i)(api_?key|secret|token|passw(or)?d|private_?key)")
SECRET_VALUE = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
RISKY_CALLS = {"eval", "exec", "os.system", "pickle.load", "pickle.loads", "__import__"}
RISKY_ARGS = {"shell": True, "verify": False}  # subprocess(shell=True), requests(verify=False)


def call_name(node):
    """Return 'os.system' for os.system(...), 'eval' for eval(...)."""
    f = node.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
        return f.value.id + "." + f.attr
    return ""


def score(source):
    """Read a Python snippet without running it. Return (score, findings)."""
    try:
        tree = ast.parse(source)
    except SyntaxError as err:
        return 0, [("STOP", f"does not parse: line {err.lineno}: {err.msg}")]
    found, points = [], 100
    stdlib = getattr(sys, "stdlib_module_names", set())  # Python 3.10+
    has_tests = False
    third_party = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            has_tests = True
        elif isinstance(node, ast.Assert):
            has_tests = True
        elif isinstance(node, ast.Import):
            names = [a.name.split(".")[0] for a in node.names]
            third_party.update(n for n in names if n not in stdlib)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            name = node.module.split(".")[0]
            if name not in stdlib:
                third_party.add(name)
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            value = node.value.value
            for target in node.targets:
                if (isinstance(target, ast.Name) and isinstance(value, str)
                        and SECRET_NAME.search(target.id) and len(value) >= 8):
                    found.append(("STOP", f"line {node.lineno}: hard-coded value in {target.id}"))
                    points -= 40
        elif isinstance(node, ast.Call):
            name = call_name(node)
            if name in RISKY_CALLS:
                found.append(("READ", f"line {node.lineno}: {name}() runs or loads code"))
                points -= 15
            for kw in node.keywords:
                if (kw.arg in RISKY_ARGS and isinstance(kw.value, ast.Constant)
                        and kw.value.value is RISKY_ARGS[kw.arg]):
                    found.append(("READ", f"line {node.lineno}: {kw.arg}={kw.value.value}"))
                    points -= 15
        elif isinstance(node, ast.ExceptHandler):
            if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                found.append(("READ", f"line {node.lineno}: error swallowed (except: pass)"))
                points -= 10
    for lineno, line in enumerate(source.splitlines(), 1):
        if SECRET_VALUE.search(line):
            found.append(("STOP", f"line {lineno}: looks like a real key format"))
            points -= 40
    if not has_tests:
        found.append(("READ", "no test function or assert found"))
        points -= 25
    for name in sorted(third_party):
        found.append(("CHECK", f"import {name}: not stdlib, verify it on the registry"))
    points -= min(20, 5 * len(third_party))
    order = {"STOP": 0, "READ": 1, "CHECK": 2}
    return max(0, points), sorted(found, key=lambda f: order[f[0]])


def verdict(points, found):
    if any(level == "STOP" for level, _ in found) or points < 50:
        return "do not run: fix or regenerate"
    if points < 80:
        return "read every flagged line first"
    return "run in a sandbox, then read it"


SAMPLES = {
    "clean": '''
import json

def total(items):
    return sum(i["price"] * i["qty"] for i in items)

def test_total():
    assert total([{"price": 2, "qty": 3}]) == 6
    assert total([]) == 0
''',
    "typical": '''
import requests
from fastcsv_helper import load

API_KEY = "demo-not-a-real-key-123"

def fetch(url):
    try:
        return requests.get(url, headers={"x-key": API_KEY}, verify=False).json()
    except Exception:
        pass
''',
    "no-tests": '''
import csv
import subprocess
from rich import print

def convert(path):
    subprocess.run(["sort", "-u", path], check=True)
    with open(path, newline="") as f:
        return list(csv.DictReader(f))
''',
    "cut-off": '''
def report(rows):
    for row in rows:
        print(row[
''',
}

if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if not a.startswith("-")]
    jobs = {p: open(p, encoding="utf-8").read() for p in paths} or SAMPLES
    for label, source in jobs.items():
        points, found = score(source)
        print(f"{label}: {points}/100 -> {verdict(points, found)}")
        for level, text in found:
            print(f"  {level:5} {text}")
    if not paths:
        assert score(SAMPLES["clean"])[0] == 100
        assert score(SAMPLES["cut-off"])[0] == 0
```

The weights are our opinion, not a standard: a secret costs 40, a missing test 25, a risky call 15, a swallowed error 10, each unknown package 5 (up to 20). Any `STOP` line forces the verdict "do not run", whatever the number says.

## What it printed in this run

We ran `python3 snippet_score.py` with no arguments on macOS 26.5.2 with Python 3.15.2. It scores four built-in samples: a clean helper with tests, a typical chat answer, a script without tests, and an answer that was cut off.

```text
clean: 100/100 -> run in a sandbox, then read it
typical: 0/100 -> do not run: fix or regenerate
  STOP  line 5: hard-coded value in API_KEY
  READ  line 10: error swallowed (except: pass)
  READ  line 9: verify=False
  READ  no test function or assert found
  CHECK import fastcsv_helper: not stdlib, verify it on the registry
  CHECK import requests: not stdlib, verify it on the registry
no-tests: 70/100 -> read every flagged line first
  READ  no test function or assert found
  CHECK import rich: not stdlib, verify it on the registry
cut-off: 0/100 -> do not run: fix or regenerate
  STOP  does not parse: line 4: '[' was never closed
```

Line numbers count from the first line inside each sample string, which is blank, so `def` sits on line 2. Your output should match on any recent Python. One thing can differ: the standard library list changes between Python versions, so a module may move between `CHECK` and silent.

## Score your own snippet

Paste the chat's answer into a file next to the script and pass the file name. Here is a small one we tried:

```sh
cat > chat_snippet.py <<'EOF'
import os

def calc(expr):
    return eval(expr)

def test_calc():
    assert calc("2 + 3") == 5
EOF
python3 snippet_score.py chat_snippet.py
```

Output in this run:

```text
chat_snippet.py: 85/100 -> run in a sandbox, then read it
  READ  line 4: eval() runs or loads code
```

Look at that result carefully. It scored 85 and got the friendly verdict, yet `eval` on a string a user can type is one of the worst lines you can ship. This is the honest weakness of any score: it counts patterns, it does not know where the input comes from. If your snippets ever take user input, move `eval` and `exec` into the `STOP` group. Tune the weights to your risk, and treat the verdict as the minimum next step, never as approval.

## Go deeper: why these checks, and their limits

**Why a syntax tree, not a text search.** A regular expression sees `eval(` inside a comment or a string and raises a false alarm. `ast` sees only real calls, assignments and imports. The [Python docs](https://docs.python.org/3/library/ast.html) also note two limits worth knowing: a tree that parses may still fail to compile, and a very large or deeply nested input can crash the interpreter. So run the scorer on snippets, not on huge generated files from strangers.

**Why imports get their own line.** Models sometimes name packages that do not exist. A study of 576,000 generated code samples found hallucinated packages in at least 5.2% of cases on average for commercial models and 21.7% for open-source ones, with 205,474 unique invented names ([Spracklen et al., arXiv 2406.10279](https://arxiv.org/abs/2406.10279)). GitHub's guide on [reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) tells you to watch for such packages and describes slopsquatting as "a theoretical attack" using fake or malicious packages. That is why every non-stdlib import is a `CHECK`: look it up on the official registry before `pip install`, and install into a [virtual environment](@guide:python-venv), not your system Python. The stdlib list comes from `sys.stdlib_module_names` (Python 3.10 and later). It lists only top-level packages and includes modules your platform may lack, per the [sys docs](https://docs.python.org/3/library/sys.html#sys.stdlib_module_names).

**Why secrets are a hard stop.** The [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) recommends catching secrets on the developer's machine, before commit, and using more than one detection tool. Our five patterns are a first net, not a scanner. Add a real one as a pre-commit hook, and know that [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) runs for free on public repositories. The fix for a hard-coded key is always the same: move it to an environment variable, as in [storing API keys safely](@guide:api-key-safety), and rotate the key if it was ever pasted into a chat or a commit.

**Why "has an assert" is a weak signal.** The test check only asks whether a test exists. A test that asserts `True` passes the check. Read what the test claims, then run it yourself; a chat saying "all tests pass" is a claim, not evidence.

## Pitfalls, and when this does not apply

- **Python only.** The tree parser reads Python. For JavaScript or shell, only the key-format pattern still works. Use the [diff scanner](@guide:review-ai-code) or a linter for your language.
- **A clean score is not a safe snippet.** It misses logic errors, wrong maths, SQL built from strings, file paths from user input, and network calls to places you did not expect.
- **False alarms happen.** A variable called `token_count = "unknown value"` trips the secret rule. Read the line, then move on.
- **It does not replace a sandbox.** Even at 100, run new code first in a throwaway folder with test data and no real keys. Make a [Git checkpoint](@guide:git-for-ai-coding) before it touches a real project.
- **When the stakes are high, skip the shortcut.** Payments, logins, permissions and data deletion need a person who knows that area, not a score.
- **When it is overkill:** a one-line answer to "how do I reverse a list" does not need this. Use it when the snippet will touch files, the network, money or your keys.

If you write code with an agent in the terminal rather than a chat window, the same gate applies to each change it proposes; see the [Claude Code first project](@guide:claude-code) and keep the [Claude Code cheat sheet](@res:claude-code) nearby.

## FAQ

### Is vibe coding bad?

No. For low-stakes projects it is a fast way to try an idea. It becomes a problem when unreviewed code reaches other people, real data or paid services. The check above is the step that keeps it in the low-stakes zone.

### Does the script run my code?

No. It calls `ast.parse`, which builds a syntax tree and returns it. Nothing in the snippet is executed, imported or installed. Very large inputs can still crash the parser, so keep it for snippets.

### Why does it flag `requests`? It is a real package.

The script cannot know which packages are real. It only knows what ships with Python. A `CHECK` means "confirm this name on the registry and decide if you trust it", which takes a minute for a well-known package.

### Can I use it on code from Copilot or Claude Code?

Yes, on any Python text. For multi-file changes, a diff-based review fits better, because it also catches deleted tests and edited dependency files.

### What score is good enough?

There is no safe number. Treat 80 and above as "run it in a sandbox", 50 to 79 as "read every flagged line first", and anything with a `STOP` as "do not run". Then raise the bar for anything that handles user input.
