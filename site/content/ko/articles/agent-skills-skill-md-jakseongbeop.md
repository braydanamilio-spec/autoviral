---
id: agent-skills
title: 에이전트 스킬(Agent Skills)이란? 첫 SKILL.md 작성법
seo_title: Agent Skills란? 첫 SKILL.md 작성법
description: 에이전트 스킬은 AI 에이전트가 필요할 때만 불러오는 지침 폴더예요. SKILL.md 형식, 약한 초안 고치기, Python 검사와 테스트를 살펴봐요.
order: 243
category: agents-tools
tags: 에이전트 스킬|SKILL.md 파일|AI 에이전트 개발
tagkeys: agent-skills|skill-md|ai-agents
flow: 반복 작업 찾기>설명 쓰기>단계 쓰기>파일 검사>호출 테스트
glance: 스킬이란=SKILL.md가 든 폴더|필수 항목=name과 description|불러오기=단계적으로 필요할 때만
anchors: Agent Skills란|SKILL.md 작성법|에이전트 스킬 튜토리얼|Claude 스킬
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: 중급
value: 약한 SKILL.md를 줄 단위로 고치는 과정, frontmatter 규칙을 검사하는 표준 라이브러리 스크립트, 호출되어야 할 때와 아닐 때의 테스트 표.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

프롬프트는 모델에게 **이번에** 무엇을 할지 알려 줘요. 에이전트 스킬(agent skill)은 **맞는 작업이 나타날 때마다** 에이전트가 꺼내 쓸 수 있는 저장된 절차예요. 구체적으로 스킬은 `SKILL.md`라는 파일이 들어 있는 폴더예요. 맨 위에 짧은 이름과 설명이 있고, 그다음에 Markdown으로 쓴 지침이 있으며, 선택적으로 스크립트와 참고 파일이 붙어요. 에이전트는 이름과 설명을 먼저 보고, 나머지는 작업에 필요할 때만 열어요.

