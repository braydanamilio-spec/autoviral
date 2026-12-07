---
id: what-is-api
title: API란? AI 도구 사용자를 위한 쉬운 설명
description: API는 한 프로그램이 다른 프로그램에 무언가를 요청하게 해 줘요. 요청, 키, 상태 코드, 비용을 직접 실행하는 오프라인 파이썬 데모로 확인해 보세요.
order: 228
category: basics
tags: API|HTTP|AI 도구
tagkeys: api|http|ai-tools
flow: 내 프로그램>키를 담은 요청>서버가 확인>상태가 담긴 응답>코드가 읽기
glance: API=프로그램 사이의 계약|요청=메서드, 주소, 헤더, 본문|키=비밀번호처럼 다루기
anchors: API란|초보자를 위한 API 설명|AI API 키|API 작동 방식
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: 초급
value: AI 도구 사용자가 마주하는 선택(채팅 앱이냐 API냐, 키, 과금)을 통해 API를 설명하고, 아홉 가지 실패 사례를 담은 오프라인 요청·응답 데모를 제공해요.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

이미 잘 되는 채팅 계정이 있는데 왜 어떤 도구는 "API 키"를 붙여 넣으라고 할까요? 둘은 서로 다른 문이기 때문이에요. **API**(애플리케이션 프로그래밍 인터페이스)는 소프트웨어용 문이에요. 한 프로그램이 다른 프로그램에 무언가를 요청하고 예측 가능한 답을 받을 수 있게 해 주는 규칙 모음이죠. 채팅창은 사람용 문이고요. 키는 소프트웨어용 문을 두드리는 계정이 누구인지 서비스에 알려 줘요.

실제로 AI API를 쓴다는 것은, 내 프로그램이 웹으로 **요청**을 보내면 서비스가 키를 확인하고 작업을 한 뒤 상태 코드와 데이터를 담은 **응답**을 돌려보낸다는 뜻이에요. 이 가이드의 나머지는 이 문장을 하나씩 뜯어 봐요.

## 전문 용어 없이 보는 개념

