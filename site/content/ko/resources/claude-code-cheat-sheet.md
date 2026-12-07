---
id: claude-code
title: Claude Code 첫 세션: 주석 달린 따라 하기와 치트시트
description: 실제 명령어와 슬래시 명령어가 나오는 주석 달린 Claude Code 첫 세션, 안전한 습관, 코딩 작업용 프롬프트 패턴, 인쇄용 체크리스트예요.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: Claude Code | 슬래시 명령어 | CLI | 초보자 | 코딩 워크플로
value: 공식 Claude Code 문서로 모든 명령어를 확인한, 한 줄씩 주석을 단 첫 세션과 프롬프트 패턴, 안전 습관이에요.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: claude 실행, 개요 질문, 계획, diff 검토, 커밋이 이어지는 주석 달린 터미널 세션
---

Claude Code 첫 세션은 10분 정도면 끝낼 수 있고, 가치의 대부분은 다섯 가지 동작에서 나와요. 깨끗한 Git 저장소에서 시작하고, 읽기 전용 질문을 하고, 수정하기 전에 계획을 세우고, 작은 변경 하나를 하고, diff를 읽는 거예요. 이 글은 예시 세션 하나를 한 줄씩 따라가고, 명령어와 습관을 치트시트로 모아요. 명령어와 기능은 바뀌기 때문에, 여기 나온 모든 명령어는 2026-12-02에 공식 문서로 확인했어요.

![주석 달린 첫 세션: claude, 개요 질문, /init, 계획, 작은 변경, /diff, 커밋|여섯 동작으로 이루어진 세션 하나, 아래에서 각각 설명해요.](/img/resources/claude-code-cheat-sheet.svg)

## 세션 전에

터미널, 프로젝트, 그리고 Claude 구독이나 Console 계정, 또는 지원되는 클라우드 제공업체가 필요해요. 문서의 퀵스타트에 시스템별 설치 명령어가 있어요. macOS, Linux, WSL에서는 네이티브 설치 프로그램을 이렇게 써요.

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

`claude --version`이 버전 번호와 `(Claude Code)`를 출력하면 성공이에요. 셸이 명령을 찾을 수 없다고 하면 설치 폴더가 PATH에 없는 거예요. 문서에 해결 방법이 있어요. 이 글을 포함해 어떤 사본보다도 항상 최신 공식 안내를 우선하세요.

그다음 프로젝트가 깨끗하게 커밋된 Git 저장소인지 확인하세요. 그게 되돌리기 버튼이에요.

```bash
cd ~/projects/shop-api
git status
```

## 주석 달린 세션

이건 **예시용** 세션이에요. 응답은 요약해서 바꿔 쓴 거지 실제 녹화가 아니고, 실제 출력은 다를 거예요. 하지만 명령어는 진짜예요. `>`로 시작하는 줄은 Claude Code 안에서 입력하는 내용이고, `#`로 시작하는 줄은 우리의 메모예요.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

각 동작이 주는 이득이에요.

1. **`claude`:** 현재 폴더에서 세션을 시작해요. 문서에 나온 변형은 이래요. `claude "task"`는 프롬프트와 함께 시작하고, `claude -p "query"`는 한 번 실행하고 종료하고, `claude -c`는 이 디렉터리의 가장 최근 대화를 이어 가고, `claude -r`은 이전 대화를 다시 열어요.
2. **읽기 전용 질문:** 문서가 드는 첫 예시도 "이 프로젝트는 무엇을 하나요?"와 "폴더 구조를 설명해 줘"예요. 답이 틀렸다면 진짜 문제는 CLAUDE.md나 폴더 구조예요.
3. **`/init`:** 명령어 레퍼런스에 따르면 CLAUDE.md 가이드로 프로젝트를 초기화해요. CLAUDE.md는 Claude를 위해 내가 쓰는 지시이고, 세션마다 로드돼요. 짧고 정확하게 유지하세요.
4. **`/plan`:** 프롬프트에서 계획 모드로 들어가요. 설명은 선택이에요. 크거나 위험한 작업에 쓰세요.
5. **프롬프트 패턴:** 이름표가 붙은 다섯 줄이 추측의 대부분을 없애 줘요.
6. **`/diff`와 테스트:** Claude가 "끝났다"고 말하는 건 증거가 아니에요. 문서의 모범 사례 페이지는 분명히 말해요. Claude에게 실행할 확인 수단을 주세요. 내 테스트가 그 수단이에요.

## 프롬프트 패턴

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

