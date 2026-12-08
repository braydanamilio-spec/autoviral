---
id: caching
title: 프롬프트 캐싱 미니 프로젝트: 45분 만에 적중 확인
description: 프롬프트 캐시를 오프라인으로 흉내 내 보고, 프리픽스를 깨뜨리는 원인을 찾고, 손익분기를 계산한 뒤, 실제 API 호출의 usage 필드로 적중을 확인해요.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: 프리픽스 캐시 요금을 오프라인으로 재현하는 시뮬레이터(유지 시간 5분과 1시간, 트래픽 패턴 4가지), 읽기 배수별 손익분기 표, 프리픽스 비교 도구를 모두 우리가 직접 실행했어요.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropic의 문서는 대략 이렇게 설명해요(우리가 의역했어요). API는 저장해 둔 프롬프트의 앞부분에서 이어서 시작할 수 있어서 같은 내용을 다시 처리하지 않아도 되고, 사용량 보고서에는 얼마나 기록됐고 얼마나 읽혔는지가 나온다는 내용이에요. 읽으면서 고개를 끄덕이기는 쉬워요. 어려운 질문은 *내* 트래픽이 정말 이득을 볼까 하는 거예요. 같은 기능이 청구서를 줄일 수도, 늘릴 수도 있으니까요.

그래서 이 미니 프로젝트는 오프라인에서 시작해요. 45분 정도 동안 캐시를 흉내 내 보고, 손익분기를 계산하고, 적중을 깨뜨리는 원인을 찾는 작은 도구를 만들어요. 그런 다음에야(선택이에요) 몇 센트를 들여 실제 API로 확인해요. 1~3단계에는 파이썬 3만 있으면 돼요. 채팅 앱만 쓴다면 캐싱을 직접 제어할 수는 없지만, 배치 규칙은 긴 프롬프트를 짤 때 여전히 도움이 돼요.

## 개념을 한 단락으로

모델은 요청할 때마다 입력을 처리해요. 수천 [토큰](@guide:tokens)에 이르는 긴 지시문이 하루 천 건의 질문에서 모두 똑같다면, 그 작업이 천 번 반복되는 거예요. 프롬프트 캐싱은 처리가 끝난 **프리픽스**를 제한된 시간 동안 보관해요. 이후 요청이 정확히 같은 내용으로 시작하면 더 낮은 요율로 그것을 다시 읽어 와요. 캐시 항목을 기록하는 데는 일반 입력보다 비용이 더 들 수 있어서, 아무도 읽지 않는 캐시는 손해예요. 답변이 만들어지는 방식은 같아요. 바뀌는 건 처리와 청구뿐이에요.

## 1단계: 서버에 코드를 올리기 전에 손익분기부터

프리픽스 가격을 기본 입력 요율로 1이라고 해요. Anthropic이 공개한 배수(2026-12-04 확인)는 5분 기록이 1.25, 1시간 기록이 2, 읽기가 0.1이고, 일부 최신 모델은 읽기 요율이 더 낮아요(0.05와 0.025). 첫 요청 이후의 모든 요청이 적중한다고 가정하고, 몇 번째 요청부터 캐싱이 더 싸지는지 세어 봐요.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

5분 기록이라면 두 번째 요청에서 이미 본전을 찾아요. 1시간 기록은 세 번째가 필요해요. 이것은 캐시되는 프리픽스만 계산한 것이고, 바뀌는 부분이나 출력은 포함하지 않아요.

## 2단계: 내 트래픽 시뮬레이션

손익분기는 적중을 전제로 해요. 실제 적중은 요청 사이의 간격에 달려 있어요. 이 **시뮬레이션**은 Anthropic 문서의 규칙을 따라요. 유지 시간은 항목이 쓰일 때마다 갱신되고, 요청이 시작된 시점부터 재요. 가정은 이래요. 안정적인 프리픽스는 하나, 요청은 시작 후 경과 분으로 주어짐, 각 요청은 적힌 시각에 정확히 시작함, 다른 이유로 인한 삭제는 없음.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

이 표가 결정의 전부예요. 트래픽이 촘촘하면 두 유지 시간 모두 잘 작동하고 기록이 더 싼 쪽이 이겨요. 8분에 한 번 요청하면 5분 캐시는 20번 기록되어 **캐시가 없을 때보다 비싸고**, 1시간 캐시는 훨씬 싸요. 90분에 한 번이면 둘 다 손해예요. 리스트를 내 로그의 타임스탬프로 바꿔 보세요.

## 3단계: 프리픽스를 깨뜨리는 원인 찾기

일치 검사는 맨 처음부터 시작하고, Anthropic은 프리픽스를 도구, system, messages 순서로 만들어요. 앞쪽에서 하나라도 다르면 그 뒤는 전부 소용없어져요. 이 도우미는 두 요청을 비교해서 어디서 갈라지는지 보여 줘요.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

