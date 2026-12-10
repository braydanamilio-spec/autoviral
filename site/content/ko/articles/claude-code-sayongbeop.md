---
id: claude-code
title: Claude Code 사용법: 45분 첫 세션 미니 프로젝트
description: 설치부터 검토까지 45분 안에 끝내는 Claude Code 사용법. 단계마다 기대 결과를 확인하며 CLAUDE.md, 권한 규칙, 안전한 첫 변경을 직접 만들어 봐요.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: A verified install path, a CLAUDE.md template, and allow/deny permission rules with their precedence.
verified: 2026-12-02
updated: 2026-12-10
format: mini-project
opening: generic-you-situation
---
터미널 창은 열려 있는데, 눈앞의 코드 폴더는 절반쯤만 이해하고 있어요. 코딩 도우미가 프로젝트를 읽고, 파일을 고치고, 테스트까지 돌려 준다는 말은 들었지만 내 작업물이 망가질까 걱정돼서 선뜻 손이 가지 않죠. 이 미니 프로젝트는 바로 그 순간을 위한 거예요. 약 45분 동안 Claude Code를 설치하고, 프로젝트를 설명하게 하고, 작은 변경 하나를 테스트와 함께 만든 뒤, 결과를 직접 검토해요. 기능과 명령어는 계속 바뀌니 공식 문서를 기준으로 삼고, 이 글은 지도처럼 쓰세요.

**만들 결과물:** 연습용 Git 저장소 안의 작은 변경 하나(테스트 포함), 짧은 CLAUDE.md, 권한 규칙 두 개.

