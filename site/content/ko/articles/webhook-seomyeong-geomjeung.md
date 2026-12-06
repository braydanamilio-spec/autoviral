---
id: webhook
title: 웹훅이란? 서명을 안전하게 검증하는 법
description: 웹훅은 어떤 일이 생기면 서비스가 내 URL을 호출하는 방식이에요. HMAC 서명, 원본 본문, 재전송과 중복 확인을 갖춘 안전한 파이썬 수신기를 만들어요.
order: 229
category: workflows
tags: 웹훅|HMAC|정보 보안
tagkeys: webhook|hmac|security
flow: 이벤트 발생>보내는 쪽이 본문에 서명>원본 바이트 검증>시간과 이벤트 ID 확인>대기열에 넣고 2xx 응답
glance: 먼저 검증=파싱이나 처리 전에|비교 방법=hmac.compare_digest|함께 처리=재전송 공격과 중복
anchors: 웹훅이란|웹훅 서명 검증|파이썬 웹훅 HMAC|웹훅 재전송 공격
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: 중급
value: GitHub가 공개한 테스트 벡터를 확인한 뒤 변조, 재전송, 중복, 잘못된 헤더, 키 교체 사례를 오프라인에서 시험하는, 검증된 표준 라이브러리 수신기.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

가게의 주문 시스템은 결제가 완료되는 순간을 알아야 해서, 결제 서비스에 내 서버의 URL을 알려 줘요. 그때부터는 그 URL을 알게 된 누구든 "결제됨"이라는 메시지를 보낼 수 있어요. 웹훅의 문제는 이 한 장면에 다 담겨 있어요.

**웹훅**은 어떤 일이 생겼을 때 서비스가 내 URL로 보내는 HTTP 요청이며, 보통 `POST`예요. 안전하게 받으려면, 보내는 쪽과 공유한 비밀 키로 **원본 요청 본문**의 HMAC을 계산하고, 서명 헤더와 상수 시간으로 비교하고, 오래됐거나 반복된 전달은 거절한 다음에야 처리해야 해요. 이 미니 프로젝트에서는 그 검사들을 만들고 직접 공격해 봐요.

## 웹훅과 폴링 중 무엇일까

일반적인 [API](@guide:what-is-api) 호출에서는 내 프로그램이 묻고 서비스가 답해요. 이 방식으로 새 이벤트를 알려면 계속 물어야 하는데, 이를 폴링이라고 해요. 웹훅은 방향을 거꾸로 돌려요.

| | API 폴링 | 웹훅 받기 |
| --- | --- | --- |
| 누가 시작하나 | 나 | 보내는 쪽 |
| 필요한 것 | 스케줄러 | 공개된 HTTPS 주소 |
| 주요 위험 | 헛된 호출, [속도 제한](@guide:rate-limit-429) | 위조, 중복, 누락된 전달 |
| 따라잡는 방법 | 다음 폴링 | 제공되는 경우 보내는 쪽의 재시도나 재전달 도구 |

노코드 도구에서 웹훅은 워크플로를 시작하는 트리거인 경우가 많아요. 그런 경우라면 AI 자동화 기초와 첫 자동화 플래너부터 시작하고, 사용하는 도구가 어떤 서명 검사를 하는지 확인하세요.

## 서명은 어떻게 작동하나

나와 보내는 쪽은 비밀 키를 공유해요. 보내는 쪽은 그 비밀 키로 본문을 SHA-256 HMAC에 통과시키고 결과를 헤더에 담아요. 나는 같은 계산을 반복해요. 일치하면 보낸 쪽이 비밀 키를 알고 있고, 서명된 바이트가 바뀌지 않았다는 뜻이에요. 내용을 숨겨 주지는 않아요. 그 일은 HTTPS가 해요.

제공업체마다 방식이 다르니, 정확한 방법은 해당 업체 페이지에서 그대로 옮기세요.

| 제공업체 | 헤더 | 서명 대상 |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, 값은 `sha256=`로 시작 | 페이로드 |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, `t=`와 `v1=` 항목 포함 | 타임스탬프, 점, 원본 본문 순 |

업체가 공식 라이브러리를 제공하면 그것을 우선하세요. Stripe는 수동 검사보다 자체 라이브러리를 권장해요. 그래도 검사를 한 번 직접 작성해 보는 것이 무엇이 잘못될 수 있는지 이해하는 가장 빠른 길이에요.

## 프로젝트: 무엇을 만드나

