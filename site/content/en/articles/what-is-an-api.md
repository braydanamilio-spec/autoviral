---
id: what-is-api
title: What Is an API? A Plain Guide for AI Tool Users
description: An API lets one program ask another for something. See requests, keys, status codes and costs, with an offline Python demo you can run.
order: 228
category: basics
tags: API|HTTP|AI tools
tagkeys: api|http|ai-tools
flow: Your program>Request with key>Server checks it>Response with status>Your code reads it
glance: API=a contract between programs|Request=method, address, headers, body|Key=treat it like a password
anchors: what is an API|API explained for beginners|AI API key|how an API works
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Beginner
value: Explains an API through the choices an AI tool user faces (chat app or API, keys, billing), with an offline request-and-response demo covering nine failure cases.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Why does one tool ask you to paste an "API key" when you already have a chat account that works? Because they are two different doors. An **API** (application programming interface) is the door for software: a set of rules that lets one program ask another program for something and get a predictable answer. The chat window is the door for people. The key tells the service which account is knocking on the software door.

In practice, using an AI API means your program sends a **request** over the web, the service checks the key, does the work, and sends back a **response** with a status code and data. The rest of this guide takes that sentence apart.

## The idea, without the jargon

[MDN's glossary](https://developer.mozilla.org/en-US/docs/Glossary/API) describes an API as features and rules inside a program that let other software interact with it, as opposed to a person using the screen. It also calls it a simple contract.

"Contract" is the useful word. The provider states what you may ask, in what form, and what comes back. You do not need to know how the work is done inside. As long as both sides keep the contract, the provider can change its internals and your program keeps working.

The term is broader than web services. A browser offers APIs for the camera or your location. When AI tools say "API", they usually mean a **web API**: the contract is used by sending messages over HTTP, the same protocol your browser uses to load pages.

## Chat app or API?

| Question | Chat app | API |
| --- | --- | --- |
| Who operates it | You, typing | Your program, or a tool acting for you |
| What you send | A message | Structured data, usually JSON |
| What comes back | Text on screen | Data your code can read |
| What identifies you | A login | A key or access token |
| Good for | Thinking, drafting, one-off questions | Repeating the same job, connecting systems |

Do not assume a chat subscription covers API use. For Claude, [Anthropic's help article](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) says the paid plans and the Console are separate products and the API is billed separately; it also says some plans include monthly API credits. Other providers set their own terms, so read the pricing page before connecting anything.

## What is inside a request

[MDN's HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) lists the parts. In everyday terms:

- **Method:** the kind of action. `GET` usually reads something; `POST` sends data to be processed.
- **Address (URL):** which service and which function. Each function's address is often called an endpoint.
- **Headers:** labels on the envelope, such as who you are and what format the content is in.
- **Body:** the content itself, for example your text and the settings, written as JSON.

A real example of the contract: the [Claude API overview](https://platform.claude.com/docs/en/api/overview) gives the base address `api.anthropic.com`, lists `POST /v1/messages` for sending messages, and names the headers a direct HTTP request needs, including a credential, `anthropic-version` and `content-type`. Official client libraries (SDKs) add most of these for you.

JSON is simply text with named fields, such as `{"text": "hello"}`. If you want a model's answer itself to follow a fixed shape, that is a separate topic: see [reliable JSON from an LLM](@guide:structured-output).

## What comes back

A response carries a **status code**, headers and usually a body. Read the code first. These meanings follow [MDN's status code reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Code | Meaning | Your first move |
| --- | --- | --- |
| 200 | The request succeeded | Read the body |
| 400 | The server will not process a malformed request | Check the body and fields |
| 401 | Not authenticated | Check that the key is present and correct |
| 403 | Known, but not allowed | Check the account's permissions |
| 404 | Resource not found | Check the address |
| 429 | Too many requests in a period | Slow down; see [handling 429 errors](@guide:rate-limit-429) |
| 500 | The server hit an unexpected problem | Wait, then retry a limited number of times |

A 200 means the exchange worked. It does not mean an AI answer is true. Check important claims, because models can [make things up](@guide:hallucination).

## Try it offline (runnable)

This script needs Python 3.9 or later, no network and no real key. It builds a genuine request object but never sends it. A function called `fake_server` plays the other side and "summarises" by returning the first sentence. No AI is involved: the point is to see the contract.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Save it as `try_api.py` and run `python3 try_api.py`. Output of our run on 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Change one thing at a time and predict the code before running. The assertions will stop the script if a case stops behaving as described. Note the order of checks: address, method, key, size, then content. Real services choose their own order and codes, so follow their documentation.

## Keys, cost and limits

An API key works like a password that can spend money. Keep it out of screenshots, shared documents, front-end code and Git. Our guide to [storing API keys safely](@guide:api-key-safety) covers where to put it and what to do after a leak.

AI APIs are commonly billed by the amount of text processed, counted in [tokens](@guide:tokens). The [tokens cheat sheet](@res:tokens) helps you estimate. Providers also limit how fast you can call and, on some, how much you can spend; the Claude overview linked above mentions both kinds of limit.

Whatever you put in a request leaves your computer. Before sending customer or personal data, read the provider's data terms and go through the [safe AI use checklist](@res:safety).

## Where you meet APIs without writing code

Automation tools connect apps through their APIs and hide the request behind a form. When such a tool asks for a key, it will call the service on your account. The [beginner guide to AI automation](@guide:automation) shows how steps fit together.

AI models can also ask your program to run a function, which may in turn call an API. That is [function calling](@guide:function-calling). And [MCP](@guide:mcp) is a shared protocol for connecting AI applications to tools and data, so each connection does not have to be invented from scratch.

There is also the reverse direction. With an API, your program asks. With a [webhook](@guide:webhook), the other service calls you when something happens.

## When you do not need an API

If you do a task a few times a month and read every answer yourself, a chat app is usually enough. An API adds a key to protect, a bill to watch and errors to handle. It starts paying off when the same input shape arrives again and again, or the result has to go straight into another system.

## Go deeper

Many web APIs are described as REST or RESTful, as Anthropic describes its own. Informally, that means resources have addresses and you act on them with HTTP methods. It is a design style, not a guarantee that two APIs look alike.

Three details matter once your code runs unattended. **Timeouts:** decide how long to wait. **Retries:** repeating a read is usually harmless, but repeating a `POST` may do the work, and bill it, twice. Check whether the provider documents a way to mark a repeat. **Versions:** some APIs ask you to name a version, as the `anthropic-version` header does, so that behaviour does not change under you without notice.

Large results are often split into pages. The Claude overview describes list endpoints that return one page and a cursor for the next. If your report seems to be missing rows, look for pagination before suspecting the data.

## Frequently asked questions

### Is an API the same as a website?

No. A website returns pages for people to read. A web API returns data for programs. One company often offers both, with separate rules.

### Do I need to know how to code to use an API?

Not always. Many tools only need you to paste a key. Reading status codes and knowing what data you are sending still helps when something fails.

### Is an API key safe to share with a colleague?

Better not. Give each person or tool its own key where the provider allows it, so you can revoke one without breaking the others.

### Why did my request work yesterday and fail today?

Read the status code and error message first. Common places to look are an expired or revoked key, a rate or spend limit, a changed address or model name, and a problem on the provider's side.
