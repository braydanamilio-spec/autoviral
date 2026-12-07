---
id: mcp-config-errors
title: MCP 서버 연결 안 될 때: 설정 JSON 고치기
description: MCP 서버가 연결되지 않나요? 설정 파일 경로, JSON 필드, 로그를 확인하고 표준 라이브러리만 쓰는 Python 점검기로 설정 파일을 검사해 보세요.
order: 206
category: agents-tools
tags: MCP|AI 에이전트|문제 해결
tagkeys: mcp|ai-agent
flow: 상태 읽기>맞는 파일 찾기>JSON 확인>명령 실행>로그 읽기
glance: 첫 확인=claude mcp list|흔한 함정=type 없는 url|수정 후=클라이언트 재시작
anchors: MCP 서버 연결 안 됨|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: 중급
value: 값을 절대 출력하지 않는 MCP 설정 파일용 표준 라이브러리 Python 점검기와 실행 가능한 고장 난 예제, 증상 표.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

MCP 서버가 연결되지 않는다면 원인은 보통 네 곳 중 하나예요. **잘못된 설정 파일, 깨진 JSON이나 틀린 필드, 실패하는 실행 명령, 재시작하지 않은 클라이언트**예요. 이 순서대로 확인하세요. Claude Code에서는 `claude mcp list`부터 시작해요. Claude Desktop에서는 Settings, Developer, Edit Config에서 설정을 열고 로그를 읽으세요.

이 페이지는 문제 해결에만 집중해요. 개념은 [MCP란](@guide:mcp)을 읽으세요. 서버를 처음부터 만들려면 [MCP 서버 만들기](@guide:mcp-server-tutorial)를 따라가세요.

## 먼저 증상 맞춰 보기

| 보이는 현상 | 가능한 원인 | 첫 조치 |
| --- | --- | --- |
| Claude Code에 MCP 서버가 하나도 안 보임 | 폴더, 범위, 파일이 잘못됨 | 아래 파일 표 확인 |
| `Failed to connect` | 명령 실패 또는 URL 무응답 | `claude mcp get <name>` 후 명령을 직접 실행 |
| `Pending approval` | 프로젝트 서버가 아직 승인 전 | `claude`를 실행해 승인 |
| `has a "url" but no "type"` | type 없는 원격 항목 | `"type": "http"`(또는 `sse`, `ws`) 추가 |
| 시작 시 시간 초과 | 느린 첫 실행(예: 패키지 다운로드) | 다시 시도하거나 `MCP_TIMEOUT` 늘리기 |
| 연결되지만 도구가 없음 | 환경 변수 누락인 경우가 많음 | 서버 문서를 읽고 `env` 채우기 |
| Claude Desktop에 서버가 없음 | JSON 문법, 잘못된 경로, 완전 재시작 안 함 | 문법 확인, 완전히 종료, 로그 읽기 |

