---
id: embeddings
title: 임베딩이란? 직접 실행해 보는 작은 유사도 검색
seo_title: 임베딩이란? 실행 가능한 유사도 검색
description: 임베딩은 텍스트를 숫자 목록으로 바꿔 소프트웨어가 의미를 비교할 수 있게 해요. 순수 Python으로 코사인 유사도를 확인하고, 실패하는 지점과 테스트 방법을 알아봐요.
order: 215
category: basics
tags: 임베딩|의미 검색|코사인 유사도
tagkeys: embeddings|semantic-search|how-ai-works
flow: 텍스트>임베딩 모델>벡터>벡터 비교>순위 결과
glance: 임베딩=숫자 목록|비교 방법=코사인 유사도|규칙=모든 벡터에 같은 모델
anchors: 임베딩이란|임베딩 설명|코사인 유사도 예제|초보자를 위한 의미 검색
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: 초급
value: 의미를 흉내 낸 벡터와 철자만 쓰는 벡터를 대비해 단어가 겹치는 것이 의미가 아닌 이유를 보여 주는 실행 가능한 실험과, 실제 모델을 테스트하는 방법.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**임베딩**은 텍스트(또는 이미지 같은 다른 항목)를 대신하는 숫자 목록으로, 의미가 관련된 항목일수록 서로 가까운 목록이 되도록 모델이 만들어요. 요약도 아니고 단어 그 자체도 아니에요. 두 목록을 간단한 계산으로 비교하면, 모델이 둘을 얼마나 관련 있다고 보는지 점수가 알려 줘요. 이것이 의미 기반 검색의 엔진이에요.

일반 검색과의 대비가 핵심이에요. 키워드 검색은 "이 글들이 같은 단어를 쓰는가?"를 물어요. 임베딩 검색은 "모델이 이 글들을 서로 가까이 두었는가?"를 물어요. "I cannot log in"(로그인이 안 돼요)과 "Reset your password"(비밀번호를 재설정하세요)는 의미 있는 단어를 하나도 공유하지 않지만 사람은 바로 연결을 알아봐요.

## 쉽게 말하면 지도

문장들을 지도에 핀으로 꽂는다고 상상해 보세요. 비밀번호 관련 문장은 한쪽 구석에, 환불 관련 문장은 다른 구석에 모여요. 임베딩은 핀의 좌표예요. 실제 지도는 좌표가 두 개지만 임베딩은 훨씬 많아서, 보통 수백에서 수천 개예요.

[Google의 Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space)는 임베딩을 임베딩 공간 속의 벡터로 설명하며, 두 항목 사이의 거리를 상대적 유사도로 읽을 수 있다고 해요. 또 개별 차원이 "디저트스러움" 같은 라벨만큼 이해하기 쉬운 경우는 드물다고 경고해요. 그러니 17번째 위치가 "돈"을 뜻하리라고 기대하지 마세요.

임베딩 모델은 [대규모 언어 모델](@guide:llm-explained)의 친척이지만 출력이 달라요. 채팅 모델은 글을 쓰고, 임베딩 모델은 숫자를 돌려줘요. 둘 다 먼저 텍스트를 [토큰](@guide:tokens)으로 읽어요.

## 어디에 쓰나

