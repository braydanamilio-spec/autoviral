---
id: rate-limit-429
title: API 429 속도 제한: 파이썬 백오프 재시도
description: Retry-After가 있으면 기다리고, 없으면 무작위 지터를 둔 백오프를 하고, 할당량 오류에서는 멈추세요. 표준 라이브러리만으로 만들어 테스트한 LLM API용 재시도 함수예요.
order: 209
category: agents-tools
tags: 속도 제한|HTTP 429|재시도
tagkeys: rate-limit|http-429|retry
flow: 상태와 본문 읽기>재시도할 수 있나>Retry-After 사용>없으면 지터 백오프>예산에서 중단
glance: 첫 번째 선택=Retry-After 따르기|대안=지터를 둔 지수 백오프|재시도 금지=지출·할당량 오류
anchors: 429 속도 제한|429 Too Many Requests API|지수 백오프 파이썬|LLM API 재시도 백오프
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: 중급
value: Retry-After 파싱, 지터, 시간 예산, 지출 한도 감지를 갖춘 테스트한 재시도 함수와 429의 종류를 구분하는 표.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

API에서 `429 Too Many Requests`를 받았나요? **기다린 다음, 제한된 횟수만 재시도하세요.** 응답에 `Retry-After` 헤더가 있으면 최소 그 시간만큼 기다리세요. 없으면 실패할 때마다 기본 지연을 두 배로 늘리고, 무작위성을 더하고, 상한을 두세요. 하지만 먼저 오류 본문을 읽으세요. 어떤 429는 지출 한도나 할당량 한도를 뜻하며, 아무리 재시도해도 해결되지 않아요.

## 이 상태 코드가 실제로 말하는 것

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4)는 429를 사용자가 정해진 시간에 너무 많은 요청을 보낸 것으로 정의해요. 응답에는 `Retry-After`가 포함될 수 있어요. 표준은 서버가 요청을 어떻게 세고 나를 어떻게 식별하는지 말하지 않으니까, API마다 자체 규칙이 있어요.

