---
id: ai-regex
title: Write a Regex with AI, Then Test It Before You Use It
seo_title: Write Regex with AI and Test It Before Using It
description: Ask AI for a regex the right way, then test it with a stdlib Python harness: match and reject cases, hidden traps and a slow-pattern timeout.
order: 224
category: prompting
tags: regex|AI coding|testing
tagkeys: regex|ai-coding|ai-testing
flow: Describe the format>List examples>Ask for a pattern>Run the tests>Time the worst case
glance: Ask with=examples to match and reject|Check with=re.fullmatch|Watch for=slow backtracking
anchors: write regex with AI|AI regex generator|test a regex|regex from a prompt
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Beginner
value: A runnable stdlib harness showing a plausible regex that accepts two inputs it should reject, plus a timeout test that catches a runaway pattern.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

```text
^ORD-\d{4}-\d{4}$
```

That line looks like a correct pattern for an order code such as `ORD-2026-0042`. In Python with `re.match`, it also accepts the code followed by a newline, and a code typed with Arabic-Indic digits. So the short answer to **how to write a regex with AI** is this: give the AI the exact format plus examples that must match and must not match, ask for a pattern for your language, then run those examples as tests before the pattern touches real data. Also time it against a long input that almost matches.

This guide builds that test in one Python file. It uses the standard library only and needs no network.

## Why a regex from AI needs a test

A regular expression is dense. One character changes what it accepts, and a wrong pattern usually raises no error. It just lets bad data in, or drops good data. An AI assistant can produce a pattern that reads well and still misses your rules, the same way it can state a [wrong fact with confidence](@guide:hallucination). It cannot know rules you never told it.

The good news is that a regex is one of the easiest things to verify. For any input the answer is yes or no. You do not need to trust the explanation that comes with the pattern. You need cases.

## Step 1: write the rules before the prompt

Take a minute and write the format in plain sentences. For the order code:

- It starts with the capital letters `ORD`.
- Then a hyphen, four digits, a hyphen and four digits.
- Digits means 0 to 9 only.
- Nothing may come before or after, including spaces and newlines.

Then list examples on both sides. Rejections matter most, because a pattern that accepts everything passes every positive example.

| Input | Should match | Rule it probes |
| --- | --- | --- |
| `ORD-2026-0042` | Yes | Normal case |
| empty text | No | Nothing typed |
| `ORD-2026-42` | No | Too few digits |
| `ORD-2026-00421` | No | Too many digits |
| `ord-2026-0042` | No | Lowercase |
| `ORD-2026-0042` plus a space | No | Trailing characters |
| `ORD-2026-0042` plus a newline | No | Trailing line break |
| Arabic-Indic digits | No | "Digit" wider than 0-9 |

## Step 2: ask the AI

Say which language or tool will run the pattern, because regex dialects differ. A pattern written for JavaScript may behave differently in Python, in a database or in a text editor.

```text
Write a regular expression for Python 3, used with re.fullmatch.
Format: ORD, hyphen, 4 digits, hyphen, 4 digits. Digits are ASCII 0-9 only.
Must match: ORD-2026-0042, ORD-1999-0000
Must NOT match: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (trailing space)
Avoid nested repetition. Explain each part in one line.
Then list five more inputs that might break your pattern.
```

