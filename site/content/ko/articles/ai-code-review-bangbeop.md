---
id: review-ai-code
title: AI가 작성한 코드, 믿기 전에 리뷰하는 법
description: AI 코드는 정해진 순서로 리뷰하세요. 범위, 테스트, 의존성, 위험한 줄, 직접 실행한 동작 순이에요. Python diff 스캐너를 함께 드려요.
order: 221
category: workflows
tags: 코드 리뷰|코딩
tagkeys: code-review|coding
flow: 범위 확인>테스트 확인>패키지 확인>줄 읽기>실행하기
glance: 먼저 읽기=변경 파일 목록|위험 신호=삭제된 테스트|증거=직접 실행함
anchors: AI 생성 코드 리뷰|AI 코드 리뷰하는 법|AI 코드 믿어도 되나|AI 코드 리뷰 체크리스트
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: 중급
value: 중단 조건이 있는 리뷰 순서와, 먼저 읽을 diff 줄을 짚어 주는 표준 라이브러리 Python 스캐너.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI 도구가 방금 파일 몇 개를 바꾸고 모두 잘 동작한다고 알려 왔어요. 믿기 전에 **다섯 가지를 순서대로 확인하세요: 변경 범위, 테스트, 새 의존성, 위험한 줄, 직접 실행했을 때의 동작**이에요. 하나라도 통과하지 못하면 바로 멈추고 돌려보내세요. 설명할 수 없는 코드는 받아들이지 마세요.

이 글은 변경 사항을 판단하는 방법을 다뤄요. 어떤 도구가 작성했는지와는 상관없어요. 먼저 되돌릴 방법이 필요하다면 [Git 체크포인트](@guide:git-for-ai-coding)를 만드세요.

## 리뷰 체크리스트

- 변경된 파일이 작업과 맞고, 설명되지 않는 추가 항목이 없어요.
- 삭제, 건너뛰기, 약화된 테스트가 없어요.
- 모든 새 의존성이 실재하고, 의도한 것이며, 꼭 필요해요.
- 비밀 값, 꺼진 보안 검사, 조용히 삼켜지는 오류가 없어요.
- 변경된 모든 줄을 자기 말로 설명할 수 있어요.
- 테스트를 실행했고, 잘못된 입력까지 포함해 기능을 써 봤어요.

순서에는 이유가 있어요. 앞쪽 확인은 빨리 끝나고, 자세히 읽는 데 시간을 쓰기 전에 변경을 거절할 수 있어요.

## 1. 범위 확인하기

```bash
git status --short
git diff HEAD --stat
```