언어 모델 API에서 "너무 많음"은 요청 수가 아닌 경우가 많아요. [Claude API](https://platform.claude.com/docs/en/api/rate-limits)는 분당 요청 수, 입력 토큰, 출력 토큰을 측정해요. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits)는 분당·일당 요청 수와 토큰 등을 나열해요. [Gemini](https://aistudio.google.com/docs/rate-limits)는 보통 분당 요청 수, 분당 입력 토큰, 일당 요청 수를 측정하며 API 키별이 아니라 프로젝트별로 적용해요. 어느 한도든 먼저 닿는 쪽이 요청을 멈춰요.

그래서 아주 긴 요청 열 개는 제한되는데 짧은 요청 백 개는 통과할 수 있어요. 단위는 [토큰이란](@guide:tokens)에서 설명하고, [AI 토큰 계산기](/ko/apps/ai-token-counter/)로 프롬프트 크기를 추정할 수 있어요.

## 재시도하기 전에 결정하기

아래 목록을 순서대로 확인하고 처음 맞는 항목에서 멈추세요.

1. **본문에 지출, 할당량, 결제 한도가 적혀 있나요?** 멈추고 사람에게 알리세요.
2. **응답에 `Retry-After`가 있나요?** 최소 그만큼 기다리세요.
3. **일시적 오류(429, 500, 502, 503, 504 또는 Claude의 529)인가요?** 지터를 둔 백오프를 하세요.
4. **400, 401, 403처럼 그 밖의 것인가요?** 요청이나 키를 고치세요. 재시도는 같은 실수를 반복해요.
5. **시도 횟수나 시간이 다 됐나요?** 깔끔하게 포기하고 작업을 나중을 위해 보관하세요.

| 보이는 것 | 의미 | 조치 |
| --- | --- | --- |
| `Retry-After`가 있는 429 | 일시적 속도 제한 | 기다린 뒤 재시도 |
| Claude `enforced_spend_limit_reached` | 월간 등급 지출 상한 | 중단. `retry-after`는 오지 않음 |
| OpenAI `insufficient_quota` 또는 `billing_hard_limit_reached` | 할당량 또는 결제 | 사람이 조치해야 함 |
| Claude `ramp_limit_exceeded` | 사용량이 너무 가파르게 증가 | 기다린 뒤 점진적으로 늘리기 |
| OpenAI `slow_down` | 요청 속도가 너무 빨리 증가 | 트래픽을 줄이고 천천히 올리기 |
| Claude 529 `overloaded_error` | 서비스 과부하 | 백오프. 내 할당량 문제가 아님 |

이 이름들은 2026-12-05에 공식 페이지에서 읽은 그대로예요. Claude의 지출 상한과 일반 속도 제한은 오류 유형 `rate_limit_error`를 함께 쓴다는 점에 주의하세요. Messages API에서는 `error.details.error_code`로 구분해요.

## 직접 실행할 수 있는 재시도 함수

표준 라이브러리만 써요. 테스트 대역은 실제 `urllib.error.HTTPError` 객체를 일으키고 시간은 가짜로 만들어, 오프라인에서 즉시 실행돼요.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

`retry429.py`로 저장하고 `python3 retry429.py`를 실행하세요. 2026-12-05 실행에서는 다음이 출력됐어요.

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

테스트에서는 무작위 함수가 항상 상한값을 반환하므로 숫자가 반복돼요. 실제 사용에서는 대기 시간이 매번 달라요.

실제 API를 호출하려면 `send`를 `timeout`을 지정해 `urllib.request.urlopen`을 한 번 호출하고 파싱한 본문을 반환하는 함수로 만드세요. 파이썬은 `code`와 `headers`가 있는 [`HTTPError`](https://docs.python.org/3/library/urllib.error.html)를 일으키고, 함수는 이것을 읽어요. 네트워크 장애와 시간 초과는 이 예제가 잡지 않는 다른 예외를 일으켜요. 반복해도 안전한지는 직접 판단하세요.

## 각 줄이 있는 이유

- **`Retry-After`는 두 가지 형식이에요.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)은 초 단위 숫자나 HTTP 날짜를 허용해요. 파서는 둘 다 처리하고 잘못된 값은 무시해요.
- **서버의 힌트가 내 공식보다 우선해요.** 예제는 알려 준 시간에 약간의 지터를 더해 기다리며, 그보다 적게 기다리지 않아요.
- **지터는 클라이언트를 흩어 놓아요.** 여러 워커가 함께 실패하고 모두 정확히 2초를 자면 다시 함께 부딪혀요.
- **한도는 하나가 아니라 둘이에요.** 최대 시도 횟수와 전체 시간 예산이에요. 서버가 한 시간을 요청해도 웹 요청이 한 시간 매달려 있으면 안 돼요.
- **마지막 오류는 다시 일으켜요.** 호출하는 쪽은 모호한 "실패" 대신 실제 상태를 볼 수 있어요. 그때쯤 본문은 이미 읽혔으니, 로그로 남기려면 `error_codes` 안에서 저장하세요.

## 루프를 추가하기 전에 SDK 확인하기

많은 SDK가 이미 재시도해요. Anthropic은 자사 SDK가 기본으로 두 번 재시도하며, 연결 오류, 시간 초과, 408, 409, 429, 500 이상을 대상으로 하고 `retry-after`와 `x-should-retry`를 따른다고 문서에 밝혀요. 이것을 직접 만든 5회 루프로 감싸면 논리적 요청 하나가 열다섯 번이 될 수 있어요. OpenAI 가이드도 일반적인 표현으로 같은 말을 해요. SDK 재시도를 끄거나 한도에 포함해 세세요.

재시도는 계층을 넘어서도 쌓여요. SDK를 재시도하는 워커를 작업 큐가 다시 재시도하면 셋이 곱해져요. 재시도를 담당할 계층 하나를 정하세요.

## 한도에 부딪히지 않게 하기

백오프는 복구 수단이지 용량 계획이 아니에요.

- **요청 간격을 조절하세요.** Claude 페이지는 분당 한도가 더 짧은 간격으로 적용될 수 있어 몰아서 보내면 실패할 수 있다고 해요. 작업을 나눠 퍼뜨리세요.
- **동시 실행을 제한하세요.** 작고 고정된 수의 워커를 쓰고 대기 상태를 함께 공유하세요.
- **남은 용량 헤더를 읽으세요.** Claude는 `anthropic-ratelimit-*`, OpenAI는 `x-ratelimit-*` 헤더를 보내요. 0이 되기 전에 속도를 줄이세요.
- **토큰을 덜 보내세요.** 기록과 쓰지 않는 문서를 잘라 내세요. Claude API에서는 기본 한도의 경우 캐시에서 읽은 토큰이 입력 토큰 한도에 포함되지 않아요. [프롬프트 캐싱](@guide:caching)과 [캐싱 체크리스트](@res:caching)를 참고하세요.
- **대량 작업은 실시간 경로에서 빼세요.** Batch API는 자체 한도가 있어요.
- 트래픽이 실제로 있고 고르게 흐를 때 **한도 상향을 요청하세요.**

실패한 요청이 공짜 용량이 아니라는 점을 기억하세요. OpenAI는 실패한 요청도 분당 한도에 포함된다고 밝혀요. 엔드포인트를 두드릴수록 상황이 나빠져요.

## 재시도와 부작용

읽기를 반복하는 것은 해가 없어요. 행동을 반복하는 것은 그렇지 않을 수 있어요. RFC 9110은 PUT, DELETE, 안전한 메서드를 멱등으로 나열하며, POST는 포함되지 않아요. 429는 보통 요청이 거부됐다는 뜻이지만, 시간 초과는 작업이 실행됐는지 알 수 없게 만들어요.

이것은 에이전트 루프에서 중요해요. [도구를 쓰는 에이전트](@guide:function-calling)가 이미 이메일을 보냈는데 다음 모델 요청이 429를 반환하면 모델 요청만 재시도하세요. 루프 전체를 다시 시작해 이메일을 또 보내지 마세요. 대상 서비스가 지원하면 멱등 키를 사용해 완료한 일을 기록하세요.

## 이 조언이 맞지 않는 경우

사람이 화면 앞에서 기다린다면 긴 대기는 나쁜 서비스예요. 서비스가 바쁘다고 보여 주고 재시도를 제안하세요. 예를 들어 [첫 자동화 워크플로](@guide:automation)처럼 무인으로 작업을 돌린다면, 실패한 항목을 큐에 넣고 계속 실패하면 누군가에게 알리세요.

## 더 깊이 알아보기

Claude 문서는 API가 **토큰 버킷**을 사용한다고 해요. 용량이 정해진 시점에 초기화되는 것이 아니라 최대치까지 계속 채워져요. 채움 방식은 꾸준한 트래픽에 유리하고 몰아치기에는 불리해요.

Claude는 **램프 제한**도 설명해요. 사용량이 급증하면 분당 한도 아래에서도 429가 반환될 수 있어요. 성공하는 수준을 유지한 뒤 단계적으로 올리라고 권해요.

출력 토큰에 대해 같은 페이지는 `max_tokens`는 Claude 출력 한도에 포함되지 않고 실제로 생성된 토큰만 포함된다고 해요. 다른 공급사도 같은 방식으로 계산한다고 가정하지 마세요.

마지막으로 모든 429를 시간, 모델, 오류 코드, 선택한 대기 시간, 있다면 요청 ID와 함께 기록하세요. 시간당 건수를 세세요. 드문 한 번은 정상이지만 꾸준히 이어진다면 설계에 필요한 것은 더 많은 재시도가 아니라 속도 조절이에요. [AI 에이전트 비용](@guide:agent-cost)에서 보듯 긴 에이전트 실행은 기록이 늘어나 이런 일이 더 잘 생겨요.

## 자주 묻는 질문 (FAQ)

### 429 이후에는 얼마나 기다려야 하나요?

`Retry-After`가 있으면 사용하세요. 없으면 1초 정도에서 시작해 매번 두 배로 늘리고, 무작위 지터를 더하고, 한 번의 대기와 전체 시간 모두에 상한을 두세요. 예제의 숫자는 예시일 뿐 공급사 규칙이 아니에요.

### 요청을 조금만 보내는데 왜 429가 나오나요?

토큰 한도나 일일 한도, 짧은 순간의 폭주 한도, 램프 제한, 지출 또는 할당량 한도에 닿았을 수 있어요. 보통 오류 본문과 헤더가 어느 것인지 알려 줘요.

### API 키를 하나 더 만들면 도움이 되나요?

한도가 조직이나 프로젝트에 적용되는 곳에서는 아니에요. Claude는 조직 수준, Gemini는 프로젝트별, OpenAI는 조직과 프로젝트별로 설정해요.

### 영원히 재시도해야 하나요?

아니요. 시도 횟수와 전체 시간을 제한하고, 작업을 저장한 뒤 실패를 보고하세요.

### 429는 503이나 529와 같은 건가요?

아니요. 429는 내 사용량에 관한 거예요. 503과 Claude의 529는 서비스가 일시적으로 처리할 수 없거나 과부하라는 뜻이에요. 둘 다 백오프로 재시도할 수 있어요.
