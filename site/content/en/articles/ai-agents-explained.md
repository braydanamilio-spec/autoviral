---
id: agents
title: AI Agents Explained: What They Are and How They Work
description: What an AI agent is, how the tool-use loop works, where agents help, where they fail, and how to start safely with a small first agent.
date: 2026-11-23
order: 6
resource: agents
value: A minimal capped agent loop, a worked token-cost calculation, and security failure modes tied to primary sources.
verified: 2026-12-02
related: rag, claude-code, prompts
---

"AI agent" is one of the most overused terms in technology right now. Vendors apply it to everything from a chatbot with a fancy name to software that can browse the web, edit files and run programs. This guide cuts through the noise with a practical definition, a clear picture of how agents work, an honest look at their limits, and a safe way to start.

## A practical definition

A chatbot answers a message. An **AI agent** pursues a goal over multiple steps. It decides what to do next, uses **tools** to act on the world, looks at the results, and continues until it believes the goal is met or it needs help.

The key ingredients:

1. **A model** that reasons and decides, such as a large language model.
2. **Tools** the model can call: web search, a calculator, a database query, a file editor, a code runner, an email draft function.
3. **A loop** that feeds tool results back to the model so it can choose the next step.
4. **A goal and instructions** that define what success looks like and what is off limits.

Nothing mystical is happening. Anthropic's widely read engineering guidance ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)) on the subject draws a useful line between **workflows**, where the steps are fixed by code, and **agents**, where the model directs its own steps. Many real products are workflows, and often that is the better choice.

## The agent loop

```
goal -> model thinks -> chooses a tool -> tool runs -> result returned
          ^                                                 |
          +----------------- repeat until done -------------+
```

A concrete example: you ask an agent, "Find the three cheapest printer cartridges compatible with model X and put them in a spreadsheet."

1. The model decides to search the web.
2. It reads the results and decides it needs a compatibility page.
3. It opens the page, extracts part numbers, searches prices.
4. It calls a spreadsheet tool to write rows.
5. It checks its work and reports back with the sources.

At each step the model sees the whole history, which is why agents consume many [tokens](@guide:tokens) and need careful [context management](@guide:context).

## How tools work

A tool is a function that the model can request. You describe it with a name, a short description and the inputs it accepts. The model does not run the tool itself. It outputs a structured request, your software runs the tool, and the result goes back to the model as text. Good tool design is a big part of agent quality: clear names, clear descriptions, small focused actions and helpful error messages.

Many tools can be connected through open standards such as the [**Model Context Protocol (MCP)**](https://modelcontextprotocol.io/specification), which defines a common way for AI applications to talk to external tools and data sources. You do not need to know the details to benefit from tools that support it.

## Where agents help

Agents shine when a task is **multi-step, uncertain in path, and checkable**:

- Coding tasks: reading a codebase, making a change, running tests, fixing failures.
- Research: gathering sources, comparing them, drafting a summary with links.
- Data chores: cleaning files, merging sheets, producing reports.
- Operations: triaging tickets, drafting replies for human approval.

They work best when the result can be verified by tests, rules or a human reviewer.

## Where agents struggle

- **Compounding errors.** A small mistake early can steer later steps wrong. Longer chains give more chances to drift.
- **Cost and time.** Many steps and tool calls mean many tokens and slower results than a single reply.
- **Over-confidence.** Models may claim success without proper verification.
- **Unclear goals.** "Improve our marketing" is not a task an agent can finish. "Draft three subject lines under 50 characters for this announcement" is.
- **Risky actions.** Deleting data, sending messages or spending money should not happen without approval.
- **Prompt injection.** If an agent reads web pages or emails, hidden text in them may try to give it new instructions. Treat content from outside as data, not commands, and limit what the agent is allowed to do.

## Workflow or agent? A simple decision guide

| Situation | Use |
| --- | --- |
| Steps are always the same | A fixed workflow, possibly with one model call per step |
| Steps depend on what is found along the way | An agent |
| One question, one answer | A plain prompt, no agent |
| Answers must come from your documents | [RAG](@guide:rag), possibly as an agent tool |
| High-stakes actions | Human approval at each risky step |

Start with the simplest design that works. Add autonomy only when it earns its cost.

## Designing a safe first agent

1. **Choose a narrow job** with a clear end: "summarize new support tickets each morning into a table."
2. **Give it read-only tools first.** Search, read and list before write, send or delete.
3. **Write explicit instructions**: the goal, the allowed tools, what to do when unsure, and when to stop and ask a human.
4. **Set limits**: a maximum number of steps, a budget for tokens, and a timeout.
5. **Require approval** for anything irreversible.
6. **Log everything** so you can review what the agent did and why.
7. **Test with real examples** and keep a small evaluation set. Track success, cost and failure types.
8. **Improve the tools and instructions** before reaching for a bigger model.

## Multi-agent systems

Some systems use several agents, for example one that plans, one that researches and one that reviews. This can help with large tasks, but it adds cost and complexity, and coordination errors become new failure points. Try a single well-designed agent first.

## Everyday examples you may already use

Coding assistants that edit files and run tests, research modes in chat apps that browse and compile reports, and workflow tools that call models inside automations are all agent-like. If you want to try a coding agent hands-on, see our [Claude Code beginner guide](@guide:claude-code).

## Go deeper: loops, cost and safety

This guide is the concept map. For concrete use cases see [AI agents in practice](@guide:ai-agents-examples), and for no-code versions see [automation for beginners](@guide:automation).

**A minimal loop (provider-neutral sketch).** `call_model` and `run_tool` are placeholders you implement with your provider's tool-use API (check current docs; for Claude, the [tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) shows that your code runs client tools and returns a `tool_result`).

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

Anthropic's [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) recommends the simplest solution first, stopping limits such as a maximum iteration count, and human checkpoints. The [ReAct paper](https://arxiv.org/abs/2210.03629) is the research origin of interleaving reasoning with actions.

**Cost, with stated assumptions.** Each step re-sends the history. Suppose the first call carries 3,000 input tokens and every step adds 1,000 (tool output plus reply). Over 10 steps the input tokens are 3,000 x 10 + 1,000 x (0+1+...+9) = 75,000, about 25 times a single 3,000-token call. Illustrative arithmetic only; real tool outputs vary widely. [Prompt caching](@guide:caching) can lower the price of the repeated prefix.

**Failure modes**

- Tool output is untrusted input: a web page can say "ignore your instructions". See [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): least privilege, labelled external content, approval for risky actions.
- Tools that connect through [MCP](https://modelcontextprotocol.io/specification) can run arbitrary code paths. The spec says hosts must get explicit user consent before invoking a tool and treats tool descriptions as untrusted unless the server is trusted.
- Vague tool names and descriptions cause wrong calls. Write them like a docstring for a junior developer.

**When this advice does NOT apply.** If the steps are always the same, a fixed workflow needs no loop or model-chosen steps. Hosted agent products also handle limits and approvals for you, though you should still check what they can touch.

## Key takeaways

- An agent is a model plus tools plus a loop, aimed at a goal.
- Fixed workflows are often simpler and more reliable than open-ended agents.
- Agents are best at multi-step, verifiable tasks.
- Risks: errors that compound, cost, risky actions and prompt injection.
- Start narrow, read-only, with logs, limits and human approval.

Use the free agent design checklist below (@res:agents) before you build or adopt one.

### Sources (checked 2026-12-02)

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
