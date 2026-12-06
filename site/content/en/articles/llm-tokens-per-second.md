---
id: llm-tokens-per-second
title: LLM Tokens Per Second: Measure TTFT and Decode Speed
seo_title: LLM Tokens Per Second: Measure It Yourself
description: Tokens per second hides two numbers: wait before the first token and speed after it. A stdlib Python script times any streaming LLM endpoint.
order: 250
category: agents-tools
tags: tokens per second|LLM latency|streaming
tagkeys: tokens-per-second|latency|streaming
flow: Pick one endpoint>Fix prompt and max tokens>Time the first token>Time the rest>Take the median of 5 runs
glance: Two numbers=TTFT and decode speed|Best count=server usage field|Our run=harness check only, no model speed
anchors: llm tokens per second|time to first token|measure LLM speed|tokens per second script
sources: Claude: reducing latency (TTFT)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency;;Claude: streaming messages|https://platform.claude.com/docs/en/build-with-claude/streaming;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama: OpenAI compatibility|https://docs.ollama.com/api/openai-compatibility;;OpenAI API: create chat completion|https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create;;Claude API pricing (fast mode)|https://platform.claude.com/docs/en/about-claude/pricing
related: local-llm, tokens, choosing-an-ai-model, llm-eval
level: Intermediate
value: One stdlib script that times OpenAI-compatible, Claude and Ollama streams, separates time to first token from decode speed, and prefers server token counts over chunks.
format: explainer-deep
opening: question
date: 2027-03-23
publish_at: 2027-03-23T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Two chat models both claim "fast". One shows its first word after two seconds and then races. The other starts at once and then crawls. Which one is faster? It depends on what you mean, and a single "tokens per second" number hides the answer.

This guide splits that number into the two parts you can actually feel. Then it gives you a short Python script, standard library only, that measures both parts on any streaming endpoint you have access to: a local [Ollama](@guide:local-llm) model, an OpenAI-compatible server, or the Claude API. You run it on your own machine. We publish the method, not a speed league table.

## The two numbers inside "tokens per second"

A model writes its answer one [token](@guide:tokens) at a time. When you stream the answer, two different waits add up.

- **Time to first token (TTFT).** Anthropic's [latency guide](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) defines it as the time the model takes to generate the first token of the response, counted from when the prompt was sent. It covers the network, any queue, loading the model, and reading your whole prompt.
- **Decode speed.** After the first token, how many more tokens arrive each second. This is what most people picture when they hear "tokens per second".

A third number is easy to get and easy to misread: **end-to-end rate**, total tokens divided by total time. It mixes the two parts. A short answer with a slow start looks terrible on this number, even if decoding is quick.

Which part matters depends on the job:

| Your job | Watch this | Why |
| --- | --- | --- |
| Chat or autocomplete a person waits on | TTFT | People notice the silent start more than the typing speed |
| Long reports, code files, translations | Decode speed | Most of the wait is after the first token |
| Agents that call the model many times | Total time per call | Each step waits for the full answer before the next tool runs |
| Batch jobs overnight | Neither, mostly | Cost and rate limits matter more than seconds |

Long prompts push TTFT up, because the model must read them before it writes. That is one more reason to keep the [context window](@guide:context) lean.

## What the server tells you, and what it does not

You can count words or chunks as they arrive, but a chunk is not a token. A server may pack several tokens into one chunk, or send one token split over two. So the script asks the server for its own count when it can:

- **OpenAI-compatible APIs.** With `stream_options: {"include_usage": true}`, the [API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) says one extra chunk arrives before `data: [DONE]`. Its `choices` list is empty and its `usage` field covers the whole request. The same page warns that an interrupted stream may never send that chunk.
- **Ollama.** The native `/api/generate` endpoint streams newline-delimited JSON. The final object has `done: true` and fields such as `eval_count` (output tokens) and `eval_duration` in nanoseconds, according to the [generate API page](https://docs.ollama.com/api/generate). Ollama's [OpenAI compatibility page](https://docs.ollama.com/api/openai-compatibility) lists streaming and `include_usage` as supported on `/v1/chat/completions` too.
- **Claude API.** The stream is server-sent events. The [streaming page](https://platform.claude.com/docs/en/build-with-claude/streaming) shows text in `content_block_delta` events and an `output_tokens` count in `message_delta`. It warns that the counts in `message_delta` are cumulative, so the script keeps the last one.

If no count arrives, the script falls back to counting chunks and prints the word "chunks" next to the number. Never compare a chunk rate from one server with a token rate from another.

## The script

Save this as `tps.py`. It uses only the standard library. Your API key comes from an environment variable, never from the command line, so it does not land in your shell history. See [storing API keys safely](@guide:api-key-safety).

```python
import argparse, json, os, statistics, sys, time, urllib.request

def stream_lines(url, body, headers):
    """Send one streaming request and yield the raw response lines."""
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=300) as resp:
        yield from resp  # one line at a time, as the server sends them

def parse(raw):
    """One SSE or NDJSON line -> (visible text, output token count or None, done)."""
    line = raw.decode("utf-8", "replace").strip()
    if line.startswith("data:"):
        line = line[5:].strip()
    if line == "[DONE]":
        return "", None, True
    if not line.startswith("{"):
        return "", None, False  # blank line, "event: ..." or ": keep-alive"
    d = json.loads(line)
    if "choices" in d:  # OpenAI-compatible chat chunk
        text = "".join((c.get("delta") or {}).get("content") or "" for c in d["choices"])
        usage = d.get("usage") or {}
        return text, usage.get("completion_tokens"), False
    kind = d.get("type")
    if kind == "error":  # Claude sends errors inside a 200 stream
        raise RuntimeError(d["error"])
    if kind == "content_block_delta":  # Claude Messages API
        return d["delta"].get("text") or "", None, False
    if kind == "message_delta":  # cumulative output_tokens
        return "", (d.get("usage") or {}).get("output_tokens"), False
    if "done" in d:  # Ollama /api/generate or /api/chat
        text = d.get("response") or (d.get("message") or {}).get("content") or ""
        return text, d.get("eval_count") if d["done"] else None, bool(d["done"])
    return "", None, False

def measure(lines, clock=time.perf_counter):
    """Time one stream. The request starts when the first line is pulled."""
    start = clock()
    first = last = None
    chunks, tokens = 0, None
    for raw in lines:
        text, count, done = parse(raw)
        now = clock()
        if text:
            chunks += 1
            first = first or now
            last = now
        if count:
            tokens = count
        if done:
            break
    end = clock()
    if first is None:
        raise RuntimeError("no text arrived")
    n = tokens or chunks  # fall back to chunks when the server sends no count
    gap = last - first
    return {"ttft_s": first - start, "total_s": end - start, "tokens": n,
            "counted": "tokens" if tokens else "chunks",
            "decode_per_s": (n - 1) / gap if gap > 0 else float("nan"),
            "end_to_end_per_s": n / (end - start)}

def request_for(fmt, url, model, prompt, max_tokens):
    if fmt == "ollama":
        return {"model": model, "prompt": prompt, "stream": True,
                "options": {"num_predict": max_tokens}}, {}
    if fmt == "claude":
        return ({"model": model, "max_tokens": max_tokens, "stream": True,
                 "messages": [{"role": "user", "content": prompt}]},
                {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2026-10-21"})
    key = os.environ.get("OPENAI_API_KEY", "")  # empty is fine for local servers
    return ({"model": model, "max_tokens": max_tokens, "stream": True,
             "stream_options": {"include_usage": True},
             "messages": [{"role": "user", "content": prompt}]},
            {"Authorization": "Bearer " + key} if key else {})

def main(argv):
    ap = argparse.ArgumentParser(description="Time a streaming LLM endpoint.")
    ap.add_argument("--url", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--format", choices=["openai", "ollama", "claude"], default="openai")
    ap.add_argument("--prompt", default="Explain in about 200 words how a bicycle gear works.")
    ap.add_argument("--max-tokens", type=int, default=400)
    ap.add_argument("--runs", type=int, default=5)
    a = ap.parse_args(argv)
    body, headers = request_for(a.format, a.url, a.model, a.prompt, a.max_tokens)
    results = []
    for i in range(a.runs):
        r = measure(stream_lines(a.url, body, headers))
        results.append(r)
        print(f"run {i + 1}: TTFT {r['ttft_s']:.2f} s, {r['tokens']} {r['counted']}, "
              f"decode {r['decode_per_s']:.1f}/s, end-to-end {r['end_to_end_per_s']:.1f}/s")
    med = lambda k: statistics.median(r[k] for r in results)
    print(f"median: TTFT {med('ttft_s'):.2f} s, decode {med('decode_per_s'):.1f} "
          f"{results[0]['counted']}/s over {a.runs} runs")

if __name__ == "__main__" and sys.argv[1:]:
    main(sys.argv[1:])
```

How it measures, in plain words:

1. The clock starts just before the request is sent. The generator sends the request when the first line is pulled, so connection time counts toward TTFT, as it should.
2. The first line that carries visible text stops the TTFT clock.
3. Decode speed is tokens after the first, divided by the time between the first and last text. That is why it uses `n - 1`.
4. Five runs by default, and the median is printed. One run tells you little.

## The harness check we ran (not a model benchmark)

We had no model to call from the sandbox where this guide was written, and the sandbox also blocked opening a local port, so we could not start a mock HTTP server. Instead we fed `measure()` a fake stream in the same process. It waits a known 0.30 seconds, then sends 21 pieces with a planned 20 ms gap, in each of the three formats. This checks the parser and the timer. **It says nothing about the speed of any model.**

```python
def fake_stream(fmt, first_delay=0.30, pieces=21, gap=0.02):
    """A pretend server: known wait before the first piece, then a fixed gap."""
    time.sleep(first_delay)
    for i in range(pieces):
        if i:
            time.sleep(gap)
        if fmt == "openai":
            yield b'data: {"choices": [{"delta": {"content": "word "}}]}\n'
        elif fmt == "claude":
            yield b'event: content_block_delta\n'
            yield b'data: {"type": "content_block_delta", "delta": {"type": "text_delta", "text": "word "}}\n'
        else:
            yield json.dumps({"response": "word ", "done": False}).encode() + b"\n"
    if fmt == "openai":
        yield b'data: {"choices": [], "usage": {"completion_tokens": 21}}\n'
        yield b"data: [DONE]\n"
    elif fmt == "claude":
        yield b'data: {"type": "message_delta", "usage": {"output_tokens": 21}}\n'
        yield b'data: {"type": "message_stop"}\n'
    else:
        yield b'{"response": "", "done": true, "eval_count": 21}\n'

# Expected: TTFT about 0.30 s; 21 tokens, 20 gaps of 0.02 s -> 20 / 0.40 = 50 per second
for fmt in ("openai", "claude", "ollama"):
    r = measure(fake_stream(fmt))
    ok = abs(r["ttft_s"] - 0.30) < 0.05 and 40 < r["decode_per_s"] <= 50.5
    print(f"{fmt:6}  TTFT {r['ttft_s']:.3f} s  {r['tokens']} {r['counted']}  "
          f"decode {r['decode_per_s']:.1f}/s  real gap {1000 / r['decode_per_s']:.1f} ms  "
          f"harness {'PASS' if ok else 'FAIL'}")
```

Our output (macOS 26.5.2, Python 3.15.2, 6 December 2026). Your numbers will differ a little on every run:

```text
openai  TTFT 0.301 s  21 tokens  decode 43.1/s  real gap 23.2 ms  harness PASS
claude  TTFT 0.303 s  21 tokens  decode 42.0/s  real gap 23.8 ms  harness PASS
ollama  TTFT 0.305 s  21 tokens  decode 42.5/s  real gap 23.5 ms  harness PASS
```

The TTFT matches the planned 0.30 s. The decode rate came out near 43 per second, not the planned 50. The reason is in the last column: `time.sleep(0.02)` slept about 23 ms on this machine, so the fake server was late, not the timer. That is a useful warning in itself. Small timing gaps are noisy, so measure answers of a few hundred tokens, not twenty.

## Run it against a real endpoint

The network path below was not run here, because we had no model or key in the sandbox. These are the commands to use on your machine. Replace the model names with ones you actually have.

```sh
# Local Ollama, native API
python3 tps.py --format ollama --url http://127.0.0.1:11434/api/generate --model YOUR_MODEL

# Any OpenAI-compatible server (Ollama's /v1 too); key read from OPENAI_API_KEY if set
python3 tps.py --format openai --url http://127.0.0.1:11434/v1/chat/completions --model YOUR_MODEL

# Claude API; key read from ANTHROPIC_API_KEY
python3 tps.py --format claude --url https://api.anthropic.com/v1/messages --model claude-haiku-5-5
```

The `anthropic-version` value in the script is the one shown on Anthropic's docs pages on 6 December 2026. If the API rejects it, copy the current value from the [streaming page](https://platform.claude.com/docs/en/build-with-claude/streaming). One more catch for the Claude line: Anthropic's latency page runs Claude Haiku 5.5 with an `effort` setting and leaves room in `max_tokens` for thinking, so part of the 400-token budget may go to thinking. Read the note on hidden tokens below before you trust its decode rate.

A fair test, in five rules:

- Same prompt and the same `--max-tokens` for every model you compare.
- Throw away the first run for local models. Ollama reports a separate `load_duration`, the time spent loading the model, and a cold first run pays it.
- Ask for an answer of at least 200 to 400 tokens, so the decode window is long enough to time.
- Run at the same time of day if you test a cloud API, since shared services are busier at some hours.
- Write down the date, model, machine and settings next to the numbers. A speed number without them cannot be checked.

## Go deeper

**Why TTFT grows with the prompt.** Before the first output token, the model has to process every input token. Ollama even reports that phase separately as `prompt_eval_duration`, and notes it covers only prompt tokens not read from its cache. Caching a long, repeated prefix is one of the few levers that cuts TTFT without changing the model. On the Claude API, the [prompt caching guide](@guide:caching) explains the rules.

**Hidden tokens skew the decode rate.** Some models think before they answer. If the server's token count includes tokens that never showed up as visible text, the script divides more tokens by the visible-text window, and the decode rate reads too high. TTFT also grows, because thinking happens before the first visible word. Check your provider's docs on how thinking is counted, or compare against the chunk count with thinking turned off.

**Client-side timing is the honest number for users.** Ollama's own `eval_count / eval_duration` is measured inside the server, so it leaves out the network and your code. It is useful for comparing hardware. The client-side numbers from this script are what a user of your app actually waits for. Report both if you can, and say which is which.

**Paying for speed.** Some providers sell faster output. Anthropic's [pricing page](https://platform.claude.com/docs/en/about-claude/pricing), checked on 6 December 2026, describes a fast mode with "up to 2.5x higher output tokens per second" at premium prices for some models. "Up to" is the provider's ceiling, not a promise for your prompt. Measure it with this script before you pay for it.

**My take.** Pick models on quality first, then check speed. A model that answers twice as fast but needs a retry half the time is slower in practice. Build a small test set, as in our guide to [LLM evals](@guide:llm-eval), and time the same cases you score. When you choose between models, the [model choice guide](@guide:choosing-an-ai-model) covers the other trade-offs.

## Pitfalls, and when this does not apply

- **Proxies and buffering.** A proxy or gateway that buffers the response turns a stream into one big block. TTFT then equals total time. If every run shows one chunk, check for buffering before you blame the model.
- **Errors inside a 200 stream.** The Claude API can send an `error` event after the stream has started. The script raises it instead of reporting a fake speed. HTTP errors before the stream, such as 401 or 429, stop the script with a traceback; see the [429 guide](@guide:rate-limit-429) for retries.
- **Rate limits and shared load.** Cloud speed changes with load you cannot see. Treat a single day's median as a sample, not a property of the model.
- **Not for non-streaming calls.** Without streaming there is no first token to time. You only get total time.
- **Does not apply to chat apps.** Websites and phone apps add their own layers. This script measures APIs, not the ChatGPT or Claude apps.

**Sources (checked 2026-12-06)**

- Anthropic: [Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency), [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Ollama: [Generate API](https://docs.ollama.com/api/generate), [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- OpenAI: [Create chat completion](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## FAQ

### What is a good number of tokens per second?

There is no single answer, and we do not publish model speeds. Decide what your users need. For chat, a short TTFT matters most. For long documents, decode speed matters. Measure your own models with the same prompt and compare.

### Is tokens per second the same as words per second?

No. A token can be a whole word, part of a word or punctuation, and the ratio changes with language. Our guide on [what tokens are](@guide:tokens) explains why. Compare tokens with tokens, and only on the same tokenizer if you can.

### Why is my first run so much slower?

For a local model, the first run often includes loading the model into memory. Ollama reports that as `load_duration`. Discard the first run and take the median of the rest.

### Can I trust speed numbers I read online?

Only if they state the model, hardware, prompt length, output length, date and how time was measured. Without those, you cannot reproduce them. Run this script on your own setup instead.

### Does streaming make the model faster?

No. Streaming does not speed up generation. It shows the first words sooner, so the wait feels shorter. Anthropic's latency guide lists streaming as a way to improve perceived responsiveness.
