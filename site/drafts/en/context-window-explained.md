---
id: context
title: Context Window Problems: Why Your AI Forgets
description: Troubleshoot context window problems: forgotten instructions, drifting answers, too-long errors and ignored facts, with ranked causes and fixes.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: A runnable simulation of three ways a full window is handled (what gets lost and what you pay), a budget function, a position-test prompt generator and checked overflow behavior.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
sources: Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic: Compaction|https://platform.claude.com/docs/en/build-with-claude/compaction;;Anthropic: Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Anthropic: Effective context engineering|https://www.anthropic.com/research/effective-context-engineering-for-ai-agents;;Liu et al.: Lost in the Middle|https://arxiv.org/abs/2307.03172
format: troubleshooting
opening: mistake
ai_review: 7a3f35ed1e4cd1b0 2026-12-05 AI reviewer (not the author)
---

The most common mistake with long AI chats is blaming the model. "It forgot what I said" feels like carelessness, so people repeat themselves louder. Often the text was simply never sent again, or it sat so deep in a crowded input that it barely counted. The limit behind both is the **context window**: all the text, measured in [tokens](@guide:tokens), that a model can reference while producing a reply, *including the reply itself*. Between turns the model does not carry your chat in its head. The application sends the history again each time.

This page is organized by symptom. Find yours, run the quick check, apply the fix. Further down, a small simulation shows why the common fixes behave so differently.

## Symptom index

| What you see | Most likely cause | Jump to |
| --- | --- | --- |
| It forgot my first instruction | Old messages were dropped or buried | Symptom 1 |
| Answers get vaguer as the chat grows | A cluttered window | Symptom 2 |
| "Prompt is too long" or a 400 error | The input does not fit | Symptom 3 |
| It misses a fact I pasted | The fact sits mid-way in a long input | Symptom 4 |
| The chat is slow and expensive | Everything is resent on every turn | Symptom 5 |

## Symptom 1: "It forgot what I told it at the start"

**Likely causes**

1. The app dropped the oldest messages. Anthropic's docs note that chat interfaces can manage the window on a rolling first-in, first-out basis.
2. The app replaced old turns with a summary, and your rule did not survive the summary.
3. The instruction is still there but buried under many later messages.

**Check.** Ask: "Quote my first instruction word for word." If it cannot, suspect causes 1 or 2. If it quotes the rule and still ignores it, suspect cause 3.

**Fix.** Put standing rules where the product keeps them on every turn, usually a [system prompt](@guide:system-prompts) or project instructions. Otherwise restate them in a recent message. For long projects, open a new chat with a summary you wrote and checked yourself.

## Symptom 2: "Answers get worse as the chat gets longer"

Old drafts, half-relevant files and abandoned ideas compete with your current question. Anthropic's documentation calls the effect **context rot**: as the token count grows, accuracy and recall degrade.

**Check.** Paste your latest question into a fresh chat with only the facts it needs. A clearly better answer means clutter was the problem.

**Fix.** New task, new chat. Carry over decisions and constraints, not the whole discussion. A larger window lets you include more; it does not make including more a good idea.

## Symptom 3: "Message too long" or an API 400 error

**Likely causes**

1. The input alone exceeds the window.
2. Input you did not count: system prompt, tool definitions, retrieved documents, images, kept thinking blocks.
3. Little room is left, so the reply is cut off.

