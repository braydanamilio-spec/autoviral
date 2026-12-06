---
id: claude-md-project-setup
title: Claude Code CLAUDE.md 설정법: 프로젝트 메모 파일 만들기
description: Claude Code CLAUDE.md 설정을 처음 하는 분을 위해 파일 위치, /init 사용법, 쓸 내용과 길이 기준을 단계별로 정리했어요.
date: 2026-12-20
publish_at: 2026-12-20T00:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|프로젝트 설정
tagkeys: claude-code|claude-md|project-setup
flow: 파일 만들기>빌드 명령 적기>규칙 적기>길이 줄이기>계속 갱신
glance: 위치=프로젝트 루트의 CLAUDE.md|시작=/init 명령으로 초안 생성|기준=짧고 구체적으로 200줄 안팎 이하
anchors: CLAUDE.md|Claude Code CLAUDE.md|CLAUDE.md 설정|프로젝트 메모 파일|Claude Code 설정
sources: Claude Code 메모리 문서|https://code.claude.com/docs/en/memory;;Claude 프롬프트 작성 모범 사례|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Anthropic 프롬프트 엔지니어링 모범 사례 글|https://claude.com/resources/articles/best-practices-for-prompt-engineering
related: claude-code, context, claude-code-vs-codex-copilot, agents, prompts
level: 중급
verified: 2026-12-02
value: A commented starter CLAUDE.md with placeholders, a table for choosing CLAUDE.md vs path-scoped rules vs CLAUDE.local.md vs hooks, and a list of real failure modes (stale commands, contradictions, secrets, treating it as enforcement).
format: teardown
opening: number-from-a-source
---