추적되지 않는 파일은 `git status`에는 나오지만 `git diff`에는 없어요. [git diff 설명서](https://git-scm.com/docs/git-diff)가 커밋, 스테이징 영역, 추적 파일만 비교한다는 데서 알 수 있어요. `git add -N .`으로 새 파일이 diff에 보이게 하고, 다 읽으면 `git reset -q`를 실행하세요. reset은 모두 스테이징 해제하고 파일은 그대로 둬요. 건너뛰지 마세요. 새 파일이 이렇게 표시만 된 상태에서는 `git restore --staged --worktree`와 `git reset --hard`가 그 파일을 삭제하고, `git stash`는 실패해요. 도구가 이미 커밋했다면 `git diff <checkpoint>..HEAD --stat`을 쓰세요.

파일마다 물어보세요. 왜 바뀌어야 했나? 버그 수정이 설정을 다시 쓰고, 폴더 전체의 서식을 바꾸고, 빌드 스크립트까지 고친다면 물어볼 만해요. 크게 뒤섞인 변경은 리뷰하기 어려워요. 관련 없는 부분은 빼거나 별도 커밋으로 나눠 달라고 하세요.

## 2. 코드보다 테스트를 먼저 보기

테스트 변경부터 여세요. [GitHub의 AI 생성 코드 리뷰 안내](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)는 빌드를 통과시키려고 삭제하거나 건너뛴 테스트를 특히 경고해요. 잘못된 출력에 맞추려 바꾼 기댓값, 시험 대상 자체를 대체해 버린 mock도 살펴보세요.

[Google의 리뷰어 안내](https://google.github.io/eng-practices/review/reviewer/looking-for.html)는 코드가 망가지면 테스트가 실제로 실패하는지 물어요. 직접 확인할 수 있어요. 수정을 되돌리고 새 테스트는 남긴 채 실행해 보세요. 그래도 통과하는 테스트는 수정에 대해 아무것도 증명하지 못해요.

테스트 통과는 시험한 경우가 통과했다는 뜻일 뿐이에요. 코드와 테스트를 같은 도구가 썼다면 같은 오해를 공유할 수 있어요. 코드가 아니라 요구 사항에서 가져온 경우를 최소 하나 직접 추가하세요.

## 3. 새 의존성 모두 확인하기

`requirements.txt`, `pyproject.toml`, `package.json` 등과 새 import 줄을 보세요. 생성된 코드에는 존재하지 않는 패키지나 함수 이름이 들어 있을 수 있어요. GitHub 안내는 슬롭스쿼팅(slopsquatting)도 언급하며, 가짜나 악성 패키지를 이용하는 이론적 공격이라고 해요. 우려되는 것은 누군가 모델이 자주 지어내는 이름으로 패키지를 올리는 일이에요.

설치 전에 공식 레지스트리에서 패키지를 찾으세요. 철자, 프로젝트 소스 링크, 유지보수 상태, 라이선스를 확인하세요. 존재한다는 것만으로는 부족해요. 악성 패키지도 존재하니까요. 표준 라이브러리나 이미 쓰는 패키지로 충분하지 않은지 물어보세요.

## 4. 스캔하고 위험한 줄 읽기

아래 스크립트는 diff를 읽고 먼저 살펴볼 줄을 알려 줘요. 표준 라이브러리만 쓰고, 오프라인으로 동작하며, 여러분의 코드를 실행하지 않아요.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

`diff_scan.py`로 저장하고 인수 없이 `python3 diff_scan.py`를 실행하면 내장 샘플을 스캔해요.

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

그다음 diff를 프로젝트 밖에 저장해 내 변경에 실행하세요.

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

삭제된 줄의 번호는 이전 파일, 추가된 줄의 번호는 새 파일 기준이에요. `dependency-file` 항목은 파일 전체를 표시하므로 0이에요.

이것은 패턴 매칭일 뿐 보안 도구가 아니에요. 논리 오류, 대부분의 비밀 값, 많은 언어를 놓치고, 무해한 줄을 표시하기도 해요. 바뀐 assertion은 새것이 괜찮아도 `test-removed`로 나와요. **보고서가 비어 있다고 코드가 안전한 것은 아니에요.** 개인정보가 들어 있을 수 있다면 diff 파일은 나중에 삭제하세요.

### 스캐너가 판단하지 못하는 부분 읽기

이제 diff 전체를 읽으세요. 새 로직마다 물어보세요.

- 비어 있거나, 빠졌거나, 아주 크거나, 악의적인 입력이면 어떻게 되나?
- 사용자 입력이 어디에서 데이터베이스 쿼리, 셸 명령, 파일 경로, 웹페이지에 닿나?
- 누가 이것을 호출할 수 있고, 어디에서 확인하나?
- 네트워크 호출이나 파일 쓰기가 중간에 실패하면 어떻게 되나?
- 프로젝트의 다른 곳에 이미 있지는 않나?

복잡성도 지적 사항이에요. Google 안내는 읽는 사람이 빨리 이해할 수 없는 코드를 너무 복잡하다고 보고, 아직 없는 필요를 위해 만들지 말라고 경고해요. 더 단순한 버전을 요청하세요.

## 5. 직접 실행하기

내 터미널에서 테스트를 실행하세요. 그다음 사용자처럼 기능을 써 보세요. 정상 경우, 빈 입력, 잘못된 타입, 같은 동작 반복이요. 운영 데이터가 아닌 테스트 데이터와 테스트 자격 증명을 쓰세요.

"모든 테스트 통과"라는 메시지는 주장이에요. 화면에 나온 출력이 증거예요. 프로젝트에 테스트가 없다면 시도한 단계와 결과를 적어 두고 다음 변경 뒤에 반복하세요. 모델을 호출하는 기능이라면 [LLM 평가 입문](@guide:llm-eval)처럼 고정된 예시 몇 개가 도움이 돼요.

모르는 코드를 실행하는 것 자체에 위험이 있어요. 무엇이든 실행하기 전에 설치 스크립트와 새 셸 명령을 읽고, 실제 비밀 값이 없는 격리 환경을 선호하세요.

## 고치기보다 거절해야 할 때

설명할 수 없거나, 작업보다 훨씬 넓게 손댔거나, 이유 없이 테스트가 약해졌거나, 고치는 데 새로 쓰는 것보다 오래 걸린다면 돌려보내거나 다시 시작하세요. 정확한 이유를 주세요. "음수 금액 테스트가 삭제됐으니 복원하고 함수를 고쳐 줘"처럼요.

노력은 위험에 맞추세요. 복사한 데이터에 쓰는 일회용 스크립트는 가볍게 봐도 돼요. 로그인, 결제, 권한, 데이터 삭제, 마이그레이션은 그 분야를 아는 사람이 필요해요. 본인이 그 사람이 아니라면 그렇게 말하고 도움을 요청하세요.

## 더 깊이 알아보기: 두 번째 리뷰어

새 리뷰어는 코드를 만든 추론을 따라가지 않았기 때문에 도움이 돼요. [Claude Code 모범 사례](https://code.claude.com/docs/en/best-practices)는 새 서브에이전트에서 diff를 리뷰하는 방법을 설명하면서, 문제를 찾으라고 하면 리뷰어는 무언가 찾아내는 경향이 있다고도 경고해요. 정확성에 영향을 주는 빈틈을 보고하게 하고, 지적 사항은 하나씩 직접 확인하세요.

모델 리뷰어도 [AI 환각](@guide:hallucination)의 이유로 자신 있게 틀릴 수 있어요. 눈이 하나 더 생길 뿐 책임을 지지는 않아요. 코드 안의 주석이나 문서가 리뷰어를 조종하려 할 수도 있는데, [프롬프트 인젝션](@guide:prompt-injection)에서 설명해요.

어시스턴트를 고르려면 내 작업으로 [같은 코딩 시험](@guide:chatgpt-vs-claude-coding)을 해 보세요. 계획하고 변경을 읽는 습관에는 [Claude Code 치트시트](@res:claude-code)를 곁에 두고, 터미널 작업이 처음이라면 [첫 세션 프로젝트](@guide:claude-code)를 보세요.

## 자주 묻는 질문 (FAQ)

### 초보자도 AI 코드를 리뷰할 수 있나요?

범위, 삭제된 테스트, 새 패키지, 동작은 확인할 수 있어요. 도구에 줄을 설명해 달라고 하고, 설명은 공식 문서에서 확인하세요. 보안이나 돈이 걸려 있다면 경험 있는 리뷰어를 구하세요.

### 테스트만 통과하면 충분한가요?

아니에요. 테스트는 작성해 넣은 경우만 다뤄요. 무엇을 검증하는지 읽고, 내 경우를 추가하고, 직접 써 보세요.

### AI가 자기 코드를 리뷰하게 해야 하나요?

특히 새 세션에서는 실수 일부를 잡을 수 있어요. 결과는 제안으로 받아들이세요. 직접 읽고 테스트를 실행하는 일을 대신하지 않아요.

### 한 번에 얼마나 리뷰해야 하나요?

완전히 이해할 수 있을 만큼 적게요. 주의가 흐트러지면 더 작은 변경을 요청하세요. 큰 커밋 하나보다 작은 커밋 여러 개가 확인하고 되돌리기 쉬워요.
