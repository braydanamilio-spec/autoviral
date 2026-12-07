---
id: mcp-server-tutorial
title: MCP 서버 만들기: 초보자를 위한 첫 번째 도구
description: 초보자를 위한 MCP 서버 튜토리얼이에요. 작고 안전한 도구 하나를 만들어 AI 앱에 연결하고, 호출되는 모습을 확인하며 보안 기초를 배워요.
date: 2026-12-17
publish_at: 2026-12-17T00:00
order: 106
category: agents-tools
tags: MCP|에이전트|초보자
tagkeys: mcp|agents|beginners
flow: 작은 도구 하나 고르기>서버 만들기>호스트에 연결>승인 켜고 테스트>권한 좁히기
glance: 첫 목표=읽기 전용 도구 하나|전송 방식=로컬은 stdio|핵심 습관=승인은 계속 켜 두기
anchors: MCP 서버 튜토리얼|MCP 서버|MCP 서버 만들기|MCP 도구|초보자 MCP
sources: MCP 아키텍처 개요|https://modelcontextprotocol.io/docs/learn/architecture;;MCP 서버 만들기|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code 개요|https://code.claude.com/docs/en/overview;;MCP 문서 홈|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: 중급
value: 호스트 설정까지 갖춘 실행 가능한 읽기 전용 Python MCP 서버와, 해를 끼칠 수 없는 첫 도구를 위한 위협 체크리스트.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI에게 위험한 것을 건드리게 하지 않고도 한 시간 안에 동작하는 MCP 서버를 만들 수 있을까요? 첫 도구가 읽기 전용이라면 가능해요. 이 **초보자를 위한 MCP 서버 튜토리얼**은 텍스트 파일을 읽는 작은 파이썬 도구 `list_tasks` 하나를 만들고, 이를 AI 앱에 연결해 어시스턴트가 호출하는 모습을 보여 줘요. MCP(Model Context Protocol)는 AI 애플리케이션을 외부 도구와 데이터에 연결하는 개방형 표준이고, 공식 [아키텍처 개요](https://modelcontextprotocol.io/docs/learn/architecture)는 이를 호스트, 클라이언트, 서버로 나눠 설명해요. 배경부터 알고 싶다면 [MCP란 무엇인지](@guide:mcp) 먼저 읽어 보세요.

## 무엇을 만드나요

서버는 세 가지 기본 요소를 제공할 수 있어요. **도구**(모델이 호출할 수 있는 함수), **리소스**(읽을 데이터), **프롬프트**(재사용 템플릿)예요. 여러분은 도구 하나, `list_tasks`를 만들어요. 할 일이 적힌 짧은 텍스트 파일을 읽는 도구예요. 무엇도 삭제하거나 보내거나 바꿀 수 없어요. 세 참여자는 이렇게 구성돼요.

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

준비물은 Python 3.10 이상, 그리고 공식 [MCP 서버 만들기](https://modelcontextprotocol.io/docs/develop/build-server) 가이드에 설명된 Python MCP SDK예요. SDK 이름은 릴리스마다 바뀌므로 최신 명령어는 그 가이드를 따르세요. 아래 코드는 가이드의 Python 빠른 시작을 고쳐 쓴 것인데, 모든 SDK 버전에서 시험해 보지는 않았어요.

여기서는 호스트가 실행하는 로컬 프로세스 방식인 **stdio**를 써요. 네트워크에 노출되지 않고 로그인을 설계할 필요도 없어요. 다른 전송 방식인 Streamable HTTP는 원격 서버용이고 제대로 된 인증이 필요하니(문서는 토큰에 OAuth를 권장해요) 나중으로 미루세요.

## 1단계: 할 일 파일 만들기

폴더를 만들고 서너 줄이 담긴 `tasks.txt` 파일을 만들어요. 예를 들면 "Send report - Tue"(화요일에 보고서 보내기), "Book dentist - Thu"(목요일에 치과 예약하기) 같은 식이에요.

예상 결과: `cat tasks.txt`를 실행하면 적은 줄이 출력돼요. 파일의 절대 경로를 적어 두세요.

## 2단계: 서버 작성하기

아래 내용을 `tasks_server.py`로 저장하고 자리표시자 경로를 바꾸세요.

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

이렇게 만든 이유가 있어요. 경로가 코드에 고정돼 있어 모델이 다른 파일로 돌릴 수 없어요. 인자에는 범위 제한이 있고, 오류 메시지는 읽기 쉬우며, docstring은 언제 써야 하는지 알려 줘요. 모델은 이름과 설명을 보고 도구를 고르므로 모호하게 쓰면 잘못 호출해요. stdio 서버는 표준 입력과 출력으로 대화하므로 `print()`를 절대 쓰지 말고, 로그는 표준 오류로 남기세요. 그러지 않으면 프로토콜 메시지가 깨질 수 있어요.

예상 결과: 터미널에서 파일을 실행하면 오류 없이 조용히 입력을 기다려요. Ctrl+C로 멈추세요.

## 3, 4단계: 시험한 다음 연결하기

### 3단계: AI 모델 없이 시험하기

MCP 프로젝트의 개발 도구 중에는 Inspector가 있어요. 모델 없이도 도구 목록을 보여 주고 호출을 시험해 볼 수 있어요. 최신 명령어는 빌드 가이드를 따르세요.

예상 결과: 설명과 `max_lines` 인자를 가진 도구 `list_tasks` 하나가 보이고, 호출하면 할 일 줄들이 반환돼요.

### 4단계: 호스트에 등록하기

Claude Desktop 같은 호스트에서는 설정의 `mcpServers` 항목에 명령과 인자를 넣어요(경로는 자리표시자예요. 설정 파일 위치는 호스트마다 다르니 해당 문서를 확인하세요).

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

호스트를 완전히 다시 시작하세요.

예상 결과: 호스트에 "tasks"라는 새 도구 또는 커넥터가 보여요.

## 5단계: 도구가 필요한 질문 하기

"이번 주에 마감인 게 뭐야?"라고 물어보세요. 호스트가 `list_tasks` 승인 요청을 띄워야 해요. 원래 그렇게 설계돼 있어요. 도구는 사용자의 승인을 받아 모델이 호출하는 함수니까요. 승인하세요.

예상 결과: 답변에 여러분의 할 일 줄들이 담겨 있어요. 그 안에서 일어난 일은 이래요. 클라이언트가 도구 목록을 알아내고, 호스트가 모델에게 이름, 설명, 스키마를 전달하고, 모델이 호출을 만들고, 호스트가 그 호출을 여러분의 서버로 보내고, 모델이 결과를 사용했어요. 도구 출력도 [컨텍스트 윈도우](@guide:context)를 소비하니 필요한 것만 반환하세요.

## 작동하지 않을 때: 가능성 높은 원인 순

| 증상 | 가장 유력한 원인 | 확인 방법 |
| --- | --- | --- |
| 도구가 전혀 안 보임 | 호스트를 완전히 재시작하지 않았거나, 시작 명령이 틀렸거나, 서버가 죽음 | 명령을 직접 실행해 오류 출력 읽기 |
| 보이지만 호출되지 않음 | 설명이 모호함 | 언제 쓰는지 적고 예시 입력 추가 |
| 이상한 프로토콜 오류 | 무언가가 표준 출력에 쓰고 있음 | `print(`를 검색하고 로그는 stderr로 |
| 쓸모없는 결과 | 출력이 너무 길거나 라벨이 없음 | 짧고 라벨이 분명한 텍스트 반환 |
| 업데이트 후 고장 | MCP와 SDK가 계속 바뀜 | 사용하는 버전의 문서 다시 읽기 |

## 더 깊이 알아보기: 안전과 확장 시점

서버는 AI를 대신해 움직이는 코드이니, 내 파일에 접근하는 여느 프로그램처럼 조심해야 해요. [AI를 안전하게 사용하기](@guide:safety)와 [AI 에이전트](@guide:agents) 가이드에서 더 자세히 다뤄요. 핵심은 이래요. 최소 권한(디스크 전체가 아니라 폴더 하나), 읽기 전용부터, 믿을 수 있을 때까지 승인 켜 두기, 아는 출처의 서버만 코드를 읽고 나서 실행하기, 비밀 값은 환경 변수에 보관하기예요.

두 번째 도구를 추가하기 전에 이 위협 점검을 해 보세요.

1. 신뢰할 수 없는 텍스트를 읽으면서 무언가를 쓰거나 보내기도 하는 도구가 있나요? 분리하세요. 파일이나 이메일 속 글에는 모델을 겨냥한 지시가 담길 수 있어요(프롬프트 인젝션).
2. 모든 인자를 검증하고 범위를 제한했나요?
3. 출력에 지시문이 들어갈 수 있나요? 도구 출력은 데이터로 취급하세요.
4. 상태를 바꾸는 작업에는 승인이 계속 켜져 있나요?

| 필요한 것 | 더 나은 선택 |
| --- | --- |
| 나만 쓰는 로컬 파일이나 스크립트 하나 | 이런 작은 stdio 서버 |
| 표준 앱 연동 | 코드를 읽어 본 뒤, 믿을 수 있는 기존 서버 |
| 정해진 시간, 규칙 기반 잡무 | [n8n 튜토리얼](@guide:n8n-tutorial-beginners)에서 다루는 것 같은 고정 워크플로 |

다음 단계로는 두 번째 도구 추가, 파일을 리소스로 제공하기, 프롬프트 템플릿 작성이 있어요. [Claude Code 개요](https://code.claude.com/docs/en/overview)는 확장 방법 중 하나로 MCP를 꼽고, 나머지 자료는 [MCP 문서 홈](https://modelcontextprotocol.io)에서 이어져요. 연습에 쓸 무료 도구가 필요하다면 [무료 AI 도구 모음](@guide:best-free-ai-tools)을 살펴보세요.

**이 조언이 맞지 않는 경우:** 이미 만들어진 서버만 쓸 거라면 직접 작성할 필요가 없어요. 그리고 노트북의 stdio 서버는 학습용 구성이에요. 공유하는 원격 서버에는 이 체크리스트를 훨씬 넘어서는 인증, 로깅, 검토가 필요해요.

어시스턴트에게 새 권한을 주기 전에 [AI 에이전트 체크리스트](@res:agents)를 읽어 보세요. 에이전트가 무엇을 해도 되는지, 무엇에 승인이 필요한지, 무엇을 금지해야 하는지 정하는 데 도움이 돼요.

## 핵심 정리

- MCP 서버는 클라이언트를 통해 AI 앱에 도구, 리소스, 프롬프트를 제공하는 작은 프로그램이에요.
- 읽기 전용 도구 하나와 로컬 stdio 연결로 시작하세요.
- 도구 이름과 설명이 분명해야 모델이 도구를 올바르게 써요.
- 어시스턴트를 연결하기 전에 개발자 도구로 시험하고, 최신 코드는 공식 가이드를 따르세요.
- 최소 권한을 지키고, 승인을 켜 두고, 모든 입력을 신뢰할 수 없는 것으로 다루세요.

## 자주 묻는 질문 (FAQ)

### MCP 서버란 무엇인가요?

Model Context Protocol을 통해 도구, 데이터, 프롬프트 템플릿을 AI 애플리케이션에 제공하는 프로그램이에요. AI 앱은 클라이언트로 접속해 서버가 무엇을 제공하는지 알아내고, 관련이 있을 때 호출할 수 있어요.

### MCP 서버를 만들려면 코딩을 해야 하나요?

네, 직접 서버를 만들려면 프로그래밍이 필요해요. 이미 만들어진 서버를 쓰는 데는 앱 설정에서 구성만 하면 되는 경우도 있어요. 어느 쪽이든 먼저 서버가 무엇에 접근할 수 있는지 읽어 보세요.

### 로컬 MCP 서버와 원격 MCP 서버는 어떻게 다른가요?

로컬 서버는 내 컴퓨터에서 주로 stdio 전송으로 돌아가요. 원격 서버는 네트워크에서 실행되고, 보통 인증과 함께 Streamable HTTP로 접속해요. 어느 쪽도 자동으로 더 안전한 것은 아니니, 누가 운영하고 어디까지 닿는지로 판단하세요.

### 어떤 AI 앱에서 MCP 서버를 쓸 수 있나요?

MCP는 개방형 표준이고, 공식 문서에는 Claude Desktop과 Claude Code를 비롯한 여러 호스트가 언급돼 있어요. 지원 여부는 앱과 버전에 따라 다르니 사용하는 앱의 문서를 확인하세요.

### MCP 서버를 어시스턴트에 연결해도 안전한가요?

접근 범위를 제한하고, 믿을 수 있는 출처의 서버를 쓰고, 승인을 켜 두면 안전하게 쓸 수 있어요. 위험은 프로토콜 자체만이 아니라 서버가 할 수 있는 일과 모델이 읽는 내용에서 나와요.