**소요 시간:** 30~60분. **준비물:** 터미널(macOS, Linux, 또는 지원되는 환경의 Windows), Git, Claude Code가 포함된 계정. [퀵스타트](https://code.claude.com/docs/en/quickstart)에 따르면 Claude 구독(Pro, Max, Ultra, Team, Enterprise), Claude Console 계정, 또는 지원되는 클라우드 제공사 중 하나가 필요해요. 요금제와 한도는 바뀌니 최신 페이지를 확인하세요.

## 단계별로 만들어 보기

### 0단계: 안전한 연습장 만들기 (5분)

망가져도 괜찮은 작은 프로젝트를 고르세요. 개인 프로젝트를 복사한 폴더도 좋고, 함수 하나와 테스트 하나만 있는 새 폴더도 좋아요. Git으로 관리하고 커밋해 두면 모든 변경을 쉽게 검토하고 되돌릴 수 있어요.

```
git status          # nothing to commit, working tree clean 이 나와야 함
git switch -c claude-trial
```

**기대 결과:** 새 브랜치에서 작업 트리가 깨끗한 상태. `git status`에 변경 사항이 보이면 먼저 커밋하거나 스태시하세요.

### 1단계: 설치하고 시작하기 (10분)

2026-12-06 기준으로 [퀵스타트](https://code.claude.com/docs/en/quickstart)는 macOS, Linux, WSL에서 네이티브 설치 프로그램(`curl -fsSL https://claude.ai/install.sh | bash`)을 권장하고, Homebrew, WinGet, Windows용 방식도 안내해요. 명령어는 바뀔 수 있으니 복사 전에 그 페이지에서 확인하세요. `curl | bash`는 원격 스크립트를 그대로 실행하므로, 조직 정책상 필요하면 내용을 먼저 읽어 보세요.

```
claude --version
cd path/to/your-project
claude
```

**기대 결과:** 버전 번호가 출력되고, 처음 실행하면 로그인 안내가 나온 뒤 평소 쓰는 말로 요청을 입력하는 프롬프트가 나타나요.

### 2단계: 읽기만 하는 둘러보기 (5분)

이렇게 요청해 보세요. "이 프로젝트가 무엇을 하는지, 어떻게 구성돼 있는지, 어떻게 실행하는지 개요를 알려 줘." 내 코드베이스를 제대로 이해하는지, 파일을 어떻게 읽는지 확인하는 단계예요. 디스크의 파일은 하나도 바뀌지 않아야 해요.

**기대 결과:** 알기 쉬운 요약. `git status`로 작업 트리가 여전히 깨끗한지 확인하세요.

### 3단계: CLAUDE.md 만들기 (5분)

`/init`을 실행하면 프로젝트를 분석해 **CLAUDE.md**를 만들어 줘요. 빌드와 테스트 명령어, 코딩 규칙, 중요한 폴더가 담겨요. 열어서 틀리거나 모호한 부분은 지우세요. Anthropic의 [메모리 문서](https://code.claude.com/docs/en/memory)는 CLAUDE.md를 강제가 아니라 컨텍스트로 다루며, 파일 하나당 200줄 안팎으로 유지하라고 권해요. 시작용 틀이에요(대괄호는 자리 표시자).

```markdown
# 프로젝트 메모
## 명령어
- 테스트: [테스트 명령어]
- 린트: [린트 명령어]
## 규칙
- [자동 생성 폴더]/는 절대 수정하지 않기
- 의존성을 추가하기 전에 먼저 물어보기
```

**기대 결과:** 프로젝트 루트에 짧은 CLAUDE.md가 생기고, 그 안의 테스트 명령어가 실제로 동작해요.

### 4단계: 계획부터 세우고 작은 변경 하나 (10분)

위험이 낮은 일을 고르세요. "날짜를 파싱하는 함수의 단위 테스트를 추가해 줘" 정도가 좋아요. 먼저 이렇게 말하세요. "바꿀 파일을 포함한 계획을 제안해 줘. 아직은 아무것도 수정하지 마." 터미널에는 계획을 제안하고 승인을 기다리는 플랜 모드가 있을 수 있고, 퀵스타트에 따르면 `Shift+Tab`으로 권한 모드를 순환해요. 계획이 마음에 들면 승인하세요.

좋은 요청에는 네 가지가 들어가요. 목표와 증상("이메일에 플러스 기호가 있으면 로그인이 500 오류로 실패해요"), 검증 방법("`tests/auth`의 테스트를 실행해 줘"), 경계("`src/billing` 안의 파일만 수정해"), 관련 파일 이름이에요. 더 자세한 내용은 [프롬프트 작성법](@guide:prompts)을 보세요.

권한 요청이 나오면 하나하나 읽으세요. 한 번만 승인하거나, 세션 동안 승인하거나, 거절하고 원하는 방식을 설명할 수 있어요. 삭제, 패키지 설치, 시스템 설정 변경, 네트워크 접근이 들어간 명령어는 특히 신중하게 보세요.

**기대 결과:** 이해한 계획, 그리고 예상한 파일만 건드린 작은 diff.

### 5단계: 직접 검증하기 (5분)

```
git diff
[테스트 명령어]
```

diff를 읽고, "테스트 통과"라는 말을 믿지 말고 직접 테스트를 돌리세요. 이해되지 않는 부분은 설명해 달라고 하고, 틀렸다면 무엇이 틀렸는지 구체적으로 알려 주세요.

**기대 결과:** 내 터미널에서 테스트가 통과하고, 바뀐 모든 줄을 설명할 수 있어요. 그런 다음 연습 브랜치에 `git commit` 하세요.

### 6단계: 규칙 두 개 고정하기 (5분)

[권한 문서](https://code.claude.com/docs/en/permissions)는 allow, ask, deny 규칙을 설명해요. deny, ask, allow 순서로 검사하므로 deny가 항상 우선해요. 문서의 문법을 바탕으로 한 예시예요(파일 위치와 키는 바뀔 수 있으니 문서를 확인하세요).

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

`*`는 하위 명령어 뒤에 두세요. `Bash(git * main)` 같은 패턴은 의도하지 않은 git 옵션과도 맞을 수 있다고 문서가 경고해요.

**기대 결과:** 자주 쓰는 명령어는 더 이상 묻지 않고, push와 `.env` 읽기는 계속 막혀 있어요.

## 정답을 확인할 수 있는 연습: 예제만 통과하는 수정 잡아내기

아직 시험해 볼 프로젝트가 없나요? 이 연습을 써 보세요. 어떤 금액(정수)을 여러 사람에게 나누는 함수가 나머지를 잃어버려요. 100을 3명이 나누면 33씩 세 몫이 돼요. `split_v1`을 파일에 저장하고 commit한 다음 Claude Code에 이렇게 요청하세요.

```
split_v1은 한 사람당 몫 하나를 반환해야 하고, 몫의 합은 원래 금액과 같아야 하며, 몫끼리의 차이는 최대 1이어야 해.
예제마다 하나씩이 아니라 다양한 금액과 인원수에 대한 테스트를 작성해. 이 파일만 수정해.
```

아래 코드는 직접 실행해 본 것이에요. 세 버전 모두 손으로 작성했고 **Claude의 출력이 아니에요**. 원본, 예제만 땜질한 "수정", 그리고 올바른 수정이에요.

```python
def split_v1(total, people):            # 원본, 버그 있음
    return [round(total / people)] * people

def split_v2(total, people):            # 예제만 통과하는 "수정"
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # 올바른 수정
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 예제 2개:", "통과" if examples else "실패", "| 틀린 경우:", bad, "/", 501 * 12)
```

```
v1 | 예제 2개: 실패 | 틀린 경우: 4452 / 6012
v2 | 예제 2개: 통과 | 틀린 경우: 4451 / 6012
v3 | 예제 2개: 통과 | 틀린 경우: 0 / 6012
```

핵심은 `v2` 줄이에요. 두 예제를 모두 통과하는데도 아주 많은 입력에서 틀려요. 예제만 주고 테스트가 통과했는지 물으면 `v2`와 `v3`를 구별할 수 없어요. **속성**(합계는 그대로, 몫의 차이는 최대 1)을 알려 주고, Claude가 작성한 함수를 `split_v3` 자리에 붙여 넣은 뒤 직접 실행해 보세요.

## 안 될 때: 빠른 해결

- **설치 후 `claude`를 찾을 수 없어요.** 새 터미널을 열어 경로를 갱신한 뒤 `claude --version`을 다시 확인하고, 퀵스타트의 안내와 비교하세요.
- **요청하지 않은 파일까지 고쳐요.** 거절하고 경계를 다시 말하세요("`src/billing`만 수정해"). 계획부터 요청하는 것도 방법이에요.
- **테스트가 통과했다는데 내 터미널에서는 실패해요.** 내 터미널을 믿으세요. 실패 출력을 그대로 붙여 넣고 고쳐 달라고 하세요.
- **세션이 길어지며 답이 흐트러져요.** 새 작업이면 `/clear`, 긴 작업이면 `/compact`로 요약하세요. [컨텍스트 윈도우](@guide:context) 관리와 같은 습관이에요.
- **권한 요청이 끝없이 나와요.** `Bash(git *)` 같은 넓은 규칙으로 해결하려 하지 마세요. 모든 git 하위 명령어가 허용돼요.

## 더 깊이 알아보기: 메모리, 비용, 한계

Claude Code는 컨텍스트 윈도우 안에서 일하고, 세션이 길어지면 파일 내용과 명령어 출력이 윈도우를 채워요. 사용량은 [토큰](@guide:tokens) 단위로 요금제나 API 청구액에 반영돼요. CLAUDE.md는 자주 불러오니 간결하게 유지하세요. 이런 도구 뒤에서는 [프롬프트 캐싱](@guide:caching)으로 반복되는 컨텍스트의 비용을 낮춰요. 문서에 따르면 세션마다 새 컨텍스트 윈도우로 시작하므로, 오래 가야 할 규칙은 채팅이 아니라 CLAUDE.md에 두어야 해요. Claude Code는 소프트웨어 작업에 특화된 [AI 에이전트](@guide:agents)예요. CLAUDE.md를 처음부터 끝까지 다룬 설명은 [CLAUDE.md 프로젝트 설정](@guide:claude-md-project-setup)을, 외부 도구 연결은 [MCP 가이드](@guide:mcp)를 보세요.

**안전 습관:** API 키 같은 비밀 정보를 도구가 읽을 수 있는 파일에 두지 말고 환경 변수와 무시 목록을 쓰세요. 이슈나 웹 페이지처럼 신뢰할 수 없는 내용에는 도구를 조종하려는 문장이 숨어 있을 수 있어요. 위험한 실험은 별도 브랜치에서 하세요.

**이 조언이 맞지 않는 경우:** 터미널을 쓰지 않는다면 데스크톱 앱, 웹, IDE 연동으로도 쓸 수 있고, 그 경우 단계가 달라요. 팀에 관리형 설정이 있다면 관리자의 규칙이 내 설정보다 우선할 수 있어요. 결과물은 빠르게 일하는 신입 동료의 작업처럼 대하세요. 유용하고 대체로 맞지만 언제나 검토할 가치가 있어요.

터미널 옆에 두고 볼 수 있도록 아래의 무료 [Claude Code 치트시트](@res:claude-code)를 내려받아 핵심만 챙기세요.

## 핵심 정리

- Git 브랜치에서 작업하고, 읽기 전용으로 시작하고, `/init`을 실행한 뒤 작은 변경 하나부터 하세요.
- 수정 전에 계획을 요청하고, 모든 권한 요청을 읽으세요.
- 내 `git diff`와 내 테스트 실행으로 검증하세요.
- deny 규칙이 우선해요. 요청을 줄이려고 넓은 allow 규칙을 쓰지 마세요.
- 세션은 한 가지에 집중시키세요. 작업 사이에는 `/clear`, 긴 작업에는 `/compact`.

### 출처 (2026-12-06 확인)

- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart)
- [How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code commands reference](https://code.claude.com/docs/en/commands)

## 자주 묻는 질문 (FAQ)

### Claude Code를 쓰려면 코딩을 할 줄 알아야 하나요?

기본적인 이해가 있으면 크게 도움이 돼요. 변경이 올바르고 안전한지 판단해야 하니까요. 초보자도 설명을 요청하며 배우는 용도로 쓸 수 있지만, 변경은 작게 하고 반드시 검토하세요.

### Claude Code는 무료인가요?

이용 조건은 Anthropic의 현재 요금제와 API 가격에 따라 달라지고 바뀔 수 있어요. 무엇이 포함되는지와 사용 한도는 공식 사이트에서 확인하세요.

### Claude Code가 프로젝트를 망가뜨릴 수도 있나요?

다른 도구처럼 실수할 수 있어요. 버전 관리, 권한 요청, 테스트 실행이 보호 장치예요. 큰 변경 전에 커밋해 두면 언제든 되돌릴 수 있어요.

### CLAUDE.md는 무엇인가요?

프로젝트 안에 두는 일반 텍스트 파일로, 테스트 실행 방법이나 따라야 할 규칙 같은 지침과 메모를 담아 Claude Code에 알려 줘요. 다른 문서처럼 자유롭게 고칠 수 있어요.

### 코드를 써 주는 챗봇과는 무엇이 다른가요?

챗봇은 복사해서 쓸 텍스트를 줘요. Claude Code는 프로젝트 안에서 직접 작업해요. 파일을 읽고, 수정하고, 명령어를 실행하고, 결과를 확인하는 과정을 반복하며 중간마다 허락을 구해요.
