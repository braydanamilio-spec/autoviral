---
id: claude-api-errors-and-cost
title: Claude API Errors and Cost: Error Codes, Prices, Usage
seo_title: Claude API Error Codes and Cost Calculator
description: Every Claude API error code and what to do next, a stdlib calculator that prices real usage objects, and where to check spend. Prices checked 2026-12-06.
order: 251
category: agents-tools
tags: Claude API|API cost|error codes
tagkeys: claude-api|cost|error-codes
flow: Read status and error type>Retry only if temporary>Log usage from every response>Price it with the calculator>Compare with the Console
glance: Never retry=400, 401, 402, 403, 404, 413|Money errors=400 own limit, 429 tier cap|Truth=Console Cost page
anchors: Claude API error codes|Claude API error 400|Claude API 403|Claude API how to check usage|Claude API cost calculator
sources: Claude API errors|https://platform.claude.com/docs/en/api/errors;;Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude API rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: Usage and Cost API|https://platform.claude.com/docs/en/manage-claude/usage-cost-api;;Claude: streaming messages|https://platform.claude.com/docs/en/build-with-claude/streaming
related: agent-cost, rate-limit-429, caching, tokens
level: Intermediate
value: One table for all Claude API error codes with retry and first-fix columns, a calculator that prices logged usage objects including cache, batch, US-only and Haiku tiers, and a usage check path.
format: troubleshooting
opening: situation
date: 2027-03-24
publish_at: 2027-03-24T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Your script worked yesterday. Today it stops with `400` and a message about usage limits, and you have not changed a line. Or the month ends and the bill is higher than your estimate. Both problems have the same root: the Claude API tells you exactly what went wrong and exactly what you used, but only if you read the right fields.

