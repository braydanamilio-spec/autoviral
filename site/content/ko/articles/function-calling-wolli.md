---
id: function-calling
title: Function Calling(도구 사용) 파이썬으로 이해하기
description: 모델은 함수를 실행하지 않아요. 요청하면 여러분의 코드가 실행하고 결과를 돌려줘요. 안전 검사를 갖춘 실행 가능한 표준 라이브러리 도구 루프.
order: 208
category: agents-tools
tags: function calling|도구 사용|AI 에이전트
tagkeys: function-calling|tool-use|ai-agent
flow: 도구 설명하기>모델이 호출 요청>요청 검사>코드 실행>결과 반환
glance: 코드를 실행하는 쪽=여러분의 애플리케이션|호출과 결과의 연결=호출 ID|필수=검사와 턴 제한
anchors: function calling 이란|LLM 도구 사용|function calling 작동 원리|AI 함수 호출
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: 중급
value: 병렬 호출, 알 수 없는 도구, 조회 실패, 거부된 쓰기 작업을 처리하는 테스트한 오프라인 도구 루프와 세 API의 필드 이름 대응표.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

도구 사용(tool use)이라고도 하는 function calling은 언어 모델이 여러분의 프로그램에 함수 실행을 **요청**할 수 있게 해요. 모델이 직접 실행하게 해 주는 것은 아니에요. 여러분이 함수를 설명하면 모델은 이름과 인수로 답하고, 실행할지는 여러분의 코드가 결정하며, 모델이 답을 마무리할 수 있도록 결과를 다시 보내요.

이 차이가 중요해요. 모델은 제안하고, 애플리케이션이 행동하며, 일어나는 일의 책임은 애플리케이션에 있어요.

## 한 번의 왕복을 쉽게 풀면

고객이 지원 봇에게 주문 A100이 어디 있는지 묻는다고 상상해 보세요. 모델은 여러분의 데이터베이스를 본 적이 없어요. 대화는 이렇게 진행돼요.

1. 앱이 질문과 `get_order` 도구 설명을 보내요.
2. 모델은 사실상 "`order_id` A100으로 `get_order`를 호출해"라고 답해요.
3. 여러분의 코드가 주문을 조회해요.
4. 앱이 이전 메시지와 결과를 담은 새 요청을 보내요.
5. 모델이 답을 쓰거나 다른 도구를 요청해요.

2~4단계는 반복될 수 있어요. 모델이 요청을 멈출 때까지 계속 도는 루프가 대부분의 [AI 에이전트](@guide:agents)의 핵심이에요.

이것은 [구조화된 JSON 출력](@guide:structured-output)과 달라요. 구조화 출력은 받는 **답**의 형태를 정해요. function calling은 대화 중간에 하는 **행동 요청**이에요.

## 도구 정의에 들어가는 것

정의는 이름, 설명, 매개변수 스키마의 세 부분이에요. Claude API에서는 `name`, `description`, `input_schema`이고, [문서](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)는 상세한 설명이 도구 성능에서 단연 가장 중요한 요소라고 해요.

약한 설명은 "주문을 가져온다"예요. 쓸모 있는 설명은 도구가 무엇을 반환하는지, 언제 쓰고 언제 쓰지 않는지, 각 인수가 어떤 모양인지 알려 줘요. 예를 들면 이래요.

```text
get_order: 주문 ID(문자 하나 뒤에 숫자)로 주문 하나를 조회한다.
상태와 도착 도시를 반환한다. 사용자가 특정 주문에 대해 물을 때
사용한다. 고객 이름으로는 검색할 수 없고 아무것도 바꾸지 않는다.
```

어시스턴트 전체의 행동 규칙은 [시스템 프롬프트](@guide:system-prompts)에, 함수 하나에 관한 규칙은 그 함수의 설명에 두세요.

## 같은 개념, 세 가지 이름 체계

이 이름들은 2026-12-05에 공식 페이지에서 읽은 거예요. 복사하기 전에 페이지를 확인하세요.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| 모델의 요청 | `tool_use` 블록 | `function_call` 항목 | `function_call` 단계 |
| 인수 | `input` 객체 | `arguments`, 파싱해야 하는 JSON 문자열 | `arguments` |
| 호출 식별자 | `id` | `call_id` | `id` |
| 여러분의 답 | `tool_use_id`가 있는 `tool_result` | `call_id`가 있는 `function_call_output` | `call_id`가 있는 `function_result` |

