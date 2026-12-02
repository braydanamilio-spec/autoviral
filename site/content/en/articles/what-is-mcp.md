---
id: mcp
title: What Is MCP (Model Context Protocol)? A Beginner's Guide
description: MCP is an open standard for connecting AI apps to tools and data. Learn clients, servers, tools, resources, prompts and the security basics.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
format: explainer-deep
opening: mistake
sources: Introducing the Model Context Protocol (Anthropic, 25 Nov 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP specification|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (official quickstart)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

The most common first mistake with MCP goes like this: you find a file server, point it at your whole home folder, switch off the approval prompts "to save clicks", and ask the assistant to "tidy things up". Nothing in the protocol stopped you, because MCP is plumbing, not a safety system. To avoid that mistake you need a clear picture of what MCP is and where each piece sits. That is what this guide builds, starting from one analogy and ending in the wire-level details.

**MCP** stands for **Model Context Protocol**. It is an open standard that Anthropic [announced on 25 November 2024](https://www.anthropic.com/news/model-context-protocol) to give AI applications one common way to connect to tools and data. Since then, many other companies and open-source projects have built support for it.

## One analogy: the universal port

Before a shared standard, every AI app needed a custom integration for every tool. With five apps and ten tools, that could mean up to fifty separate connections to build and maintain. Think of a laptop with a different socket for every device you own. MCP is the single standard port: wrap a tool once as an MCP server, and any app that speaks MCP can plug into it. The [specification](https://modelcontextprotocol.io/specification/latest) says the messages are JSON-RPC 2.0, and that the design took inspiration from the Language Server Protocol.

The analogy has a limit worth remembering: a port moves data and nothing more. It does not decide whether the device on the other end is trustworthy.

## The picture in words

```
  YOU
   |  ask, approve or deny
   v
+--------------------------+        +-------------------+
| HOST (the AI app)        |        | MODEL             |
|  +--------------------+  | <----> | decides whether   |
|  | MCP CLIENT         |  |        | to use a tool     |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  JSON-RPC 2.0 messages
             |  (local: stdio  |  remote: network)
             v
+--------------------------+
| MCP SERVER               |   exposes: tools / resources / prompts
|  wraps a file system, a  |
|  database, a calendar... |
+--------------------------+
```

The flow has five steps. You configure a server in your AI app. The app asks the server what it offers. When you make a request, the model can choose to call a capability. The app sends that call to the server and returns the result to the model. The model uses the result to answer you. Many apps ask you to approve a call before it runs: keep that on until you fully understand the server.

## Inside the box: the three things a server offers

| Concept | What it is | Who controls it | Simple example |
| --- | --- | --- | --- |
| **Tools** | Actions the model can ask to run | The model proposes, you approve | "Create a calendar event," "run a database query" |
| **Resources** | Data the app can read as context | The app or user selects it | A file, a document, a database record |
| **Prompts** | Reusable prompt templates | The user picks one | "Summarize this report in a standard format" |

Rule of thumb: **tools do things, resources provide information, prompts provide starting points.** A server may offer one or all three, and not every app supports every concept, so check the documentation of the app you use.

Servers also run in two places. **Local servers** run on your own computer, often started by your app, and may reach whatever your user account can reach. **Remote servers** run on the internet, usually operated by a provider, so you trust that provider with your requests and data. Neither is automatically safer. Ask: who wrote this server, what can it access and what does it do with my data? In practice, MCP is one way an [AI agent](@guide:agents) gets its hands and eyes, tools such as [Claude Code](@guide:claude-code) can use servers to extend what they do, and a server can be the bridge through which an assistant retrieves data, complementing [RAG](@guide:rag).

## A minimal server (Python, stdio)

The [official quickstart](https://modelcontextprotocol.io/docs/develop/build-server) installs `mcp[cli]` with `uv`, needs Python 3.10 or higher and says to use Python SDK 2.0.0 or higher. SDK class names have changed between versions, so **check the current docs** before copying.

```python
# Sketch based on the official quickstart. Names in quotes are placeholders.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # server name shown to the client

@mcp.tool()
async def word_count(text: str) -> str:
    """Count the words in a piece of text."""   # the model reads this description
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # local server started by the AI app
```

Two details show how the pieces connect. The docstring becomes the tool description the model reads, which is why the spec treats descriptions as untrusted input from untrusted servers. And the quickstart warns that a stdio server must never write to stdout (so no `print()`), because that corrupts the JSON-RPC messages. Log to stderr instead. For a full build, follow our [MCP server tutorial](@guide:mcp-server-tutorial).

## Where the analogy breaks: security internals

The spec's [security principles](https://modelcontextprotocol.io/specification/latest) say users must consent before data is shared or any tool is invoked, that tools represent arbitrary code execution, and that tool descriptions should be treated as untrusted unless the server is trusted. The protocol cannot enforce this, so the host and you must. The general habits are in [using AI safely](@guide:safety).

| Risk | Example | Mitigation |
| --- | --- | --- |
| Over-broad scope | File server pointed at your whole disk | One folder, read-only |
| Untrusted tool text | A description or result with hidden instructions | Trusted sources only, keep approvals on |
| Prompt injection via content | A web page the assistant reads | Do not combine untrusted input, private data and send-out tools |
| Excessive agency | A tool that can delete or pay | Split read and write tools, require confirmation |
| Leaked secrets | Token in a config you share | Env variables, short-lived narrow tokens |

**Prompt injection** is text the model reads, in a web page, email or document, that contains instructions trying to make it do something you did not ask for. These risks map to entries such as Prompt Injection and Excessive Agency in the [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

Before installing a third-party server, answer five questions: who maintains it and can you read the source; what exact permissions or scopes it asks for; whether it runs locally with your user rights or remotely with your data leaving the machine; whether you can start with a throwaway account and read-only access; and whether you know how to remove it and revoke its token. Then start small: one low-risk use case such as a folder of non-sensitive notes, read-only access, manual approval on, harmless test data, and expand step by step.

**When this advice does NOT apply:** if you only use a hosted app's built-in connectors with an admin-managed policy, much of this is handled for you, though the least-privilege idea still holds. And for a one-off task, a plain script or API call may be simpler than MCP.

Planning to give an assistant tools? Grab our free [agent design checklist](@res:agents) and walk through goal, tools, limits and review points before you connect anything.

## Key takeaways

- MCP is an open standard, introduced by Anthropic in November 2024, for connecting AI apps (clients) to tools and data (servers).
- It replaces many custom integrations with one common way to connect.
- Servers can offer tools (actions), resources (data) and prompts (templates).
- Local servers run on your machine; remote servers run online. Neither is automatically safe.
- Use least privilege, trust only servers you trust, watch for prompt injection and keep approvals on.

**Sources (checked 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25 Nov 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP specification](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, official quickstart](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## FAQ

### Is MCP only for Claude?

No. Anthropic introduced it, but it is an open standard and other AI apps and tools can support it. Check each app's documentation to see what it supports.

### Do I need to code to use MCP?

Not always. Many apps let you add ready-made servers through settings. Building your own server does need programming skills.

### What is the difference between MCP and an API?

An API is a specific interface for one service. MCP is a common protocol that lets AI apps discover and use capabilities from many servers in a consistent way, and a server often wraps an API underneath.

### Is MCP safe?

The protocol is a way of connecting things, so safety depends on the servers you choose, the permissions you give and your settings. Apply least privilege and keep approvals on.

### What is prompt injection?

It is when text the AI reads, such as a web page or email, contains instructions that try to make the AI do something you did not ask for. It is a good reason to be careful with powerful tools and untrusted content.