This guide covers both halves. First, every error code on the official [errors page](https://platform.claude.com/docs/en/api/errors), read on 6 December 2026, with what to do next. Then a small Python calculator that prices the `usage` object the API returns, and the places where you can check your real spending. If you want to forecast what an agent will cost before you build it, read [AI agent cost](@guide:agent-cost) first; this page is the "after" half: price what actually ran.

## Every error code, and what to do next

Each error comes back as JSON with an `error` object holding a `type` and a `message`, plus a `request_id`. Read the type and the message before anything else.

| Status | `error.type` | What it usually means | Retry? | First thing to check |
| --- | --- | --- | --- | --- |
| 400 | `invalid_request_error` | Something in the request format or content is wrong. Also sent when you hit a spend limit **you set yourself** | No | Read the message. A spend-limit message starts with "You have reached your specified" |
| 401 | `authentication_error` | The key is malformed, revoked or expired | No | Is the right key loaded? A message starting "CORS requests are not allowed" means the call came from a browser: send it from your back end |
| 402 | `billing_error` | Billing or payment problem | No | Payment details in the Claude Console |
| 403 | `permission_error` | The key cannot use this resource | No | Organization and workspace settings |
| 404 | `not_found_error` | The resource was not found | No | Endpoint path and any IDs in the URL |
| 409 | `conflict_error` | The request clashes with the current state of a resource | After resolving | What else changed the resource |
| 413 | `request_too_large` | Request is over the size limit (128 MB for Messages) | No | Send less: split the job or shrink large files |
| 429 | `rate_limit_error` | Rate limit, ramp limit or monthly tier spend cap | Depends | `retry-after` header and `error.details.error_code` |
| 500 | `api_error` | Unexpected error inside Anthropic | Yes, unless `x-should-retry: false` | Keep the `request_id` for support |
| 504 | `timeout_error` | The request timed out while processing | With care | Use streaming or batches for long requests |
| 529 | `overloaded_error` | The API is temporarily overloaded for all users | Yes, with backoff | Usually not your request; back off |

A few rows need more than a cell:

- **400 has one common trap.** The errors page lists "prefill not supported": Claude 4.6 and later models reject a request whose last message is a prefilled assistant turn. If you copied old example code, check that first.
- **429 has three causes.** On the Messages API, `error_code` is `enforced_spend_limit_reached` for the tier spend cap and `ramp_limit_exceeded` when usage rose too sharply. The spend-cap 429 has no `retry-after` header and keeps failing until access resumes. Our [429 guide](@guide:rate-limit-429) has a tested retry function, so it is not repeated here.
- **413 never reaches the API.** The page says Cloudflare returns it first on the first-party API.
- **Errors can arrive after a 200.** In a [stream](https://platform.claude.com/docs/en/build-with-claude/streaming), an `error` event can appear mid-way, for example `overloaded_error`. The status was already 200, so status checks miss it. Our [tokens per second guide](@guide:llm-tokens-per-second) shows a parser that raises on it.

**What the SDK already does.** By default the official SDKs retry a failed request up to two times. They follow `x-should-retry` when present, and otherwise retry connection errors, timeouts, 408, 409, 429 and 500 and above. They wait for `retry-after` if sent, or back off from 0.5 to 8 seconds. Do not wrap a second retry loop around that without thinking: you multiply the waits.

## The two money errors look different

This is the part that confuses people most, so here it is on its own:

| Situation | Status | How to recognize it | How to fix |
| --- | --- | --- | --- |
| You set an organization or workspace spend limit and reached it | 400 `invalid_request_error` | Message starts "You have reached your specified API usage limits" (or "workspace API usage limits") | Raise or remove your limit in the Console |
| Your usage tier's monthly cap is reached | 429 `rate_limit_error` | `error_code: enforced_spend_limit_reached`, no `retry-after` | Wait until 00:00 UTC on the 1st, or request a higher tier |

The [rate limits page](https://platform.claude.com/docs/en/api/rate-limits), checked 6 December 2026, lists the monthly caps as $500 for Start, $1,000 for Build and $200,000 for Scale. Custom tier has none. One exception to the table: a limit on the Claude Code workspace can return a 429 with a `retry-after` header instead of the 400. These figures change, so check the page before you plan around them.

## Price what actually ran

Every response has a `usage` object. The rate limits page gives the fields: `input_tokens` (only tokens after the last cache breakpoint), `cache_creation_input_tokens`, `cache_read_input_tokens`, and `output_tokens`. Total input is the sum of the first three. Web search adds a count under `server_tool_use`.

Prices below are from the [pricing page](https://platform.claude.com/docs/en/about-claude/pricing), checked on **6 December 2026**, in USD per million tokens. Prices change: check the page before you rely on them.

| Model | Input | 5 min cache write | 1 h cache write | Cache read | Output |
| --- | --- | --- | --- | --- | --- |
| Claude Opus 5.5 | 4 | 5 | 8 | 0.20 | 20 |
| Claude Sonnet 5.5 | 2 | 2.50 | 4 | 0.10 | 10 |
| Claude Sonnet 5 | 2 | 2.50 | 4 | 0.20 | 10 |
| Claude Haiku 5.5, prompt up to 100,000 tokens | 0.10 | 0.125 | 0.20 | 0.01 | 0.50 |
| Claude Haiku 5.5, prompt over 100,000 tokens | 0.50 | 0.625 | 1 | 0.05 | 2.50 |

The same page says the Batch API costs 50 percent less on input and output, US-only inference (`inference_geo: "us"`) multiplies all token prices by 1.1 on Claude 4.6 and later models, and web search costs $10 per 1,000 searches plus tokens. It also notes that Claude 4.7 and later models use a newer tokenizer that produces about 30 percent more tokens for the same text, which matters if you compare against an older bill. More on counting in [what tokens are](@guide:tokens).

Save as `claude_cost.py`. Edit `PRICES` when the pricing page changes.

```python
import json

# USD per million tokens, Claude API pricing page, checked 2026-12-06.
# (input, 5m cache write, 1h cache write, cache read, output). Re-check before use.
PRICES = {
    "claude-opus-5-5":   (4.00, 5.00, 8.00, 0.20, 20.00),
    "claude-sonnet-5-5": (2.00, 2.50, 4.00, 0.10, 10.00),
    "claude-sonnet-5":   (2.00, 2.50, 4.00, 0.20, 10.00),
    "claude-haiku-5-5":  (0.10, 0.125, 0.20, 0.01, 0.50),   # prompts up to 100,000 tokens
    "claude-haiku-5-5>100k": (0.50, 0.625, 1.00, 0.05, 2.50),
}
WEB_SEARCH_USD = 10 / 1000  # per search, plus tokens

def cost(model, usage, batch=False, us_only=False, cache_ttl="5m"):
    """Price one response from its `usage` object. Returns USD."""
    inp = usage.get("input_tokens", 0)
    write = usage.get("cache_creation_input_tokens", 0)
    read = usage.get("cache_read_input_tokens", 0)
    out = usage.get("output_tokens", 0)
    prompt = inp + write + read  # Haiku 5.5's tier looks at all input tokens
    if model == "claude-haiku-5-5" and prompt > 100_000:
        model = "claude-haiku-5-5>100k"
    p_in, p_w5, p_w1, p_read, p_out = PRICES[model]
    p_write = p_w5 if cache_ttl == "5m" else p_w1
    usd = (inp * p_in + write * p_write + read * p_read + out * p_out) / 1_000_000
    if batch:
        usd *= 0.5   # Batch API: 50% off input and output
    if us_only:
        usd *= 1.1   # inference_geo "us" on models 4.6 and later
    searches = (usage.get("server_tool_use") or {}).get("web_search_requests", 0)
    return usd + searches * WEB_SEARCH_USD

def total_from_log(path, model):
    """Sum a JSONL file where each line is one response's usage object."""
    with open(path) as f:
        return sum(cost(model, json.loads(line)) for line in f if line.strip())
```

Here is a check with real-shaped data. The first `usage` object is copied from the web search example on the pricing page.

```python
# The usage object from the web search example on the pricing page
example = {"input_tokens": 105, "output_tokens": 6039,
           "cache_read_input_tokens": 7123, "cache_creation_input_tokens": 7345,
           "server_tool_use": {"web_search_requests": 1}}
for model in ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"):
    print(f"{model:18} ${cost(model, example):.4f}")

# Same plain request, normal vs Batch API vs US-only inference
plain = {"input_tokens": 1200, "output_tokens": 300}
print(f"sonnet 5.5 plain ${cost('claude-sonnet-5-5', plain):.4f}  "
      f"batch ${cost('claude-sonnet-5-5', plain, batch=True):.4f}  "
      f"us-only ${cost('claude-sonnet-5-5', plain, us_only=True):.5f}")

# Haiku 5.5 tier switch: 99,000 vs 101,000 prompt tokens, 1,000 output
for prompt in (99_000, 101_000):
    u = {"input_tokens": prompt, "output_tokens": 1000}
    print(f"haiku 5.5, {prompt:,} prompt tokens: ${cost('claude-haiku-5-5', u):.4f}")

# A tiny log, one usage object per line: plain, cache read, cache write
with open("usage_log.jsonl", "w") as f:
    for u in (plain,
              {"input_tokens": 50, "cache_read_input_tokens": 20000, "output_tokens": 400},
              {"input_tokens": 80, "cache_creation_input_tokens": 20000, "output_tokens": 350}):
        f.write(json.dumps(u) + "\n")
print(f"log total on claude-sonnet-5-5: ${total_from_log('usage_log.jsonl', 'claude-sonnet-5-5'):.4f}")
```

Our output (macOS 26.5.2, Python 3.15.2, 6 December 2026). This is arithmetic on the prices above, so you should get the same numbers until the prices change:

```text
claude-haiku-5-5   $0.0140
claude-sonnet-5-5  $0.0897
claude-opus-5-5    $0.1693
sonnet 5.5 plain $0.0054  batch $0.0027  us-only $0.00594
haiku 5.5, 99,000 prompt tokens: $0.0104
haiku 5.5, 101,000 prompt tokens: $0.0530
log total on claude-sonnet-5-5: $0.0652
```

Three things stand out:

1. **Cache writes dominate the example.** In the Sonnet 5.5 line, the 7,345 written tokens cost about 26 times more than the 7,123 read tokens. Caching only pays if later calls read that prefix again. Our [prompt caching guide](@guide:caching) explains how to keep it stable.
2. **The Haiku 5.5 cliff is real.** Going from 99,000 to 101,000 prompt tokens makes the call about five times more expensive, because the whole request moves to the higher tier, cache reads included.
3. **One cache write can outweigh many plain calls.** In the three-line log, the request that wrote 20,000 tokens to cache costs more than the other two together.

## How to check your real usage

Your own calculation is an estimate. Anthropic's numbers are the bill. Check them in this order.

1. **Per response.** Log the `usage` object and the `request-id` header from every call. The errors page says every response carries `request-id`; include it when you contact support.
2. **In the Console.** The [Usage and Cost API page](https://platform.claude.com/docs/en/manage-claude/usage-cost-api) names the Console pages: Usage at `platform.claude.com/spending/api-usage` and Cost at `platform.claude.com/spending/cost`. Set your own limit at `platform.claude.com/spending/spend-limits`. The Usage page also has rate limit charts that show your cache rate.
3. **By API, for teams.** Organizations can pull reports with an Admin API key. The page marks the endpoints below as legacy and recommends the newer Usage and Cost Analytics API for new integrations. Individual Console accounts cannot create an Admin API key. We could not run this here, because it needs an admin key:

```sh
curl "https://api.anthropic.com/v1/organizations/usage_report/messages?starting_at=2026-12-01T00:00:00Z&ending_at=2026-12-06T00:00:00Z&group_by[]=model&bucket_width=1d" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

The same page says usage data usually appears within about 30 minutes, cost data is daily, and the most recent bucket can be incomplete. So an alert built on it will always lag a little. Keep the admin key away from your app code; see [storing API keys safely](@guide:api-key-safety).

## Go deeper

**Why your estimate and the Cost page disagree.** The usual suspects: thinking or tool-use tokens you did not count, the tool-use system prompt the API adds (the pricing page lists 286 tokens for Opus 5.5 and Sonnet 5.5 with `auto`), 1-hour cache writes priced as 5-minute ones, Haiku requests that crossed 100,000 tokens, US-only routing, retries that each cost tokens, and Console playground use, which is not tied to an API key. Reconcile one day at a time, grouped by model.

**There is no free tier.** The pricing page says the API has no free tier or self-serve trial, and the minimum credit purchase is $5. If a tutorial says "free", it means a different product.

**My take on limits.** Set your own spend limit well below your tier cap. You then get the friendly 400 with a clear message, under your control, instead of the 429 that locks the whole organization until the next month. Add a per-run budget in code too: compute `cost()` after every call and stop the loop when a run passes a threshold you choose. The forecast model in [AI agent cost](@guide:agent-cost) helps you pick that threshold.

## Pitfalls, and when this does not apply

- **Matching on message text.** The errors page says new `type` values and error codes can appear, and for some APIs only the message tells causes apart. Match on `type` and `error_code`, fall back to the status, and treat unknown codes as "do not retry blindly".
- **Retrying a 400 or 401.** It repeats the mistake and can trip limits. Fix the request or key.
- **Cloud platforms.** On Amazon Bedrock or Google Cloud (Google managed), the cloud provider bills you at its own prices. The table above is for the first-party Claude API.
- **Subscriptions.** Claude app plans have their own limits. This page covers the pay-per-token API only.
- **Fast mode, batches and managed agents** have their own prices and rules. The calculator handles batch and US-only multipliers but not fast mode or session runtime.

**Sources (checked 2026-12-06)**

- Anthropic: [Errors](https://platform.claude.com/docs/en/api/errors), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Rate limits](https://platform.claude.com/docs/en/api/rate-limits), [Usage and Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api), [Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming)

## FAQ

### What does Claude API error 400 mean?

The request has a problem with its format or content, and the message says which. It can also mean you reached a spend limit you set yourself. Read the message; retrying will not help.

### Why do I get 403 with a valid key?

A 403 `permission_error` means the key is valid but not allowed to use that resource. Check the key's workspace and your organization's access settings in the Console. A bad or expired key gives 401 instead.

### Is 529 my fault?

No. It means the API is temporarily overloaded across users. Back off and retry, and keep your retries capped so a long outage does not turn into a retry storm.

### How do I check how much I have spent?

Open the Cost page in the Claude Console. For a live estimate, log the `usage` object of every response and price it with the calculator above. Teams with an Admin API key can pull daily cost reports.

### Do cached tokens count toward rate limits?

On the default limits, cache reads do not count toward input tokens per minute, while cache writes do, according to the rate limits page. They are still billed at the cache read price.
