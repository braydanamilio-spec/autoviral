---
id: webhook
title: What Is a Webhook? Verify Its Signature Safely
description: A webhook is a service calling your URL when something happens. Build a safe receiver in Python: HMAC signature, raw body, replay and duplicate checks.
order: 229
category: workflows
tags: webhook|HMAC|security
tagkeys: webhook|hmac|security
flow: Event happens>Sender signs the body>You verify the raw bytes>Check age and event ID>Queue, then reply 2xx
glance: Verify first=before parsing or acting|Compare with=hmac.compare_digest|Also handle=replays and duplicates
anchors: what is a webhook|verify webhook signature|webhook HMAC Python|webhook replay attack
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Intermediate
value: A tested stdlib receiver that checks GitHub's published test vector and then exercises tampering, replay, duplicate, malformed-header and key-rotation cases offline.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Your shop's order system needs to know the moment a payment clears, so you give the payment service a URL on your server. From then on, anyone who learns that URL can also send it a message saying "paid". That is the whole webhook problem in one scene.

A **webhook** is an HTTP request, usually a `POST`, that a service sends to your URL when something happens. To accept it safely: compute an HMAC of the **raw request body** with the secret you share with the sender, compare it in constant time with the signature header, reject old or repeated deliveries, and only then act. In this mini-project you build those checks and attack them yourself.

## Webhook or polling?

With a normal [API](@guide:what-is-api) call, your program asks and the service answers. To learn about new events that way you must keep asking, which is called polling. A webhook turns the direction around.

| | Polling an API | Receiving a webhook |
| --- | --- | --- |
| Who starts | You | The sender |
| You need | A scheduler | A public HTTPS address |
| Main risk | Wasted calls, [rate limits](@guide:rate-limit-429) | Forged, repeated or missed deliveries |
| How you catch up | Next poll | Sender retries or a redelivery tool, if offered |

In no-code tools, a webhook is often the trigger that starts a workflow. If that is your case, begin with [AI automation basics](@guide:automation) and the [first automation planner](@res:automation), and check which signature checks your tool performs.

## How the signature works

You and the sender share a secret. The sender runs the body through HMAC with SHA-256, using that secret as the key, and puts the result in a header. You repeat the calculation. A match shows the sender knew the secret and the signed bytes were not changed. It does not hide the content; HTTPS does that job.

Providers differ, so copy the exact recipe from your provider's page:

| Provider | Header | What is signed |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, value starts `sha256=` | The payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, with `t=` and `v1=` entries | Timestamp, a dot, then the raw body |

Where the provider ships an official library, prefer it. Stripe recommends its own libraries over a manual check. Writing the check once by hand is still the fastest way to understand what can go wrong.

## The project: what you will build

Our demo uses its own header, `t=<seconds>,v1=<hex>`, shaped like Stripe's idea. It is **not** a drop-in verifier for any provider. The steps in order:

1. Refuse a missing secret and an oversized body.
2. Parse the header strictly: one timestamp, at least one signature.
3. Compute the HMAC over the bytes exactly as received.
4. Compare with `hmac.compare_digest`.
5. Check the timestamp is within five minutes.
6. Only now parse the JSON and read the event ID.
7. Queue new events once, and answer quickly.

## The code (runnable)

Python 3.9 or later, standard library only, no network. The clock is passed in as a number so each run behaves the same. The first check reproduces the test secret, payload and signature that GitHub publishes.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Save it as `hook.py` and run `python3 hook.py`. Output of our run on 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Read the results

**Body changed.** Altering the amount breaks the signature.

**Re-serialised JSON.** The data is identical, but spacing differs, so the bytes differ. This is the mistake to watch for in web frameworks: they parse the body for you, and you then sign your own rewritten version. Stripe's page says plainly that it needs the raw body. Read the bytes first, verify, then parse.

