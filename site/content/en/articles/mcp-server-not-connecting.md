---
id: mcp-config-errors
title: MCP Server Not Connecting: Fix Your Config JSON
description: MCP server not connecting? Check the config file path, the JSON fields and the logs, then run a stdlib Python checker on your config file.
order: 206
category: agents-tools
tags: MCP|troubleshooting|Claude Code
tagkeys: mcp|ai-agent
flow: Read the status>Find the right file>Check the JSON>Run the command>Read the logs
glance: First check=claude mcp list|Classic trap=url without type|After editing=restart the client
anchors: MCP server not connecting|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Intermediate
value: A stdlib Python checker for MCP config files that never prints your values, with a runnable broken sample and a symptom table.
format: troubleshooting
opening: mistake
date: 2027-01-20
publish_at: 2027-01-20T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

If your MCP server is not connecting, the mistake is usually in one of four places: **the wrong config file, broken JSON or a wrong field, a launch command that fails, or a client you did not restart**. Check them in that order. In Claude Code, start with `claude mcp list`. In Claude Desktop, open the config from Settings, Developer, Edit Config, then read the logs.

This page is only about repair. For the concept, read [what MCP is](@guide:mcp). To build a server from nothing, follow the [MCP server tutorial](@guide:mcp-server-tutorial).

## Match the symptom first

| What you see | Likely cause | First action |
| --- | --- | --- |
| Claude Code shows no MCP servers | Wrong folder, scope or file | Check the file table below |
| `Failed to connect` | Command fails or URL does not answer | `claude mcp get <name>`, then run the command yourself |
| `Pending approval` | Project server not approved yet | Run `claude` and approve |
| `has a "url" but no "type"` | Remote entry without a type | Add `"type": "http"` (or `sse`, `ws`) |
| Timeout at startup | Slow first run, for example a package download | Retry, or raise `MCP_TIMEOUT` |
| Connected, but no tools | Often a missing environment variable | Read the server's docs, fill `env` |
| Server missing in Claude Desktop | JSON syntax, bad path, no full restart | Check syntax, quit completely, read logs |