Claude API에서 클라이언트 도구를 원하는 응답은 `stop_reason: "tool_use"`를 가져요. 결과는 어시스턴트 메시지 바로 뒤에 오는 `user` 메시지에 넣고, 모든 호출마다 결과를 하나씩 두며, 결과 블록은 어떤 텍스트보다 앞에 놓아요.

Claude는 웹 검색처럼 Anthropic 쪽에서 실행되는 **서버 도구**도 제공해요. 이 글은 여러분의 코드에서 실행되는 도구를 다뤄요.

## 직접 실행할 수 있는 도구 루프

이 스크립트는 파이썬 표준 라이브러리만 쓰고, 키도 네트워크도 필요 없어요. 대본대로 움직이는 대역이 모델 역할을 하며 Claude 형식의 블록을 써요. 한 번에 조회 두 건, 이어서 취소, 그다음 존재하지 않는 도구를 요청해요.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

`tool_loop.py`로 저장하고 `python3 tool_loop.py`를 실행하세요. 2026-12-05 실행에서는 다음이 출력됐어요.

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

출력을 한 줄씩 읽어 보세요.

- `t1`은 성공했으므로 데이터가 일반 결과로 돌아가요.
- `t2`는 실패했어요. 루프는 멈추지 않고 `is_error`와 함께 이유를 돌려줘서, 모델이 스스로 바로잡거나 사용자에게 알릴 수 있어요.
- `t3`은 데이터를 바꾸는 작업이었고 `approve` 함수가 거절했어요. 아무것도 취소되지 않았고, 마지막 `assert`가 이를 확인해요.
- `t4`는 목록에 없어요. 등록한 이름만 실행할 수 있어요.

이것은 루프와 보호 장치를 시험하는 것이지 특정 모델의 판단을 시험하는 것이 아니에요. 실제 API를 쓰려면 `lambda`를 `messages`와 도구 정의를 보내고 응답의 `content`와 `stop_reason`을 반환하는 함수로 바꾸세요. 예제는 첫 번째 블록을 최종 텍스트로 읽고 `LookupError`만 처리해요. 실제 코드에서는 텍스트 블록을 찾고, 다른 중단 이유를 처리하고, 함수가 실제로 일으킬 수 있는 오류를 잡아야 해요.

## 실제 대상에 손대게 하기 전의 규칙

스키마는 모델에게 무엇을 보낼지 알려 줘요. 그래도 코드에서 검사해야 해요.

- **이름은 허용 목록으로.** 딕셔너리에서 함수를 찾으세요. 모델이 고른 문자열을 `eval`, 모듈에 대한 `getattr`, 셸에 절대 넘기지 마세요.
- **인수를 검증하세요.** 타입, 범위, 소유권을 확인하세요. 형식이 올바른 주문 ID가 다른 고객의 것일 수 있어요.
- **신원은 모델이 아니라 세션에서.** 사용자 ID는 로그인 시스템에서 가져오고, 도구 인수에서 받지 마세요.
- **쓰기에는 관문을 두세요.** 삭제, 결제, 전송에는 사람의 확인이나 코드의 엄격한 규칙이 필요해요.
- **턴 수를 제한하세요.** 예제는 다섯 번에서 멈춰요. 상한이 없으면 혼란에 빠진 루프가 비용을 계속 써요.
- **결과는 작게.** 데이터베이스 행 전체가 아니라 모델에 필요한 필드만 반환하세요.

도구 결과에는 이메일이나 웹페이지처럼 외부에서 온 텍스트가 자주 담겨요. Anthropic의 지침은 모델을 겨냥한 지시가 들어 있을 수 있으니 그 내용을 신뢰할 수 없는 것으로 다루라는 거예요. 다른 사람의 글을 읽는 도구를 행동할 수 있는 도구에 연결하기 전에 [프롬프트 인젝션 방어](@guide:prompt-injection)를 읽으세요.

설계 질문을 인쇄해 쓰고 싶다면 [에이전트 설계 체크리스트](@res:agents)를 보세요.

## 쓰지 말아야 할 때

어떤 함수를 호출할지 프로그램이 이미 안다면 그냥 호출하세요. "주문을 가져온 뒤 요약하기" 같은 고정 단계에는 모델의 결정이 필요 없어요. 조회를 직접 실행하고 결과를 프롬프트에 넣으세요. 시험하기 더 저렴하고 실패하는 방식도 더 적어요.