Claude Code 관련 행은 공식 [문제 해결 가이드](https://code.claude.com/docs/en/mcp-quickstart)를 따라요. 상태와 메시지는 버전에 따라 달라지니, 다르게 보이면 먼저 업데이트하세요.

## 맞는 파일을 고치고 있나요?

| 클라이언트와 범위 | 파일 |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local(기본값) | `~/.claude.json`의 해당 프로젝트 항목 아래 |
| Claude Code, project | 프로젝트 루트의 `.mcp.json` |
| Claude Code, user | `~/.claude.json`의 최상위 `mcpServers` |

Claude Desktop과 Claude Code는 이 파일들을 공유하지 않아요. Claude Code 문서에는 `~/.claude/mcp.json`, `~/.claude/.mcp.json`처럼 **읽지 않는** 경로도 나와 있어요. local 범위 서버는 추가한 프로젝트에 속하므로 다른 폴더에서는 사라진 것처럼 보여요. 거기서 다시 추가하거나 `--scope user`를 쓰세요.

도구가 처음이라면 [Claude Code 첫 세션](@guide:claude-code)을 보세요. [CLAUDE.md](@guide:claude-md-project-setup)는 서버 정의가 아니라 지침을 담는 파일이에요.

## 올바른 파일의 모습

공식 빠른 시작에서 가져온 이 `.mcp.json`에는 원격 서버와 로컬 서버가 하나씩 있어요.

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

원격 항목에는 `type`과 `url`이 필요해요. 로컬(stdio) 항목에는 `command`가 필요하고, 보통 `args`, 선택적으로 `env`를 써요. Claude Code는 `type`이 없는 항목을 stdio로 읽기 때문에 `url`만 있으면 실패해요. 공식 Claude Desktop 가이드는 로컬 항목을 `command`와 `args`로 보여 주므로, Claude Code에서 복사한 원격 항목이 거기서도 동작한다고 가정하지 마세요.

흔히 찾아봐야 할 실수:

- 마지막 항목 뒤의 쉼표나 주석. 표준 JSON은 둘 다 허용하지 않아요.
- Windows 경로의 백슬래시 한 개. JSON 안에서는 `C:\\Users\\name\\data`라고 쓰세요.
- 명령줄 전체를 `command`에 넣는 것. 프로그램은 거기에, 각 인수는 `args`에 넣으세요.
- `./data` 같은 상대 경로. [디버깅 가이드](https://modelcontextprotocol.io/docs/tools/debugging)는 작업 디렉터리가 정의되지 않을 수 있다고 경고하니 절대 경로를 쓰세요.
- 같은 키를 두 번 쓰기. Python 파서는 마지막 것만 남기고, 다른 파서도 조용히 그렇게 할 수 있어요.

JSON을 직접 입력하기 싫다면 [MCP 설정 생성기](/ko/apps/mcp-config-generator/)가 클라이언트에 맞는 블록을 만들어 줘요.

## 진단 스크립트 실행하기

이것을 `mcp_check.py`로 저장하세요. 표준 라이브러리만 쓰고, 내 컴퓨터에서 실행되며, 네트워크 연결을 열지 않고 서버도 시작하지 않아요. 필드 이름, 서버 이름, 줄 번호를 알려 주고 값은 절대 알려 주지 않아요.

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

먼저 인수 없이 `python3 mcp_check.py`를 실행하세요. 스크립트에 내장된 일부러 고장 낸 예제를 시험하며, `self-test passed`로 끝나야 해요. 그 실행 결과는 이래요.

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

고장 난 항목 세 개에서 오류 두 개와 경고 세 개가 나왔어요. 이제 내 파일을 확인하세요.

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

`ERROR`가 있으면 종료 코드는 1이에요. `WARN` 줄은 오탐일 수 있는 힌트예요. 결과가 깨끗하면 형태가 맞아 보인다는 뜻이지, 서버가 동작한다는 뜻은 **아니에요**. 스크립트는 `~/.claude.json` 안에 중첩된 프로젝트별 항목은 읽지 않아요. 그런 항목에는 `claude mcp get <name>`을 쓰세요.

도움을 받겠다고 설정을 대화창이나 공개 이슈에 붙여 넣지 마세요. 토큰이 들어 있을 수 있어요. 대신 점검기의 출력 줄을 공유하세요.

## 실행 명령 자체를 시험하기

`command`와 `args`를 터미널에 복사하세요. [로컬 서버 가이드](https://modelcontextprotocol.io/docs/develop/connect-local-servers)가 바로 이 방법을 권해요. 프로그램이 시작해서 입력을 기다리면 좋은 신호예요. 오류는 보통 Node.js처럼 무엇이 빠졌는지 알려 줘요. 패키지는 내 권한으로 실행되니 믿는 것만 실행하세요.

터미널에서는 되는데 클라이언트에서 안 된다면 환경을 비교하세요.

- stdio 서버는 제한된 환경 변수만 물려받아요. 필요한 것은 `env`로 넘기세요.
- 클라이언트가 프로그램을 못 찾을 수 있어요. `which npx`(macOS, Linux)를 실행하고 `command`에 전체 경로를 쓰세요.
- `claude mcp get <name>`이 보여 주는 명령이 의도한 것인지 확인하세요. CLI에서 추가할 때는 `--`가 Claude의 옵션과 서버 명령을 나눠야 해요.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package`와 `YOUR_KEY`는 자리 표시자예요. 원격 서버는 URL에 `curl -I`를 해 보면 응답 여부를 알 수 있어요. `401`이나 `403`은 인증이 필요하다는 뜻이고, `404`나 `405`여도 서버는 살아 있을 수 있어요. 많은 엔드포인트가 POST만 받기 때문이에요. PowerShell에서는 `curl.exe`를 쓰세요.

## 변경 적용하고 로그 읽기

Claude Code는 세션 시작 시 `.mcp.json`을 읽으므로 종료했다가 다시 시작하세요. 이전에 프로젝트 서버를 거부했다면 `claude mcp reset-project-choices`를 실행하세요. Claude Desktop은 앱을 완전히 종료하세요. 창을 닫는 것만으로는 부족해요.

Claude Code에서 첫 시작이 느리면 시작 제한 시간(밀리초)을 늘리세요.

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop은 MCP 로그를 여기에 써요.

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

`mcp.log`에는 연결 이벤트와 실패가 담겨요. `mcp-server-NAME.log`에는 해당 서버의 stderr가 담기는데, 오류만 있는 것은 아니에요. 로그에 개인 정보가 있을 수 있으니 공유하기 전에 읽어 보세요.

## 더 깊이 알아보기

**stdout은 프로토콜의 것이에요.** stdio 서버는 stdout에 로그를 남기면 안 돼요. 실수로 들어간 `print()` 하나가 메시지를 망칠 수 있어요. 로그는 stderr로 남기세요.

**클라이언트 없이 시험하기.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)는 서버에 직접 연결해요.

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

확인했을 때는 Node.js 22.23.4+, 24.22.1+ 또는 26.12.1+가 필요했어요. Inspector는 연결되는데 클라이언트가 안 되면 설정, 환경, 클라이언트 로그를 보세요. 둘 다 실패하면 서버를 보세요. Inspector 문서는 Inspector가 `env`의 비밀 값을 저장할 수 있다고도 경고하니 그 안내를 먼저 읽으세요.

**`.mcp.json`의 변수.** Claude Code는 `command`, `args`, `env`, `url`, `headers`의 `${VAR}`와 `${VAR:-default}`를 확장해요. 덕분에 팀은 토큰을 커밋하지 않고 파일을 커밋할 수 있어요. 기본값이 없는 미설정 변수는 문자 그대로 남고 경고가 떠요. [MCP 레퍼런스](https://code.claude.com/docs/en/mcp)를 참고하세요.

**연결됐다고 안전한 것은 아니에요.** 도구 결과는 모델이 읽는 텍스트이므로, [에이전트](@guide:agents)에게 쓰기 권한을 주기 전에 [프롬프트 인젝션](@guide:prompt-injection) 위험과 [AI 안전하게 쓰기](@guide:safety) 습관을 살펴보세요.

## 자주 묻는 질문 (FAQ)

### Claude Desktop에서는 되는데 Claude Code에서는 왜 안 되나요?

읽는 파일이 달라요. Claude Code에도 서버를 추가하세요. macOS나 WSL에서는 `claude mcp add-from-claude-desktop`으로 항목을 가져올 수 있어요.

### 수정해도 아무것도 안 바뀌는 이유는 뭔가요?

경로를 확인한 뒤 클라이언트를 재시작하세요. Claude Code에서는 `claude mcp list`를 실행해 파싱 경고를 찾아보세요. 형식이 잘못된 항목은 건너뛰고 나머지는 불러와요.

### 점검을 통과하면 서버가 연결되나요?

아니요. 스크립트는 텍스트를 읽을 뿐이에요. 인증 정보, 패키지, 네트워크, 프로토콜 문제는 명령 시험, 로그, Inspector가 필요해요.

### API 키는 어디에 두어야 하나요?

나만 읽을 수 있는 파일이면 `env`에, Claude Code에서는 `${VAR}` 참조 뒤에 두세요. 공유하는 `.mcp.json`에는 후자가 좋아요. 실제 키는 절대 커밋하지 말고, 실수로 공유한 키는 폐기하세요.