The Claude Code rows follow its [troubleshooting guide](https://code.claude.com/docs/en/mcp-quickstart). Statuses and messages change between versions, so update first if yours look different.

## Are you editing the right file?

| Client and scope | File |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (default) | `~/.claude.json`, under the project's entry |
| Claude Code, project | `.mcp.json` in the project root |
| Claude Code, user | `~/.claude.json`, top-level `mcpServers` |

Claude Desktop and Claude Code do not share these files. The Claude Code docs also list paths it does **not** read, including `~/.claude/mcp.json` and `~/.claude/.mcp.json`. A local-scope server belongs to the project where you added it, so it seems to vanish in another folder. Re-add it there, or use `--scope user`.

New to the tool? See the [first Claude Code session](@guide:claude-code). Note that [CLAUDE.md](@guide:claude-md-project-setup) holds instructions, not server definitions.

## What a correct file looks like

This `.mcp.json`, taken from the official quickstart, has one remote and one local server:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Remote entries need `type` and `url`. Local (stdio) entries need `command`, usually with `args`, and optionally `env`. Claude Code reads an entry with no `type` as stdio, which is why a bare `url` fails. The official Claude Desktop guide shows local entries with `command` and `args`, so do not assume a remote entry copied from Claude Code works there.

Typical mistakes to look for:

- A comma after the last item, or comments. Standard JSON allows neither.
- Single backslashes in Windows paths. Write `C:\\Users\\name\\data` inside JSON.
- The whole command line in `command`. Put the program there and each argument in `args`.
- Relative paths such as `./data`. The [debugging guide](https://modelcontextprotocol.io/docs/tools/debugging) warns that the working directory may be undefined, so use absolute paths.
- The same key twice. Python's parser keeps only the last one, and other parsers may do the same quietly.

Prefer not to type the JSON by hand? The [MCP config generator](/apps/mcp-config-generator/) builds the block for your client.

## Run the diagnostic script

Save this as `mcp_check.py`. It uses only the standard library, runs on your machine, opens no network connection and starts no server. It reports field names, server names and line numbers, never the values.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Run `python3 mcp_check.py` with no arguments first. It tests a deliberately broken sample built into the script and must end with `self-test passed`. This is the output of that run:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Two errors and three warnings, from three broken entries. Then check your own file:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

The exit code is 1 when there is an `ERROR`. `WARN` lines are hints that can be false alarms. A clean result means the shape looks right, **not** that the server works. The script does not read the per-project entries nested inside `~/.claude.json`; use `claude mcp get <name>` for those.

Do not paste your config into a chat or a public issue to get help. It may hold tokens. Share the checker's lines instead.

## Test the launch command itself

Copy `command` and `args` into a terminal. The [local server guide](https://modelcontextprotocol.io/docs/develop/connect-local-servers) suggests exactly this. A program that starts and then waits for input is a good sign. An error usually names what is missing, such as Node.js. Only run packages you trust, because they run with your permissions.

If it works in the terminal but not in the client, compare the environment:

- A stdio server inherits only a limited set of environment variables. Pass what it needs through `env`.
- The client may not find the program. Run `which npx` (macOS, Linux) and use the full path in `command`.
- Check that the command shown by `claude mcp get <name>` is what you meant. When adding from the CLI, `--` must separate Claude's options from the server command.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` and `YOUR_KEY` are placeholders. For a remote server, `curl -I` with its URL shows whether it answers: `401` or `403` means you need to authenticate, while `404` or `405` can still mean the server is up, because many endpoints accept only POST. In PowerShell, use `curl.exe`.

## Apply the change and read the logs

Claude Code reads `.mcp.json` at session start, so exit and start again. If you once rejected a project server, run `claude mcp reset-project-choices`. In Claude Desktop, quit the app completely; closing the window is not enough.

For a slow first start in Claude Code, raise the startup limit (milliseconds):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop writes MCP logs here:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` holds connection events and failures. `mcp-server-NAME.log` holds that server's stderr, which is not only errors. Logs can contain private data, so read them before sharing.

## Go deeper

**stdout belongs to the protocol.** A stdio server must not log to stdout; one stray `print()` can disturb the messages. Log to stderr.

**Test without your client.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) connects to a server directly:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

When we checked, it required Node.js 22.23.4+, 24.22.1+ or 26.12.1+. If Inspector connects and your client does not, look at config, environment and client logs. If both fail, look at the server. Its docs also warn that it can store `env` secrets, so read that note first.

**Variables in `.mcp.json`.** Claude Code expands `${VAR}` and `${VAR:-default}` in `command`, `args`, `env`, `url` and `headers`. This lets a team commit the file without committing tokens. An unset variable with no default stays as literal text and produces a warning. See the [MCP reference](https://code.claude.com/docs/en/mcp).

**Connected is not the same as safe.** Tool results are text the model reads, so review [prompt injection](@guide:prompt-injection) risks and the habits in [using AI safely](@guide:safety) before giving [agents](@guide:agents) write access.

## Frequently asked questions

### Why does the server work in Claude Desktop but not in Claude Code?

They read different files. Add the server to Claude Code too. On macOS or WSL, `claude mcp add-from-claude-desktop` can import entries.

### Why do my edits change nothing?

Check the path, then restart the client. In Claude Code, run `claude mcp list` and look for a parse warning; malformed entries are skipped while others still load.

### Does a passing check mean the server will connect?

No. The script reads text. Credentials, packages, network and protocol problems need the command test, logs or Inspector.

### Where should I put API keys?

In `env` for a file only you can read, or, in Claude Code, behind a `${VAR}` reference, which is the choice for a shared `.mcp.json`. Never commit a real key, and revoke any key you have shared by accident.
