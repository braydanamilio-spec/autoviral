---
id: rag-hands-on-tutorial
title: RAG 실습 튜토리얼: AI에게 우리 핸드북 가르치기
description: RAG 실습 튜토리얼이에요. 핸드북을 청크로 나누고 임베딩해 검색한 다음, AI가 내 문서를 근거로 출처를 밝히며 답하게 만드는 과정을 단계별로 따라 해 보세요.
date: 2026-12-29
publish_at: 2026-12-29T00:00
order: 111
category: agents-tools
tags: RAG 튜토리얼|임베딩|지식 베이스
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: 문서 모으기>청크로 나누기>임베딩해 저장>상위 결과 검색>출처와 함께 답하기
glance: 핵심 아이디어=먼저 검색, 그다음 답변|가장 어려운 부분=좋은 청크와 깨끗한 문서|안전 점검=출처를 밝히고 검증
anchors: RAG 튜토리얼|RAG 단계별 실습|RAG 시스템 만들기|RAG 구축 방법|검색 증강 생성 튜토리얼
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: 중급
verified: 2026-12-02
value: 의존성 없이 바로 실행되는 청크 분할·검색 스크립트와 recall@k 테스트, 청크와 검색 선택을 위한 판단 표, 그리고 대부분의 튜토리얼이 건너뛰는 보안 실패 유형(프롬프트 인젝션, 접근 제어).
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

