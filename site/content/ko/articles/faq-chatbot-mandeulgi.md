---
title: 사람에게 넘겨주는 가게용 간단한 FAQ 챗봇 만들기
seo_title: FAQ 챗봇: 가게용 간단한 챗봇 만들기
description: 가게나 웹사이트용 간단한 FAQ 챗봇을 순수 Python으로 만들어요. 승인된 답변, 분명한 상담원 연결, 테스트, 솔직한 한계까지 다뤄요.
tags: 챗봇|소상공인|Python
tagkeys: chatbot|small-business|python
flow: 질문 모으기>연결 기준 정하기>코드 실행>일부러 깨 보기>공개하기
glance: 필요한 것=Python 표준 라이브러리|답변=승인된 문구만|확실치 않으면=되묻거나 사람에게
anchors: FAQ 챗봇|홈페이지 간단한 챗봇|작은 가게 고객 상담 챗봇|챗봇 상담원 연결
level: 초급
value: 동점과 상담원 연결 사례를 포함한 테스트가 있는 실행 가능한 매처와, 키워드 매칭이 실패하는 지점에 대한 솔직한 설명.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T00:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

밤에 고객이 배송이 되는지 물었는데 아침까지 아무도 답하지 않아요. 작은 가게라면 간단한 **FAQ 챗봇**이 이를 대신할 수 있어요. 승인된 짧은 답변 목록을 갖고, 질문을 그중 하나에 연결하고, 나머지는 모두 사람에게 넘겨요. 언어 모델이 필요 없고, 여러분이 쓴 글만 반복하기 때문에 반품 정책을 지어낼 수도 없어요.

아래에서 순수 Python으로 하나 만들고, 테스트하고, 고객 앞에 어떻게 내놓을지 정해요.

## 챗봇 종류 고르기

| 종류 | 답하는 방식 | 주요 위험 |
| --- | --- | --- |
| 메뉴 버튼 | 고객이 선택지를 누름 | 자유 입력을 처리하지 못함 |
| 키워드 매처(이 프로젝트) | 가장 가까운 승인된 답변을 찾음 | 특이한 표현을 잘못 읽음 |
| 내 문서를 활용하는 언어 모델 | 새 문장을 작성함 | 사실이 아닌 말을 할 수 있음 |

흔한 질문을 감당하는 가장 단순한 것부터 시작하세요. 나중에 모델을 추가한다면 먼저 [AI가 지어내는 이유](@guide:hallucination)를 읽으세요.

## 1단계: 실제 질문 모으기

사용해도 되는 메시지를 살펴보고 묶으세요. 이름, 전화번호, 주소는 지우세요. 영업시간, 배송, 반품, 결제가 전형적인 묶음이지만, 실제 고객이 묻는 내용을 쓰세요.

묶음마다 사장님이 승인한 답변 하나를 작성하세요. 짧게 쓰고 사실을 담으세요. 재고나 주문 상태처럼 자주 바뀌는 것은 고정 답변으로 두면 안 돼요.

## 2단계: 사람에게 넘길 것 정하기

코드를 쓰기 전에 이 목록부터 만드세요.

- 금전 분쟁과 환불
- 파손되거나 분실된 상품
- 분노나 불만
- 건강, 안전, 법률이 관련된 모든 것
- 사람을 요청하는 고객
- 챗봇이 명확히 연결할 수 없는 모든 질문

넘긴 건은 반드시 누군가에게 전달돼야 해요. 언제쯤 답을 받을 수 있는지 알려 주고, 대기열을 확인하세요.

## 3단계: 코드 실행하기

아래를 `faq_bot.py`로 저장하고 `python3 faq_bot.py`를 실행하세요. 표준 라이브러리만 사용해요. 가게와 정책은 가상이에요.

주의: 이 코드의 단어 분리는 a~z와 0~9만 인식해요. 한글은 건너뛰므로 예시 데이터는 영어로 두거나, 한국어를 처리하려면 단어 분리 방식을 바꿔야 해요.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

`words` 함수는 메시지를 소문자로 바꾸고 Python의 [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) 모듈로 악센트 표시를 제거해요. `reply`는 먼저 상담원 연결 단어를 찾아요. 없으면 겹치는 키워드를 세고, 한 주제만 앞설 때에만 답해요. 동점이거나 일치가 0개면 "unsure"(확실치 않음)가 돼요. 이 스크립트에서 "unsure"는 메시지만 보내므로, 실제 버전에서는 그 대화를 직원 대기열에도 넣어야 해요. 연결 단어는 정확히 일치해야 해요. 직접 추가하기 전에는 "refunds"가 "refund"와 일치하지 않아요.

## 4단계: 일부러 깨 보기

여덟 개의 테스트는 그 여덟 메시지가 예상대로 동작한다는 것만 보여 줘요. 실제 고객에게 얼마나 자주 맞는지는 전혀 알려 주지 않아요. 오타, 한 메시지에 담긴 두 질문, 속어, "I do not want to return it"(반품하고 싶지 않아요) 같은 부정문을 시험해 보세요. 마지막 문장은 단어를 세는 방식이 의미를 무시하기 때문에 여전히 반품 답변을 받아요.