데모는 Stripe의 아이디어를 닮은 자체 헤더 `t=<seconds>,v1=<hex>`를 써요. 어느 업체에도 그대로 끼워 쓸 수 있는 검증기는 **아니에요**. 순서는 다음과 같아요.

1. 비밀 키가 없거나 본문이 너무 크면 거절한다.
2. 헤더를 엄격하게 파싱한다. 타임스탬프 하나, 서명 하나 이상.
3. 받은 그대로의 바이트로 HMAC을 계산한다.
4. `hmac.compare_digest`로 비교한다.
5. 타임스탬프가 5분 이내인지 확인한다.
6. 이제야 JSON을 파싱하고 이벤트 ID를 읽는다.
7. 새 이벤트는 한 번만 대기열에 넣고 빠르게 응답한다.

## 코드 (실행 가능)

파이썬 3.9 이상, 표준 라이브러리만 쓰고 네트워크는 필요 없어요. 시계는 숫자로 넘기므로 실행할 때마다 똑같이 동작해요. 첫 번째 검사는 GitHub가 공개한 테스트 비밀 키, 페이로드, 서명을 재현해요.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

`hook.py`로 저장하고 `python3 hook.py`를 실행하세요. 2026-12-05에 실행한 출력이에요.

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## 결과 읽기

**본문이 바뀜.** 금액을 바꾸면 서명이 깨져요.

**다시 직렬화한 JSON.** 데이터는 같지만 공백이 달라서 바이트가 달라요. 웹 프레임워크에서 특히 조심해야 할 실수예요. 프레임워크가 본문을 대신 파싱해 주면, 결국 내가 다시 쓴 버전에 서명을 계산하게 돼요. Stripe 페이지는 원본 본문이 필요하다고 분명히 말해요. 먼저 바이트를 읽고, 검증한 다음, 파싱하세요.

