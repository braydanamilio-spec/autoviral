---
id: agent-cost
title: AI 에이전트 비용: 왜 불어나고 어떻게 추정할까
description: 단계 수로 에이전트 1회 실행 비용을 계산하는 공식과 Python 스크립트. 2026-12-06 기준 Claude API 가격으로 프롬프트 캐싱 유무를 비교해요.
order: 202
category: agents-tools
tags: AI 에이전트|API 비용|프롬프트 캐싱
tagkeys: ai-agent|cost|prompt-caching
flow: 고정 토큰 세기>단계당 토큰 세기>단계 수 정하기>캐시 유무로 계산>한도 설정
glance: 근본 원인=단계마다 기록을 다시 전송|20단계=입력 595,000토큰 (가정)|첫 해결책=단계 수 제한
anchors: AI 에이전트 비용|AI 에이전트 운영 비용|Claude API 비용 계산기|프롬프트 캐싱 절감
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: 중급
value: 단계 수 기준의 실행 가능한 비용 모델, 세 가지 Claude 모델의 캐싱 유무 비교표, 효과 순으로 정리한 개선책.
format: experiment
opening: number-from-a-source
date: 2026-12-08
publish_at: 2026-12-08T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5는 입력 100만 토큰당 $2, 출력 100만 토큰당 $10예요([가격 페이지](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-06 확인). 싸게 들려요. 그런데 아래 가정으로 20단계 에이전트를 한 번 실행하면 **입력 595,000토큰**을 읽고, 캐싱 없이는 약 **$1.29**, 캐싱을 쓰면 **$0.29**가 들어요. 하루 100번 실행하면 차이는 약 $100이에요.

이건 명시한 가정에서 나온 계산이지 실제 청구서가 아니에요. 본인 숫자를 넣을 수 있도록 아래에 공식을 적었어요. 간단한 양식이 필요하면 [에이전트 비용 추정기](/ko/apps/agent-cost-estimator/)를 쓰세요.

## 청구액이 단계 수보다 빠르게 느는 이유

API는 대신 기억해 주지 않아요. [에이전트](@guide:agents)는 매 단계마다 시스템 프롬프트, 도구 정의, 그리고 이전의 모든 도구 호출과 결과를 다시 보내요. 20번째 단계는 앞선 19개 단계의 모든 것에 값을 치러요.

`S`를 고정 부분, `H`를 단계마다 기록에 더해지는 양, `n`을 단계 수라고 해요. 총 입력 토큰은 다음과 같아요.

```text
n × S + H × n × (n − 1) / 2
```

두 번째 항은 제곱으로 늘어요. `S` = 6,000, `H` = 2,500이면 5단계는 55,000토큰, 20단계는 595,000, 40단계는 2,190,000을 읽어요. 단계를 20에서 40으로 두 배 늘리면 입력은 약 3.7배가 돼요.

## 가정

| 설정 | 값 | 실제 수치를 얻는 곳 |
| --- | --- | --- |
| 시스템 프롬프트와 도구 | 6,000토큰 | 보내기 전 [토큰 계산](https://platform.claude.com/docs/en/build-with-claude/token-counting) |
| 단계당 도구 결과 | 2,000토큰 | 토큰 계산, 또는 단계 간 총 입력 증가분에서 직전 출력을 뺀 값 |
| 단계당 출력 | 500토큰 | `usage` 필드 |
| 캐시 | 5분 쓰기, 모든 단계가 5분 이내 | `usage`의 캐시 읽기·쓰기 필드 |

도구 정의도 입력 토큰이에요. 가격 페이지에는 API가 덧붙이는 도구 사용 시스템 프롬프트도 나와 있는데, 예를 들어 Sonnet 5.5에서 `auto`일 때 286토큰이에요. 여기서는 6,000 안에 포함해 셌어요.

## 사용한 가격

100만 토큰당 달러, 2026-12-06 [Anthropic 가격 페이지](https://platform.claude.com/docs/en/about-claude/pricing) 기준이에요.

| 모델 | 입력 | 5분 캐시 쓰기 | 캐시 읽기 | 출력 |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (프롬프트 100,000토큰까지) | 0.10 | 0.125 | 0.01 | 0.50 |
| Claude Sonnet 5.5 | 2 | 2.50 | 0.10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0.20 | 20 |

가격 페이지에 따르면 캐시 읽기 가격은 Sonnet 5.5와 Opus 5.5에서 입력 가격의 0.05배, Haiku 5.5에서 0.1배예요. Haiku 5.5는 100,000토큰을 넘는 프롬프트에 더 높은 요금 구간이 있어요(입력 $0.50, 출력 $2.50). 긴 에이전트 실행은 쉽게 넘어요.

## 숫자 돌려 보기

`agent_cost.py`로 저장하고 `SYSTEM`, `PER_STEP`, `OUT`과 `(5, 20, 40)` 반복문의 단계 수를 고친 뒤 `python3 agent_cost.py`를 실행하세요.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

우리 출력 결과(실행 1회당 $)예요.

| 모델 | 5단계 | 20단계 | 40단계 |
| --- | --- | --- | --- |
| Haiku 5.5, 캐시 없음 / 있음 | 0.0067 / 0.0036 | 0.0645 / 0.0171 | 100,000토큰 초과, 다른 구간 |
| Sonnet 5.5, 캐시 없음 / 있음 | 0.135 / 0.069 | 1.290 / 0.288 | 4.580 / 0.667 |
| Opus 5.5, 캐시 없음 / 있음 | 0.270 / 0.138 | 2.580 / 0.576 | 9.160 / 1.335 |

Sonnet 5.5로 40단계를 돌리면 캐싱이 거의 7배 저렴해요. 5단계에서는 약 2배에 그치는데, 다시 읽을 것이 적기 때문이에요.

## 개선책, 순서대로

1. **단계 수를 제한하세요.** 루프에 `max_steps`를 넣어요. 막힌 에이전트가 멈춰요.
2. **[프롬프트 캐싱](@guide:caching)을 켜세요.** 프롬프트 앞부분을 바꾸지 마세요. 지시문 맨 위의 타임스탬프 하나로도 깨져요. 최소 길이와 유효 시간은 [문서](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)를 보세요.
3. **도구 결과를 줄이세요.** 파일 전체가 아니라 관련된 20줄을 돌려주세요. `H`는 제곱 항에 들어 있어요.
4. **오래된 기록은 요약하세요.** [컨텍스트 윈도우](@guide:context)가 차면 하고, 이후 캐시가 다시 쓰인다는 점은 받아들이세요.
5. **작업에 맞는 모델을 고르세요.** 분류나 추출은 품질을 측정한 뒤라면 더 싼 모델로 보낼 수 있어요. [모델 고르기](@guide:choosing-an-ai-model)를 참고하세요.

3번 개선책을 공식으로 빠르게 확인하면, 20단계에서 도구 결과를 2,000토큰에서 500토큰으로 줄일 때 입력은 595,000에서 310,000으로 거의 절반이 돼요.

## 믿기 전에 측정하세요

모든 API 응답에는 `usage` 필드가 있어요. 실행마다 단계 수, 입력 토큰, 캐시 쓰기, 캐시 읽기, 출력 토큰을 기록하세요. 두 번째 단계부터 캐시 읽기가 0이면 캐싱이 동작하지 않는 거예요.

실제 실행 20~50회 뒤에 추정치와 로그를 비교하세요. 평균보다 편차가 중요해요. 60단계짜리 실행 몇 번이 청구액의 대부분일 수 있어요.

## 더 깊이 알아보기

이 모델이 빠뜨린 것들이 있어요. 1시간 캐시 쓰기는 더 비싸고, 서버 측 도구에는 추가 요금이 붙으며(가격 페이지는 웹 검색을 1,000회당 $10, 토큰 별도로 안내해요), 오류 뒤 재시도도 있어요. 그리고 [사고 토큰](https://platform.claude.com/docs/en/build-with-claude/thinking)은 이 세 모델에서 기본으로 켜져 있고 출력으로 청구돼요(단계당 출력 500토큰에 포함해야 해요). 단계 사이 간격이 캐시 유효 시간을 넘으면 쓰기 비용을 다시 내요.

함께 읽기: [토큰이란](@guide:tokens), [에이전트가 정말 필요할까](@guide:agents), [프롬프트 캐싱 계산기](/ko/apps/prompt-caching-calculator/).

## 자주 묻는 질문 (FAQ)

### 구독 앱 안의 에이전트도 비용이 같나요?

아니요. 이 글은 토큰당 과금하는 API를 계산해요. 구독 요금제에는 자체 한도와 규칙이 있어요.

### 입력과 출력 중 무엇이 더 중요한가요?

위 모델들은 토큰당 출력이 입력보다 5배 비싸지만, 여러 단계 에이전트는 많이 읽어요. 캐시 없는 20단계 Sonnet 실행에서 입력은 $1.19, 출력은 $0.10이에요.

### 캐싱하면 답변이 나빠지나요?

캐싱은 처리한 프롬프트 텍스트를 재사용할 뿐, 보내는 내용은 바뀌지 않아요. 할 일은 앞부분을 똑같이 유지하는 거예요.

### 예상 밖의 청구를 피하려면요?

코드에 단계와 토큰 한도를 두고, API 콘솔에서 지출 한도를 설정하고, 한 번의 실행이 직접 정한 기준을 넘으면 알림이 오게 하세요.
