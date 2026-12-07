---
id: ai-crawlers
title: Block AI Crawlers in robots.txt, Keep AI Search
description: Which AI bots train, which ones search, a copy-paste robots.txt, and a Python check, because the standard library can answer differently by version.
order: 201
category: workflows
tags: robots.txt|AI crawlers|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Pick your goal>Look up bot names>Write robots.txt>Run the check>Read server logs
glance: Training=GPTBot, ClaudeBot|Search=OAI-SearchBot, Claude-SearchBot|Not a=security barrier
anchors: block AI crawlers|robots.txt for AI bots|block GPTBot|what is llms.txt
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: Beginner
value: A robots.txt that separates training bots from search bots, a runnable RFC 9309 matcher, and a measured result showing Python 3.9.6 and 3.15.2 read the same file differently.
format: mini-project
opening: question
date: 2026-12-30
publish_at: 2026-12-30T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

How do you keep your writing out of AI training data while still being cited when people ask ChatGPT or Claude? Short answer: in `robots.txt`, **block the training bots** (`GPTBot`, `ClaudeBot`, the `Google-Extended` token) and **leave the search bots alone** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Put this file at the root of your domain:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Change `/private/` and the sitemap address to yours. If you prefer a form, use our [robots.txt and llms.txt generator](/apps/llms-txt-robots-generator/).

## What each bot does

This table summarises each company's own documentation, read on 5 December 2026. Names and policies change, so open the source before editing a live file.

| robots.txt name | Company | Documented purpose | Note |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Content that may be used for training | Set independently of the search bot |
| `OAI-SearchBot` | OpenAI | Show pages in ChatGPT search | Opting out removes you from search answers; navigational links can remain |
| `ChatGPT-User` | OpenAI | Fetches a user asked for | robots.txt "may not apply" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Content that may contribute to training | `Crawl-delay` is supported |
| `Claude-SearchBot` | Anthropic | Improve search results | Blocking may reduce visibility |
| `Claude-User` | Anthropic | Fetch pages to answer a user | Blocking stops that retrieval |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Training future Gemini models and [grounding in Gemini products](https://developers.google.com/crawling/docs/google-extended); no effect on Google Search | No separate HTTP user agent; blocking it may remove you as a source there |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Perplexity search results | Stated as not used to train foundation models |
| `Perplexity-User` | Perplexity | Fetches a user asked for | Stated to generally ignore robots.txt |

The user-initiated rows show the limit: robots.txt does not guarantee that no machine ever reads a page.

## Three things robots.txt cannot do

- **It is not security.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) says these rules are not a form of access authorization. Private material belongs behind a login.
- **It does not remove pages from Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) says a blocked URL can still be indexed if others link to it. Use `noindex` or a password for that.
- **It does not pull back data already collected.** Anthropic describes blocking `ClaudeBot` as a signal to exclude **future** material from training datasets.

## The trap in rule order

RFC 9309 says the **longest matching rule** wins, and when an `Allow` and a `Disallow` are equivalent, `Allow` should be used. Many people assume the first line wins.

We ran one file through `urllib.robotparser` from the [Python standard library](https://docs.python.org/3/library/urllib.robotparser.html). It lists `Disallow: /private/` before `Allow: /private/press/`:

| Python | May a search bot read `/private/press/a`? |
| --- | --- |
| 3.9.6 | No (the earlier rule wins) |
| 3.15.2 | Yes (longest match) |

We only tested these two versions, on macOS. The practical point: do not trust a checker until you know how it matches rules. To be safe with both readings, put the narrow `Allow` line **before** the broad `Disallow`.

## Check your own file in five minutes

The script below uses only the standard library. Replace `ROBOTS` with your file and run `python3 check_robots.py`. The `rfc` column is our short matcher written from RFC 9309 (enough for `*` and `$`). The `stdlib` column is whatever your Python answers.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

What to look for with the sample file (your values depend on your own rules): `GPTBot` should be `False` for every path, and `OAI-SearchBot` should be `True` for `/guide/`. If the two columns differ, your file depends on who reads it, so reorder the lines.

One easy mistake: when a bot has its own group, it uses **only** that group and does not add the `*` rules. In the sample above `GPTBot` is blocked everywhere, so nothing is lost. If you create a group just to add `Crawl-delay`, copy your `Disallow` lines into it.

## Do you need llms.txt?

[llms.txt](https://llmstxt.org/) is a **proposal** published in September 2024: a Markdown file, usually at your site root, with a required H1 title, then an optional summary and link lists. It blocks nothing.

For Google Search, the [official documentation](https://developers.google.com/search/docs/appearance/ai-features) says these files are not used and neither help nor harm rankings. Treat it as an extra for tools that choose to read it, not as an SEO trick.

## Go deeper

After deploying, open `https://example.com/robots.txt` (with your own domain) and confirm the server returns the right text. Under RFC 9309 crawlers should not use a cached copy for more than 24 hours unless the file is unreachable, and OpenAI notes that search changes take about 24 hours.

Then read your server logs. A user-agent string can be faked, so if you filter at the firewall, compare against the IP lists a company publishes (OpenAI and Perplexity do). Anthropic notes that IP blocking may not reliably preserve your opt-out.

Related reading: [using AI safely](@guide:safety), [what tokens are](@guide:tokens), [what MCP is](@guide:mcp), [AI privacy settings](@guide:ai-privacy-checklist) and [AI hallucinations](@guide:hallucination).

## Frequently asked questions

### Does blocking GPTBot cost me ChatGPT traffic?

OpenAI documents `GPTBot` and `OAI-SearchBot` as independent settings. Blocking the first while allowing the second is a valid setup.

### Does blocking Google-Extended hurt Google rankings?

Google describes `Google-Extended` as a control token, separate from `Googlebot`, which serves Search. Do not block `Googlebot` if you want to stay on Google.

### What if I want to block every AI bot?

The table covers only OpenAI, Anthropic, Google and Perplexity. Add those names to a `Disallow: /` group, plus others you find in your logs; robots.txt cannot guarantee every AI bot is blocked. You trade away citations in AI search, and user-initiated fetches may still happen.

### How often should I review the file?

Every few months. Companies can add bot names, and a name you did not list falls into the `*` group.
