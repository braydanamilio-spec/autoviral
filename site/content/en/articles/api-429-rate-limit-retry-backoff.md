---
id: rate-limit-429
title: API 429 Rate Limit: Retry With Backoff in Python
description: Wait for Retry-After, otherwise back off with random jitter, and stop on quota errors. A tested stdlib retry function for LLM APIs.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|retry
tagkeys: rate-limit|http-429|retry
flow: Read status and body>Is it retryable?>Use Retry-After>Else back off with jitter>Stop at a budget
glance: First choice=obey Retry-After|Fallback=exponential backoff with jitter|Never retry=spend or quota errors
anchors: 429 rate limit|429 Too Many Requests API|exponential backoff Python|retry with backoff LLM API
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Intermediate
value: A tested retry function with Retry-After parsing, jitter, a time budget and spend-limit detection, plus a table that separates the kinds of 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Got `429 Too Many Requests` from an API? **Wait, then retry a limited number of times.** If the response has a `Retry-After` header, wait at least that long. If it does not, double a base delay after each failure, add randomness and cap it. But read the error body first: some 429s mean a spending or quota limit, and no amount of retrying fixes those.

## What the code actually says

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) defines 429 as the user having sent too many requests in a given time. The response may include `Retry-After`. The standard does not say how a server counts requests or identifies you, so every API has its own rules.

