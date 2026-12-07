---
id: ai-regex
title: AI로 정규식을 작성하고 쓰기 전에 테스트하기
seo_title: AI로 정규식 작성하고 사용 전에 테스트하는 법
description: AI에게 정규식을 제대로 요청한 뒤, 표준 라이브러리 파이썬 하네스로 테스트해요. 일치와 거부 사례, 숨은 함정, 느린 패턴 타임아웃까지 다뤄요.
order: 224
category: prompting
tags: 정규식|AI 코딩|AI 품질
tagkeys: regex|ai-coding|ai-testing
flow: 형식 설명>예시 나열>패턴 요청>테스트 실행>최악의 경우 시간 재기
glance: 요청할 때=일치할 예와 거부할 예|확인 방법=re.fullmatch|주의=느린 백트래킹
anchors: AI 정규식 작성|AI 정규식 생성기|정규식 테스트|프롬프트로 정규식 만들기
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: 초급
value: 그럴듯한 정규식이 거부해야 할 입력 두 개를 받아들이는 모습을 보여 주는 실행 가능한 표준 라이브러리 하네스와, 폭주하는 패턴을 잡는 타임아웃 테스트.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

이 한 줄은 `ORD-2026-0042` 같은 주문 코드에 맞는 올바른 패턴처럼 보여요. 하지만 파이썬에서 `re.match`로 쓰면, 뒤에 줄바꿈이 붙은 코드나 아랍-인도 숫자로 입력한 코드도 받아들여요. 그러니 **AI로 정규식을 작성하는 법**의 짧은 답은 이거예요. AI에게 정확한 형식과 함께 일치해야 하는 예와 일치하면 안 되는 예를 주고, 사용하는 언어용 패턴을 요청한 다음, 패턴이 실제 데이터를 건드리기 전에 그 예들을 테스트로 실행하세요. 거의 일치하는 긴 입력으로 시간도 재 보세요.

이 가이드는 그 테스트를 파이썬 파일 하나로 만들어요. 표준 라이브러리만 쓰고 네트워크는 필요 없어요.

## AI가 만든 정규식에 테스트가 필요한 이유

정규식은 촘촘한 표기예요. 문자 하나가 받아들이는 범위를 바꾸고, 잘못된 패턴은 대개 오류를 내지 않아요. 나쁜 데이터를 들여보내거나 좋은 데이터를 버릴 뿐이에요. AI 어시스턴트는 읽기에는 그럴듯하지만 여러분의 규칙을 놓친 패턴을 만들 수 있어요. [틀린 사실을 자신 있게 말하는 것](@guide:hallucination)과 같아요. 알려 주지 않은 규칙은 알 수 없어요.

좋은 소식은 정규식이 검증하기 가장 쉬운 것 중 하나라는 점이에요. 어떤 입력이든 답은 예 아니면 아니요예요. 패턴에 딸려 온 설명을 믿을 필요가 없어요. 필요한 건 사례예요.

## 1단계: 프롬프트 전에 규칙 적기

잠깐 시간을 내서 형식을 평범한 문장으로 적으세요. 주문 코드의 경우는 이래요.

- 대문자 `ORD`로 시작해요.
- 그다음 하이픈, 숫자 네 자리, 하이픈, 숫자 네 자리예요.
- 숫자는 0부터 9까지만이에요.
- 앞뒤에 공백과 줄바꿈을 포함해 아무것도 올 수 없어요.

그다음 양쪽의 예를 나열하세요. 거부 사례가 가장 중요해요. 모든 것을 받아들이는 패턴은 긍정 예시를 전부 통과하기 때문이에요.

| 입력 | 일치해야 하나 | 확인하는 규칙 |
| --- | --- | --- |
| `ORD-2026-0042` | 예 | 정상 사례 |
| 빈 텍스트 | 아니요 | 아무것도 입력 안 함 |
| `ORD-2026-42` | 아니요 | 자릿수 부족 |
| `ORD-2026-00421` | 아니요 | 자릿수 초과 |
| `ord-2026-0042` | 아니요 | 소문자 |
| `ORD-2026-0042` 뒤에 공백 | 아니요 | 뒤에 붙은 문자 |
| `ORD-2026-0042` 뒤에 줄바꿈 | 아니요 | 뒤에 붙은 줄바꿈 |
| 아랍-인도 숫자 | 아니요 | "숫자"가 0-9보다 넓음 |

## 2단계: AI에게 요청하기

정규식은 방언이 다르니까 패턴을 실행할 언어나 도구를 알려 주세요. 자바스크립트용 패턴은 파이썬, 데이터베이스, 텍스트 편집기에서 다르게 동작할 수 있어요.

