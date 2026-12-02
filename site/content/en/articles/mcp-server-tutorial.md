---
id: mcp-server-tutorial
title: MCP Server Tutorial for Beginners: Your First Tool
description: An MCP server tutorial for beginners: build one small, safe tool, connect it to an AI app, watch it get called and learn the security basics.
date: 2026-12-08
publish_at: 2026-12-08T14:00
order: 106
category: agents-tools
tags: MCP|Agents|Beginners
tagkeys: mcp|agents|beginners
flow: Choose one tiny tool>Build the server>Connect it to a host>Test with approvals>Tighten permissions
glance: First goal=One read-only tool|Transport=stdio for local|Key habit=Keep approvals on
anchors: MCP server tutorial|MCP server|build an MCP server|MCP tool|MCP for beginners
sources: MCP architecture overview|https://modelcontextprotocol.io/docs/learn/architecture;;Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code overview|https://code.claude.com/docs/en/overview;;MCP documentation home|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Intermediate
value: A runnable read-only Python MCP server with host config plus a threat checklist, written for a first tool that cannot do harm.
verified: 2026-12-02
---

Tomás has used AI assistants for months, but they always stop at the edge of the chat window. They cannot look at his task list or check a small file on his laptop. One weekend he decides to give an assistant exactly one new ability: reading a short list of tasks from a text file. Nothing that can delete, send or change anything. He starts the connection, asks "What is due this week?", and watches the assistant call his tool and answer with his own data. It is a small moment, and it explains MCP better than any diagram.

This **MCP server tutorial for beginners** walks through the same idea: what you are building, how a first server is structured, how to connect it, and how to keep it safe. If you want the background first, read our introduction to [what MCP is](@guide:mcp).

## What you are building

MCP, the Model Context Protocol, is an open standard for connecting AI applications to tools and data. The official [architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) describes three participants:

- **Host**: the AI application, such as Claude Desktop, an IDE or a coding assistant.
- **Client**: a component inside the host that keeps one connection to one server.
- **Server**: the program that provides context. This is the part you build.

A server can offer three kinds of primitives: **tools** (functions the model can call), **resources** (data to read) and **prompts** (reusable templates). For a first project, build one tool. The official quickstart does the same: it builds a small weather server with two tools and connects it to Claude Desktop.

## Choose a tiny, safe first tool

The best first tool is boring. Good candidates:

- read-only: list the lines of one file
- count words in a piece of text you pass in
- look up a value from a small local table
- return the current date in a chosen format

Poor first candidates are tools that send emails, write files, delete things or call paid APIs. Start with read-only, because a mistake then costs you nothing.

Write down, in one sentence each, what the tool does, what input it takes and what it returns. A clear description matters: the model chooses tools based on their name and description, so vague wording leads to wrong calls. Our [AI agents guide](@guide:agents) explains how assistants decide which action to take.

## Local or remote: pick stdio for learning

The architecture page lists two transports:

| Transport | Where it runs | Good for |
| --- | --- | --- |
| stdio | A local process on your machine, started by the host | Learning, personal tools |
| Streamable HTTP | A remote server reached over the network | Shared services, with proper authentication |

For a first server, use stdio. It has no network exposure and no login to design. The documentation recommends OAuth for obtaining tokens with remote HTTP servers, which is a good reason to postpone remote servers until you are comfortable.

One practical detail from the MCP docs: a stdio server communicates over standard input and output, so your code should not print random text to standard output. Send logs to standard error instead, or the protocol messages can be corrupted. Check the current build guide for the exact advice in your language.

## Step by step: build and connect

The exact code depends on the language and SDK, and the SDKs evolve, so follow the official [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) guide for current commands. The overall process is the same everywhere.

1. **Pick a language and SDK.** The official guide offers several. Choose the one you already know.
2. **Create a project folder** and install the SDK as the guide describes, preferably in an isolated environment.
3. **Define one tool.** Give it a clear name, a plain-language description and an input schema that lists each argument and its type.
4. **Write the function body.** Keep it small and handle bad input with a clear error message instead of crashing.
5. **Run the server over stdio** using the instructions in the guide.
6. **Test it with a developer tool first.** The MCP project lists an Inspector among its development tools, which lets you see the tool list and try a call without involving an AI model.
7. **Register it in a host.** In the host's settings, add your server with the command that starts it. Follow that host's current documentation, because the settings location and format differ.
8. **Restart the host and ask a question** that should trigger the tool.

When the host calls your tool, you will usually see a prompt asking you to approve the call. That is the design: the MCP documentation describes tools as functions the model can call with user approval.

## What happens when the assistant uses your tool

Under the hood, the sequence from the architecture page is simple:

1. The client asks the server what it offers (discovery and a tool list).
2. The host gives the model the list of tool names, descriptions and input schemas.
3. You ask a question. The model decides that a tool is relevant and produces a call with arguments.
4. The host sends that call to your server and receives the result.
5. The model uses the result in its answer.

