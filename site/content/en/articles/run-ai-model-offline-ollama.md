---
id: local-llm
title: Run an AI Model Offline on Your Computer With Ollama
description: Run an AI model offline with Ollama: install, pull a model, switch off cloud features, check memory use and call the local API from Python.
order: 210
category: basics
tags: Ollama|local LLM|offline AI
tagkeys: local-llm|beginners
flow: Install Ollama>Pull a model>Turn cloud off>Disconnect and test>Call the local API
glance: Local address=127.0.0.1:11434|Needs internet=for downloads|Check memory=ollama ps
anchors: run AI offline|local LLM|Ollama|run AI model on your computer
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Beginner
value: A stdlib Python client that refuses remote models and measures speed, plus a memory estimate and an offline proof test.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To run an AI model offline, **install Ollama, download one model while you are online, turn its cloud features off, and then chat with that model on your own computer**. The download needs internet. Running a downloaded local model does not send your prompts to Ollama, according to its [FAQ](https://docs.ollama.com/faq). The rest of this page shows the steps, how to prove it works offline, and where a local model will disappoint you.

New to the idea of a model? Read [what a large language model is](@guide:llm-explained) first. It explains why one file on disk can answer questions at all.

## When a local model is the right choice

A local model is a trade. You gain control over where text goes. You give up convenience, and often answer quality.

| Your situation | Local model | Hosted assistant |
| --- | --- | --- |
| No reliable connection | Works after setup | Does not work |
| Text must stay on the machine | Good fit, if cloud features are off | Needs an approved agreement |
| You need the strongest answers | Often weaker | Usually the better bet |
| Old or small computer | May be slow or not load | Runs fine |
| You want current news | Knows nothing new by itself | Depends on the product |

Good first jobs are rewriting a paragraph, summarising short notes, drafting a commit message or explaining a code snippet. These are tasks where you can check the result yourself. For a wider comparison, see [which AI model to use](@guide:choosing-an-ai-model).

## Install Ollama and download one model

1. Download the app for macOS, Windows or Linux by following the [quickstart](https://docs.ollama.com/quickstart). The [GitHub repository](https://github.com/ollama/ollama) also lists terminal install commands. Read any install script before you pipe it into a shell.
2. Open the app, or start it from your terminal.
3. Choose a model in the Ollama library. Start with a small one.
4. Download and run it. Replace `MODEL_NAME` with the exact name from the library.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Type `/bye` to leave the chat. These commands help you manage what you have:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` lists installed models. `ps` shows the models loaded in memory right now. `stop` unloads one, and `rm` deletes it from disk. The full list is in the [CLI reference](https://docs.ollama.com/cli).

Each model has its own licence. Ollama being open source does not decide what you may do with a model's output. Read the model's licence before any work use.

## Will it fit in your computer?

A rough estimate needs two numbers: how many parameters the model has, and how many bits store each one. The weights take about `parameters × bits ÷ 8` bytes.

As a worked example, take 7 billion parameters stored at 4 bits each. That is 7,000,000,000 × 4 ÷ 8, or about 3.5 GB. At 8 bits the same model needs about 7 GB. This is arithmetic, not a measurement. Real use is higher, because the running program and the conversation also need memory.

Lower bit counts are called quantisation. They shrink the file, and they can cost some accuracy. Compare answers on your own tasks before you pick.

After you load a model, run `ollama ps` and read the processor column. The FAQ explains it: all GPU means the model sits fully in graphics memory, all CPU means it sits in system memory, and a split means both. A split or CPU run is usually slower.

## Turn off cloud features, then prove it

Ollama can also run cloud models. Those are not offline, and your prompt leaves your computer. To use local only mode, the FAQ gives two options. Set `OLLAMA_NO_CLOUD=1`, or put this in `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

If the file already has settings, add the key to them instead of replacing the file. Restart Ollama afterwards. You lose cloud models and web search.

Setting a variable in one terminal does not always reach an app started from a menu or as a service. Follow the FAQ's instructions for your operating system.

Now test the claim yourself:

- Pull the model while you are online, and run it once.
- Quit Ollama completely, then turn off Wi-Fi and unplug any network cable.
- Start Ollama again and run `ollama ls`. Your model should be listed.
- Ask a question with `ollama run`. An answer means this setup works without a network.
- Reconnect only after you have checked every feature you plan to use.

Local does not mean secret. Other software on your computer, backups and shell history can still hold your text. The habits in [using AI safely](@guide:safety) and the [safe AI use checklist](@res:safety) still apply.

## Call the local model from Python

Ollama serves an HTTP API on your machine. By default it binds to `127.0.0.1` port `11434`. The script below uses only the standard library. It lists local models, skips entries that point to a remote host, asks one question and reports speed.

Save it as `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Run it with no arguments first. This mode uses made-up replies, so it works with no Ollama and no network:

```bash
python3 local_llm.py
```

This is the output of our run:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

The 25 comes from the fake numbers in the script. It says nothing about your hardware. With Ollama running, use the real commands:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

Speed is `eval_count` divided by `eval_duration`. The [generate API](https://docs.ollama.com/api/generate) reports the duration in nanoseconds, so the script divides by one billion. The API streams by default. The script sets `stream` to false to get one JSON reply. The remote check relies on the `remote_host` and `remote_model` fields of the [model list](https://docs.ollama.com/api/tags). It is a safety net, not a replacement for local only mode.

## Go deeper

**Context length.** This is how much text the model can consider at once, counted in [tokens](@guide:tokens). The Ollama [context length page](https://docs.ollama.com/context-length) says the default depends on available graphics memory, and that a larger window needs more memory. If a long document seems to be ignored, this is a likely cause. Check the current default there, because it can change. Our guide to [context window problems](@guide:context) explains the symptoms.

You can set it when you start the server:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Memory after a reply.** The FAQ says a model stays loaded for a few minutes by default. The `keep_alive` setting changes that, and `ollama stop` unloads it at once.

**Who can reach the API.** The [authentication page](https://docs.ollama.com/api/authentication) states that the local API needs no authentication. The default address only accepts connections from your own computer. Changing `OLLAMA_HOST` to `0.0.0.0` exposes it to your network. Do not do that unless you have put access control in front of it.

**Disk space.** Models are large. The FAQ lists the default folder for each system and the `OLLAMA_MODELS` variable to move it.

**Judge quality with your own cases.** Write ten real inputs and what a good answer looks like. Run them on two models. Our guide to [LLM evals](@guide:llm-eval) shows how to keep that fair.

## Troubleshooting

- **No answer on port 11434.** Ollama is not running. Open the app or run `ollama serve`.
- **Model not found.** Run `ollama ls` and copy the name exactly, including the part after the colon.
- **Very slow replies.** Check `ollama ps`. Try a smaller model or a shorter context.
- **Download fails behind a company network.** You may need a proxy. See the FAQ, and ask your IT team first.
- **Confident but wrong answers.** Small models can invent facts. Check anything that matters against a primary source.

## When this advice does not apply

This page covers one person on one computer. A shared team server needs authentication, logging, updates and an owner. A regulated workplace may forbid unapproved software, even if it runs offline. We tested the script's offline mode only. We did not benchmark models or hardware for this page, so we make no speed claims.

## Frequently asked questions

### Do I need internet to use Ollama?

You need it to download Ollama and the models. After that, local models run on your machine. Test with the network off, as shown above.

### Do I need a graphics card?

No. The FAQ describes models running fully on the CPU. Expect that to be slower than a GPU.

### Do I need an account or an API key?

Not for the local API. Signing in is for cloud models and some publishing or download features.

### Can a local model read my files?

Not by itself. A model only sees the text you send it. A tool or agent you connect to it may read files, so check its permissions.

### How do I update or remove it?

The FAQ says the macOS and Windows apps download updates automatically, and Linux users re-run the install script. Delete models with `ollama rm`.
