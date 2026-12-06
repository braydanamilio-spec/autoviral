---
id: structured-output
title: LLM에서 안정적으로 JSON 받는 방법
description: 스키마로 제약한 구조화 출력을 쓰고 코드에서 검증하세요. 재시도를 포함한 실행 가능한 Python 검증기와 처리해야 할 실패 사례를 다룹니다.
order: 204
category: prompting
tags: 구조화 출력|JSON|프롬프트
tagkeys: structured-output|json|prompting
flow: 스키마 정의>구조화 출력 사용>중단 사유 확인>코드에서 검증>오류를 담아 재시도
glance: 최선의 선택=API가 강제하는 스키마|그래도 필요=내 코드의 점검|주의=거절과 중간 끊김
anchors: LLM 구조화 출력|LLM에서 JSON 받기|JSON 스키마 LLM|AI가 JSON 반환하게 하기
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: 중급
value: Python이 기본으로 받아들이는 입력까지 거부하는, 테스트를 거친 표준 라이브러리 검증기와 재시도 루프, 그리고 증상별 해결 표.
format: troubleshooting
opening: answer-first
date: 2027-01-11
publish_at: 2027-01-11T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

LLM에서 안정적으로 JSON을 받으려면 세 가지를 하세요. 첫째, "JSON으로 답해"라는 문장만 쓰지 말고 JSON Schema를 사용하는 제공업체의 **구조화 출력** 기능을 쓰세요. 둘째, 답이 왜 멈췄는지 확인하세요. 셋째, **결과를 내 코드에서 검증**하고, 정확한 오류를 되돌려 보내며 제한된 횟수만 재시도하세요. 스키마는 답의 형태를 고정합니다. 값이 옳다는 것은 증명하지 않습니다.

## "JSON으로 돌려줘"가 깨지는 이유

프롬프트는 요청일 뿐 제약이 아닙니다. 채팅창에서는 멀쩡해 보여도 파서를 망가뜨릴 수 있습니다. 전형적인 증상과 해결책은 다음과 같습니다.

| 증상 | 가능한 원인 | 해결책 |
| --- | --- | --- |
| JSON 앞에 글이 붙음 | 모델이 대화하듯 답함 | 구조화 출력 사용. 안 되면 거부하고 재시도 |
| 코드 블록에 감싼 JSON | 채팅 서식 습관 | 바깥 블록 하나만 벗기고 그 이상은 하지 않기 |
| 중간에 끝남 | 출력 토큰 한도 | 중단 사유를 확인하고 한도 상향 |
| 숫자가 문자열로 옴 | 타입을 지정하지 않음 | 스키마에 타입을 넣고 점검 |
| 지어낸 분류 값 | 개방형 필드 | `enum` 사용 |
| 형태는 맞고 값이 틀림 | 모델이 추측함 | 업무 규칙 점검, 사람의 검토 |

앞의 항목들은 형식 문제입니다. 마지막은 [환각](@guide:hallucination) 문제이며 어떤 파서로도 해결할 수 없습니다.

## 세 가지 제어 수준

**1단계: 프롬프트만.** 필드를 설명하고, 예시 하나를 주고, 객체만 반환하라고 말합니다. 채팅 앱을 포함해 어디서나 쓸 수 있지만 아무것도 보장하지 않습니다. [프롬프트를 명확하게 쓰기](@guide:prompts)가 도움이 되며, [Prompt Builder](/ko/apps/prompt-builder/)에서 지시문 초안을 만들 수 있습니다.