이 형식은 Anthropic이 개발했고, 여러 에이전트 제품이 지원하는 [개방형 표준](https://agentskills.io/home)으로 공개됐어요. 개별 기능의 지원 여부는 제품마다 다르니 사용하는 도구의 문서를 확인하세요.

## 스킬 안에는 무엇이 있나

[사양](https://agentskills.io/specification)에서 필수인 것은 `SKILL.md`뿐이에요. 나머지 폴더는 관례예요.

```text
weekly-report/
├── SKILL.md        필수: 메타데이터와 지침
├── scripts/        선택: 에이전트가 실행할 수 있는 코드
├── references/     선택: 필요할 때 읽는 문서
└── assets/         선택: 템플릿과 기타 파일
```

불러오기는 단계적으로 일어나요. 문서에서는 이를 점진적 공개(progressive disclosure)라고 불러요.

| 단계 | 불러오는 것 | 시점 |
| --- | --- | --- |
| 발견 | `name`과 `description` | 시작할 때, 모든 스킬 |
| 활성화 | `SKILL.md` 본문 | 작업이 일치할 때 |
| 실행 | 참조된 파일과 스크립트 | 필요한 만큼만 |

덕분에 스킬이 관련될 때까지 [컨텍스트 윈도우](@guide:context)가 비어 있어요. 사양은 주 파일을 500줄 미만으로 유지하고 자세한 내용은 별도 파일로 옮기라고 권해요.

## 스킬, 프로젝트 파일, MCP 서버, 프롬프트 중 무엇을?

| 필요한 것 | 선택할 것 |
| --- | --- |
| 일회성 요청 | 평범한 [잘 쓴 프롬프트](@guide:prompts) |
| 모든 세션에 적용되는 사실과 규칙 | [CLAUDE.md](@guide:claude-md-project-setup) 같은 프로젝트 파일 |
| 가끔 쓰는 여러 단계의 절차 | 스킬 |
| 외부 시스템이나 데이터 접근 | 도구나 [MCP 서버](@guide:mcp) |
| 매번 반드시 일어나야 하는 일 | 말이 아니라 코드나 훅 |

[Claude Code 문서](https://code.claude.com/docs/en/skills)는 두 번째 줄을 구체적으로 설명해요. 같은 절차를 계속 채팅에 붙여 넣고 있거나, CLAUDE.md의 어떤 부분이 사실에서 절차로 커졌을 때 스킬을 만드세요. 스킬과 MCP 서버는 함께 쓸 수 있어요. 서버는 동작을 제공하고, 스킬은 팀이 그것을 어떻게 쓰는지 설명해요.

## 뜯어보기: 약한 초안

이것은 이 글을 위해 만든 예시이며 실제 프로젝트의 파일이 아니에요.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`**는 형식을 어겨요. 이름은 최대 64자이고, 소문자, 숫자, 하이픈을 쓰며, 하이픈으로 시작하거나 끝나지 않고, 하이픈을 연달아 쓰지 않으며, 폴더 이름과 같아야 해요. Claude 플랫폼은 "claude"와 "anthropic"이라는 [단어를 예약](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)해 두기도 해요.

**`description: Helps with reports.`**는 유효하지만 쓸모가 없어요. 에이전트가 내 요청과 비교하는 것이 바로 이 줄이에요. 스킬이 **무엇을 하는지와 언제 쓰는지**를 사람들이 실제로 입력할 만한 단어로 써야 해요. 최대 1024자예요. Anthropic의 [작성 가이드](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)는 3인칭으로 쓰라고 해요.

**본문**은 다른 곳만 가리키고, 참조한 파일은 예시에 존재하지 않아요. 파일을 읽어도 단계, 한계, 출력 형태를 알 수 없어요.

## 고친 버전

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

무엇이 왜 바뀌었을까요.

- 설명에 작업과, 스킬을 불러야 할 표현이 담겼어요.
- 단계가 순서대로이고, 입력이 없을 때 할 일을 알려 줘요.
- 규칙이 보내지 않기를 포함한 한계를 정해요.
- 출력에 확인할 수 있는 형태가 생겼어요.

작성 가이드는 모델이 이미 유능하다고 가정하라고도 해요. 보고서가 무엇인지 설명하지 마세요. 모델이 알 수 없는 것, 즉 여러분의 제목, 한계, 예외를 쓰세요.

## Python으로 파일 검사하기

아래를 `check_skill.py`로 저장하고 `python3 check_skill.py`를 실행하세요. 표준 라이브러리만 사용해요. 한 줄짜리 `key: value` 필드를 읽는 방식이라 간단한 린트일 뿐 YAML 파서는 아니에요. 글자는 a부터 z까지만 허용해서 사양보다 더 엄격하기도 해요.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

출력은 다음과 같아요.

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

"Use when" 검사는 형식의 규칙이 아니라 우리가 습관적으로 하는 확인이에요. 더 완전한 형식 검사를 위해 사양은 참조 라이브러리 `skills-ref`를 안내해요.

## 어디에 둘까

Claude Code에서 문서화된 위치는 개인 프로젝트용 `~/.claude/skills/<skill-name>/SKILL.md`와 저장소 안의 `.claude/skills/<skill-name>/SKILL.md`예요. 후자는 커밋해 공유할 수 있어요. 에이전트가 스킬을 고르게 두거나 `/skill-name`을 입력할 수 있어요. 위치는 바뀔 수 있고 제품마다 달라요. Anthropic의 개요는 커스텀 스킬이 claude.ai, API, Claude Code 사이에 동기화되지 않는다는 점도 알려 줘요. 도구가 처음이라면 [클로드 코드 사용법](@guide:claude-code)부터 시작하세요.

## 호출되는지 테스트하기

이전 대화의 도움을 받지 않도록 새 세션을 열고 다음을 시도해 보세요.

| 입력 | 스킬을 불러와야 할까? |
| --- | --- |
| "Write my weekly report from these notes" | 예 |
| "Summarize what I finished this week" | 예 |
| "Summarize this research paper" | 아니요 |
| "What is a status code?" | 아니요 |

불러오지 않으면 실제로 사용한 단어를 설명에 추가하고, 파일이 불러오는 위치에 있으며 frontmatter가 1행에서 시작하는지 확인하세요. 너무 자주 불러오면 설명을 좁히세요. Claude Code에서는 부작용이 있는 스킬에 `disable-model-invocation: true`를 설정해 나만 시작할 수 있게 할 수 있어요.

호출은 테스트의 절반일 뿐이에요. 같은 입력 몇 개로 스킬이 있을 때와 없을 때의 출력을 비교하세요. [LLM 평가 입문](@guide:llm-eval)의 방법이 여기에도 통해요.

## 설치 전 안전 점검

스킬은 지침이고, 때로는 코드이기도 해요. 설치할 때는 소프트웨어를 설치하듯 다루세요.

- 직접 작성했거나 신뢰하는 출처의 스킬을 쓰세요.
- 스크립트를 포함한 모든 파일을 읽고, 목적으로 설명되지 않는 네트워크 호출이나 파일 접근이 없는지 확인하세요.
- 외부에서 콘텐츠를 가져오는 스킬은 조심하세요. [주입된 지시](@guide:prompt-injection)가 섞여 들어올 수 있어요.
- 스킬 파일에 비밀번호나 키를 넣지 마세요.
- 사전 승인된 도구는 신중히 검토하세요. `allowed-tools` 필드는 사양에서 실험적으로 표시돼 있어요. Claude Code에서는 저장소 안의 스킬이 이 필드로 묻지 않고 도구를 실행할 수 있으니, 남의 저장소에서 작업하기 전에 확인하세요.
- `!` 뒤에 명령이 오는 줄이나, 백틱 세 개와 `!`로 여는 코드 블록을 찾아보세요. Claude Code는 모델이 스킬을 읽기 전에 이를 실행할 수 있어요.

[AI가 작성한 코드를 리뷰하는](@guide:review-ai-code) 습관은 함께 들어 있는 스크립트에도 적용돼요. 도구 자체의 한 장짜리 참고 자료는 [Claude Code 치트시트](@res:claude-code)를 보세요.

## 더 깊이 알아보기

**테스트 케이스를 일찍 쓰세요.** Anthropic은 먼저 스킬 없이 작업을 실행해 어디서 실패하는지 기록하고, 테스트 시나리오 몇 개를 만든 뒤, 그 틈을 메울 만큼만 작성하라고 권해요.

**참조는 한 단계 깊이로 유지하세요.** 보조 파일은 `SKILL.md`에서 직접 링크하세요. 파일이 다시 파일을 가리키는 사슬은 일부만 읽힐 수 있어요.

**깨지기 쉬운 단계에는 스크립트를 쓰세요.** 테스트한 스크립트는 매번 똑같이 동작하고, 출력만 컨텍스트에 들어가면 돼요. 에이전트가 스크립트를 실행해야 하는지 읽기만 해야 하는지 분명히 쓰세요.

**실행 환경에 유의하세요.** 내 노트북에서 도는 스크립트가 다른 곳에서는 실패할 수 있어요. 개요에 따르면 Claude API의 스킬은 네트워크에 접근할 수 없고 실행 중에 패키지를 설치할 수 없어요.

## 자주 묻는 질문 (FAQ)

### 스킬을 쓰려면 코딩을 알아야 하나요?

아니요. 스킬은 Markdown 파일 하나일 수도 있어요. 스크립트는 선택이에요.

### 스킬은 에이전트와 같은 건가요?

아니요. [에이전트](@guide:agents)는 계획하고 행동하는 주체예요. 스킬은 에이전트가 불러올 수 있는 지식과 단계예요.

### 스킬은 항상 지켜지나요?

아니요. 모델에게 주는 안내라서 에이전트가 불러오지 못하거나 모든 줄을 따르지 않을 수 있어요. 엄격한 한계는 권한이나 코드로 강제하세요.

### 내 스킬이 다른 도구에서도 작동할까요?

기본 `SKILL.md` 형식은 공유되지만 추가 필드, 위치, 사용 가능한 도구는 달라요. 쓰려는 제품마다 테스트하세요.
