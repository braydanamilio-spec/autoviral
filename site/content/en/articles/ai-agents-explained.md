---
id: agents
title: Do You Need an AI Agent? A Decision Tree
description: AI agent, fixed workflow or plain prompt? A decision tree, a runnable guarded loop, token and reliability math, and the safety limits to set.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: A runnable agent loop with a scripted stand-in model that shows the approval gate, repeated-call stop and token budget firing, plus token-growth and step-reliability calculations we ran.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
ai_review: 11d42705c736784c 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-09
---

Anthropic's engineering team reports that in its data, agents typically use about 4x more tokens than chat interactions, and multi-agent systems about 15x more than chats ([multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)). That is part of the price of autonomy, and it is why the first question should not be "how do I build an agent?" but "do I need one?". This page takes you from your situation to a recommendation, then lets you watch the guard rails of a small agent work.

## First, what counts as an agent

A chatbot answers a message. An **AI agent** works toward a goal over several steps: the model picks the next action, your software runs a **tool** (search, file reader, database query, email), the model reads the result and decides again, until it is done or stopped.

Anthropic's [Building effective agents](https://www.anthropic.com/research/building-effective-agents) draws the useful line: in a **workflow**, models and tools follow predefined code paths; in an **agent**, the model dynamically directs its own process and tool use. The same article recommends the simplest solution possible, which might mean no agentic system at all.

## The decision tree

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situation | Use | Why |
| --- | --- | --- |
| Answers must come from your documents | [RAG](@guide:rag) | One lookup is usually a fixed step |
| Fix a bug, run tests, repeat | A coding agent such as [Claude Code](@guide:claude-code) | Tests check the result; you review diffs |
| Sort tickets into a table each morning | Workflow | The steps never change |
| "Improve our marketing" | Neither | Nothing can check it; rewrite the goal |

For no-code versions of branch 2, see [automation for beginners](@guide:automation). For worked cases, see [agent examples](@guide:ai-agents-examples).

## Watch the guard rails work

The loop below is a **simulation**: `scripted` plays the part of the model with a fixed list of tool calls, so you can run it offline and nothing is sent anywhere. The guards are the real subject: a step cap, a token budget, approval for non-read tools and a repeated-call stop. Token sizes are assumptions: 3,000 for the first call, 1,000 more per step.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

In the second run we scripted the model to obey an instruction planted in a web page. The approval gate stopped the email without needing to recognize the attack. In the last run the budget fired before the step cap, which is why you want both.

To make it real, replace `scripted` with a model call. With Claude, the [tool use docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) show the round trip: the model returns a `tool_use` block, your code runs the operation and sends back a `tool_result`.

## If you build one

Pick one narrow job with a clear finish. Start with read-only tools. State the goal, the allowed tools, what to do when unsure and when to ask. Log every call. Keep a small set of test tasks and record success, cost and failure type before you change the model. Several agents add cost and coordination, so try one first.

## Go deeper

**Token growth, from the same assumptions.** And a second calculation: if each step succeeds independently with probability p, a chain of n steps succeeds with p to the power n. Real steps are not independent and agents can recover from errors, so treat it as intuition, not a forecast.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Doubling the steps from 10 to 20 more than triples the input tokens here. [Prompt caching](@guide:caching) can lower the price of the repeated prefix; [tokens](@guide:tokens) explains how usage is counted.

**Where the pattern comes from.** The [ReAct paper](https://arxiv.org/abs/2210.03629) studied interleaving reasoning with actions, which is the shape of most agent loops today.

**Security.** Treat tool output as data. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) notes that it is unclear whether fool-proof prevention of prompt injection exists, and advises least privilege and human approval for privileged actions. For [MCP](@guide:mcp) connections, the [specification](https://modelcontextprotocol.io/specification) says hosts must obtain explicit user consent before invoking any tool, and should treat tool descriptions as untrusted unless they come from a trusted server.

**Where this simulation is too simple.** It trusts tool *names*. A "read" tool that fetches any URL can still leak data through the address it requests, so restrict arguments as well. And short, [clearly written instructions](@guide:prompts) help but are not a security boundary.

**When it does not apply.** If steps never change, you never needed a loop. Hosted agent products manage limits for you, but check what they can touch.

Use the free agent design checklist (@res:agents) before you build or adopt one.

### Sources (checked 2026-12-04)

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## FAQ

### Is an AI agent the same as a chatbot?

No. A chatbot replies. An agent takes several steps and uses tools to act. Some chat apps include agent features.

### Are agents safe with my files or email?

Only with limits you control: minimum access, read-only first, approval before sending or deleting.

### Do I need to code to use one?

Not for ready-made products. Building your own usually needs code or a visual automation tool.

### What is MCP?

The Model Context Protocol is an open standard for connecting AI applications to tools and data sources.