```text
re.fullmatch와 함께 쓸 Python 3용 정규식을 작성해 주세요.
형식: ORD, 하이픈, 숫자 4자리, 하이픈, 숫자 4자리. 숫자는 ASCII 0-9만.
일치해야 함: ORD-2026-0042, ORD-1999-0000
일치하면 안 됨: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (뒤 공백)
중첩 반복은 피해 주세요. 각 부분을 한 줄로 설명해 주세요.
그런 다음 당신의 패턴을 깨뜨릴 수 있는 입력 다섯 개를 더 나열해 주세요.
```

[Anthropic의 프롬프트 가이드](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)는 예시를 출력을 이끄는 가장 믿을 만한 방법 중 하나로 설명하고, 모델에게 테스트 기준에 비추어 답을 확인하라고 요청하는 것을 권해요. 도움은 되지만, 모델의 자기 점검은 테스트가 아니에요. 프롬프트의 마지막 줄은 추가 사례 아이디어를 얻는 용도일 뿐이에요. 각 사례의 기대 답은 직접 정하세요. 요청을 구성하는 법은 [더 좋은 프롬프트 작성법](@guide:prompts)을 보거나 [프롬프트 빌더](/ko/apps/prompt-builder/)에서 초안을 만들어 보세요.

실제 고객 레코드를 예시로 붙여 넣지 마세요. [안전한 AI 사용 체크리스트](@res:safety)가 개인 데이터 전반에 권하듯, 모양이 같은 값을 지어내세요.

## 3단계: 테스트 실행하기

아래 파일의 `DRAFT`는 **그럴듯한 첫 답을 보여 주려고 직접 손으로 쓴** 패턴이에요. 어떤 모델이 만든 것이 아니며, 어떤 제품에 대해서도 말해 주지 않아요. 여러분의 어시스턴트가 돌려준 것으로 바꾸세요. 파일을 `regex_test.py`로 저장하고 `python3 regex_test.py`를 실행하세요.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

다음이 출력돼요.

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

위험한 패턴은 타임아웃으로 중단되기 때문에 실행에는 약 2초가 걸려요.

## 4단계: 두 가지 실패 읽기

