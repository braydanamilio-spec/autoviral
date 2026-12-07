---
id: ai-privacy-checklist
title: AI 개인정보 설정 체크리스트: 10분 점검
description: ChatGPT, Claude, Gemini용 AI 개인정보 설정 체크리스트예요. 학습, 메모리, 기록, 공유 설정을 약 10분 만에 점검하세요.
date: 2027-01-15
publish_at: 2027-01-15T00:00
order: 126
category: basics
tags: 개인정보|설정|안전
tagkeys: privacy|settings|safety
flow: 설정 열기>학습 확인>메모리 점검>기록 정리>습관 정하기
glance: 소요 시간=약 10분|대상=ChatGPT, Claude, Gemini|핵심=설정과 습관
anchors: AI 개인정보 설정 체크리스트|AI 개인정보 설정|ChatGPT 개인정보 설정|AI 개인정보 체크리스트
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: 초급
verified: 2026-12-02
value: 복사해 쓰는 로컬 가림 처리 스크립트와 녹색·노랑·빨강 데이터 분류표. 2026-12-02에 제공업체 도움말에서 다시 확인한 설정 정보를 바탕으로 해요.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

흔한 오해는 "학습을 껐으니 내 대화는 비공개야"예요. 모델 개선을 끄면 앞으로의 대화가 쓰이는 방식이 바뀔 뿐이에요. 저장된 대화가 삭제되거나, 모든 시스템에서 숨겨지거나, 남이 로그인할 수 있는 계정이 보호되는 것은 아니에요.

이 **AI 개인정보 설정 체크리스트**는 이미 가진 계정을 위한 10분 점검이고, 항목을 묶어 체크할 수 있게 했어요. 메뉴 이름과 기본값은 바뀌니, 단계는 검색어로 삼고 각 제공업체의 현재 도움말에서 확인하세요.

어떤 설정도 민감한 데이터 공유를 위험 없게 만들지 못해요. 최선의 개인정보 보호는 여전히 유출되면 감당 못 할 것은 붙여 넣지 않는 거예요. [AI 안전하게 사용하기](@guide:safety) 가이드와 [ChatGPT 안전할까](@guide:is-chatgpt-safe) 글에서 이 사고방식을 다뤄요.

## 체크리스트

타이머를 맞추고, 사용하는 어시스턴트마다 각 그룹을 점검하세요.

### 그룹 1: 계정

- [ ] 개인, 직장, 학교 계정 중 무엇인지 알아요. 비즈니스·엔터프라이즈 요금제는 별도 약관이 적용되는 경우가 많고, 관리자가 일부 설정을 제어할 수 있어요.
- [ ] 계정에 강력하고 고유한 비밀번호와 2단계 인증이 있어요.
- [ ] 더 이상 필요 없는 공유 링크를 삭제했어요.
- [ ] 연결된 앱, 플러그인, 브라우저 확장 프로그램을 점검하고 안 쓰는 것을 제거했어요.

### 그룹 2: 학습과 메모리

- [ ] 학습 또는 "모델 개선" 설정을 찾아 의도적으로 선택했어요.
- [ ] 메모리 설정을 찾아 대화 간 개인화를 원하는지 정했어요.
- [ ] 어떤 채팅 모드가 임시 또는 시크릿인지 알고, 한 번뿐인 민감한 질문에 써요.

### 그룹 3: 기록

- [ ] 대화를 얼마나 보관할지 정하고, 제품이 제공하면 자동 삭제를 설정했어요.
- [ ] 개인정보가 담긴 오래된 대화를 삭제했어요.
- [ ] 대화를 삭제하면 내 화면에서 사라지지만, 반드시 모든 곳에서 즉시 지워지는 것은 아니라는 점을 이해해요.

### 그룹 4: 습관

- [ ] 붙여 넣지 않을 목록을 적었어요: 비밀번호, 카드·신분증 번호, 건강 정보, 보호 의무가 있는 모든 것.
- [ ] 붙여 넣기 전에 이름, 주소, 계좌번호를 가려요(아래 스크립트).
- [ ] 파일 전체가 아니라 필요한 단락만 붙여 넣어요.
- [ ] 몇 달 뒤 다시 점검하도록 알림을 설정했어요.