[Anthropic's prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) describes examples as one of the most reliable ways to steer output, and suggests asking the model to check its answer against test criteria. That helps, but the model checking itself is not a test. The last line of the prompt is only a source of extra case ideas. Decide the expected answer for each one yourself. For more on structuring requests, see [how to write better prompts](@guide:prompts), or draft one in the [prompt builder](/apps/prompt-builder/).

Do not paste real customer records as examples. Invent values with the same shape, as the [safe AI use checklist](@res:safety) advises for private data in general.

## Step 3: run the tests

In the file below, `DRAFT` is a pattern **written by hand to illustrate a plausible first answer**. No model produced it, and it says nothing about any product. Replace it with whatever your assistant returns. Save the file as `regex_test.py` and run `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

It prints:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

The run takes about two seconds because the risky pattern is stopped by the timeout.

## Step 4: read the two failures

**The newline.** The [Python documentation](https://docs.python.org/3/library/re.html) says `$` matches at the end of the string, or just before a newline at the end. So `^...$` with `re.match` accepts a code that carries a line break. `re.fullmatch` asks for the whole string to match, which is what a validator needs.

**The digits.** The same documentation says that for text patterns, `\d` matches any Unicode decimal digit, not only 0 to 9. Write `[0-9]`, or pass the `re.ASCII` flag, when a downstream system expects plain digits.

Neither failure is visible when you try only the normal case. Both appear because the case list was written from the rules, not from the pattern.

If you actually want Unicode digits, change the expected value in the case list. The test records your decision; it does not make it for you.

## Step 5: time the worst case

Some patterns are correct and still dangerous. Many regex engines work by backtracking: when a match fails, they try other ways to split the text. [OWASP's page on ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) explains that for certain patterns the number of paths grows exponentially with input length. Its warning sign is a repeated group that contains another repetition, or overlapping alternatives, such as `(a+)+$`.

`(\w+\s?)+` has that shape. The space is optional, so a run of letters can be split between rounds of the group in a huge number of ways. With 40 letters followed by `!`, the match did not finish within the two seconds allowed. The rewrite `\w+(?:\s\w+)*` requires a separator before each new word, which removes the ambiguity.

The two patterns are not identical. The risky one accepts a trailing space and the safer one does not. Whenever you replace a pattern for speed, rerun the match and reject cases to see what else changed.

A timeout test is evidence about the inputs you tried, not a proof. Try long runs of each character class your pattern repeats, each ending in a character that forces failure.

## Ask for a repair, not a new guess

When a case fails, send back the pattern, the failing input, what happened and what you expected:

```text
Pattern: ^ORD-\d{4}-\d{4}$  used with re.match
Input: "ORD-2026-0042\n"  got: match  expected: no match
Fix only this, and explain which part caused it.
```

After the repair, run **all** cases again. A fix for one input can break another. This is the same habit as [testing a prompt before changing it](@guide:llm-eval), only cheaper, because grading is exact.

Keep the cases next to the code. When someone later edits the pattern, the old rules are still checked. If you use a coding assistant inside your project, the [Claude Code beginner guide](@guide:claude-code) shows how to let it run such a file for you; read its changes to the cases as carefully as its changes to the pattern.

## When a regex is the wrong tool

Use a parser or a library when the input has nesting or a published grammar, such as HTML, JSON or CSV with quoted fields. For dates, a pattern can check the shape, but not that 30 February does not exist; parse the value with `datetime`. For email addresses, a loose shape check plus a confirmation message tells you more than a very long pattern.

## Go deeper

**Escaping.** Write Python patterns as raw strings, `r"..."`, so backslashes reach the regex engine unchanged. If you build a pattern from user text, pass that text through `re.escape`.

**Length limits.** Check the length of the input before matching. It is a cheap limit on how bad a slow pattern can get, though exponential patterns can stall on short inputs too, as the 40-letter case shows.

**Random inputs.** Beyond hand-picked cases, generate many strings from the characters your format uses, and compare the regex with a second, plainer check written with `split` and `isdigit`. Remember that `isdigit` also accepts non-ASCII digits, so test `isascii` too.

**Other engines.** This harness tests Python behavior only. If the pattern will run in a browser or a database, run the same cases there.

## Key takeaways

- Write the rules and the reject cases before you read the AI's pattern.
- Validate with `re.fullmatch`, and use `[0-9]` when you mean ASCII digits.
- Treat nested or overlapping repetition as a reason to run a timeout test.
- Rerun every case after any change, however small.
- Keep the test file next to the code that uses the pattern.

## FAQ

### Can I trust a regex that AI explains clearly?

Not on the explanation alone. A clear explanation can describe what the author intended and not what the engine does. Run cases.

### How many test cases are enough?

There is no fixed number. Cover each rule with at least one input that breaks only that rule, plus empty input, extra characters at both ends and a long near-match.

### Is it safe to paste my data into the prompt?

Use invented values with the same shape. Read the service's data terms before sharing anything real, and see how this site uses AI on the [AI content page](@page:ai).

### What if I do not use Python?

The method is the same: a list of inputs with expected results, run in the engine that will use the pattern.

Next: practise on one format from your own work. You are done when you can say which rule each rejected case protects.