큰 작업이라면 "먼저 계획을 제안해. 아직 아무것도 수정하지 마."를 덧붙이세요. 문서의 팁도 취지는 같아요. 구체적으로 쓰라는 거예요. "잘못된 자격 증명을 입력하면 사용자에게 빈 화면이 보이는 로그인 버그를 고쳐 줘"가 "버그를 고쳐 줘"보다 나아요.

## 명령어 치트시트

| 명령어 | 하는 일 (명령어 레퍼런스 기준) |
| --- | --- |
| `/help` | 사용 가능한 명령어를 보여 줘요 |
| `/init` | CLAUDE.md 가이드로 프로젝트를 초기화해요 |
| `/plan [description]` | 계획 모드로 들어가요. 작업을 함께 줄 수도 있어요 |
| `/diff` | Claude의 수정을 포함해 작업 트리 변경 사항을 검토해요 |
| `/context` | 현재 컨텍스트 사용량을 색깔 격자로 보여 줘요 |
| `/compact [instructions]` | 대화를 요약해서 컨텍스트를 비워요 |
| `/clear` | 컨텍스트가 빈 새 대화를 시작해요 |
| `/resume [session]` | ID나 이름으로 대화를 다시 열거나 선택 창을 열어요 |
| `/rewind` | 대화나 코드를 이전 시점으로 되감아요 |
| `/model [model]` | 모델을 바꾸고 새 세션의 기본값으로 저장해요 |
| `/memory` | CLAUDE.md 파일과 자동 메모리 설정을 편집해요 |
| `/permissions` | 도구의 허용, 확인, 거부 규칙을 관리해요 |

`/`를 입력하면 내가 쓸 수 있는 전체 목록이 보여요. 목록은 버전, 플러그인, 스킬에 따라 달라요. 퀵스타트의 단축키는 이래요. Tab은 자동 완성, 위쪽 화살표는 기록 불러오기, `Shift+Tab`은 권한 모드 순환이에요.

## 안전 습관

- **먼저 커밋하고, 실험은 브랜치에서 하세요.** 그러면 잘못된 수정은 `git restore` 한 번이면 돌아가요. `/rewind`로 대화와 코드 체크포인트를 되돌릴 수도 있어요.
- **권한 모드를 알아 두세요.** 모범 사례 페이지에 따르면 새 터미널 세션은 자동 모드로 시작해요. 분류기가 일상적인 행동은 승인하고 위험한 행동은 막는데, 조직이 이를 바꿀 수도 있어요. `Shift+Tab`을 눌러 모드를 보거나 바꾸세요. "절대 안 돼" 규칙은 희망에 맡기지 말고 거부 규칙에 넣으세요. `/permissions`를 쓰면 돼요.
- **승인하기 전에 명령을 읽으세요.** 승인을 요청받을 때 특히 삭제, `sudo`, 설치 명령을 살펴보세요.
- **Claude가 읽을 수 있는 파일에 비밀 정보를 두지 마세요.** 환경 변수를 쓰고 실제 키는 저장소 밖에 두세요.
- **신뢰할 수 없는 텍스트를 조심하세요.** 이슈, 웹 페이지, 붙여 넣은 로그에는 AI를 겨냥한 지시가 들어 있을 수 있어요. 데이터로 다루세요.
- **커밋하기 전에 테스트를 돌리고 `git diff`를 읽으세요.**

## 흔한 실수

- 지저분한 저장소에서 시작해서 어떤 변경이 Claude의 것인지 모르게 되는 것.
- 아무도 정확하게 관리하지 않는 거대한 CLAUDE.md를 편집하는 것.
- 작은 변경 하나가 아니라 "전부 고쳐 줘"라고 요청하는 것.
- 관련 없는 작업 사이에 컨텍스트를 비우지 않아서 예전 세부 사항이 새 답변에 스며드는 것.

## 더 깊이 알아보기

**컨텍스트가 예산이에요.** 세션은 매번 새 컨텍스트 윈도우로 시작해요. `/context`로 사용량을 보고, `/compact`로 긴 작업을 요약하고(초점 지시를 줄 수 있어요), 관련 없는 작업 사이에는 `/clear`를 쓰세요. 문서에 따르면 윈도우가 차기 전에 대화가 자동으로 압축되기도 해요. 그래서 수동 압축은 무엇을 남길지 조종하는 용도예요.

**CLAUDE.md와 자동 메모리:** CLAUDE.md는 내 거예요. 코딩 표준, 워크플로, 아키텍처를 담아요. 자동 메모리는 Claude가 내 수정 사항을 보고 스스로 쓰는 메모예요. 범위와 로드 한도는 메모리 문서를, 설정 방법은 [CLAUDE.md 설정 가이드](@guide:claude-md-project-setup)를 보세요.