**2단계: JSON 모드.** 일부 API는 스키마를 강제하지 않고 유효한 JSON을 만드는 모드를 제공합니다. [OpenAI 가이드](https://developers.openai.com/api/docs/guides/structured-outputs)는 이 선을 분명히 합니다. JSON 모드와 Structured Outputs 모두 유효한 JSON을 주지만 스키마를 따르는 것은 후자뿐이며, 가능하면 항상 Structured Outputs를 쓰라고 권합니다.

**3단계: 스키마 제약 출력.** 요청과 함께 JSON Schema를 보냅니다. 기본으로 선택해야 할 방식입니다.

## 제공업체별 명칭

아래 이름은 2026-12-05에 공식 페이지에서 확인한 것입니다. 바뀔 수 있으니 복사하기 전에 페이지를 여세요.

| 제공업체 | 스키마를 넣는 곳 | 알아 둘 점 |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, 타입 `json_schema` | 객체에는 `additionalProperties: false`가 필요. 원시 스키마에서는 숫자·문자열 길이 제한을 지원하지 않음 |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, 타입 `json_schema`, `strict: true` | 거절과 불완전한 답은 따로 처리해야 함 |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `mime_type: application/json`과 `schema`를 담은 `response_format` | JSON Schema의 일부만 지원. 일부 키워드는 강제되지 않음 |

각 업체는 JSON Schema의 **부분 집합**을 지원하며 그 범위가 서로 다릅니다. Claude API에서는 SDK 도우미가 지원하지 않는 제약을 전송 내용에서 제거하고도 원래 제약을 검증할 수 있습니다. 원시 스키마에서는 지원하지 않는 기능이 있으면 400 오류가 반환됩니다.

모델이 여러분에게 답하는 대신 함수를 호출해야 한다면 도구 호출(tool calling)을 쓰세요. [AI 에이전트](@guide:agents)와 [MCP](@guide:mcp) 구성에서 흔한 경우입니다.

## 모델이 채울 수 있는 스키마 설계하기

- 필드 이름은 뜻이 드러나게 지으세요. `d1`이 아니라 `delivery_date`입니다.
- 선택지가 정해진 값은 `enum`을 쓰세요. 모델이 억지로 거짓을 말하지 않도록 `other`나 `unknown` 값을 추가하세요.
- 입력에 없을 수 있는 정보는 `null`을 허용하세요.
- 중첩은 얕게 유지하세요. Gemini 페이지는 매우 크거나 깊이 중첩된 스키마가 거부될 수 있다고 경고합니다.
- 필드가 모호하면 `description` 설명을 추가하세요.

작업 규칙은 시스템 프롬프트에, 형태는 스키마에 두세요. 같은 필드에 대한 설명을 두 가지로 따로 관리하지 마세요.

## 검증하고 재시도하기 (실행 가능)

이 스크립트는 Python 3.9 이상만 있으면 됩니다. 네트워크도 키도 쓰지 않습니다. 가짜 모델이 고정된 답 세 개를 돌려줍니다. 하나는 잡담이 붙었고, 하나는 타입이 틀렸고, 하나는 코드 블록에 감쌌지만 올바릅니다.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

`check_json.py`로 저장하고 `python3 check_json.py`를 실행하세요. 2026-12-05에 저희가 실행한 출력은 다음과 같습니다.

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

이것은 어떤 모델이 아니라 검증기와 루프를 시험하는 것입니다. 실제로 쓰려면 lambda를 제공업체를 호출해 `(text, stop_reason)`을 반환하는 함수로 바꾸세요. 사유 문자열 `refusal`과 `max_tokens`는 Claude가 쓰는 값입니다. 다른 업체의 값은 여기에 대응시키세요.

답이 끊긴 경우 같은 한도로 재시도하면 또 실패할 가능성이 큽니다. `ask` 함수 안에서 출력 한도를 올리세요. 한도를 세는 방식은 [토큰이란 무엇인가](@guide:tokens)를 보세요.

## 스키마를 써도 남는 함정

**거절과 잘림.** [Anthropic 페이지](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)에 따르면 거절은 `stop_reason: "refusal"`과 함께 상태 200을 반환하며, 텍스트가 스키마에 맞지 않을 수 있습니다. `max_tokens`로 멈추면 불완전할 수 있습니다. OpenAI는 `refusal` 필드와 `incomplete` 상태를 설명합니다.

**enum 대소문자.** 같은 Claude 페이지는 `enum`과 `const` 문자열의 대소문자가 보장되지 않는다고 합니다. 이 경우에는 대소문자를 무시하고 비교한 뒤 표준 값으로 바꾸세요. 위 예제는 일부러 엄격하게 만들었습니다.

**Python은 관대합니다.** [json 모듈 문서](https://docs.python.org/3/library/json.html)에 따르면 `json.loads`는 `NaN`과 `Infinity`를 받아들이고, 중복 키는 마지막 값만 남깁니다. 스크립트의 두 훅은 둘 다 거부합니다. `1e999` 같은 거대한 리터럴은 여전히 무한대로 파싱되고, 400자리 정수는 받아들여지지만 float로 바꾸기에는 너무 큽니다. 그래서 `price`에 상한을 둡니다(값은 직접 정하세요).

**Python에서 `True`는 정수입니다.** `isinstance(True, int)`가 참이므로 스크립트는 `type(...) is int`를 씁니다.

**신뢰할 수 없는 입력.** 이메일에서 추출한 유효한 JSON에도 공격자의 값이 담길 수 있습니다. 자동으로 실행하기 전에 [프롬프트 인젝션 방어](@guide:prompt-injection)를 읽으세요.

## 이 조언이 맞지 않는 경우

사람이 답을 읽는다면 일반 텍스트가 대개 더 낫습니다. 출력이 긴 산문이라면 전부를 JSON 문자열 하나에 넣는 것은 이스케이프 위험만 늘고 얻는 것이 적습니다. 규칙이나 정규식으로 필드를 정확히 추출할 수 있다면 모델이 아예 필요 없을 수도 있습니다.

## 더 깊이

제약 디코딩(constrained decoding)은 출력이 스키마로 만든 문법에 맞도록 모델이 생성할 수 있는 토큰을 제한합니다. Anthropic은 미리 대비할 만한 결과를 문서화합니다. 스키마를 처음 사용할 때 컴파일 지연이 생기고, 컴파일된 문법은 마지막 사용 후 24시간 동안 캐시되며, 복잡한 스키마는 400 오류로 거부될 수 있습니다. 선택적 필드와 유니언 타입은 복잡도를 높입니다.

순서도 중요할 수 있습니다. Claude API에서는 필수 속성이 먼저, 선택 속성이 그다음에 출력됩니다. 파서가 키 순서에 의존하지 않게 하세요.

JSON 스키마 자체는 메시지와 별도로 캐시될 수 있으므로, 속성 이름이나 enum 값에 개인 정보나 비밀 데이터를 넣지 마세요.

마지막으로 내 데이터로 측정하세요. 실제 입력과 기대 출력을 담은 파일을 두고, 프롬프트·스키마·모델을 바꿀 때마다 실행해 두 숫자를 따로 세세요. 검증에 실패한 답과, 통과했지만 틀린 답입니다.

## 자주 묻는 질문 (FAQ)

### 구조화 출력이 정답을 보장하나요?

아니요. 형태만 제약합니다. Gemini 문서도 애플리케이션에서 항상 값을 검증하라고 권합니다.

### API 없이 채팅 앱에서 JSON을 받을 수 있나요?

필드 목록과 예시를 주고 요청할 수 있습니다. 결과는 검증되지 않은 것으로 여기고, 사용하기 전에 파서에 통과시키세요.

### 깨진 JSON을 코드가 자동으로 고쳐야 하나요?

신중해야 합니다. 바깥 코드 블록 하나를 제거하는 것은 위험이 낮습니다. 빠진 괄호를 추측해 넣으면 잘린 답이 완전해 보이는 잘못된 데이터가 될 수 있습니다. 대신 재시도하세요.

### 재시도는 몇 번까지 허용해야 하나요?

작은 고정 횟수를 정하세요. 예제는 세 번입니다. 계속 실패하면 입력을 기록해 사람에게 넘기세요. 스키마나 프롬프트를 손봐야 할 가능성이 큽니다.