On the Anthropic API, per its [context window page](https://platform.claude.com/docs/en/build-with-claude/context-windows) (checked 2026-12-04): an input that alone exceeds the window returns a 400 `invalid_request_error`. On Claude 4.5 models and newer, a request where input plus `max_tokens` exceeds the window is accepted, and if generation reaches the limit it stops with `stop_reason: "model_context_window_exceeded"`. Earlier models return a validation error instead. Other providers differ.

**Check.** Use your provider's token counter, and read the stop reason of a cut-off reply.

**Fix.** Send the relevant slice: chapter 3 rather than the whole file, a function and its direct dependencies rather than the repository. For large collections, [retrieval (RAG)](@guide:rag) picks passages per question.

## Symptom 4: "It ignored a fact I pasted"

Position matters. Liu and colleagues, in ["Lost in the Middle"](https://arxiv.org/abs/2307.03172), observed that performance was often highest when the relevant information sat at the beginning or end of the input and degraded significantly in the middle. That study used the models of its time, so test yours with the generator below.

**Fix.** Long material first, question last, and ask the model to quote the passage it relies on. Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommends putting long documents (20k+ tokens) above the query and reports that a query at the end can improve quality by up to 30% in its tests, especially with complex, multi-document inputs.

## Symptom 5: "The chat is slow and expensive"

Each turn resends the history, so input tokens grow with every message, and tool results in an [agent](@guide:agents) loop pile up the same way. **Check** the usage numbers returned by the API. **Fix** by summarizing, clearing old tool results, and using [prompt caching](@guide:caching) for the stable beginning. Caching changes what you pay, not whether the tokens occupy the window.

## What each fix really does: a simulation

The script below is a **simulation, not a test of any product**. Assumptions: a toy window of 8,000 tokens, 700 reserved for the reply, a 300-token system prompt, a 100-token rule in your first message, then turns that each add 600 tokens of history. It compares three policies over 30 turns.

```python
WINDOW, RESERVE, SYSTEM, RULE, TURN, TURNS = 8000, 700, 300, 100, 600, 30

def run(policy):
    history = [("rule", RULE)]          # your first message
    billed, lost_at = 0, None
    for t in range(1, TURNS + 1):
        history.append(("turn", TURN))
        size = lambda: SYSTEM + sum(n for _, n in history)
        if size() > WINDOW - RESERVE:
            if policy == "drop-oldest":
                while size() > WINDOW - RESERVE:
                    history.pop(0)
            elif policy == "pin-rule":
                while size() > WINDOW - RESERVE:
                    history.pop(1)
            elif policy == "summarize":  # keep last 3 turns, rest becomes 500 tokens
                history = [("summary", 500)] + history[-3:]
        if lost_at is None and all(k != "rule" for k, _ in history):
            lost_at = t
        billed += size()
    return lost_at, billed

print("policy       rule text gone at   input tokens over 30 turns")
for p in ("drop-oldest", "pin-rule", "summarize"):
    lost, billed = run(p)
    print(f"{p:<12} {str(lost or 'never'):<19} {billed:,}")
```

```text
policy       rule text gone at   input tokens over 30 turns
drop-oldest  12                  175,100
pin-rule     never               177,000
summarize    12                  128,800
```

Read it like this. Dropping the oldest message loses your rule as soon as the window first fills. Pinning keeps the rule at about the same cost. Summarizing is the cheapest here because it empties the window in one go, but the original wording is gone, and whether the rule survives depends on the summary. These totals follow only from the assumed sizes; change the constants to match your chat.

## Go deeper

**Budget before you send.** Everything in the request counts: system prompt, messages including tool results, images and documents, and tool definitions. The output, thinking included, counts too.

```python
def room_for_documents(window, reply, system=0, tools=0, history=0):
    return window - reply - system - tools - history

for window in (200_000, 1_000_000):
    free = room_for_documents(window, reply=8_000, system=2_000, tools=3_000, history=20_000)
    print(f"window {window:>9,}: {free:>9,} tokens left for documents")
```

```text
window   200,000:   167,000 tokens left for documents
window 1,000,000:   967,000 tokens left for documents
```

The two window sizes are the ones Anthropic lists (1M on a set of newer models, 200k on other Claude models); the other numbers are assumptions.

**Position test generator.** This builds three versions of the same long input with one planted fact. Paste each into your model, ask the question, repeat three times and count correct answers.

```python
def position_test(fact, filler_line, lines=400):
    body = [f"{i:03d}. {filler_line}" for i in range(lines)]
    out = {}
    for name, at in (("start", 5), ("middle", lines // 2), ("end", lines - 5)):
        doc = body[:at] + [fact] + body[at:]
        out[name] = "\n".join(doc) + "\n\nQuestion: what is the archive code? Quote the line."
    return out

tests = position_test("The archive code is KV-4821.", "Routine status note, nothing to report.")
for name, text in tests.items():
    line = next(i for i, s in enumerate(text.splitlines(), 1) if "KV-4821" in s)
    print(f"{name:<6} fact on line {line:>3} of {len(text.splitlines())}")
```

```text
start  fact on line   6 of 403
middle fact on line 201 of 403
end    fact on line 396 of 403
```

The filler is deliberately dull and identical, which makes this an easy test. Replace it with your own documents for a realistic one. We have not run it against any model.

**Server-side help.** Anthropic offers [compaction](https://platform.claude.com/docs/en/build-with-claude/compaction), which has Claude summarize older turns on the server, and context editing, which clears old tool results or thinking blocks. Compaction is in beta, so check current model support before relying on it. Its engineering team's [context engineering note](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) states the aim well: the smallest set of high-signal tokens that gets the outcome.

**When this does not matter.** Short chats and small files never come near the limit. And if a task truly needs the whole text, such as cross-checking a contract end to end, trimming will lose meaning: choose a model with a larger window and verify the result. For coding sessions, see the [Claude Code guide](@guide:claude-code).

The free [context window checklist](@res:context) gives you a short routine before pasting a big document, and our [prompt habits](@guide:prompts) help keep instructions short.

**Sources (checked 2026-12-04)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)
- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)

## FAQ

### Is the context window the same as the model's memory?

It is closer to short-term working memory for the current reply. "Memory" features in some apps are a separate layer that stores facts and puts them back into the window later.

### Does a bigger context window always give better answers?

No. It lets you include more, but accuracy and recall can degrade as the input grows, and every resent token costs time and money.

### Do cached tokens free up space?

No. Cached prefixes still occupy the window; only their price changes.

### Can I make the window bigger?

Not yourself. It belongs to the model, and sometimes to your plan. You can use it better or pick a model with a larger one.