RAG라는 이름을 붙인 [Lewis 연구진](https://arxiv.org/abs/2005.11401)의 논문은 사전 학습된 텍스트 생성기를 검색 가능한 문서 기억과 짝지어, 모델이 외운 것에만 의존하지 않고 찾아볼 수 있게 해요(논문 초록을 우리가 바꿔 말한 거예요). 이것이 검색 증강 생성의 전부이고, 한 시간 안에 작동하는 축소판을 만들 수 있어요. 이 **RAG 단계별 실습 튜토리얼**은 미니 프로젝트예요. 마일스톤 다섯 개가 있고, 각각 확인할 수 있는 결과가 있어요.

개념부터 알고 싶다면 [RAG 입문 설명](@guide:rag)을 먼저 읽어 보세요.

## 무엇을 만들고 무엇이 필요한가

직원 핸드북에 관한 질문에 답하고, 사용한 절을 출처로 밝히는 작은 도우미를 만들어요. 두 단계로 나뉘어요. **색인**(문서를 청크로 나누고, 각각을 임베딩이라는 숫자 지문으로 바꿔 저장)과 **답변**(질문을 임베딩하고, 가장 가까운 청크를 찾아 프롬프트에 붙인 뒤, 모델에게 그것만으로 답하라고 지시)이에요.

필요한 것은 Python 3(표준 라이브러리만), 텍스트 편집기, 그리고 선택 사항으로 마지막 프롬프트를 붙여 넣을 채팅 도우미예요. 시간은 30~60분이에요. 이 프로젝트의 임베딩 단계는 모든 것이 오프라인에서 돌아가도록 만든 장난감 수준의 단어 가방 대체물이에요. 실제 임베딩 모델을 어디에 끼우는지는 마일스톤 5에서 보여 줘요. RAG가 애초에 맞는 도구인지 확신이 없다면 끝부분의 "이 조언이 맞지 않는 경우"를 보세요.

아래의 모든 코드는 2026-12-02에 Python 3 환경에서 우리가 실행했어요. 표시한 출력은 작은 샘플 파일에서 관찰한 것이며, 여러분 문서에 대한 보장은 아니에요.

## 마일스톤

### 마일스톤 1: 작고 깨끗한 원본 파일 만들기

다음을 `handbook.md`로 저장하세요. 이 튜토리얼을 위해 지어낸 예시 핸드북이에요.

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

기대 결과: 절이 네 개인 파일이에요. 내 문서를 쓸 때는 제목을 유지하고(의미를 담고 있어요), 중복과 옛 버전을 제거하고, 스캔본은 OCR로 실제 텍스트로 바꾸고, 인용을 위해 파일 이름, 절, 날짜를 기록하세요. 먼저 기밀 여부를 확인하세요. [AI 안전하게 사용하기](@guide:safety)를 참고하세요.

### 마일스톤 2: 제목 기준으로 청크 나누기

다음을 `rag.py`로 저장하세요. 마크다운 제목에서 나눈 뒤 겹치는 단어 창으로 나누고, 제목을 메타데이터로 남겨요.

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

맨 아래에 다음을 추가하고 `python3 rag.py`를 실행하세요.

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

기대 결과(우리가 본 것): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. 각 절이 120단어보다 짧아서 절마다 청크 하나예요. 긴 절에서는 제목당 청크가 여러 개 보여요.

### 마일스톤 3: 검색하고 상위 결과 읽기

파일 끝에 추가하세요.

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

기대 결과(우리가 본 것): 첫 줄은 `[Remote work]`로 시작하고 "up to 3 days per week"를 포함해요. 두 번째 결과는 `[Annual leave]`였는데, 2위는 흔히 잡음이라는 점을 일깨워 줘요.

### 마일스톤 4: 의심하는 사람처럼 테스트하기

대부분의 RAG 시스템은 검색에서 실패하니, 프롬프트를 손대기 전에 먼저 측정하세요. 정답 절을 알고 있는 질문을 추가해요.

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

기대 결과(우리가 본 것): `recall@1 0.8`과 `recall@3 1.0`. 한 질문이 1위에서 빗나갔어요. 식비 질문이 "Security"로 갔는데, 장난감 임베딩은 겹치는 단어를 맞추고, "meals", "business", "trip"이 Expenses 본문에 없기 때문이에요(본문에는 "travelling"이라고 되어 있어요). 이 실패는 여러분 사본의 버그가 아니라 배울 점이에요. 실제 임베딩 모델은 의미를 포착해서 더 잘 처리할 거예요. 가정하지 말고 측정해서 확인하세요. 내 문서에서는 실제 질문 15~30개를 쓰고, 답이 아예 없는 질문도 몇 개 넣으세요. 검색, 충실성, 거절, 인용, 그리고 정책이 바뀔 때 색인을 어떻게 갱신할지 확인하세요.

### 마일스톤 5: 답변 프롬프트 조립하기

상위 청크를 이 틀에 붙여 넣고 아무 채팅 도우미에게나 보내세요. 각 부분이 왜 있는지는 [프롬프트 작성 가이드](@guide:prompts)와 [프롬프트 엔지니어링 가이드](@guide:prompt-engineering-guide), 그리고 [Anthropic의 프롬프트 모범 사례](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)가 설명해요.

```text
당신은 우리 직원 핸드북 도우미입니다. 아래 발췌문만 사용해 질문에
답하세요. 답이 발췌문에 없으면 "핸드북에서 찾을 수 없었습니다."라고
말하세요. 각 주장 뒤에는 절 이름을 대괄호로 표시해 출처를 밝히세요.

발췌문:
[Remote work] Staff may work from home up to 3 days per week. ...

질문: 일주일에 며칠까지 재택근무할 수 있나요?
```

기대 결과: "주 3일까지 [Remote work]" 같은 답이에요. 그다음 육아휴직 정책처럼 핸드북에 없는 것을 물어보세요. 기대하는 것은 거절 문장이에요. 모델이 대신 기억에서 답하면 "발췌문만" 지시를 더 강하게 하세요. 더 나아가려면 `embed`를 실제 임베딩 모델 호출로 바꾸세요. 청크와 질문에 같은 모델을 쓰고, 모델 이름을 기록하고, 모델을 바꾸면 전부 다시 임베딩하세요. [OpenAI의 임베딩 가이드](https://developers.openai.com/api/docs/guides/embeddings)가 읽기 좋은 참고 자료예요.

## 잘 안 될 때

| 증상 | 가능한 원인 | 시도할 것 |
| --- | --- | --- |
| 문서는 맞는데 문단이 틀림 | 청크가 너무 큼 | 제목을 따라 더 작은 청크 |
| 답이 생각 중간에서 끊김 | 청크가 너무 작고 겹침 없음 | 겹침 늘리기, 청크에 제목 유지 |
| 코드와 정확한 용어를 놓침 | 임베딩이 이를 흐림 | 키워드 검색 추가(하이브리드) |
| 맞는 청크가 6위 | 순위가 약함 | 재순위화 또는 k 늘리기 |
| 모델이 발췌문을 무시 | 프롬프트에 경계 없음 | "발췌문만"과 거절 문장 추가 |
| `FileNotFoundError` | 폴더가 틀림 | `handbook.md`가 있는 폴더에서 실행 |

하이브리드 검색이나 재순위화는 기본 버전이 작동하고 차이를 측정할 수 있게 된 뒤에만 추가하세요.

## 더 깊이 알아보기: 청크 문맥, 보안, 비용, 한계

**사라진 문맥.** 청크는 원래 문서의 문맥을 잃을 수 있어요. Anthropic의 [컨텍스추얼 리트리벌(contextual retrieval)](https://www.anthropic.com/news/contextual-retrieval) 글은 색인하기 전에 청크가 어디에 속하는지 짧은 설명을 덧붙여요. 이 글은 문맥을 더하고 키워드 검색과 임베딩 검색을 결합하자 Anthropic의 자체 테스트에서 검색 실패가 줄었다고 보고해요(예: 상위 20개 청크에서 5.7%에서 2.9%로, 재순위화를 하면 더 낮아짐). 회사의 자체 데이터에 대한 결과로 보고, 여러분의 데이터로 측정하세요.

**보안.** 검색해 온 텍스트는 신뢰할 수 없는 것으로 다루세요. 문서에 모델을 겨냥한 지시가 들어 있을 수 있어요(프롬프트 인젝션). 사람들이 읽을 수 있는 청크만 받도록 검색 시점에 접근 제어를 적용하세요. 답마다 어떤 청크를 썼는지 로그로 남기세요.

**계산으로 보는 비용.** 임베딩 비용은 대략 (모든 청크의 총 토큰 수) x (제공업체의 토큰당 가격)이며, 처음 한 번에 더해 변경 시 재임베딩이 들어요. 토크나이저로 토큰을 세고([토큰](@guide:tokens) 참고) 현재 가격을 확인하세요. 답변 비용은 질문당 k x 청크 크기에 비례하고, 청크는 [컨텍스트 윈도우](@guide:context)를 차지해요.

**실시간 데이터.** 고정된 폴더 대신 도구에서 데이터를 가져오게 하고 싶다면 [MCP 서버 만들기 튜토리얼](@guide:mcp-server-tutorial)을 보세요. RAG는 환각을 줄이지만 없애지는 못해요. [AI 환각 현상](@guide:hallucination)을 참고하세요.

**이 조언이 맞지 않는 경우:** 핸드북 전체가 모델의 컨텍스트 윈도우에 넉넉히 들어가고 거의 바뀌지 않는다면, 파이프라인을 만드는 것보다 통째로 붙여 넣는 편이 나을 수 있어요. 합계처럼 정확하고 구조화된 답이 필요하면 데이터베이스 쿼리가 더 좋은 도구예요. 출처 기반 도우미에 파일을 올리는 것 같은 노코드 방식은 개인 실험에는 괜찮지만 청크 분할과 검색을 덜 제어할 수 있어요. 비용과 한도는 다양하니 요금을 확인하고, [최고의 무료 AI 도구](@guide:best-free-ai-tools)도 살펴보세요.

## 체크리스트로 시작하기

실제 문서에 적용하기 전에 무료 [RAG 시작 체크리스트](@res:rag)를 훑어보세요. 위 마일스톤을 문서, 청크 분할, 테스트, 안전을 다루는 한 장짜리 계획으로 바꿔 줘서, 동료들 앞이 아니라 종이 위에서 문제를 잡을 수 있어요.

## 핵심 정리

- RAG는 먼저 내 문서에서 관련 부분을 찾고, 그다음 모델에게 그것으로 답하게 해요.
- 파이프라인은 깨끗한 문서, 청크, 임베딩, 검색, 인용을 요구하는 프롬프트, 테스트예요.
- 프롬프트를 고치기 전에 recall 테스트로 검색을 측정하세요.
- 발췌문만으로 답하고, 찾지 못하면 그렇다고 말하라고 지시하세요.
- 답할 수 없는 질문으로도 테스트하세요. RAG는 환각을 줄일 뿐 없애지 않아요.

## 자주 묻는 질문 (FAQ)

### RAG를 쉽게 말하면 무엇인가요?

RAG는 검색 증강 생성(retrieval-augmented generation)이에요. 시스템이 질문과 가장 관련 있는 구절을 내 문서에서 검색해 AI에게 주면, AI가 학습 때 배운 것에만 의존하지 않고 그 구절로 답해요.

### RAG 시스템을 만들려면 코딩을 해야 하나요?

첫 실험에는 필요 없어요. 일부 도우미는 파일을 올리고 출처가 붙은 답을 받을 수 있어요. 청크 분할, 검색, 비용을 더 세밀하게 제어하려면 다음 단계는 작은 스크립트나 로우코드 워크플로예요.

### RAG와 파인튜닝의 차이는 무엇인가요?

RAG는 질문하는 시점에 최신 정보를 모델에게 주며, 문서를 바꾸면 쉽게 갱신돼요. 파인튜닝은 추가 학습으로 모델의 동작을 바꾸며, 자주 바뀌는 사실보다는 문체나 형식에 더 적합해요.

### 청크는 얼마나 커야 하나요?

가장 좋은 크기가 하나 정해져 있지는 않아요. 절이나 문단 몇 개처럼 완결된 생각 하나를 담는 청크로 시작하고, 약간의 겹침을 더한 뒤, 조정하기 전에 실제 질문으로 검색을 테스트하세요.

### RAG를 쓰면 AI가 환각을 멈추나요?

모델 앞에 맞는 글이 있으니 위험은 낮아지지만 없어지지는 않아요. 검색이 부실하거나 문서가 빠졌거나 프롬프트가 약하면 여전히 틀린 답이 나올 수 있으니, 인용을 요구하고 중요한 주장은 검증하세요.
