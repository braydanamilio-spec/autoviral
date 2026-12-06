---
id: mcp-server-tutorial
title: MCP Server Tutorial for Beginners: Your First Tool
description: An MCP server tutorial for beginners: build one small, safe tool, connect it to an AI app, watch it get called and learn the security basics.
date: 2026-12-14
publish_at: 2026-12-14T14:00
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
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
---

Can you build a working MCP server in under an hour without giving an AI anything dangerous to touch? Yes, if the first tool is read-only. This **MCP server tutorial for beginners** walks you through one small Python tool, `list_tasks`, that reads a text file, then connects it to an AI app and shows the assistant calling it. MCP, the Model Context Protocol, is an open standard for connecting AI applications to external tools and data, and the official [architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) splits it into hosts, clients and servers. For the background first, read our introduction to [what MCP is](@guide:mcp).

## What you are building

A server can offer three primitives: **tools** (functions the model can call), **resources** (data to read) and **prompts** (reusable templates). You will build one tool, `list_tasks`, that reads a short text file of tasks. Nothing can delete, send or change anything. The three participants:

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

Prerequisites: Python 3.10 or newer, and the Python MCP SDK as described in the official [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) guide. SDK names change between releases, so follow that guide for current commands. We adapted the code below from its Python quickstart but have not tested it on every SDK version.

We use **stdio**, a local process started by the host. It has no network exposure and no login to design. The other transport, Streamable HTTP, is for remote servers and needs proper authentication (the docs recommend OAuth for tokens), so postpone it.

## Milestone 1: create the task file

Make a folder and a file `tasks.txt` with three or four lines, for example "Send report - Tue" and "Book dentist - Thu".

Expected result: `cat tasks.txt` prints your lines. Note its absolute path.

## Milestone 2: write the server

Save this as `tasks_server.py`, replacing the placeholder path:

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

Why it is built this way: the path is fixed in code, so the model cannot steer it to another file. The argument is bounded, errors are readable, and the docstring says when to use the tool. The model picks tools by name and description, so vague wording leads to wrong calls. A stdio server talks over standard input and output, so never `print()`; log to standard error or protocol messages can be corrupted.

Expected result: running the file from a terminal waits silently for input, with no error. Stop it with Ctrl+C.

## Milestones 3 and 4: test, then connect

### Milestone 3: test without an AI model

The MCP project lists an Inspector among its development tools, which shows the tool list and lets you try a call with no model involved. Follow the build guide for the current command.

Expected result: you see one tool, `list_tasks`, with its description and `max_lines` argument, and a call returns your task lines.

### Milestone 4: register it in a host

In a host such as Claude Desktop the config uses a `mcpServers` entry with a command and arguments (paths are placeholders; the file location differs per host, so check its docs):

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

Restart the host fully.

Expected result: the host shows a new tool or connector named "tasks".

## Milestone 5: ask a question that needs the tool

Ask: "What is due this week?" The host should show an approval prompt for `list_tasks`. That is the design: tools are functions the model can call with user approval. Approve it.

Expected result: the answer contains your own task lines. What happened underneath: the client discovered the tool list, the host gave the model the names, descriptions and schemas, the model produced a call, the host sent it to your server and the model used the result. Tool output also consumes the [context window](@guide:context), so return only what is needed.

## It did not work: ranked causes

| Symptom | Most likely cause | Check |
| --- | --- | --- |
| Tool never appears | Host not fully restarted, wrong start command, or the server crashed | Run the command manually and read the error output |
| Tool appears but is never called | Vague description | Say when to use it, add an example input |
| Strange protocol errors | Something prints to standard output | Search for `print(`; log to stderr |
| Unhelpful result | Output too long or unlabelled | Return short, clearly labelled text |
| Broke after an update | MCP and SDKs evolve | Re-read the docs for your version |

## Go deeper: safety and when to go further

A server is code that acts for an AI, so apply the caution you would to any program with access to your files. Our guides on [using AI safely](@guide:safety) and [AI agents](@guide:agents) go further. Essentials: least privilege (one folder, not your disk), read-only first, approvals on until you trust it, run only servers from sources you recognise after reading their code, and keep secrets in environment variables.

Before you add a second tool, run this threat check:

1. Does any tool both read untrusted text and write or send anything? Separate them. Text in files or emails can carry instructions aimed at the model (prompt injection).
2. Is every argument validated and bounded?
3. Could the output contain instructions? Treat tool output as data.
4. Do approvals stay on for anything that changes state?

| Need | Better choice |
| --- | --- |
| One local file or script for yourself | A small stdio server like this one |
| Standard app integration | An existing server you trust, after reading its code |
| Scheduled, rule-based chores | A fixed workflow, such as in our [n8n tutorial](@guide:n8n-tutorial-beginners) |

Next steps: add a second tool, expose a file as a resource or write a prompt template. The [Claude Code overview](https://code.claude.com/docs/en/overview) lists MCP among the ways to extend it, and the [MCP documentation home](https://modelcontextprotocol.io) links the rest. For free tools to practise with, see the [best free AI tools](@guide:best-free-ai-tools).

**When this advice does NOT apply.** If you only want ready-made servers, you do not need to write one. And a stdio server on your laptop is a learning setup; a shared remote server needs authentication, logging and review well beyond this checklist.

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