**줄바꿈.** [파이썬 문서](https://docs.python.org/3/library/re.html)에 따르면 `$`는 문자열 끝, 또는 끝에 있는 줄바꿈 바로 앞에서 일치해요. 그래서 `re.match`에 `^...$`를 쓰면 줄바꿈이 붙은 코드를 받아들여요. `re.fullmatch`는 문자열 전체가 일치하기를 요구하며, 검증기에 필요한 것이 바로 이거예요.

**숫자.** 같은 문서에 따르면 텍스트 패턴에서 `\d`는 0부터 9만이 아니라 모든 유니코드 십진 숫자와 일치해요. 뒤쪽 시스템이 일반 숫자를 기대한다면 `[0-9]`를 쓰거나 `re.ASCII` 플래그를 넘기세요.

정상 사례만 시도하면 두 실패 모두 보이지 않아요. 사례 목록을 패턴이 아니라 규칙에서 작성했기 때문에 둘 다 드러나는 거예요.

실제로 유니코드 숫자를 원한다면 사례 목록의 기대값을 바꾸세요. 테스트는 여러분의 결정을 기록할 뿐, 대신 결정하지 않아요.

## 5단계: 최악의 경우 시간 재기

올바르지만 여전히 위험한 패턴도 있어요. 많은 정규식 엔진은 백트래킹으로 동작해요. 일치에 실패하면 텍스트를 나누는 다른 방법을 시도해요. [OWASP의 ReDoS 페이지](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS)는 어떤 패턴에서는 경로 수가 입력 길이에 따라 지수적으로 늘어난다고 설명해요. 경고 신호는 `(a+)+$`처럼 안에 또 다른 반복이나 겹치는 선택지를 가진 반복 그룹이에요.

`(\w+\s?)+`가 그런 모양이에요. 공백이 선택 사항이라서 글자 나열을 그룹의 반복 사이에서 엄청나게 많은 방식으로 나눌 수 있어요. 글자 40개 뒤에 `!`를 붙인 입력은 허용한 2초 안에 매칭이 끝나지 않았어요. 다시 쓴 `\w+(?:\s\w+)*`는 새 단어 앞에 반드시 구분자를 요구해서 모호함이 사라져요.

두 패턴은 똑같지 않아요. 위험한 쪽은 끝의 공백을 받아들이고 안전한 쪽은 받아들이지 않아요. 속도 때문에 패턴을 바꿀 때마다 일치와 거부 사례를 다시 실행해서 무엇이 더 바뀌었는지 확인하세요.

타임아웃 테스트는 시도한 입력에 대한 증거일 뿐 증명이 아니에요. 패턴이 반복하는 각 문자 클래스마다 긴 나열을 만들고, 각각 실패를 강제하는 문자로 끝내 보세요.

## 새로 추측하게 하지 말고 수정을 요청하기

사례가 실패하면 패턴, 실패한 입력, 실제 결과, 기대한 결과를 돌려보내세요.

```text
패턴: ^ORD-\d{4}-\d{4}$  re.match와 함께 사용
입력: "ORD-2026-0042\n"  결과: 일치  기대: 불일치
이것만 고치고, 어느 부분이 원인인지 설명해 주세요.
```

수정 후에는 **모든** 사례를 다시 실행하세요. 한 입력을 위한 수정이 다른 입력을 깨뜨릴 수 있어요. [프롬프트를 바꾸기 전에 테스트하는 것](@guide:llm-eval)과 같은 습관이며, 채점이 정확하니 비용이 더 적을 뿐이에요.

사례를 코드 옆에 두세요. 나중에 누군가 패턴을 수정해도 예전 규칙이 계속 확인돼요. 프로젝트 안에서 코딩 어시스턴트를 쓴다면 [Claude Code 초보자 가이드](@guide:claude-code)에서 이런 파일을 실행하게 하는 방법을 볼 수 있어요. 어시스턴트가 사례를 바꾼 부분은 패턴을 바꾼 부분만큼 꼼꼼히 읽으세요.

## 정규식이 잘못된 도구일 때

HTML, JSON, 따옴표 필드가 있는 CSV처럼 입력에 중첩 구조나 공개된 문법이 있으면 파서나 라이브러리를 쓰세요. 날짜의 경우 패턴은 모양은 확인할 수 있지만 2월 30일이 없다는 것은 몰라요. `datetime`으로 값을 파싱하세요. 이메일 주소는 아주 긴 패턴보다 느슨한 형식 확인과 확인 메일이 더 많은 것을 알려줘요.

## 더 깊이 알아보기

**이스케이프.** 파이썬 패턴은 원시 문자열 `r"..."`로 써야 백슬래시가 정규식 엔진에 그대로 전달돼요. 사용자 텍스트로 패턴을 만든다면 그 텍스트를 `re.escape`에 통과시키세요.

**길이 제한.** 매칭 전에 입력 길이를 확인하세요. 느린 패턴이 얼마나 나빠질 수 있는지를 제한하는 값싼 방법이에요. 다만 40글자 사례가 보여 주듯 지수적 패턴은 짧은 입력에서도 멈출 수 있어요.

**무작위 입력.** 손으로 고른 사례 외에도, 형식이 쓰는 문자로 문자열을 많이 생성해서 정규식 결과를 `split`과 `isdigit`으로 쓴 더 단순한 두 번째 검사와 비교하세요. `isdigit`은 ASCII가 아닌 숫자도 받아들이니 `isascii`도 함께 확인하세요.

**다른 엔진.** 이 하네스는 파이썬 동작만 테스트해요. 패턴이 브라우저나 데이터베이스에서 실행된다면 거기서도 같은 사례를 돌리세요.

## 핵심 정리

- AI의 패턴을 읽기 전에 규칙과 거부 사례를 적으세요.
- `re.fullmatch`로 검증하고, ASCII 숫자를 뜻할 때는 `[0-9]`를 쓰세요.
- 중첩되거나 겹치는 반복은 타임아웃 테스트를 해야 할 이유로 여기세요.
- 아무리 작은 변경이라도 모든 사례를 다시 실행하세요.
- 테스트 파일은 패턴을 쓰는 코드 옆에 두세요.

## 자주 묻는 질문 (FAQ)

### AI가 명확하게 설명한 정규식은 믿어도 되나요?

설명만으로는 안 돼요. 명확한 설명이 엔진의 실제 동작이 아니라 작성자의 의도를 말하는 것일 수 있어요. 사례를 실행하세요.

### 테스트 사례는 몇 개면 충분한가요?

정해진 수는 없어요. 각 규칙마다 그 규칙만 어기는 입력을 최소 하나 두고, 빈 입력, 양 끝의 추가 문자, 거의 일치하는 긴 입력도 넣으세요.

### 내 데이터를 프롬프트에 붙여 넣어도 안전한가요?

모양이 같은 지어낸 값을 쓰세요. 실제 데이터를 공유하기 전에 서비스의 데이터 약관을 읽고, 이 사이트가 AI를 어떻게 쓰는지는 [AI 콘텐츠 페이지](@page:ai)에서 확인하세요.

### 파이썬을 쓰지 않으면요?

방법은 같아요. 기대 결과가 있는 입력 목록을 패턴을 쓸 엔진에서 실행하면 돼요.

다음 단계: 업무에서 쓰는 형식 하나로 연습해 보세요. 거부된 사례 각각이 어떤 규칙을 지키는지 말할 수 있으면 끝난 거예요.