놓친 사례를 찾을 때마다 그 메시지를 `TESTS`에 추가하고, 모든 테스트가 다시 통과할 때까지 키워드를 바꾸세요. [작은 평가 세트](@guide:llm-eval)와 같은 습관이에요. 일치하지 않은 메시지를 정기적으로 검토하세요. 어떤 답변이 빠졌는지 보여 줘요.

"the"나 "you" 같은 아주 흔한 단어를 키워드로 넣지 마세요. 엉뚱한 주제의 점수를 올려요.

## 5단계: 고객 앞에 내놓기

이 스크립트에는 채팅 창이 없어요. 흔한 방법은 고객이 이미 메시지를 보내는 플랫폼의 자동 응답 기능, 채팅 위젯 서비스, 또는 `reply`를 호출하는 자체 소형 웹 서비스예요. 무언가를 연결하기 전에 플랫폼이 무엇을 허용하고 규칙에 뭐라고 쓰여 있는지 확인하세요. 직접 연결한다면 다음으로 배울 것은 [API란 무엇인지](@guide:what-is-api)와 [웹훅 검증](@guide:webhook)이에요.

어떤 방법을 택하든 다음을 지키세요.

- 처음에 자동 응답 도우미라고 알려 주세요.
- 사람에게 연락할 수 있는 방법을 눈에 보이게 제공하세요.
- 채팅에서 비밀번호, 카드 번호, 신분증을 요구하지 마세요.
- 필요한 메시지만 저장하고 읽을 수 있는 사람을 제한하세요.

공개 의무와 관련해 [EU AI법 제50조](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)는 제공자가 사람과 직접 상호작용하는 AI 시스템을, 명백한 경우가 아니라면 상대가 AI 시스템임을 사람이 알 수 있도록 설계해야 한다고 정해요. 규칙 기반 매처가 AI 시스템에 해당하는지, 판매 지역에서 어떤 규칙이 적용되는지는 이 가이드가 답하지 않는 질문이에요. 어쨌든 고객에게 자동 응답이라고 알리는 것은 합리적인 기본값이며, 이는 법률 자문이 아니에요.

## 나중에 언어 모델을 추가한다면

모델은 다양한 표현을 더 잘 처리하지만 새로운 실패 방식도 가져와요. Anthropic의 [환각 줄이기](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) 가이드는 모델이 모른다고 말해도 된다고 명시적으로 허용하라고 권해요. OWASP는 입력이 모델의 동작을 의도치 않게 바꾸는 [프롬프트 인젝션](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)을 설명하며, 완벽한 예방법이 있는지는 불분명하다고 해요. 대책으로는 모델의 권한 제한과 고위험 작업에 대한 사람의 승인 요구 등이 있어요.

신중한 설계는 승인된 답변을 유일한 출처로 두고, 모델이 자유롭게 쓰는 대신 그중에서 고르게 하며, 환불이나 주문 변경은 절대 맡기지 않아요. 자세한 내용은 [프롬프트 인젝션 줄이기](@guide:prompt-injection)를 보세요.

## 더 깊이 알아보기

정확한 단어 대신 의미로 맞추는 것은 [임베딩](@guide:embeddings)으로 가능해요. 더 긴 문서에서 답하려면 [단계별로 만드는 검색(RAG)](@guide:rag-hands-on-tutorial)으로 이어져요. 어느 쪽이든 시작하기 전에 단순한 버전이 정말 부족한지 확인하세요. 일치하지 않은 메시지 로그가 알려 줘요. AI가 가게를 도울 수 있는 다른 영역은 [소상공인 AI 활용법](@guide:ai-for-small-business)을 보세요.

## 정확하게 유지하기

답변의 책임자를 한 명 정하세요. 가격 규칙, 배송 업체, 휴무 일정이 바뀌면 그날 챗봇을 업데이트하고 테스트를 다시 실행하세요. 틀린 자동 답변은 늦은 답변보다 더 큰 비용을 낳을 수 있어요. 챗봇을 쉽게 끌 수 있는 방법을 마련해 두세요.

## 자주 묻는 질문 (FAQ)

### AI 모델 비용을 내야 하나요?

이 버전은 필요 없어요. 매처는 모델이나 네트워크 없이 작동해요. 호스팅과 채팅 플랫폼에는 각자의 약관이 있어요.

### 주문 상태를 확인할 수 있나요?

지금 코드로는 안 돼요. 주문 시스템 연결과 질문자가 누구인지 확인하는 방법이 필요하므로 처음에는 사람에게 넘기세요.

### 답변은 몇 개로 시작해야 하나요?

자주 받고 매번 같은 방식으로 답할 수 있는 질문만 넣으세요. 짧고 정확한 목록이 유지하기 쉬워요.

### 두 주제가 일치하면 어떻게 되나요?

코드는 확실치 않다고 답하고 주제 목록을 보여 줘요. 두 답 중 하나를 추측하는 것보다 다시 묻는 편이 나아요.