도구 사용은 사람이 무엇을 썼는지에 따라 선택이 달라질 때 제값을 해요. 같은 도구를 여러 AI 애플리케이션에서 공유하고 싶다면, 도구를 노출하는 프로토콜인 [MCP](@guide:mcp)를 살펴보세요.

## 더 깊이 알아보기

**정의도 토큰을 써요.** 이름, 설명, 스키마는 입력으로 전송되고, 호출과 결과 블록도 마찬가지예요. [토큰이란](@guide:tokens)을 참고하고, 기록을 다시 보내는 루프가 어떻게 커지는지는 [에이전트 비용 추정기](/ko/apps/agent-cost-estimator/)로 확인하세요.

**도구가 너무 많으면 선택이 나빠져요.** OpenAI는 느슨한 지침으로, 턴을 시작할 때 사용할 수 있는 함수를 20개 미만으로 유지하라고 제안해요. Gemini 페이지는 후보가 늘수록 선택 정확도가 떨어진다고 해요. 거의 같은 것은 합치고, 드물게 쓰는 도구는 필요할 때만 불러오세요.

**엄격한 스키마.** Claude와 OpenAI 모두 `strict: true`를 제공해요. OpenAI의 strict 모드는 모든 객체에 `additionalProperties: false`가 있어야 하고 모든 속성을 `required`에 나열해야 해요. 선택 값은 `null`을 허용해 표현해요. strict 모드는 형태를 제약할 뿐, 값이 타당한지는 보지 않아요. 직접 디버깅할 때 인수가 깨진 문자열로 온다면 [JSON 수정 도구](/ko/apps/llm-json-fixer/)로 원인을 확인할 수 있어요.

**선택 제어.** 각 API에는 `tool_choice` 설정이 있어요. 자동, 강제, 없음이고 표기는 서로 달라요. Anthropic은 일부 모델이 강제 도구 사용을 거부한다고 문서에 밝히고 있으니, 의존하기 전에 확인하세요.

**병렬 호출.** 응답 하나에 여러 호출이 담길 수 있어요. 모두 처리하세요. 원하면 읽기는 함께 실행해도 되지만, 쓰기를 병렬로 실행하기 전에는 순서를 생각하세요.

**재시도.** 모델 API는 루프 중간에 요청을 거부할 수 있어요. 이미 실행한 도구가 아니라 API 요청을 재시도하세요. [429 속도 제한 처리](@guide:rate-limit-429)를 참고하세요. 쓰기 도구는 실행한 호출 ID를 기록해 재시작 때 반복되지 않게 하세요.

**측정하세요.** 기대하는 도구와 인수를 적은 질문 목록을 만들고, 어떤 도구도 호출하면 안 되는 질문도 넣으세요. [초보자를 위한 LLM 평가](@guide:llm-eval)처럼, 설명이나 모델을 바꿀 때마다 다시 실행하세요.

## 자주 묻는 질문 (FAQ)

### 모델이 제 코드를 실행하나요?

여러분이 정의한 도구는 실행하지 않아요. 모델은 요청을 돌려주고 애플리케이션이 실행해요. 공급사가 제공하는 서버 도구는 예외로, 공급사의 인프라에서 실행돼요.

### function calling은 에이전트와 같은 건가요?

아니요. 호출 한 번과 답 한 번이 function calling이에요. 에이전트는 보통 루프를 반복하며, 목표나 한도에 닿을 때까지 앞선 결과를 보고 다음 단계를 골라요.

### 도구가 실패하면 무엇을 반환해야 하나요?

어떤 ID를 찾지 못했는지처럼 짧고 구체적인 오류를 반환하세요. Claude API에서는 `is_error`를 true로 설정해요. 스택 트레이스나 비밀 정보는 넣지 마세요.

### API가 왜 제 도구 결과를 거부하나요?

Claude API에서 흔한 원인은 호출 중 하나의 결과가 빠졌거나, 호출과 결과 사이에 다른 메시지가 끼었거나, 결과 블록 앞에 텍스트를 둔 경우예요.

### 모델이 인수 값을 지어낼 수 있나요?

네. Anthropic은 요청에 필수 값이 없으면 모델이 추측할 수 있다고 밝혀요. 검증하고, 중요할 때는 사용자에게 물어보세요.