**예외가 있으면 안 되는 규칙**은 프롬프트가 아니라 거부 규칙, 샌드박싱, 훅에 넣으세요. 모델의 판단은 틀릴 수 있어요. 문서도 자동 모드 자체에 대해 그렇게 말해요.

**이 조언이 맞지 않는 경우:** 이 글은 터미널 CLI를 다뤄요. 데스크톱, 웹, IDE 버전은 화면 구성이 달라요. 또 요금제, 제공 여부, 기본값은 계정과 조직에 따라 달라요.

## 자주 묻는 질문 (FAQ)

### Git을 먼저 알아야 하나요?
커밋하고 diff를 볼 수 있을 정도면 돼요. 되돌릴 수 있게 시작 전에 커밋하고, 이해되지 않는 Git 명령은 Claude에게 설명해 달라고 하세요.

### `/clear`와 `/compact`는 무엇이 다른가요?
`/clear`는 컨텍스트가 빈 새 대화를 시작해요. `/compact`는 같은 대화를 유지하되 요약해서 공간을 비워요. 관련 없는 작업 사이에는 `/clear`를, 긴 작업 하나 안에서는 `/compact`를 쓰세요.

### 지운 대화는 어떻게 되찾나요?
`/resume`을 쓰거나 `claude -r`로 시작하세요. `claude -c`는 현재 디렉터리의 가장 최근 대화를 이어 가요.

### 명령어를 실행하게 둬도 안전한가요?
권한 모드와 거부 규칙에 따라 달라요. 승인을 요청받는 내용을 읽고, 비밀 정보는 손이 닿지 않게 두고, 커밋하기 전에 diff와 테스트를 검토하세요.

### 내 명령어 목록이 이 글과 왜 다른가요?
명령어는 버전, 플랫폼, 요금제, 플러그인, 스킬에 따라 달라요. 세션에서 `/help`나 `/`를 입력하면 실제 목록이 나와요.

## 출처 (2026-12-02 확인)

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## 관련 글

- [Claude Code 가이드](@guide:claude-code)
- [CLAUDE.md 프로젝트 설정](@guide:claude-md-project-setup)
- [컨텍스트 윈도우 쉽게 이해하기](@guide:context)
- [AI 모델 고르기](@guide:choosing-an-ai-model)
- [MCP 쉽게 이해하기](@guide:mcp)

## 인쇄용 체크리스트 {#print}

### 첫 세션

- [ ] 프로젝트가 Git 저장소에 있고 커밋되어 있어요.
- [ ] 공식 최신 안내대로 Claude Code를 설치했어요.
- [ ] 프로젝트 폴더에서 `claude`로 시작했어요.
- [ ] 먼저 읽기 전용으로 프로젝트 개요를 물어봤어요.
- [ ] `/init`을 실행하고 생성된 CLAUDE.md를 편집했어요.
- [ ] 작은 변경 하나를 하고 diff를 검토했어요.

### 명령어 (현재 목록은 `/help`로 확인하세요)

| 명령어 | 용도 |
| --- | --- |
| `/help` | 명령어 목록 보기 |
| `/init` | 시작용 CLAUDE.md 만들기 |
| `/clear` | 새 작업을 위해 깨끗하게 시작하기 |
| `/compact` | 긴 세션 요약하기 |
| `/model` | 모델 고르기 |

### 코드용 프롬프트 패턴

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

큰 작업이라면 이렇게 덧붙이세요: "먼저 계획을 제안해. 아직 아무것도 수정하지 마."

### 안전

- [ ] 큰 변경 전에 커밋하고, 실험은 브랜치에서 해요.
- [ ] 승인하기 전에 모든 명령을 읽어요. 특히 삭제, sudo, 설치 명령이에요.
- [ ] 도구가 읽을 수 있는 파일에 비밀 정보를 두지 않고, 환경 변수를 써요.
- [ ] 커밋하기 전에 테스트를 돌리고 `git diff`를 읽어요.
- [ ] 이슈와 웹 페이지의 신뢰할 수 없는 텍스트를 조심해요.

### 컨텍스트를 가볍게 유지하기

- [ ] 관련 없는 작업 사이에는 `/clear`를 해요.
- [ ] 긴 작업의 기록이 비대해지면 `/compact`를 해요.
- [ ] CLAUDE.md는 짧고 정확하게 유지해요.

명령어와 기능은 바뀌어요. 공식 문서가 기준이에요.