## 어시스턴트별 설정 위치

이름은 작성 시점의 각 제공업체 도움말 기준이며, 전에도 이름이 바뀐 적이 있어요.

| 어시스턴트 | 확인할 곳 | 도움말 내용 | 출처 |
| --- | --- | --- | --- |
| ChatGPT | 설정의 Data controls | 개인용 Free, Plus, Pro에서는 모델 개선용 공유가 기본으로 켜져 있어요. "Improve the model for everyone"을 꺼도 기록은 남아요. 메모리는 별도 설정이에요. 임시 채팅은 기록, 메모리, 모델 개선에서 빠지지만 안전을 위해 최대 30일 보관될 수 있어요. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | 개인정보 설정 | 개인 요금제(Free, Pro, Max)에서는 대화와 코딩 세션이 Claude 개선에 쓰여도 되는지 선택해요(Model Improvement). 시크릿 채팅은 켜져 있어도 쓰이지 않아요. 신고 표시된 대화는 안전 작업에 쓰일 수 있어요. Claude for Work와 API는 별도 약관이에요. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity(Keep Activity) | 대화를 Google 계정에 저장할지 제어해요. 기본값은 계정과 지역에 따라 달라요. 꺼도 일정 기간 대화가 보관될 수 있어요. 자동 삭제와 "끄고 삭제"가 있어요. 직장·학교 계정은 변경이 안 될 수 있어요. | [Google](https://support.google.com/gemini/answer/13278892) |

## 각 설정이 하는 일과 하지 않는 일

| 설정 | 보통 하는 일 | 하지 않는 일 |
| --- | --- | --- |
| 학습 거부 | 앞으로의 대화가 모델 개선에 쓰이지 않게 함 | 이미 쓰였거나 저장된 데이터 제거 |
| 메모리 끄기 | 대화 간 개인화 중단 | 그것만으로 과거 대화 삭제 |
| 임시·시크릿 채팅 | 메모리와 학습 사용 생략 | 모든 시스템에서 내용을 안 보이게 함 |
| 대화 삭제 | 내 화면과 기록에서 제거 | 모든 곳의 즉시 삭제 보장 |
| 강력한 계정 보안 | 남이 나로 로그인하는 것을 막음 | 제공업체의 데이터 처리 제어 |

## 더 깊이 알아보기: 먼저 분류하고, 그다음 지우기

무엇을 지키는지 알아야 설정이 도움이 돼요. 세 가지 색 규칙이면 몇 초 만에 결정할 수 있어요.

| 색 | 예시 | 규칙 |
| --- | --- | --- |
| 녹색 | 공개된 글, 내가 게시한 글 | 자유롭게 붙여 넣기 |
| 노랑 | 내부 메모, 이름, 초안, 고객 관련 내용 | 가리거나, 임시 모드를 쓰거나, 승인된 업무 계정 사용 |
| 빨강 | 비밀번호, 카드·신분증 번호, 건강 정보, 법규나 계약으로 보호되는 데이터 | 개인용 채팅에는 절대 붙여 넣지 않기 |

이 Python 스크립트는 붙여 넣기 전에 내 컴퓨터에서 눈에 띄는 패턴을 가려요. `scrub.py`로 저장하고 `python3 scrub.py < draft.txt`를 실행하세요.

```python
import re, sys

# Order matters: card numbers first, so the phone pattern does not eat them.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

이름, 도로명 주소, 자유 형식의 비밀은 잡지 못하니 붙여 넣기 전에 결과를 읽으세요. 안전망일 뿐 보장은 아니에요.

위 제공업체 페이지에서 2026-12-02에 확인한, 뜻밖일 수 있는 세부 사항이에요(약관은 바뀌어요).

- **임시 채팅이 보관 기간 0은 아니에요.** OpenAI는 임시 채팅이 모델 개선에는 쓰이지 않지만 안전 목적으로 최대 30일 보관될 수 있다고 해요.
- **피드백 버튼은 대화 전체를 복사할 수 있어요.** Anthropic 페이지에 따르면 좋아요나 싫어요를 누르면 관련 대화가 최대 5년 저장돼요.
- **임시 채팅을 저장하면 상태가 바뀌어요.** OpenAI는 저장한 임시 채팅이 일반 설정을 따른다고 안내해요.
- **붙여 넣은 내용에 지시가 들어 있을 수 있어요.** 문서나 웹페이지의 숨은 글이 어시스턴트를 조종할 수 있는데, 이를 프롬프트 인젝션이라고 해요. 답변도 확인하세요. [환각 가이드](@guide:hallucination)가 방법을 보여 줘요. 앞서 쓴 내용은 대화의 컨텍스트에 남아요([컨텍스트 윈도우 가이드](@guide:context)).

직장에서 AI를 쓴다면 먼저 회사 정책을 따르세요. 개인정보를 아예 넣지 않는 프롬프트는 [프롬프트 가이드](@guide:prompts)와 [프롬프트 엔지니어링 입문](@guide:prompt-engineering-guide)을 보세요. [무료 AI 도구 추천](@guide:best-free-ai-tools) 글은 무료 요금제가 보통 무엇을 맞바꾸는지 짚어요. [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)는 위험을 생각할 때의 중립적인 참고 자료예요.

**이 조언이 맞지 않는 경우:** 관리되는 직장·학교 계정에서는 관리자 정책과 계약이 개인 설정보다 우선하니 먼저 관리자에게 물어보세요. 또 남이 내 계정에 들어오면 어떤 설정도 소용없으니 2단계 인증이 먼저예요.

## 지금 점검하기

무료 [안전 체크리스트](@res:safety)를 인쇄하거나 저장하고, 각 어시스턴트의 설정을 열어 타이머가 도는 동안 그룹을 체크해 나가세요.

## 핵심 정리

- 개인정보 보호는 두 가지예요. 제공업체 설정과 내가 붙여 넣기로 한 것.
- 각 어시스턴트에서 학습 설정, 메모리, 기록, 임시 채팅 모드를 찾으세요.
- 학습 거부는 앞으로의 사용에 영향을 줄 뿐 모든 것을 지우지 않아요.
- 계정 유형이 중요해요. 직장·학교 계정은 다른 규칙을 따라요.
- 붙여 넣기 전에 개인정보를 가리고, 몇 달마다 설정을 점검하세요.

## 자주 묻는 질문 (FAQ)

### ChatGPT가 내 대화로 학습하지 않게 하려면 어떻게 해야 하나요?

ChatGPT의 Data controls 설정에서 모두를 위한 모델 개선 옵션을 끄세요. 임시 채팅도 학습에 쓰이지 않는다고 안내돼요. 메뉴 이름은 바뀌니 OpenAI의 현재 도움말을 확인하세요.

### 학습을 끄면 과거 대화가 삭제되나요?

아니요. 보통 앞으로의 대화 사용에 영향을 주고, 저장된 대화는 삭제할 때까지 남아요. 삭제는 별도 단계예요.

### 시크릿이나 임시 채팅은 완전히 비공개인가요?

아니요. 이 모드는 보통 메모리와 모델 개선 사용을 생략하지만, 응답을 위해 대화가 처리되고 안전 검토 규칙이 적용될 수 있어요. 비밀을 붙여 넣어도 된다는 뜻이 아니에요.

### 직장이나 학교 AI 계정은 다른가요?

대체로 그래요. 비즈니스·교육 요금제에는 별도 데이터 약관이 있는 경우가 많고 관리자가 설정을 제어할 수 있어요. IT 담당자에게 묻거나 요금제 문서를 읽으세요.

### AI 채팅에 절대 붙여 넣으면 안 되는 것은 무엇인가요?

비밀번호, 금융 계좌번호, 정부 발급 신분증 번호, 고객 기밀 데이터, 법이나 계약상 보호해야 하는 모든 것이에요. 애매하면 가리거나 빼세요.
