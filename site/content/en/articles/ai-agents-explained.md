---
id: agents
title: Do You Need an AI Agent? A Decision Tree
description: Decide whether you need an AI agent, a fixed workflow or a plain prompt, with a decision tree, a capped agent loop, cost arithmetic and safety limits.
date: 2026-11-23
order: 6
resource: agents
value: A minimal capped agent loop, a worked token-cost calculation, and security failure modes tied to primary sources.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: rag, claude-code, prompts
format: decision-tree
opening: number-from-a-source
---

Anthropic's engineering team reports that in its data, agents typically use about 4x more tokens than chat interactions, and multi-agent systems about 15x more ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). That is the price tag on autonomy, and it is why the first question about an agent should not be "how do I build one?" but "do I need one?". This page walks from your situation to a recommendation, then shows what a safe first agent looks like.

## First, what counts as an agent

A chatbot answers a message. An **AI agent** pursues a goal over several steps: it picks the next action, calls **tools** (search, a file editor, a database query, a code runner), reads the result and continues until it believes the goal is met or it needs help. The ingredients are a model, tools, a loop and a goal with limits.

Anthropic's [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) draws the line that matters for the tree below: in a **workflow**, code fixes the steps; in an **agent**, the model directs its own steps. Many products sold as agents are workflows, and often that is the better design.

## The decision tree

Start at question 1 and follow the answers.

```
1. Is it one question and one answer?
   YES -> Plain prompt. Stop.
   NO  -> go to 2

2. Are the steps the same every time?
   YES -> Fixed workflow (one model call per step, code in charge). Stop.
   NO  -> go to 3

3. Does the path depend on what is found along the way?
   NO  -> Fixed workflow with a branch or two. Stop.
   YES -> go to 4

4. Can a test, a rule or a human check the result?
   NO  -> Do not automate yet. Keep a human doing the steps, AI drafting.
   YES -> go to 5

5. Is any action irreversible (send, delete, pay, publish)?
   YES -> Agent with read-only tools plus human approval on each risky step.
   NO  -> Agent with a step cap, token budget and logs.
```

A shorter lookup for common cases:

| Situation | Use | Trade-off |
| --- | --- | --- |
| Answers must come from your documents | [RAG](@guide:rag), possibly as an agent tool | You own chunking and evaluation |
| Fix a bug, run tests, loop until green | A coding agent such as [Claude Code](@guide:claude-code) | Needs review of every diff |
| Triage tickets into a table each morning | Workflow, maybe one agent step | Fewer surprises, less flexible |
| "Improve our marketing" | Neither: the goal is not checkable | Rewrite the goal first |

## Branch 1 to 3: why simpler wins

Each extra step is another chance to drift. A small mistake early steers later steps wrong, and models sometimes claim success without verifying. Cost and time grow with every tool call, because each step re-sends the history. Start with the simplest design that works and add autonomy only when it earns its cost. For no-code versions see [automation for beginners](@guide:automation).

## Branch 4: "can it be checked?"

Agents shine when a task is multi-step, uncertain in path and checkable: coding with tests, research with linked sources, data cleanup with row counts, ticket triage with a human reviewer. A goal like "draft three subject lines under 50 characters for this announcement" is checkable. "Make us look good" is not.

## Branch 5: if you build one

1. Choose a narrow job with a clear end.
2. Give it read-only tools first: search, read, list before write, send or delete.
3. Write explicit instructions: goal, allowed tools, what to do when unsure, when to stop and ask.
4. Set a maximum number of steps, a token budget and a timeout.
5. Require approval for anything irreversible, and log everything.
6. Keep a small evaluation set and track success, cost and failure types.
7. Improve the tools and instructions before reaching for a bigger model.

Multi-agent setups (a planner, a researcher, a reviewer) can help with large tasks but add cost and new coordination failures. Try one well-designed agent first. For concrete cases see [AI agents in practice](@guide:ai-agents-examples).

## Go deeper: the loop, the cost and the risks

**A minimal loop (provider-neutral sketch).** `call_model` and `run_tool` are placeholders you implement with your provider's tool-use API. For Claude, the [tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) shows that your code runs client tools and returns a `tool_result`.

```python
MAX_STEPS = 8                      # hard stop: never loop forever
READ_ONLY = {"search", "read_file"}  # tools allowed without approval

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # placeholder
    if not reply.tool_calls:                     # model answered: done
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Denied by user."
        else:
            result = run_tool(call)              # placeholder
        messages.append(tool_result(call, result))  # placeholder
else:
    print("Stopped: step limit reached")         # report, do not retry silently
```

The [ReAct paper](https://arxiv.org/abs/2210.03629) is the research origin of interleaving reasoning with actions.

**Cost, with stated assumptions.** Suppose the first call carries 3,000 input tokens and every step adds 1,000 (tool output plus reply). Over 10 steps the input tokens are 3,000 x 10 + 1,000 x (0+1+...+9) = 75,000, about 25 times a single 3,000-token call. This is illustrative arithmetic; real tool outputs vary widely. [Prompt caching](@guide:caching) can lower the price of the repeated prefix, and [tokens](@guide:tokens) explains how usage is counted.

**Risks tied to sources**

- Tool output is untrusted input: a web page can say "ignore your instructions". See [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): least privilege, labelled external content, approval for risky actions.
- Tools connected through [MCP](https://modelcontextprotocol.io/specification) open new code paths. The spec says hosts must get explicit user consent before invoking a tool and should treat tool descriptions as untrusted unless the server is trusted.
- Vague tool names and descriptions cause wrong calls. Write them like a docstring for a junior developer.

**When this does NOT apply.** If the steps are always the same, you never needed the loop, so the tree ends at question 2. Hosted agent products handle limits and approvals for you, though you should still check what they can touch. And the 4x and 15x figures describe one vendor's data, not a law: measure your own runs.

Use the free agent design checklist below (@res:agents) before you build or adopt one.

## Key takeaways

- An agent is a model plus tools plus a loop, aimed at a goal.
- Walk the tree: plain prompt, then fixed workflow, then agent, only when needed.
- Agents need a checkable result; if you cannot check it, do not automate it.
- Start read-only, with a step cap, logs and human approval on risky actions.
- Treat everything the agent reads from outside as data, not commands.

### Sources (checked 2026-12-06)

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## FAQ

### Is an AI agent the same as a chatbot?

No. A chatbot replies to messages. An agent pursues a goal across multiple steps and uses tools to act. Some chatbots include agent features.

### Do agents think for themselves?

They choose steps based on the model's reasoning about the goal and results, within the tools and rules you provide. They do not have goals of their own beyond those instructions.

### Are agents safe to give access to my files or email?

Only with care. Grant the minimum access needed, prefer read-only at first, require approval for sending or deleting, and be cautious with untrusted content such as web pages.

### Do I need to code to use an agent?

Not always. Many products include agents with a chat interface. Building a custom one usually involves code or a visual automation tool.

### What is MCP?

The Model Context Protocol is an open standard for connecting AI applications to tools and data sources in a consistent way.