[OpenAI의 임베딩 가이드](https://developers.openai.com/api/docs/guides/embeddings)는 이런 용도를 꼽아요.

| 용도 | 답하는 질문 |
| --- | --- |
| 검색 | 내 질의와 가장 관련 있는 글은? |
| 클러스터링 | 어떤 메시지들이 묶이나? |
| 추천 | 이 항목과 비슷한 것은? |
| 이상 탐지 | 나머지와 다른 항목은? |
| 분류 | 이 글은 어느 라벨에 가장 가깝나? |

다섯 가지 모두 같은 동작이에요. 대상을 벡터로 바꾸고 거리를 비교해요.

## 코사인 유사도, 한 번만

흔히 쓰는 점수는 **코사인 유사도**예요. 두 화살표가 얼마나 같은 방향을 가리키는지를 나타내요. 대응하는 위치끼리 곱해 더한 다음 두 길이로 나눠요. 방향이 같으면 1, 직각이면 0이에요. 길이는 무시하므로 `[1, 2]`와 `[10, 20]`의 점수는 1이에요.

위치가 두 개인 계산 예를 볼게요. `a = [3, 4]`, `b = [4, 3]`이라고 해요. 대응 곱은 12와 12, 합은 24예요. 두 화살표의 길이는 각각 5예요. 따라서 점수는 24를 25로 나눈 0.96이에요.

OpenAI는 자사 임베딩에 코사인 유사도를 권하며, 길이가 1로 정규화돼 있어 단순 내적도 같은 값이 나온다고 해요. [Claude 문서](https://platform.claude.com/docs/en/build-with-claude/embeddings)는 Voyage AI 임베딩에 대해 같은 설명을 하며, Anthropic은 자체 임베딩 모델을 제공하지 않는다고 밝혀요.

## 실험: 의미 대 철자

Python만 있으면 실행할 수 있는 작은 검색이에요. 두 부분으로 돼 있어요.

- 라벨을 붙인 세 위치를 가진, 제가 손으로 정한 **의미형 벡터**. 어떤 모델도 만들지 않았어요. 좋은 임베딩 모델이 지향하는 모습을 보여 줘요.
- 텍스트에서 계산한 **철자 전용 벡터**: 세 글자 조각의 개수. 실제 계산이지만 의미는 전혀 몰라요.

`embed_demo.py`로 저장하고 `python3 embed_demo.py`를 실행하세요.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

출력은 이래요.

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## 결과가 보여 주는 것

첫 번째 블록이 성공하는 것은 제가 답을 숫자 속에 써넣었기 때문이에요. 어떤 모델에 대한 증거도 아니에요. 원리만 보여 줘요. 관련된 글의 벡터가 가까우면 검색은 점수 정렬일 뿐이에요.

진짜 교훈은 두 번째 블록이에요. 철자만 쓰면 세 질의 모두 0에 가까운 점수로 틀린 문장을 골라요. 서로 짝이어야 할 문장들은 세 글자 조각을 거의 공유하지 않아요. 이 간격을 메우는 것이 학습된 임베딩 모델의 일이에요. 방대한 텍스트에서 어떤 표현이 함께 쓰이는지 배우므로, 위치에 직접 라벨을 붙일 필요가 없어요.

모든 검색은 무언가를 돌려준다는 점도 주목하세요. 점수 0.07도 "가장 좋은 결과"가 돼요. "관련된 것이 없음"이라고 말하지 않는 시스템은 자신 있게 엉뚱한 것을 보여 줘요. 최소 점수를 정하되, 모델마다 점수 범위가 다르므로 내 테스트 질문으로 고르세요.

## 실제 모델로 바꾸기

손으로 만든 벡터를 모델 호출로 바꾸세요. 나머지(`cosine`과 `search`)는 그대로예요. 크게 두 가지 선택지가 있어요.

- **호스팅 API.** 텍스트를 보내고 벡터를 받아요. 비공개 자료를 보내기 전에 제공업체의 데이터 약관과 현재 요금을 확인하세요.
- Sentence Transformers 같은 **로컬 라이브러리**. [의미 검색 페이지](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)는 문서 모음과 질의를 같은 공간에 임베딩하는 방법을 설명해요. 모델 파일은 한 번 내려받아야 하고 품질은 제각각이에요.

영어가 아닌 언어에는 다국어 모델을 찾으세요. [사전 학습 모델 페이지](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html)에는 여러 언어 중 베트남어를 지원하는 모델이 몇 가지 있고, 리더보드를 믿기보다 후보를 내 작업으로 시험해 보라고 조언해요.

절대 굽히지 않는 규칙이 하나 있어요. 문서와 질의를 **같은 모델**로 임베딩하세요. 다른 모델의 벡터는 다른 지도에 살아요. 모델을 바꾸면 전부 다시 임베딩하세요.

어떤 모델은 텍스트가 질의인지 문서인지 알려 주길 원해요. [Sentence Transformers 페이지](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)는 짧은 질문으로 긴 단락을 찾는 검색을 "비대칭"이라 부르고 질의용과 문서용 메서드를 따로 제공해요. Voyage의 `input_type` 매개변수도 비슷한 목적이에요.

## 믿기 전에 테스트하기

실제 질의 20개를 쓰고, 각각 1위로 나와야 할 글을 표시하세요. 검색을 실행해 정답이 1위인 횟수와 상위 3위 안에 든 횟수를 세세요. 아무것도 일치하지 않아야 하는 질의도 몇 개 넣으세요. 그런 다음 같은 목록으로 두 모델을 비교하세요. 모든 [작은 평가](@guide:llm-eval)와 같은 습관이에요.

틀린 사례를 읽어 보세요. 흔한 원인은 아주 짧은 글, 여러 주제가 섞인 긴 글, 사내 전문 용어, 정확한 코드예요. `ERR-4012` 같은 코드에는 일반 키워드 검색을 함께 붙이세요.

## RAG와의 관계

검색 증강 생성(RAG)은 임베딩 검색으로 관련 단락을 찾아 채팅 모델에 건네요. 이 글은 검색 단계에서 멈춰요. 전체 파이프라인은 [RAG 입문](@guide:rag)을 읽고 [RAG 실습 튜토리얼](@guide:rag-hands-on-tutorial)을 만들어 보세요. 검색이 정말 필요한지 모르겠다면 [프롬프트, RAG, 파인튜닝 중 무엇을 고를까](@guide:choose-approach)에서 다른 선택지와 비교해 보세요. [RAG 시작 체크리스트](@res:rag)는 첫 프로젝트를 계획하는 데 도움이 돼요.

유용한 임베딩 프로젝트 중 상당수는 채팅 모델이 필요 없어요. 고객 문의 묶기, 거의 중복된 질문 찾기, 관련 글 추천 등이에요. 모두 직접 살펴볼 수 있는 목록을 출력해요.

## 더 깊이 알아보기

**한 번만 정규화하세요.** 저장할 때 각 벡터를 길이로 나눠 두세요. 그러면 이후 코사인 유사도는 내적만 하면 되어 더 저렴해요.

**차원은 메모리를 써요.** 단순 계산으로 100,000개 벡터 × 1,024개 숫자 × 4바이트는 인덱스를 빼고 약 410메가바이트예요. 짧은 벡터는 공간을 아끼지만 정확도가 얼마나 줄어드는지 측정하세요. OpenAI 벡터를 직접 줄였다면 가이드는 다시 정규화하라고 해요.

**대규모 검색.** 질의를 모든 벡터와 비교하는 방식은 단순하고 정확해요. Sentence Transformers 페이지는 약 100만 개까지의 모음에 이 방식을 권해요. 그 이상이라면 정확도를 조금 내주고 속도를 얻는 근사 최근접 이웃 인덱스를 살펴보세요.

**비슷하다고 사실은 아니에요.** "가게는 일요일에 열어요"와 "가게는 일요일에 닫아요"는 같은 주제라 가까운 점수가 나올 수 있어요. 유사도는 동의 여부나 사실 확인이 아니에요.

**저장한 벡터도 데이터예요.** 원본 텍스트와 같은 주의와 접근 규칙으로 다루세요.

## 이 글의 한계

손으로 정한 벡터는 기하학적 원리만 보여 줘요. 여기서는 실제 임베딩 모델을 실행하지 않았으므로, 어떤 모델이 여러분의 문장에 어떤 점수를 줄지에 대해 아무 주장도 하지 않아요. 믿고 쓰기 전에 직접 만든 테스트 목록을 돌려 보세요.

## 핵심 정리

- 임베딩은 관련 항목이 가까이 놓이도록 만든 숫자 목록이에요.
- 코사인 유사도는 길이가 아니라 방향을 비교해요.
- 문서와 질의에는 한 모델을 쓰세요.
- 모든 검색은 1위 결과를 내놓으니 기준 점수를 정하고 테스트하세요.
- 비슷하다고 옳은 것은 아니에요.

## 자주 묻는 질문 (FAQ)

### 임베딩과 토큰은 같은 건가요?

아니요. 토큰은 모델이 읽는 텍스트 조각이에요. 임베딩은 항목을 나타내는 벡터이고, 그 항목은 문장이나 문서 전체일 수도 있어요.

### 벡터 데이터베이스가 필요한가요?

작은 모음에는 필요 없어요. 배우고 테스트하는 데는 메모리의 목록과 위의 `search` 함수면 충분해요.

### 임베딩에서 원문을 복원할 수 있나요?

임베딩은 해독하도록 설계된 것이 아니지만 익명이라고 여기지는 마세요. 원문처럼 보호하세요.

### 가장 좋은 결과가 왜 틀리나요?

대개 텍스트 조각이 여러 주제를 담고 있거나, 모델이 해당 언어에 약하거나, 질의가 정확한 코드를 쓰기 때문이에요. 틀린 사례를 살펴보고 정확히 일치해야 하는 용어에는 키워드 검색을 더하세요.

다음 단계: [RAG가 이 검색을 쓰는 방법](@guide:rag).
