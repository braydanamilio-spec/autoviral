---
id: n8n-pricing-api-community
title: n8n Pricing, API and Community Edition: Count Before You Pay
seo_title: n8n Pricing and API: Count Executions First
description: Compare n8n Cloud plans and the free Community edition, count your monthly executions with a Python script, and call webhooks and the n8n API.
order: 252
category: workflows
tags: n8n|API|webhook
tagkeys: n8n|api|webhook
flow: List your triggers>Count executions>Pick Cloud or self-hosted>Create a scoped API key>Trigger and monitor from code
glance: Billing unit=one production execution, any number of steps|Free option=self-hosted Community edition|API key header=X-N8N-API-KEY
anchors: n8n pricing|n8n community edition|n8n API|n8n webhook|n8n execution limit
sources: n8n pricing|https://n8n.io/pricing/;;n8n Docs: Understand executions (quota counting)|https://docs.n8n.io/build/understand-workflows/understand-executions;;n8n Docs: Community edition features|https://docs.n8n.io/deploy/host-n8n/community-edition-features;;n8n Docs: Try free then choose a plan|https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial;;n8n Docs: API authentication|https://docs.n8n.io/connect/n8n-api/authentication;;n8n Docs: API pagination|https://docs.n8n.io/connect/n8n-api/pagination;;n8n Docs: API rate limits|https://docs.n8n.io/connect/n8n-api/rate-limits;;n8n Docs: Executions API reference|https://docs.n8n.io/connect/n8n-api/build-and-run/executions;;n8n Docs: Webhook node|https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook;;n8n Docs: License FAQ|https://docs.n8n.io/n8n-community-license/community-license/license-faq
related: n8n-tutorial-beginners, n8n-vs-zapier-make, system-vs-user-prompt, n8n-docker, webhook, api-key-safety, rate-limit-429
level: Intermediate
value: A plan table built from the n8n pricing page and docs on one date, a stdlib calculator that applies n8n's own execution-counting rules per trigger type, and a webhook plus REST API client tested here against an in-process stand-in server.
format: experiment
opening: situation
date: 2027-03-25
publish_at: 2027-03-25T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Your first n8n workflow works. Now you want three more: an hourly report, a mail check every five minutes, and a form that posts leads into a webhook. The trial clock is ticking, and the pricing page shows numbers like 2.5K and 10K. Will that be enough, or do you need to host it yourself?

This guide answers that with arithmetic, not guesses. You get a plan table taken from n8n's own pages (checked 6 December 2026), a short Python script that counts executions the way n8n's docs say they are counted, and a small client that triggers a webhook and reads your execution history through the n8n API.

New to n8n? Build one workflow with the [beginner tutorial](@guide:n8n-tutorial-beginners) first. Still choosing between tools? See [n8n vs Zapier vs Make](@guide:n8n-vs-zapier-make). This page picks up where those stop.

## What you pay for: a run, not a step

The pricing page puts it plainly: "An execution is a single run of your entire workflow." It also says the number of steps and the amount of data do not matter. A two-node workflow and a forty-node workflow cost the same per run.