**ASCII가 아닌 서명.** [hmac 문서](https://docs.python.org/3/library/hmac.html)에 따르면 `compare_digest`는 ASCII일 때만 문자열을 받아요. 양쪽을 바이트로 인코딩하면 이상한 헤더는 오류를 일으키지 않고 거절돼요. 타이밍 정보가 샐 수 있으니 `==`는 쓰지 마세요.

**이전 키와 새 키.** 헤더에는 서명이 여러 개 있을 수 있고, 하나만 일치해도 충분해요. Stripe는 비밀 키 교체 중에 이런 일이 있다고 설명해요.

**같은 전달이 다시 옴.** 200을 반환하지만 대기열에는 아무것도 넣지 않아요. 중복 자체는 공격이 아니며, 오류로 응답하면 재시도만 더 부를 수 있어요.

## 재전송 공격과 중복

유효한 서명이 붙은 메시지를 누가 가로채면, 제한을 두지 않는 한 계속 유효해요. 두 가지 방법이 도움이 돼요. **서명된 타임스탬프**가 있으면 오래된 메시지를 거절할 수 있어요. Stripe 라이브러리는 기본 허용 오차가 5분이고, 재시도에는 새 타임스탬프가 붙어요. **처리한 ID 기록**은 같은 이벤트가 두 번 작동하는 것을 막아요.

GitHub 방식은 타임스탬프 없이 페이로드에 서명해요. 이 회사의 [모범 사례](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks)는 재전달해도 그대로인 `X-GitHub-Delivery` 헤더를 가리켜요. 여기서부터는 우리의 추론이에요. 서명은 그 헤더가 아니라 페이로드를 다루므로, 헤더는 중복 대비 보조 수단으로 보고, 동작 자체도 반복해도 안전하게 만드세요. 예를 들어 주문이 이미 결제됨으로 표시됐는지 확인하는 식이에요.

## 실제 서버에 올리기

`receive`는 위의 데모 헤더만 이해해요. GitHub, Stripe 등 실제 발신자에게는 `verify`를 해당 업체의 방식이나 공식 라이브러리로 바꾸세요. 그러지 않으면 진짜 전달이 모두 거절돼요. 헤더 문자열, 손대지 않은 본문 바이트, 그리고 `int(time.time())`로 얻은 현재 시각을 넘겨요. 그런 다음:

- HTTPS로만 서비스하고, 보내는 쪽의 인증서 검사는 켜 두세요.
- 비밀 키는 코드가 아니라 환경 변수나 비밀 저장소에서 읽으세요. [키 안전하게 보관하기](@guide:api-key-safety)를 보세요.
- 본문 크기는 전부 메모리에 올린 뒤가 아니라 읽는 동안 제한하세요.
- 메모리의 집합과 목록은 데이터베이스와 진짜 대기열로 바꾸세요. ID에 고유 제약을 걸고, "ID 기록"과 "대기열 넣기"가 함께 성공하거나 함께 실패하게 만드세요.
- 빠르게 응답하세요. GitHub는 10초 안에 2xx 응답을 기대하고, Stripe는 느린 작업 전에 응답하라고 해요.
- 공개 수신기를 `http.server`로 만들지 마세요. [문서](https://docs.python.org/3/library/http.server.html)에 운영 환경에는 권장하지 않는다고 나와 있어요.
- 거절은 이유와 함께 기록하되, 비밀 키나 페이로드 전체는 남기지 마세요.

어떤 프레임워크는 사이트 간 요청 위조(CSRF) 방어로 외부의 `POST` 요청을 막아요. Stripe는 웹훅 경로를 예외로 해야 할 수 있다고 안내해요. 그 경로에만, 그리고 서명 검사가 갖춰진 상태에서만 하세요.

## 유효한 서명이 증명하지 않는 것

내용이 무해해지는 것은 아니에요. 진짜 이벤트 안의 고객 메모도 여전히 낯선 사람이 쓴 글이에요. 그것을 모델에 넘긴다면 [프롬프트 인젝션](@guide:prompt-injection)을 읽고, 위험한 동작은 사람의 확인 뒤에 두세요. [안전한 AI 사용 체크리스트](@res:safety)는 두 번째 점검에 유용해요. 데이터가 개인정보라면 얼마나 보관할지 정하고 개인정보 처리 안내에 밝히세요.

이 가이드에서 오류를 발견하면 [알려 주세요](@page:contact).

## 더 깊이 알아보기

**순서는 보장되지 않아요.** Stripe는 이벤트가 생성된 순서대로 도착하지 않을 수 있다고 해요. 늦게 온 "생성됨" 이벤트가 더 새로운 "결제됨" 상태를 덮어쓰지 않게 하세요. 확실하지 않으면 API에서 현재 객체를 가져오세요.

**전달 누락은 생겨요.** 재시도 동작은 제각각이에요. Stripe는 라이브 모드에서 최대 3일 동안 지수 백오프로 자동 재시도한다고 문서에 밝혀요. GitHub 페이지는 장애 후에 놓친 웹훅을 재전달하라고 안내해요. 업체 페이지를 읽기 전에는 재시도를 한다고 가정하지 마세요. 내 기록과 업체 기록을 비교하는 주기적인 대조 작업은 합리적인 안전장치예요.

**왜 단순 해시가 아니라 HMAC인가요?** 본문의 해시는 누구나 만들 수 있어요. 일치하는 HMAC은 비밀 키를 가진 쪽만 만들 수 있어요. 이는 나도 만들 수 있다는 뜻이므로, 두 당사자 사이의 출처는 증명하지만 외부인에게 증명하지는 못해요.

→ [AI가 작성한 코드, 믿기 전에 리뷰하는 법](@guide:review-ai-code)

## 자주 묻는 질문 (FAQ)

### URL에 비밀 토큰을 넣으면 충분한가요?

더 약한 방법이에요. URL은 로그나 스크린샷에 남기 쉽고, 토큰은 본문이 바뀌었는지 전혀 알려 주지 않아요. 보내는 쪽이 서명을 제공하면 서명을 쓰세요.

### 업체가 웹훅에 서명하지 않으면 어떻게 하나요?

호출은 단서로만 취급하세요. 처리하기 전에 내 인증 정보로 업체 API에서 진짜 객체를 가져오고, 업체 문서가 안내하는 다른 방법으로 접근을 제한하세요.

### 비밀 키가 맞는데 왜 검증이 실패하나요?

원본 바이트에 서명을 계산하는지, 바로 이 엔드포인트와 모드의 비밀 키를 쓰는지, 업체 설명대로 타임스탬프나 접두어를 포함하는지, 16진수끼리 비교하는지 확인하세요.

### 공개 URL 없이 시험할 수 있나요?

네. 위 스크립트는 URL이 필요 없어요. 실제 이벤트의 경우 일부 업체는 Stripe CLI 같은 전달 도구를 제공하고, 터널링 서비스로 로컬 포트를 임시 시험용으로 열 수도 있어요.