**Non-ASCII signature.** According to the [hmac documentation](https://docs.python.org/3/library/hmac.html), `compare_digest` accepts text only if it is ASCII. Encoding both sides to bytes means a strange header is rejected instead of raising an error. Do not use `==`, which can leak timing information.

**Old key plus new key.** The header may carry several signatures, and one match is enough. Stripe describes this during secret rotation.

**Same delivery again.** It returns 200 but queues nothing. A duplicate is not an attack by itself; answering with an error may only invite more retries.

## Replay and duplicates

A captured message with a valid signature stays valid unless you limit it. Two tools help. A **signed timestamp** lets you reject old messages; Stripe's libraries default to a five-minute tolerance, and a retry gets a fresh timestamp. A **record of processed IDs** stops the same event from acting twice.

GitHub's scheme signs the payload without a timestamp. Its [best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) point to the `X-GitHub-Delivery` header, which stays the same on redelivery. Our inference: since the signature covers the payload and not that header, treat the header as help against duplicates, and also make the action itself safe to repeat, for example by checking whether the order is already marked paid.

## Put it on a real server

`receive` only understands the demo header above. For GitHub, Stripe or another real sender, replace `verify` with that provider's recipe or official library, or every genuine delivery will be rejected. Pass it the header string and the untouched body bytes, with the current time from `int(time.time())`. Then:

- Serve only over HTTPS, and keep certificate checks on at the sender.
- Load the secret from the environment or a secret store, never from the code. See [storing keys safely](@guide:api-key-safety).
- Limit the body size while reading, not after loading everything into memory.
- Replace the in-memory set and list with a database and a real queue. Make "record the ID" and "enqueue" succeed or fail together, with a unique constraint on the ID.
- Reply fast. GitHub expects a 2xx response within 10 seconds; Stripe asks for it before slow work.
- Do not build a public receiver on `http.server`; its [documentation](https://docs.python.org/3/library/http.server.html) says it is not recommended for production.
- Log rejections with a reason, but not the secret or the full payload.

Some frameworks block outside `POST` requests with cross-site request forgery protection. Stripe notes you may need to exempt the webhook route. Do that only for this route, and only with signature checking in place.

## What a valid signature does not prove

It does not make the content harmless. A customer's note inside a genuine event is still text written by a stranger. If you pass it to a model, read about [prompt injection](@guide:prompt-injection) and keep risky actions behind a human check. The [safe AI use checklist](@res:safety) is a useful second pass. If the data is personal, decide how long you keep it and say so in your privacy notice.

If you find an error in this guide, please [tell us](@page:contact).

## Go deeper

**Order is not guaranteed.** Stripe says events may not arrive in the order they were generated. Do not let a late "created" event overwrite a newer "paid" state. When in doubt, fetch the current object from the API.

**Missed deliveries happen.** Retry behaviour varies. Stripe documents automatic retries with exponential backoff for up to three days in live mode; GitHub's page tells you to redeliver missed webhooks after an outage. Do not assume your provider retries at all until you have read its page. A periodic reconciliation job that compares your records with the provider's is a sensible backstop.

**Why HMAC and not a plain hash?** Anyone can hash a body. Only a holder of the secret can produce the matching HMAC. It also means that you could produce it too, so it proves origin between two parties, not to an outsider.

## Frequently asked questions

### Is a secret token in the URL enough?

It is weaker. URLs tend to end up in logs and screenshots, and the token says nothing about whether the body was changed. Use signatures when the sender offers them.

### What if my provider does not sign webhooks?

Treat the call as a hint only. Fetch the real object from the provider's API with your own credentials before acting, and restrict access in whatever other ways the provider documents.

### Why does verification fail although the secret is right?

Check that you sign the raw bytes, use the secret for this exact endpoint and mode, include the timestamp or prefix the way the provider describes, and compare hex with hex.

### Can I test without a public URL?

Yes. The script above needs none. For real events, some providers offer forwarding tools, such as the Stripe CLI, and tunnelling services can expose a local port for temporary testing.