What starts a run is what matters. The docs page [Understand executions](https://docs.n8n.io/build/understand-workflows/understand-executions) lists the rules for paid plans, Cloud and self-hosted alike:

| Trigger or run | Counts toward the quota? |
| --- | --- |
| Schedule Trigger | Yes, every time it fires, whatever the outcome |
| Polling trigger (for example Google Drive Trigger) | Only when it finds new data |
| Webhook Trigger | Every inbound request that starts the workflow, even an empty `{}` body |
| Webhook request that fails before the workflow starts | No |
| Manual run from the editor | No |
| Sub-workflow called with Execute Sub-workflow | No, only the parent counts |
| Error workflow | No |

Two habits follow. Put big logic inside one workflow, or in sub-workflows, instead of chaining many triggered workflows. And treat a public webhook as a meter that anyone with the URL can spin.

## Cloud plans and the Community edition, side by side

Figures from the [n8n pricing page](https://n8n.io/pricing/) and docs, checked 2026-12-06. Prices are in euros per month, billed annually. The page has a monthly toggle, but the monthly amounts were not in the page text we read, and the annual toggle says "Save 17%". Plans change often, so check the provider page before you decide.

| | Starter | Pro | Business | Community edition |
| --- | --- | --- | --- | --- |
| Where it runs | Hosted by n8n | Hosted by n8n | Self-hosted only (Cloud has a waitlist) | Self-hosted |
| Price | 20 EUR/mo | 50 EUR/mo | 667 EUR/mo | Free |
| Executions per month | 2,500 | 10,000 | 40,000 | No quota described (the docs give quotas for paid plans) |
| Concurrent executions | 5 | Up to 50 | Not stated | No limit by default |
| Execution log kept | 7 days | 30 days | Not stated | Your own database |
| SSO, environments, Git | No | No | Yes | No |
| Public API | Yes | Yes | Yes | Yes |

Enterprise is "Contact Sales", runs in the Cloud or self-hosted, and lists "200+" concurrent executions. All plans list unlimited users and workflows.

The **Community edition** has "almost the complete feature set", per its [features page](https://docs.n8n.io/deploy/host-n8n/community-edition-features). Missing are custom variables, environments, external secrets, external storage for binary data, log streaming, multi-main mode, team projects, SSO, sharing of workflows and credentials, and Git version control. Registering with your email gets a free license key that unlocks folders, debug in editor and custom execution data.

Free does not mean any use. The [license FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq) calls it the Sustainable Use License. Running your own business on it is allowed, and so is building automations for clients on your instance, as long as the clients cannot create or edit those workflows. Hosting n8n as a service where clients build their own workflows is not.

The **Cloud trial** gives 14 days of Pro features, capped at 1,000 executions with Starter computing power, per the [trial page](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial). If you do not upgrade, n8n deletes the instance, and you have 90 days to download your workflows. The [n8n API docs](https://docs.n8n.io/connect/n8n-api/) add that the API is not available during the trial.

## Count your executions in two minutes

Save this as `n8n_count.py`, edit the three lines under "Your workflows", and run `python3 n8n_count.py`. It uses only the standard library.

```python
import math

# Plan figures from n8n.io/pricing, checked 2026-12-06. Prices change: check the page.
PLANS = {  # name: (EUR per month, billed annually; production executions per month)
    "Starter (Cloud)": (20, 2_500),
    "Pro (Cloud)": (50, 10_000),
    "Business (self-hosted)": (667, 40_000),
}
DAYS = 30

def monthly_executions(schedule_fires, polls, webhook_requests):
    """Counting rules from the n8n docs page "Understand executions":
    a Schedule Trigger counts every fire, a polling trigger counts only
    when it finds new data, a webhook counts every request that starts
    the workflow. Manual runs, sub-workflows and error workflows are free.
    The number of nodes in a workflow does not matter."""
    per_day = sum(schedule_fires)
    per_day += sum(math.ceil(n * share) for n, share in polls)
    per_day += webhook_requests
    return per_day * DAYS

# Your workflows, per day. Edit these.
schedule_fires = [24, 1]      # hourly report, daily digest
polls = [(288, 0.10)]         # inbox checked every 5 min, new mail in 10% of checks
webhook_requests = 120        # form submissions

total = monthly_executions(schedule_fires, polls, webhook_requests)
print(f"Production executions per month: {total:,}")
for name, (eur, quota) in PLANS.items():
    verdict = "fits" if total <= quota else "over quota"
    print(f"  {name:24} {quota:>6,}/mo  EUR {eur:>3}  {verdict}, {total / quota:.0%} used")

# How many webhook requests a day could you add before Pro is full?
other = monthly_executions(schedule_fires, polls, 0)
print("Room on Pro for webhooks:", (PLANS["Pro (Cloud)"][1] - other) // DAYS, "requests/day")
```

Output in this run (macOS 26.5, Python 3.15.2):

```text
Production executions per month: 5,220
  Starter (Cloud)           2,500/mo  EUR  20  over quota, 209% used
  Pro (Cloud)              10,000/mo  EUR  50  fits, 52% used
  Business (self-hosted)   40,000/mo  EUR 667  fits, 13% used
Room on Pro for webhooks: 279 requests/day
```

Read it this way. The hourly report alone is 720 runs a month. The mail check is 8,640 polls, but only about 870 count because most find nothing. The webhook is the big one at 3,600. If the form gets busy or spammed, the webhook line moves first.

The 10% share and the 30-day month are assumptions. Use the executions list in your own instance for a week to get your real numbers.

## Recipe: trigger a webhook and read executions from Python

Two doors lead into n8n from code. A **Webhook node** gives each workflow its own URL that starts a run. The **public REST API** at `/api/v1` lets you list and manage workflows and executions, with a key sent in the `X-N8N-API-KEY` header ([authentication docs](https://docs.n8n.io/connect/n8n-api/authentication)). Create the key under Settings, then n8n API.

n8n itself is not run here, and this sandbox does not allow opening a local port. So the client below is tested against an **in-process stand-in**: a fake handler plugged into Python's `urllib`. It copies what the docs specify: the `/webhook/` and `/webhook-test/` paths, the API key header, `limit`, `cursor` and `nextCursor`, and a 429 with `Retry-After`. Its response bodies are simplified and are not n8n's real ones.

The stand-in first:

```python
import email.message, io, json, urllib.parse, urllib.request

class FakeN8n(urllib.request.BaseHandler):
    """In-process STAND-IN for an n8n instance, for testing the client only.
    It is NOT n8n. Paths (/webhook/, /webhook-test/, /api/v1/executions),
    the X-N8N-API-KEY header, limit/cursor/nextCursor and the 429 +
    Retry-After behaviour follow the n8n docs. Response bodies are simplified."""
    handler_order = 100  # answer before urllib's real network handler

    def __init__(self, api_key, webhook_token):
        self.api_key, self.webhook_token = api_key, webhook_token
        self.executions = [{"id": i, "workflowId": "wf1",
                            "status": "error" if i in (3, 5) else "success"}
                           for i in range(1, 6)]
        self.throttle_next_api_call = True  # send one 429 to test retries

    def route(self, method, path, query, headers, body):
        if path.startswith("/webhook-test/"):
            return 404, {"message": "test webhook not listening"}, {}
        if path.startswith("/webhook/") and method == "POST":
            if headers.get("x-webhook-token") != self.webhook_token:
                return 403, {"message": "wrong token"}, {}  # no execution recorded
            new_id = len(self.executions) + 1
            self.executions.append({"id": new_id, "workflowId": "wf1", "status": "success"})
            return 200, {"received": json.loads(body or b"{}")}, {}
        if path == "/api/v1/executions" and method == "GET":
            if headers.get("x-n8n-api-key") != self.api_key:
                return 401, {"message": "Unauthorized"}, {}
            if self.throttle_next_api_call:
                self.throttle_next_api_call = False
                return 429, {"message": "Too many requests"}, {"Retry-After": "1"}
            rows = [e for e in self.executions
                    if e["status"] == query.get("status", [e["status"]])[0]]
            limit = min(int(query.get("limit", ["100"])[0]), 250)
            start = int(query.get("cursor", ["0"])[0])
            page = rows[start:start + limit]
            more = start + limit < len(rows)
            return 200, {"data": page, "nextCursor": str(start + limit) if more else None}, {}
        return 404, {"message": "not found"}, {}

    def http_open(self, req):
        url = urllib.parse.urlsplit(req.full_url)
        headers = {k.lower(): v for k, v in req.header_items()}
        status, body, extra = self.route(req.get_method(), url.path,
                                         urllib.parse.parse_qs(url.query), headers, req.data)
        msg = email.message.Message()
        msg["Content-Type"] = "application/json"
        for k, v in extra.items():
            msg[k] = v
        resp = urllib.request.addinfourl(io.BytesIO(json.dumps(body).encode()), msg, req.full_url, status)
        resp.msg = "fake"
        return resp

    https_open = http_open
```

Now the client you would keep. It retries on 429 after the wait the server asks for, and it follows `nextCursor` until the last page. The page size is capped at 250, the maximum in the [pagination docs](https://docs.n8n.io/connect/n8n-api/pagination) (the default is 100).

```python
import json, time, urllib.error, urllib.parse, urllib.request

class N8nClient:
    """Small stdlib client: trigger a webhook, page through executions."""

    def __init__(self, base_url, api_key=None, webhook_token=None, opener=None):
        self.base = base_url.rstrip("/")
        self.api_key, self.webhook_token = api_key, webhook_token
        self.opener = opener or urllib.request.build_opener()

    def _call(self, method, path, query=None, body=None, headers=None, tries=3):
        url = self.base + path + ("?" + urllib.parse.urlencode(query) if query else "")
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        if data is not None:
            req.add_header("Content-Type", "application/json")
        for attempt in range(tries):
            try:
                with self.opener.open(req, timeout=30) as r:
                    return r.status, json.loads(r.read() or b"null")
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < tries - 1:
                    wait = int(e.headers.get("Retry-After", "1"))
                    print(f"  429 from server, waiting {wait}s (attempt {attempt + 1})")
                    time.sleep(wait)
                    continue
                return e.code, json.loads(e.read() or b"null")

    def trigger(self, path, payload, test=False):
        prefix = "/webhook-test/" if test else "/webhook/"
        headers = {"X-Webhook-Token": self.webhook_token} if self.webhook_token else {}
        return self._call("POST", prefix + path, body=payload, headers=headers)

    def executions(self, status=None, page_size=100):
        query = {"limit": min(page_size, 250)}  # the API maximum is 250
        if status:
            query["status"] = status
        while True:
            code, page = self._call("GET", "/api/v1/executions", query,
                                    headers={"X-N8N-API-KEY": self.api_key})
            if code != 200:
                raise RuntimeError(f"API returned {code}: {page}")
            yield from page["data"]
            if not page.get("nextCursor"):
                return
            query["cursor"] = page["nextCursor"]
```

And the test run against the stand-in:

```python
fake = FakeN8n(api_key="test-key", webhook_token="s3cret")
opener = urllib.request.build_opener(fake)   # real use: leave opener out
n8n = N8nClient("http://localhost:5678", api_key="test-key",
                webhook_token="s3cret", opener=opener)

print("good token  ->", n8n.trigger("new-lead", {"email": "a@example.com"}))
print("test URL    ->", n8n.trigger("new-lead", {}, test=True))
n8n.webhook_token = "wrong"
print("wrong token ->", n8n.trigger("new-lead", {"email": "b@example.com"}))
n8n.webhook_token = "s3cret"

ids = [e["id"] for e in n8n.executions(page_size=2)]
print("all executions, pages of 2:", ids)
print("failed only:", [e["id"] for e in n8n.executions(status="error")])
bad = N8nClient("http://localhost:5678", api_key="nope", opener=opener)
try:
    list(bad.executions())
except RuntimeError as err:
    print("bad key ->", err)
```

Output in this run:

```text
good token  -> (200, {'received': {'email': 'a@example.com'}})
test URL    -> (404, {'message': 'test webhook not listening'})
wrong token -> (403, {'message': 'wrong token'})
  429 from server, waiting 1s (attempt 1)
all executions, pages of 2: [1, 2, 3, 4, 5, 6]
failed only: [3, 5]
bad key -> API returned 401: {'message': 'Unauthorized'}
```

What this proves: the client builds the right URLs and headers, walks all three pages, filters by status, waits once on a 429, and reports a bad key. The rejected webhook added no execution, which mirrors the docs rule that requests failing before the workflow starts are not counted. What it does not prove: the exact status codes and bodies a real n8n returns. Check those against your own instance.

**To use it for real:** drop the `opener=` argument, set `base_url` to your instance (Cloud: `https://<name>.app.n8n.cloud`), read the key from an environment variable, and in the Webhook node pick **Header auth** with the same header name and value. The `status` filter accepts values such as `error`, `success` and `waiting`, per the [executions reference](https://docs.n8n.io/connect/n8n-api/build-and-run/executions). Keep keys out of code, as in [storing API keys safely](@guide:api-key-safety).

## Go deeper: limits that bite later

**Test URL vs production URL.** Each Webhook node has two URLs. The test URL listens for 120 seconds after you click "Listen for test event" and shows data in the editor. The production URL works only after you publish and does not show data in the editor ([common issues page](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/common-issues)). The path parts default to `webhook` and `webhook-test` and can be changed with `N8N_ENDPOINT_WEBHOOK` and `N8N_ENDPOINT_WEBHOOK_TEST` on self-hosted instances ([endpoint variables](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/endpoints)).

**Payload size.** The [Webhook node docs](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook) give a 16 MB maximum payload. Self-hosted, `N8N_PAYLOAD_SIZE_MAX` changes it. For files, send a link, not the file.

**Webhook protection.** The node offers Basic auth, Header auth, JWT auth, n8n User Auth and None, plus an "IP(s) Allowlist" that answers 403 to other addresses. If the sender signs requests, also verify the signature in the workflow, as explained in [what is a webhook](@guide:webhook).

**API rate limits.** From n8n 2.47.0 an admin can switch on limits per API key. They are off by default. The defaults are 1,200 reads and 600 writes per 60 seconds across all endpoints, and 1,000 reads and 500 writes per endpoint ([rate limits docs](https://docs.n8n.io/connect/n8n-api/rate-limits)). Over the limit you get a 429 with `Retry-After`. The general pattern is in [handling 429 errors](@guide:rate-limit-429).

**Key scopes.** Scoped keys are on all plans from n8n 2.14.0. Before that, non-Enterprise keys had full access. Listing executions needs the `execution:list` scope. Give a monitoring script nothing more.

**Safe retries.** From 2.45.0, a POST can carry an `Idempotency-Key` header, so a retried request returns the first response instead of running twice. It does not apply to webhooks. For those, deduplicate inside the workflow.

**Concurrency.** On Cloud, runs above your plan's limit wait in a queue and run in order. Self-hosted in regular mode has no limit until you set `N8N_CONCURRENCY_PRODUCTION_LIMIT` ([concurrency docs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/control-concurrency)).

**Not using the API?** Set `N8N_PUBLIC_API_DISABLED=true` on a self-hosted instance, as the [n8n docs recommend](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/disable-the-public-api). The rest of the server hardening is in our [n8n Docker guide](@guide:n8n-docker).

## Our view: which one to pick

These are judgment calls, not measurements.

- **Under about 2,500 runs and no server skills:** Starter. You pay for not being on call. Watch the 7-day log: a failure found on day 8 is gone.
- **A few busy webhooks, or you need 30 days of history:** Pro. The jump from Starter is small next to an evening lost to a self-hosting outage.
- **You already run servers, or volume is unpredictable:** the Community edition. No execution quota is described for it, so a spammed webhook costs CPU, not a bill. But updates, backups, TLS and the encryption key are now yours.
- **You need SSO, environments or Git:** that is Business or Enterprise. The Community edition leaves all three out.

One trade-off people miss: on Cloud a runaway trigger shows up as quota use. Self-hosted, it shows up as a slow server at 3 a.m. Neither is free.

## Pitfalls, and when this does not apply

- **Counting steps instead of runs.** That is the Zapier and Make habit. In n8n, steps are free and triggers cost. Our [AI agent cost guide](@guide:agent-cost) has the matching trap for AI calls inside a workflow, which are billed by the AI provider, not n8n.
- **A schedule set to every minute "just to be safe".** That is 43,200 runs in 30 days, above Business. Poll instead if the source supports it: empty polls do not count.
- **Testing against the production URL.** Every test request is a real, counted run. Use the test URL while building.
- **Letting the trial lapse with work in it.** The instance is deleted. Download workflows first.
- **Does not apply** to Enterprise contracts, the Startup offer the pricing page mentions, or AI usage billed as credits. The plan figures here may be out of date by the time you read this, so check the provider page.

## Sources (checked 2026-12-06)

Plan figures, quotas and retention come from the [n8n pricing page](https://n8n.io/pricing/). Counting rules come from [Understand executions](https://docs.n8n.io/build/understand-workflows/understand-executions). API details come from the authentication, pagination, rate limits and executions pages linked above. Edition limits come from the Community edition features page and the license FAQ. Script outputs are from our own run in this sandbox. Your numbers will differ.

## FAQ

### Is n8n free?

The self-hosted Community edition is free under the Sustainable Use License, with limits on commercial use such as offering n8n as a service. n8n Cloud has a 14-day trial, then paid plans starting at 20 EUR a month billed annually (checked 2026-12-06).

### Do test runs count toward my n8n execution limit?

No. Manual runs from the editor, sub-workflows and error workflows do not count. Production runs started by schedules, polls with new data and webhooks do.

### Does a workflow with more nodes cost more?

Not in executions. The pricing page says a run counts once no matter how many steps it has or how much data it processes. More nodes can still mean longer runs and more AI or API costs outside n8n.

### Can I use the n8n API on the free trial?

No. The docs say the API is not available on the free trial. It is available on Cloud Starter, Pro and Enterprise and on all self-hosted editions.

### What is the difference between a webhook and the n8n API?

A webhook starts one specific workflow when something posts to its URL. The API manages your instance: list workflows and executions, retry or stop runs, and more, using an API key.