Claude Code 문서는 CLAUDE.md 한 파일을 **200줄 안팎 이하**로 유지하라고 권해요. 파일이 길수록 컨텍스트를 더 쓰고 지침을 지키는 정도가 떨어질 수 있기 때문이에요([메모리 문서](https://code.claude.com/docs/en/memory)). 이 한도를 넘기는 파일 대부분은 큰 실수 하나 때문이 아니라, 그럴듯해 보이는 작은 줄이 수십 개 쌓여서 무너져요.

그래서 이번 글은 개요 대신 **해부**예요. 현실적인 파일 하나를 **예시**로 놓고(이 글을 위해 직접 만든 것이고 실제 프로젝트의 파일이 아니에요) 한 줄씩 뜯은 다음, 고친 버전을 보여 드려요. 도구가 처음이라면 [Claude Code 사용법](@guide:claude-code)과 공식 [개요](https://code.claude.com/docs/en/overview)를 먼저 보세요.

## 예시: 괜찮아 보이지만 그렇지 않은 CLAUDE.md

```markdown
# My App
웹 앱입니다. TypeScript와 React, Node 백엔드를 씁니다.
우리는 깔끔한 코드를 사랑합니다. 좋은 코드를 쓰고 신중하세요.
파일 목록: src/index.ts, src/app.tsx, src/api/users.ts, ... (40줄 더)
항상 탭을 쓰세요. 탭은 절대 쓰지 마세요. (스타일 가이드 참고)
테스트: npm test
스테이징 DB 비밀번호는 hunter2 입니다.
generated 폴더는 절대 건드리지 마세요, 정말 중요합니다!!!
인증은 아래 긴 글을 보세요.
(인증 설계 글 180줄을 그대로 붙여 넣음)
```

악의적인 줄은 하나도 없어요. 모두 좋은 이유로 누군가 추가한 거예요. 이제 해부해 볼게요.

## 한 줄씩: 무엇이 문제이고 왜 해로운가

| 예시 줄 | 문제 | 해로운 이유 |
|---|---|---|
| "TypeScript와 React, Node 백엔드를 씁니다" | 코드에서 Claude가 알 수 있는 내용 | 컨텍스트만 쓰고 정보는 더하지 않아요 |
| "좋은 코드를 쓰고 신중하세요" | 확인할 수 없는 문장 | 지켰는지 Claude도 사람도 판단할 수 없어요 |
| 모든 파일 목록 | 저장소를 그대로 복제 | 금방 낡아요. 문서에 따르면 `/doctor` 정리는 디렉터리 구조처럼 Claude가 코드베이스에서 스스로 알아낼 수 있는 내용을 잘라내요 |
| "항상 탭, 절대 탭 금지" | 모순 | 문서가 경고하듯 Claude가 둘 중 아무거나 고를 수 있어요 |
| "DB 비밀번호는 hunter2" | 커밋되는 파일에 들어간 비밀 | 버전 관리에 남아요. 환경 변수나 권한 규칙을 쓰세요 |
| "generated 폴더 건드리지 마세요!!!" | 글로 쓴 강제 규칙 | 문서는 CLAUDE.md를 강제 설정이 아닌 컨텍스트로 봐요 |
| "(180줄짜리 글)" | 긴 설명을 본문에 삽입 | 200줄 기준을 넘겨요. 링크나 임포트로 바꾸세요 |

문서의 두 가지 사실이 표의 대부분을 설명해요. 첫째, CLAUDE.md는 **강제 설정이 아닌 컨텍스트**예요. 절대 일어나면 안 되는 동작에는 훅과 권한을 쓰라고 안내해요. 둘째, **구체적이고 간결할수록** 일관되게 지켜져요. 줄 하나하나가 왜 비용이 드는지는 [컨텍스트 윈도우](@guide:context)에서, 그 비용이 세션마다 반복되는 이유는 [토큰](@guide:tokens)에서 설명해요.

### 고친 뒤: 수리한 파일

```markdown
# <프로젝트 이름>
<!-- 관리자 메모: 블록 수준 HTML 주석은 불러오기 전에 제거되므로 컨텍스트를 쓰지 않아요 -->

## 명령어
- 설치: `<npm ci>`   테스트: `<npm test>`   린트: `<npm run lint>`

## 규칙
- 작업이 끝났다고 말하기 전에 테스트와 린트를 실행한다.
- `<src/generated/>`는 직접 수정하지 않고 `<npm run codegen>`으로 다시 생성한다.
- 새 의존성을 추가하기 전에 먼저 물어본다.
- TypeScript strict 모드를 쓰고, API 핸들러는 `src/api/`에 둔다.

## 자세한 내용
@docs/architecture.md
```

남은 모든 줄은 확인할 수 있거나("테스트를 돌렸나?"), Claude가 짐작할 수 없는 내용이거나, 더 긴 파일을 가리켜요. 꺾쇠 부분을 내 값으로 바꾸고, 확인할 수 없는 줄은 지우세요.

임포트가 만능은 아니에요. `@경로` 문법은 불러온 파일을 가져오는 파일과 함께 컨텍스트로 펼치기 때문에, 문서가 밝히듯 정리에는 도움이 돼도 컨텍스트 비용은 줄이지 못해요. 그저 언급만 하고 싶다면 경로를 백틱으로 감싸세요.

### 고친 줄은 어디에 두어야 하나

예시의 몇몇 줄은 애초에 자리가 틀렸어요. 아래 표는 메모리 문서를 따라요.

| 하고 싶은 일 | 쓸 것 | 이유 |
|---|---|---|
| 팀과 명령, 관례 공유 | 프로젝트 `CLAUDE.md`(`./CLAUDE.md` 또는 `./.claude/CLAUDE.md`) | 매 세션 불러오고 git으로 관리 |
| 모든 프로젝트에 내 선호 적용 | `~/.claude/CLAUDE.md` | 어디서든 적용 |
| 개인 샌드박스 주소나 시험 데이터 | `CLAUDE.local.md`(gitignore) | 비공개, 불러오는 방식은 CLAUDE.md와 동일 |
| 회사 전체 표준 | 관리형 정책 파일 | IT가 설정 |
| 일부 파일에만 규칙 적용 | `paths` 필드가 있는 `.claude/rules/*.md` | Claude가 해당 파일을 만질 때만 불러와요 |
| 절대 일어나면 안 되는 일 보장 | 권한 규칙이나 훅 | 모델의 판단이 아니라 클라이언트가 강제해요 |

작업 디렉터리와 그 위 디렉터리의 파일은 세션 시작 때, 하위 폴더의 파일은 필요할 때 불러와요. 덮어쓰지 않고 합쳐지기 때문에 상위 파일, 사용자 파일, 중첩 파일이 모르는 사이에 서로 모순될 수 있어요.

`.claude/rules/api.md`로 저장하는 경로 지정 규칙이에요.

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- 모든 엔드포인트는 입력을 검증하고 표준 오류 형식으로 응답한다.
```

그리고 "제발 건드리지 마세요!!!"를 대신하는 권한 규칙이에요. 비밀 파일 읽기를 막는 예시이고, 의존하기 전에 [개요](https://code.claude.com/docs/en/overview)에서 연결되는 공식 문서의 권한 항목에서 현재 문법을 확인하세요.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## 내 파일에 적용하기

1. 터미널에서 프로젝트를 열고 Claude Code를 실행해요.
2. `/init`을 실행해요. 문서에 따르면 코드베이스를 분석해 명령과 관례의 초안을 만들고, 이미 CLAUDE.md가 있으면 덮어쓰지 않고 개선안을 제안해요.
3. 초안에 위 해부 표를 적용해요. 뻔한 것은 지우고, 모순은 풀고, 비밀은 빼요.
4. Claude가 짐작할 수 없는 것을 더해요. 팀의 습관, 숨은 함정, 일부러 둔 이상한 구조예요.
5. 시험해요. 새 세션에서 "이 프로젝트에서 아는 명령이 뭐야?"라고 묻고, 규칙 하나를 건드릴 일을 시켜 보세요(예: generated 폴더 수정). Claude가 거절하거나 되묻는지 보세요. 규칙이 무시되면 강조를 더하기 전에 더 짧고 구체적으로 고쳐요.
6. 파일을 커밋해요. 개인 메모는 로컬 파일에 두고 `.gitignore`에 추가해요.

관리 요령도 있어요. 같은 일로 Claude를 두 번 바로잡았다면 줄을 추가하고, 한 달에 한 번은 더 이상 맞지 않는 규칙을 지우세요. `/memory`를 열면 메모리 설정을 관리할 수 있어요. CLAUDE.md와 자동 메모리도 달라요. CLAUDE.md는 내가 쓴 것이고, 자동 메모리는 Claude가 배운 것이에요. 파일은 [프롬프트 작성법](@guide:prompts)의 습관과 함께 써야 효과가 커요. [Claude 프롬프트 작성 모범 사례](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)와 [Anthropic 블로그 글](https://claude.com/resources/articles/best-practices-for-prompt-engineering)도 함께 보세요.

## 더 깊이 보기: 에이전트, AGENTS.md, 한계

Claude Code는 파일을 읽고 명령을 실행하고 연결된 도구를 쓰는 에이전트로 동작할 수 있어요. Anthropic의 [효과적인 에이전트 구축](https://www.anthropic.com/research/building-effective-agents) 글은 명확한 지침과 적절한 한계를 권하는데, 프로젝트 메모 파일이 바로 그 역할이에요. 도구가 닿는 범위를 넓히려면 [Model Context Protocol](https://modelcontextprotocol.io)과 [MCP란 무엇인가](@guide:mcp)를 읽어 보세요. 에이전트 전반은 [AI 에이전트란](@guide:agents)에서 다뤄요. 저장소에 이미 `AGENTS.md`가 있다면, 문서에 따르면 CLAUDE.md가 없을 때 Claude가 그것을 읽을 수 있고, CLAUDE.md가 임포트해서 중복 규칙을 피할 수도 있어요. 자세한 동작은 버전에 따라 다르니 문서를 확인하세요.

**이 조언이 맞지 않는 경우.** 한 번 쓰고 버릴 스크립트나 임시 폴더에는 메모 파일이 과해요. 작업만 말하면 돼요. 그리고 메모 파일은 위험한 작업에 대한 테스트, 코드 리뷰, 권한을 대신하지 못해요.

파일을 정리하는 동안 곁에 둘 참고용으로 [Claude Code 무료 체크리스트](@res:claude-code)를 내려받아 명령과 설정 단계를 터미널 옆에 두세요.

## 핵심 요약

- CLAUDE.md는 Claude가 매 세션 시작 때 읽는 지침을 담아요.
- `/init`으로 초안을 만들고, 줄이고, 뻔하지 않은 것을 더하세요.
- 짧고 구체적으로, 200줄 안팎 이하를 목표로 하세요.
- 행동을 이끌 뿐 강제하지는 않아요. 꼭 지킬 규칙에는 훅이나 권한을 쓰세요.
- 사용자, 프로젝트, 로컬 파일로 범위를 나누고 비밀은 넣지 마세요.
- 낡거나 충돌하는 규칙은 정기적으로 점검해 지우세요.

## FAQ

### Claude Code의 CLAUDE.md는 무엇인가요?

Claude Code가 매 세션 시작 때 읽는 마크다운 지침 파일이에요. 프로젝트 규칙, 명령, 관례를 매번 반복하지 않아도 되고, 프로젝트, 사용자, 로컬, 조직 수준에 둘 수 있어요.

### CLAUDE.md 파일은 어디에 두나요?

공유용 프로젝트 파일은 프로젝트 루트의 `./CLAUDE.md` 또는 `./.claude/CLAUDE.md`에 두고 커밋하세요. 모든 프로젝트에 적용할 개인 선호는 `~/.claude/CLAUDE.md`에, 프로젝트별 개인 메모는 로컬 파일에 두고 `.gitignore`에 추가하세요.

### CLAUDE.md는 얼마나 길어야 하나요?

공식 문서는 파일 하나를 200줄 안팎 이하로 권해요. 길수록 컨텍스트를 더 쓰고 지침이 덜 지켜질 수 있어서예요. 드물게 필요한 세부는 경로 지정 규칙이나 링크한 파일로 옮기세요.

### Claude는 CLAUDE.md를 항상 따르나요?

보장되지는 않아요. 파일은 강제 설정이 아닌 컨텍스트로 취급되므로 구체적이고 간결한 지침이 가장 잘 먹혀요. 절대 일어나면 안 되는 동작에는 글에 기대지 말고 권한이나 훅을 쓰세요.

### CLAUDE.md를 자동으로 만들 수 있나요?

네. `/init`을 실행하면 Claude가 코드베이스를 분석해 찾아낸 명령과 관례로 시작 파일의 초안을 만들어요. 팀의 암묵적 규칙까지는 알 수 없으니 초안을 검토하고 고치세요.