Seeing this once, with your own tool, makes bigger systems much easier to understand. It also explains why tool descriptions matter, why errors should be readable, and why a server should return only what is needed. If a tool returns too much text, it can also eat into the [context window](@guide:context).

## Keep it safe from day one

A server is code that acts for an AI, so apply the same caution you would to any program with access to your files or accounts. Our guides on [using AI safely](@guide:safety) and MCP security basics cover this in more depth. The essentials:

- **Least privilege.** Give the server access to one folder or one dataset, not your whole disk.
- **Read-only first.** Add write or delete abilities only when you truly need them, and make those require confirmation.
- **Keep approvals on** until you trust the behaviour.
- **Trust the source.** Run only servers you wrote or that come from sources you recognise, and read the code or documentation first.
- **Beware of prompt injection.** Text in files, web pages or emails can contain instructions aimed at the model. Do not combine untrusted content, private data and the power to send information out.
- **Protect secrets.** Keep keys in environment variables or the host's secure settings, never in prompts or shared files.
- **Validate input.** Treat every argument as untrusted, as you would in any program.

## Common first-time problems

- **The tool never appears.** The host may not have restarted, the start command may be wrong, or the server crashed. Run it manually and read the error output.
- **The model never calls the tool.** The description may be vague. Describe when to use it and give an example input.
- **Strange protocol errors.** Check that nothing is printing to standard output in a stdio server.
- **The result is unhelpful.** Return structured, short and clearly labelled text.
- **Behaviour changes after an update.** MCP and its SDKs continue to evolve, so check the docs for the version you use.

## Where to go next

Once the first tool works, you can add a second tool, expose a file as a resource or write a prompt template. You can also see how coding assistants use servers: the [Claude Code overview](https://code.claude.com/docs/en/overview) lists MCP among the ways to extend it, and our [Claude Code guide](@guide:claude-code) covers the basics. If you prefer a no-code route to connect apps, the [n8n tutorial for beginners](@guide:n8n-tutorial-beginners) shows a different approach. For a wider view of free tools to practise with, see the [best free AI tools](@guide:best-free-ai-tools).

## Go deeper: a runnable read-only server and a threat checklist

Here is the "task list" tool from Tomás's story. It is adapted from the official Python quickstart (Python 3.10+ and a recent Python MCP SDK, per the [build guide](https://modelcontextprotocol.io/docs/develop/build-server)). SDK names change between releases, so compare the imports with the current guide; we adapted it but have not tested it on every SDK version.

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Register it in a host such as Claude Desktop, whose config uses a `mcpServers` entry with a command and arguments (paths are placeholders):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

### Why this design is safe-ish

The path is fixed in code, not supplied by the model, so it cannot be steered to another file. The argument is bounded, errors are readable, and the description says when to use the tool. Never accept a file path from the model without confining it to one folder.

### Decision framework: custom server or something else?

| Need | Better choice |
| --- | --- |
| One local file or script for yourself | A small stdio server like this |
| Standard app integration | An existing server from a source you trust, after reading its code |
| Scheduled, rule-based chores | A fixed workflow instead of an agent |

### Threat checklist before you add a second tool

1. Does any tool both read untrusted text and write or send anything? Separate them.
2. Is every argument validated and bounded?
3. Could the output contain instructions? Treat tool output as data.
4. Are secrets in environment variables, not code?
5. Do approvals stay on for anything that changes state?

**When this advice does NOT apply.** If you only want to use ready-made servers, you do not need to write one. And a stdio server on your laptop is a learning setup; a shared remote server needs authentication, logging and review beyond this checklist.

Before you give any assistant a new power, read the [AI agents checklist](@res:agents), which helps you decide what an agent may do, what needs approval and what should stay off limits.

## Key takeaways

- An MCP server is a small program that exposes tools, resources or prompts to an AI app through a client.
- Start with one read-only tool and a local stdio connection.
- Clear tool names and descriptions are what let the model use your tool correctly.
- Test with a developer tool before involving an assistant, and follow the official guide for current code.
- Use least privilege, keep approvals on and treat all input as untrusted.

## FAQ

### What is an MCP server?

It is a program that makes tools, data or prompt templates available to AI applications over the Model Context Protocol. The AI app connects through a client, discovers what the server offers and can call it when relevant.

### Do I need to code to build an MCP server?

Yes, building your own server needs programming. Using ready-made servers may only need configuration in an app's settings. Whichever you choose, read what the server can access first.

### What is the difference between a local and a remote MCP server?

A local server runs on your own machine, usually through the stdio transport. A remote server runs on a network and is reached over Streamable HTTP, typically with authentication. Neither is automatically safer, so judge each by who runs it and what it can reach.

### Which AI apps can use MCP servers?

MCP is an open standard, and several hosts, including Claude Desktop and Claude Code, are named in the official documentation. Support varies by app and version, so check your app's own docs.

### Is it safe to connect an MCP server to my assistant?

It can be, if you limit access, use servers from sources you trust and keep approvals on. The risk comes from what the server can do and what content the model reads, not from the protocol alone.