With language model APIs, "too many" is often not about request count. The [Claude API](https://platform.claude.com/docs/en/api/rate-limits) measures requests, input tokens and output tokens per minute. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) lists requests and tokens per minute and per day, among others. [Gemini](https://aistudio.google.com/docs/rate-limits) usually measures requests per minute, input tokens per minute and requests per day, applied per project rather than per API key. Whichever limit you reach first stops you.

So ten very long requests can be limited while a hundred short ones pass. [What tokens are](@guide:tokens) explains the unit, and the [AI token counter](/apps/ai-token-counter/) helps you estimate prompt size.

## Decide before you retry

Walk down this list and stop at the first match.

1. **The body names a spend, quota or billing limit?** Stop and tell a person.
2. **The response says `Retry-After`?** Wait at least that long.
3. **Is the error temporary (429, 500, 502, 503, 504, or Claude's 529)?** Back off with jitter.
4. **Anything else, such as 400, 401 or 403?** Fix the request or the key. Retrying repeats the mistake.
5. **Out of attempts or time?** Give up cleanly and keep the job for later.

| What you see | Meaning | Action |
| --- | --- | --- |
| 429 with `Retry-After` | Temporary rate limit | Wait, then retry |
| Claude `enforced_spend_limit_reached` | Monthly tier spend cap | Stop; no `retry-after` is sent |
| OpenAI `insufficient_quota` or `billing_hard_limit_reached` | Quota or billing | A person must act |
| Claude `ramp_limit_exceeded` | Usage rose too sharply | Wait, then increase gradually |
| OpenAI `slow_down` | Request rate rose too fast | Reduce traffic, ramp up slowly |
| Claude 529 `overloaded_error` | Service overloaded | Back off; it is not your quota |

These names come from the official pages as read on 2026-12-05. Note that Claude's spend cap and its ordinary rate limit share the error type `rate_limit_error`; on the Messages API, `error.details.error_code` tells them apart.

## A retry function you can run

Standard library only. The test doubles raise real `urllib.error.HTTPError` objects, and time is faked, so it runs offline and instantly.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Save it as `retry429.py` and run `python3 retry429.py`. Our run on 2026-12-05 printed:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

For the test, the random function always returns the upper bound, so the numbers repeat. In real use each wait differs.

To call a live API, make `send` a function that does one `urllib.request.urlopen` call with a `timeout` and returns the parsed body. Python raises [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) with `code` and `headers`, which is what the function reads. Network failures and timeouts raise other exceptions that this sample does not catch; decide for yourself whether repeating them is safe.

## Why each line is there

- **`Retry-After` comes in two forms.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) allows a number of seconds or an HTTP date. The parser handles both and ignores junk.
- **Server hint beats your formula.** The sample waits the hinted time plus a little jitter, never less.
- **Jitter spreads clients out.** If many workers fail together and all sleep exactly two seconds, they collide again together.
- **Two limits, not one.** A maximum attempt count and a total time budget. If the server asks for an hour, a web request should not hang for an hour.
- **The last error is re-raised.** Callers can see the real status instead of a vague "failed". Its body has already been read by then, so save it inside `error_codes` if you want to log it.

## Check your SDK before adding a loop

Many SDKs already retry. Anthropic documents that its SDK retries twice by default, covering connection errors, timeouts, 408, 409, 429 and 500 or above, and that it follows `retry-after` and `x-should-retry`. If you wrap that in your own loop of five, one logical request can become fifteen. OpenAI's guide says the same thing in general terms: disable SDK retries or count them in your limits.

Retries also stack across layers. A job queue that retries a worker that retries an SDK multiplies all three. Pick one layer to own retries.

## Stop hitting the limit

Backoff is recovery, not capacity planning.

- **Pace requests.** Claude's page says a per-minute limit may be enforced over shorter intervals, so a burst can fail. Spread the work out.
- **Limit concurrency.** Use a small, fixed number of workers and share one view of the cooldown.
- **Read the remaining-capacity headers.** Claude sends `anthropic-ratelimit-*` headers; OpenAI sends `x-ratelimit-*`. Slow down before reaching zero.
- **Send fewer tokens.** Trim history and unused documents. On the Claude API, tokens read from cache do not count toward the input-token limit for its default limits; see [prompt caching](@guide:caching) and the [caching checklist](@res:caching).
- **Move bulk work off the live path.** Batch APIs have their own limits.
- **Ask for a higher limit** once the traffic is real and smooth.

Remember that failed requests are not free capacity: OpenAI states that unsuccessful requests count toward your per-minute limit, so hammering the endpoint makes things worse.

## Retries and side effects

Repeating a read is harmless. Repeating an action may not be. RFC 9110 lists PUT, DELETE and safe methods as idempotent; POST is not among them. A 429 normally means the request was refused, but a timeout leaves you unsure whether the work happened.

This matters in agent loops. If a [tool-using agent](@guide:function-calling) has already sent an email and the next model request returns 429, retry only the model request. Do not restart the whole loop and send the email again. Record what has been done, using an idempotency key if the target service supports one.

## When this advice does not fit

If a person is waiting on screen, long sleeps are poor service. Show that the service is busy and offer to retry. If you run unattended jobs, for example in a first [automation workflow](@guide:automation), put the failed item in a queue and alert someone when it keeps failing.

## Go deeper

Claude's documentation says its API uses a **token bucket**: capacity refills continuously up to the maximum instead of resetting at fixed moments. A refill model rewards steady traffic and punishes bursts.

Claude also describes **ramp limits**, which can return 429 while you are still under your per-minute limits, because usage grew sharply. The advice is to hold at a level that succeeds and then raise it step by step.

For output tokens, the same page says `max_tokens` does not count toward the Claude output limit; only tokens actually generated do. Do not assume other providers calculate it the same way.

Finally, log every 429 with the time, model, error code, wait chosen and the request id if present. Count them per hour. A rare one is normal; a steady stream means the design needs pacing, not more retries. Long agent runs make this likelier because history grows, as shown in [AI agent cost](@guide:agent-cost).

## Frequently asked questions

### How long should I wait after a 429?

Use `Retry-After` when present. Without it, start around a second, double each time, add random jitter and cap both the single wait and the total. The numbers in the sample are examples, not provider rules.

### Why do I get 429 when I send few requests?

You may have hit a token or daily limit, a short burst limit, a ramp limit, or a spend or quota limit. The error body and headers usually say which.

### Does creating another API key help?

Not where limits apply to the organization or project. Claude sets them at organization level, Gemini per project, and OpenAI per organization and project.

### Should I retry forever?

No. Cap attempts and total time, then save the work and report the failure.

### Is 429 the same as 503 or 529?

No. 429 is about your usage. 503 and Claude's 529 point to a service that is temporarily unable or overloaded. Both can be retried with backoff.
