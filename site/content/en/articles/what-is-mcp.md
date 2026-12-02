---
id: mcp
title: What Is MCP (Model Context Protocol)? A Beginner's Guide
description: MCP is an open standard for connecting AI apps to tools and data. Learn clients, servers, tools, resources, prompts and the security basics.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
---

If you follow AI news, you will have seen the letters **MCP** next to words like "connectors", "integrations" and "agents". MCP stands for **Model Context Protocol**. It is an open standard that Anthropic introduced in late 2024 to give AI applications one common way to connect to tools and data. Since then, many other companies and open-source projects have built support for it.

This guide explains MCP without jargon: what problem it solves, how the pieces fit together, the three main concepts, the difference between local and remote servers, and the security habits you need before you plug anything in.

## The problem MCP solves

A language model on its own can only work with the text you give it. To be useful in real work, it often needs to reach outside: read a file, search a database, check a calendar, create a ticket. Before a shared standard, every AI app needed a custom integration for every tool. If you have five apps and ten tools, that could mean up to fifty separate connections to build and maintain.

MCP offers a common "plug shape." A tool is wrapped once as an MCP **server**, and any AI app that speaks MCP can use it. A popular analogy is a universal port: instead of a different cable for every device, you use one standard connector.

## The basic architecture

MCP has three roles:

- **Host or client app**: the AI application you use, such as a chat assistant, a coding tool or an agent framework. It contains an MCP **client** that talks to servers.
- **Server**: a small program that exposes capabilities from some tool or data source, such as a file system, a database, a calendar or a project tracker.
- **The model**: it decides, based on your request, whether to use what the servers offer.

The flow looks like this:

1. You connect (configure) a server in your AI app.
2. The app asks the server what it offers.
3. When you make a request, the model can choose to call a capability.
4. The app sends that call to the server and returns the result to the model.
5. The model uses the result to answer you.

Many apps ask you to approve a call before it runs. Keep that approval step on until you fully understand what a server does.

## The three core concepts

MCP servers can offer three kinds of things:

| Concept | What it is | Simple example |
| --- | --- | --- |
| **Tools** | Actions the model can ask to run | "Create a calendar event," "run a database query" |
| **Resources** | Data the app can read as context | A file, a document, a database record |
| **Prompts** | Reusable prompt templates the user can choose | "Summarize this report in a standard format" |

A rule of thumb: **tools do things, resources provide information, prompts provide starting points.** A single server may offer just one of these or all three. Not every AI app supports every concept, so check the documentation of the app you use.

## Local versus remote servers

Servers can run in two places:

- **Local servers** run on your own computer, often started by your AI app. They are handy for working with your files or local tools. They may have access to whatever your user account can reach, so be careful about what they are allowed to touch.
- **Remote servers** run on the internet, usually operated by a service provider. You connect over the network, often with a login or permission screen. They are convenient for online services, but you are trusting that provider with your requests and data.

Neither is automatically safer. The right question is: who wrote this server, what can it access and what does it do with my data?

## What can you do with MCP?

Some everyday examples of what an MCP-enabled assistant could do, depending on which servers you connect:

- read and summarize files from a chosen folder
- look up information in a documentation site
- query a database in read-only mode
- create or update tasks in a project tool
- help a coding assistant inspect a repository

MCP is one way an [AI agent](/guides/ai-agents-explained/) gets its hands and eyes. Tools such as [Claude Code](/guides/claude-code-beginner-guide/) can use MCP servers to extend what they can do. It also complements [RAG](/guides/rag-for-beginners/): a server can be the bridge through which an assistant retrieves relevant data.

## Security: the part not to skip

Giving an AI access to tools means giving it the power to act, so apply the same caution you would to any software with access to your accounts.

### Use least privilege

Give each server the smallest access it needs. Prefer read-only access when possible. Limit a file server to one folder, not your entire disk. Use accounts or tokens with narrow permissions, and avoid connecting a main administrator account.

### Trust only servers you trust

A server is code that can run on your machine or handle your data. Install servers only from sources you recognize, read what permissions they request and check the project's current documentation. Be wary of unknown packages with a catchy name.

### Beware of prompt injection

Text that the model reads can contain hidden instructions, for example in a web page, an email or a document. This is called **prompt injection**. If an assistant reads untrusted content and also has powerful tools, an attacker could try to trick it into misusing them. Reduce the risk by:

- keeping approval prompts on for sensitive actions
- not combining untrusted content with access to private data and the ability to send it out
- reviewing what the assistant plans to do before you allow it

### Protect secrets

Keep keys and tokens out of prompts and shared documents. Use the secure configuration options the app or server provides, and revoke access you no longer use.

### Keep it tidy

Disable servers you are not using, review your connected list occasionally and check the provider's current documentation for updates and security notices.

## A safe way to start

1. Pick one low-risk use case, such as reading a folder of non-sensitive notes.
2. Choose a server from a source you recognize and read its documentation.
3. Grant read-only, narrowly scoped access.
4. Keep manual approval on.
5. Test with harmless data and watch what the assistant asks to do.
6. Expand step by step only if you are comfortable.

## Key takeaways

- MCP is an open standard, introduced by Anthropic in late 2024, for connecting AI apps (clients) to tools and data (servers).
- It replaces many custom integrations with one common way to connect.
- Servers can offer tools (actions), resources (data) and prompts (templates).
- Local servers run on your machine; remote servers run online. Neither is automatically safe.
- Use least privilege, trust only servers you trust, watch for prompt injection and keep approvals on.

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