[MDN 용어집](https://developer.mozilla.org/en-US/docs/Glossary/API)은 API를, 사람이 화면을 사용하는 것과 달리 다른 소프트웨어가 상호작용할 수 있게 해 주는 프로그램 안의 기능과 규칙이라고 설명해요. 간단한 계약이라고도 부르고요.

쓸모 있는 단어는 "계약"이에요. 제공자는 무엇을 어떤 형식으로 요청할 수 있고 무엇이 돌아오는지 밝혀요. 내부에서 일이 어떻게 처리되는지 알 필요는 없어요. 양쪽이 계약을 지키는 한 제공자는 내부를 바꿀 수 있고 내 프로그램은 계속 작동해요.

이 용어는 웹 서비스보다 범위가 넓어요. 브라우저는 카메라나 위치를 위한 API를 제공해요. AI 도구가 "API"라고 할 때는 보통 **웹 API**를 말해요. 브라우저가 페이지를 불러올 때 쓰는 것과 같은 프로토콜인 HTTP로 메시지를 보내 계약을 이용하는 방식이에요.

## 채팅 앱일까, API일까?

| 질문 | 채팅 앱 | API |
| --- | --- | --- |
| 누가 조작하나 | 내가 직접 입력 | 내 프로그램, 또는 나를 대신하는 도구 |
| 무엇을 보내나 | 메시지 | 구조화된 데이터, 보통 JSON |
| 무엇이 돌아오나 | 화면의 글 | 코드가 읽을 수 있는 데이터 |
| 무엇으로 나를 식별하나 | 로그인 | 키 또는 액세스 토큰 |
| 알맞은 용도 | 생각 정리, 초안, 일회성 질문 | 같은 작업 반복, 시스템 연결 |

채팅 구독에 API 사용이 포함된다고 가정하지 마세요. Claude의 경우 [Anthropic 도움말 문서](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console)는 유료 요금제와 Console이 별개의 제품이고 API는 따로 청구된다고 설명해요. 일부 요금제에는 월간 API 크레딧이 포함된다는 내용도 있어요. 다른 제공자는 각자의 조건을 정하니, 무언가를 연결하기 전에 요금 페이지를 읽어 보세요.

## 요청 안에는 무엇이 있을까

[MDN의 HTTP 개요](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)에 구성 요소가 나와 있어요. 일상적인 말로 하면 이래요.

- **메서드:** 동작의 종류예요. `GET`은 보통 무언가를 읽고, `POST`는 처리할 데이터를 보내요.
- **주소(URL):** 어떤 서비스의 어떤 기능인지 나타내요. 각 기능의 주소를 흔히 엔드포인트라고 불러요.
- **헤더:** 봉투에 붙은 라벨 같은 것으로, 누구인지, 내용이 어떤 형식인지 등을 담아요.
- **본문:** 내용 그 자체예요. 예를 들면 JSON으로 작성한 내 글과 설정이에요.

계약의 실제 예를 볼게요. [Claude API 개요](https://platform.claude.com/docs/en/api/overview)는 기본 주소 `api.anthropic.com`을 알려 주고, 메시지를 보내는 `POST /v1/messages`를 제시하며, 직접 HTTP 요청에 필요한 헤더로 인증 정보, `anthropic-version`, `content-type` 등을 명시해요. 공식 클라이언트 라이브러리(SDK)는 이 대부분을 대신 넣어 줘요.

JSON은 `{"text": "hello"}`처럼 이름 붙은 필드가 있는 텍스트일 뿐이에요. 모델의 답변 자체가 정해진 형태를 따르게 하고 싶다면 별개의 주제예요. [LLM에서 안정적으로 JSON 받는 방법](@guide:structured-output)을 보세요.

## 무엇이 돌아올까

응답에는 **상태 코드**, 헤더, 그리고 보통 본문이 담겨요. 코드부터 읽으세요. 아래 의미는 [MDN의 상태 코드 참고 문서](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)를 따라요.

| 코드 | 의미 | 먼저 할 일 |
| --- | --- | --- |
| 200 | 요청이 성공함 | 본문 읽기 |
| 400 | 형식이 잘못된 요청은 서버가 처리하지 않음 | 본문과 필드 확인 |
| 401 | 인증되지 않음 | 키가 있고 올바른지 확인 |
| 403 | 누구인지는 알지만 허용되지 않음 | 계정 권한 확인 |
| 404 | 리소스를 찾을 수 없음 | 주소 확인 |
| 429 | 일정 시간에 요청이 너무 많음 | 속도 늦추기, [429 오류 처리](@guide:rate-limit-429) 참고 |
| 500 | 서버에 예상치 못한 문제 발생 | 기다렸다가 제한된 횟수만 재시도 |

200은 주고받기가 성공했다는 뜻이에요. AI의 답이 사실이라는 뜻은 아니에요. 모델은 [없는 내용을 지어낼 수 있으니](@guide:hallucination) 중요한 주장은 확인하세요.

## 오프라인으로 해 보기 (실행 가능)

이 스크립트에는 Python 3.9 이상만 있으면 되고, 네트워크도 진짜 키도 필요 없어요. 실제 요청 객체를 만들지만 절대 보내지는 않아요. `fake_server`라는 함수가 상대편 역할을 하며 첫 문장을 돌려주는 것으로 "요약"해요. AI는 전혀 쓰지 않아요. 계약을 눈으로 보는 것이 목적이에요.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

`try_api.py`로 저장하고 `python3 try_api.py`를 실행하세요. 2026-12-05에 실행한 결과예요.

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

한 번에 하나씩 바꾸고, 실행하기 전에 코드를 예상해 보세요. 어떤 사례가 설명과 다르게 동작하면 assert 문이 스크립트를 멈춰요. 확인 순서도 눈여겨보세요. 주소, 메서드, 키, 크기, 그다음 내용이에요. 실제 서비스는 저마다 순서와 코드를 정하니 해당 문서를 따르세요.

## 키, 비용, 제한

API 키는 돈을 쓸 수 있는 비밀번호와 같아요. 스크린샷, 공유 문서, 프런트엔드 코드, Git에 들어가지 않게 하세요. [API 키 안전하게 보관하는 법](@guide:api-key-safety) 가이드에서 어디에 두고 유출 뒤에는 무엇을 할지 다뤄요.

AI API는 흔히 처리한 텍스트 양을 [토큰](@guide:tokens)으로 세어 과금해요. [토큰 치트시트](@res:tokens)가 추정에 도움이 돼요. 제공자는 호출 속도를 제한하고, 일부는 지출 금액도 제한해요. 위에 링크한 Claude 개요에는 두 종류의 제한이 모두 언급돼요.

요청에 넣은 것은 무엇이든 내 컴퓨터를 벗어나요. 고객 데이터나 개인 데이터를 보내기 전에 제공자의 데이터 조건을 읽고 [AI 안전 사용 체크리스트](@res:safety)를 확인하세요.

## 코드를 쓰지 않아도 API를 만나는 곳

자동화 도구는 API로 앱을 연결하고 요청을 입력 양식 뒤에 숨겨요. 그런 도구가 키를 요구하면, 그 도구는 내 계정으로 서비스를 호출해요. [초보자용 AI 자동화 가이드](@guide:automation)는 단계들이 어떻게 이어지는지 보여 줘요.

AI 모델이 내 프로그램에 함수를 실행해 달라고 요청할 수도 있고, 그 함수가 다시 API를 호출할 수 있어요. 이것이 [함수 호출(function calling)](@guide:function-calling)이에요. 그리고 [MCP](@guide:mcp)는 AI 애플리케이션을 도구와 데이터에 연결하는 공통 프로토콜이라, 연결마다 처음부터 새로 만들 필요가 없어요.

반대 방향도 있어요. API에서는 내 프로그램이 요청해요. [웹훅](@guide:webhook)에서는 어떤 일이 생기면 상대 서비스가 나를 호출해요.

## API가 필요 없는 경우

한 달에 몇 번 하는 작업이고 모든 답을 직접 읽는다면 보통 채팅 앱으로 충분해요. API를 쓰면 지켜야 할 키, 살펴야 할 청구서, 처리해야 할 오류가 늘어나요. 같은 형태의 입력이 계속 들어오거나 결과가 곧바로 다른 시스템으로 가야 할 때부터 효과가 나타나요.

## 더 깊이 알아보기

Anthropic이 자사 API를 설명하듯, 많은 웹 API가 REST 또는 RESTful이라고 소개돼요. 대략 말하면 리소스마다 주소가 있고 HTTP 메서드로 다룬다는 뜻이에요. 설계 스타일일 뿐이지 두 API가 비슷하게 생겼다는 보장은 아니에요.

코드가 사람 없이 돌아가기 시작하면 세 가지가 중요해져요. **타임아웃:** 얼마나 기다릴지 정하세요. **재시도:** 읽기를 반복하는 것은 보통 문제없지만, `POST`를 반복하면 작업이 두 번 실행되고 두 번 청구될 수 있어요. 반복 요청을 표시하는 방법을 제공자가 문서로 안내하는지 확인하세요. **버전:** `anthropic-version` 헤더처럼 버전을 지정하라고 요구하는 API가 있어요. 모르는 사이에 동작이 바뀌지 않게 하기 위해서예요.

큰 결과는 흔히 페이지로 나뉘어요. Claude 개요에는 한 페이지와 다음 페이지용 커서를 돌려주는 목록 엔드포인트가 설명돼 있어요. 보고서에 행이 빠진 것 같다면 데이터를 의심하기 전에 페이지 처리를 살펴보세요.

## 자주 묻는 질문 (FAQ)

### API는 웹사이트와 같은 건가요?

아니요. 웹사이트는 사람이 읽을 페이지를 돌려줘요. 웹 API는 프로그램이 쓸 데이터를 돌려줘요. 한 회사가 둘 다, 각각 다른 규칙으로 제공하는 경우가 많아요.

### API를 쓰려면 코딩을 알아야 하나요?

항상 그렇지는 않아요. 많은 도구는 키만 붙여 넣으면 돼요. 그래도 상태 코드를 읽을 줄 알고 어떤 데이터를 보내는지 알면 문제가 생겼을 때 도움이 돼요.

### API 키를 동료와 공유해도 안전한가요?

안 하는 편이 좋아요. 제공자가 지원한다면 사람이나 도구마다 키를 따로 주세요. 그러면 다른 곳에 영향 없이 하나만 폐기할 수 있어요.

### 어제는 되던 요청이 오늘은 왜 실패하나요?

상태 코드와 오류 메시지부터 읽으세요. 흔히 살펴볼 곳은 만료되거나 폐기된 키, 속도 또는 지출 한도, 바뀐 주소나 모델 이름, 제공자 쪽 문제예요.