글자 수는 대용품이에요. 제공사는 글자가 아니라 토큰이나 콘텐츠 블록 단위로 맞춰 봐요. 중요한 건 결과의 모양이에요. 실제 프로젝트에서는 이 순서를 지키세요.

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## 4단계(선택): 실제 API로 확인

이 부분은 우리가 **실행하지 않았어요**(본인의 API 키가 필요해요). Anthropic 문서의 요청 형태를 그대로 따랐어요. `anthropic`을 설치하고, 환경 변수에 `ANTHROPIC_API_KEY`를 설정하고, 자리 표시자 대신 현재 모델 이름을 넣은 뒤, 5분 안에 두 번 실행하세요.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

첫 실행에서는 첫 번째 숫자가 크고, 다음 실행에서는 두 번째 숫자가 클 거예요. 문서에 따르면 `input_tokens`는 마지막 브레이크포인트 뒤의 내용만 세므로, 실제 입력 총량은 세 값의 합이에요.

읽기가 계속 0이라면 이렇게 확인해 보세요.

1. 프리픽스가 모델의 최소 길이를 넘나요? Anthropic은 모델에 따라 512~4,096토큰이라고 하고, 그보다 짧은 프롬프트는 캐싱 없이, 오류도 없이 처리돼요.
2. 3단계의 비교를 실제 요청 두 개에 돌려 보세요.
3. 도구 이름, 설명, 매개변수가 바뀌었나요? 그러면 캐시 전체가 무효가 돼요.
4. 호출 사이에 유지 시간보다 더 오래 지났나요?
5. 요청을 병렬로 보냈나요? 항목은 첫 응답이 시작된 뒤에야 사용할 수 있어요.
6. `cache_control`이 계속 같은 마지막 블록에 붙어 있나요, 바뀌는 블록에 붙어 있지 않나요?

## 더 깊이 알아보기

**의외의 한계.** Anthropic에서는 브레이크포인트를 최대 4개까지 설정할 수 있고, 조회는 각 브레이크포인트에서 최대 20개 블록까지만 거슬러 올라가요. 그래서 기록 사이에 대화가 그보다 더 길어지면 적중을 놓칠 수 있어요. 캐시는 조직 간에 공유되지 않아요.

**다른 제공사(2026-12-04 확인).** OpenAI의 [안내서](https://developers.openai.com/api/docs/guides/prompt-caching)에는 GPT-5.6 이후 모델의 최소 1,024토큰, 기본 유지 시간 30분에 기록 요율 1.25배, 모델에 따라 0.1배 또는 0.05배인 읽기, 그리고 usage의 `cached_tokens`가 나와요. Google의 [Gemini 문서](https://aistudio.google.com/docs/caching)는 기록 추가 요금이 없는 암묵적 캐싱과 Gemini 3, 4 모델의 최소 4,096토큰을 설명하고, 보관은 최선 노력 방식이며 절감은 보장되지 않는다고 밝혀요.

**어디에 들어맞나.** 캐싱은 여러 방법 중 하나예요. 프롬프트를 줄이거나, 문서 전체 대신 [검색](@guide:rag)을 쓰거나, 대화 기록을 요약하는 것도 보내는 양을 줄여 줘요. 캐시된 토큰도 여전히 [컨텍스트 윈도우](@guide:context)를 차지해요. 흔한 구성은 캐시된 [시스템 프롬프트](@guide:system-prompts) 뒤에 바뀌는 자료를 붙이는 거예요. [Claude Code](@guide:claude-code) 같은 코딩 도구도 안정적인 앞부분에 의존해요.

**개인정보.** 캐시된 내용도 여러분의 데이터예요. 보관 약관을 읽고, 사용자별 비밀 정보는 공유 프리픽스에 절대 넣지 마세요.

**해당하지 않는 경우.** 최소 길이에 못 미치는 프롬프트, 일회성 요청, 간격이 아주 넓은 트래픽이에요. 지연 시간은 측정하지 않았기 때문에, 지연 시간에 대해서는 우리가 따로 주장하지 않아요.

배포하기 전에 프롬프트를 점검하려면 무료 [프롬프트 캐싱 체크리스트](@res:caching)를 써 보세요.

**출처 (2026-12-04 확인)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## 자주 묻는 질문 (FAQ)

### 프롬프트 캐싱을 쓰면 답변이 달라지나요?

입력이 처리되고 청구되는 방식이 달라질 뿐, 모델에게 묻는 내용은 달라지지 않아요.

### 캐시된 프롬프트는 얼마나 오래 유지되나요?

제공사와 모델에 따라 달라요. Anthropic은 5분 또는 1시간이고, 다른 곳은 기본값이 달라요. 최신 문서를 확인하세요.

### 캐싱은 모델이 저를 기억하는 것과 같은 건가요?

아니요. 같은 내용에 대한 임시 최적화일 뿐, 여러분을 기억하는 게 아니에요.

### 캐싱 때문에 청구서가 더 커질 수도 있나요?

네, 기록에 추가 요금이 들고 아무도 읽기 전에 항목이 만료되는 경우예요. 위의 8분 행이 그 예예요.
