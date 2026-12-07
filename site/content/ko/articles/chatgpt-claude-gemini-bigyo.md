---
id: compare
title: ChatGPT vs Claude vs Gemini 비교: 내게 맞는 AI 고르는 법
description: AI 도우미를 고르는 기준표: 작업 적합성, 컨텍스트 크기, 개인정보, 요금 방식, 생태계를 비교하고, 직접 해 보는 3가지 작업 테스트까지 안내해요.
date: 2026-11-26
order: 9
related: context, prompts, free-workflow
value: 판정 표, 가정을 밝힌 토큰 비용 계산 예시, 함정 목록으로 3가지 작업 테스트를 더 빠르고 덜 편향되게 해 줘요.
verified: 2026-12-02
format: head-to-head
opening: question
sources: Claude models overview and pricing (Anthropic docs)|https://platform.claude.com/docs/en/about-claude/models/overview;;OpenAI models (API docs)|https://developers.openai.com/api/docs/models;;Gemini models|https://aistudio.google.com/docs/models;;Data controls FAQ (OpenAI Help)|https://help.openai.com/en/articles/7730893-data-controls-faq;;Is my data used for model training? (Anthropic privacy center)|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework;;Claude plans and pricing|https://claude.com/pricing;;Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;ChatGPT plans|https://chatgpt.com/pricing;;Google AI plans (Gemini)|https://gemini.google/us/subscriptions/?hl=en
---
세 도우미가 모두 내 질문에 유창하게 답한다면, 우리는 정확히 무엇을 비교하고 있는 걸까요? 유창함은 아니에요. 셋 다 갖추고 있으니까요. 실제로 차이를 만드는 것은 다섯 곳에 모여 있고, 그중 대부분은 제품이 아니라 내 상황에 달려 있어요. OpenAI, Anthropic, Google의 모델, 한도, 요금제도 자주 바뀌어서 고정된 순위는 우리가 만든 것이라도 금방 낡아요. 그래서 이 글은 기준표를 먼저 보여 주고, 기준마다 어떻게 판단할지 판정을 내리고, "이럴 땐 이쪽" 안내로 이어 가요. 마지막에는 한 시간짜리 테스트를 드리니, 최종 선택은 내 근거에 맡기세요.

## 기준표 한눈에 보기

| 기준 | 비교할 것 | 답이 있는 곳 | 결정하는 사람 |
| --- | --- | --- | --- |
| 작업 적합성 | 내 작업에서의 어조, 구조, 지시 이행 | 내가 직접 하는 나란히 테스트 | 나 |
| 컨텍스트와 파일 | 입력 크기, 파일 규칙, 한도를 넘을 때의 동작 | [Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI](https://developers.openai.com/api/docs/models), [Gemini](https://aistudio.google.com/docs/models) 모델 페이지 | 내 문서 |
| 개인정보와 데이터 | 학습 설정, 보관 기간, 임시 채팅, 요금제별 차이 | [OpenAI 데이터 제어](https://help.openai.com/en/articles/7730893-data-controls-faq), [Anthropic 학습 데이터 안내](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) | 내 데이터와 내 직장 |
| 요금 방식 | 무료 한도, 정액제와 사용량 기반, 채팅과 API 청구 | 각 제공사의 최신 요금 페이지 | 내 사용량 |
| 생태계 | 커넥터, 앱, API, 이미 쓰는 업무 도구 모음 | 각 제품의 연동 문서 | 내가 매일 쓰는 도구 |

이 표는 점수판이 아니라 지도로 읽으세요. 다섯 행 어디에도 영구적인 우승자는 없어요.

## 기준별 판정

**작업 적합성: 모두에게 맞는 우승자는 없어요.** 도우미마다 문체, 지시를 따르는 정도, 내 자료를 다루는 방식이 달라요. 차이는 실제로 있지만 사람마다 달라요. 퍼즐 벤치마크 점수는 내 말투로 메일을 잘 쓰는지 거의 알려 주지 않아요. 판정: 내 작업으로만 가려져요(아래 테스트 참고).

**컨텍스트와 파일: 숫자를 내 문서에 맞추세요.** [컨텍스트 윈도우](@guide:context)는 모델이 한 번에 고려할 수 있는 텍스트의 양이에요. 윈도우가 크다고 무조건 좋은 것은 아니에요. 긴 입력은 [토큰](@guide:tokens)을 더 쓰고, 응답이 느려질 수 있으며, 아주 긴 입력 속 정보를 모델이 덜 안정적으로 쓰기도 해요. 채팅 앱과 개발자용 API의 한도가 다른지도 확인하세요. 판정: 페이지에서 가장 큰 숫자가 아니라 내 실제 문서가 필요로 하는 크기를 고르세요.

**개인정보: 원칙은 비슷하고 설정이 달라요.** 제공사마다 모델 학습 설정과 임시 채팅의 동작을 각자 문서로 밝히고 있고, 무료, 유료, 팀, 엔터프라이즈 요금제마다 규칙이 다른 경우가 많아요. 회사나 학교 계정은 개인 계정보다 엄격한 편이에요. 판정: 더 나은 제품은 최신 문서를 읽고 설정까지 마친 쪽이에요. 조직의 정책이 있다면 그것이 먼저예요.

**요금: 헤드라인 가격이 아니라 결제 방식을 비교하세요.** 정액 구독은 예측하기 쉽고, 사용량 기반은 가볍거나 자동화된 사용에 더 쌀 수 있어요. 채팅 구독에는 API 사용이 포함되지 않는 경우가 많고요. 판정: 내 사용량으로 계산해 보세요(계산 예시는 아래 더 깊이 알아보기에 있어요).

**생태계: 실제 결정타인 경우가 많아요.** 아무리 좋은 답도 매번 다섯 군데에 복사해 붙여야 한다면 쓸모가 줄어요. 한 회사의 업무 도구 모음 안에서 산다면 그 도우미가 내장돼 있는지 보세요. 직접 무언가를 만든다면 API, SDK, [MCP](@guide:mcp) 같은 표준을 비교하세요. 판정: 일상의 편의는 순수한 모델 성능보다 이미 쓰는 도구와의 연동이 좌우하는 경우가 많아요.

## A, B, C 중 이럴 땐 이쪽

이 표는 상황마다 무엇을 비중 있게 볼지 짝지어 줘요. 브랜드 이름은 적지 않았으니 제품이 바뀌어도 쓸모가 있어요. 날짜를 밝힌 브랜드별 추천은 바로 뒤의 "필요별 추천"을 보세요.

| 내 상황 | 이런 도우미 쪽으로 | 트레이드오프 |
| --- | --- | --- |
| 가끔 글쓰기와 질문 | 무료 한도가 넉넉하고 화면이 가장 편한 쪽 | 메시지 제한, 혼잡한 시간대의 느린 접속 |
| 긴 보고서, 계약서, 녹취록 | 내 가장 긴 실제 파일을 잘리지 않고 받는 쪽 | 토큰이 많을수록 비용이 늘고 활용이 고르지 않을 수 있음 |
| 하루 대부분을 한 업무 도구 모음에서 보냄 | 그 도구 모음에 내장된 쪽 | 한 생태계에 묶임 |
| 민감하거나 규제된 데이터 | 요금제 단위의 데이터 약관과 관리자 통제를 확인할 수 있는 쪽 | 비즈니스 요금제는 더 비쌈 |
| 앱 개발 | 토큰당 API 가격과 내 언어용 SDK가 나은 쪽 | 채팅 구독에는 API 사용이 포함되지 않음 |
| 중요한 질문에 두 번째 의견이 필요함 | 주력과 다른 제공사의 도우미 | 계정 두 개를 관리하고 어떤 데이터를 어디에 넣을지 규칙이 필요 |

둘 이상 쓰는 것도 충분히 정당한 선택이에요. 주력 도우미 하나에 특정 작업용 하나를 더하는 사람이 많고, 무료 요금제 덕분에 부담 없이 시험해 볼 수 있어요. 조합하는 한 가지 방법은 [무료 AI 도구 워크플로](@guide:free-workflow)에 있어요. 코딩 용도는 [코딩은 ChatGPT vs Claude?](@guide:chatgpt-vs-claude-coding)를, 한 제공사 안에서 모델 크기를 고르는 방법은 [어떤 AI 모델을 쓸까](@guide:choosing-an-ai-model)를 참고하세요.

## 필요별 추천

많은 독자가 원하는 분명한 답이에요. 먼저 단서를 읽으세요. **우리는 세 도우미를 직접 나란히 시험해 보지 않았어요.** 아래 추천은 2026-12-06에 읽은 각 제공사의 요금제·가격 페이지와 이 글에서 이미 출처를 밝힌 사실에만 근거해요. 추천은 "공개된 조건상 이 필요에 가장 잘 맞는다"는 뜻이지 "답을 더 잘 쓴다"는 뜻이 아니에요. 가격과 요금제 내용은 자주 바뀌니 결제하기 전에 링크한 페이지를 확인하세요.

| 필요 | 추천 | 이유 (제공사 페이지, 2026-12-06 확인) | 트레이드오프 |
| --- | --- | --- | --- |
| 무료 요금제 | 공개된 조건만으로는 뚜렷한 추천 없음: 셋 다 써 보세요 | [Gemini 요금제 페이지](https://gemini.google/us/subscriptions/?hl=en)는 무료에 "Gemini 이용"과 15 GB 저장 공간만 적고 모델 이름은 밝히지 않아요. [Claude 무료](https://claude.com/pricing)는 Opus와 Claude Code가 빠지고 5시간마다, 매주 "제한된 사용량"이 있어요. [ChatGPT 무료](https://chatgpt.com/pricing)는 Instant용 GPT-6 Luna(컨텍스트 27K)와 제한된 Codex를 적어요. | 셋 모두 무료 요금제의 메시지 한도를 공개하지 않아서, 한도는 걸려 봐야 알 수 있어요. |
| 코딩 | Claude Pro | [Claude Pro](https://claude.com/pricing)(월 결제 $20)에는 Claude Code가 포함되고 Claude 무료에는 없어요. ChatGPT Plus에도 Codex가 포함되지만, 가져온 페이지에는 가격이 보이지 않았어요. | ChatGPT(Codex, 무료는 제한)와 Google(Antigravity, 무료와 AI Plus는 제한)도 코딩 에이전트를 함께 제공하니, 쓰는 편집기와 저장소에 맞춰 고르세요. [코딩은 ChatGPT vs Claude?](@guide:chatgpt-vs-claude-coding)를 보세요. |
| 긴 문서 | Claude | [Claude 요금제 페이지](https://claude.com/pricing)는 무료를 포함한 모든 요금제에서 컨텍스트 윈도우가 최대 1M(모델마다 다름)이라고 적어요. ChatGPT는 추론용으로 256K(Plus)에서 400K(Pro)를 적고, Gemini 요금제 페이지는 컨텍스트 윈도우 100만 토큰을 적지만 어느 요금제에서 쓸 수 있는지는 분명하지 않아요. | 큰 윈도우도 토큰과 주의력을 써요. 붙여 넣는 내용을 줄이세요. |
| 개인정보와 데이터 제어 | Claude Team, 또는 직장이 승인한 요금제 | [Claude 요금제 페이지](https://claude.com/pricing)는 Team과 Enterprise가 기본적으로 내 데이터를 학습에 쓰지 않는다고 적어요. Claude와 ChatGPT의 개인 요금제는 둘 다 학습에 쓰지 않으려면 직접 끄는 방식(옵트아웃)이에요. | 개인 요금제는 학습을 내가 직접 꺼야 하고, 비즈니스 요금제는 좌석당 비용이 더 들어요. |
| 생태계 | Google Workspace 사용자라면 Gemini | [Google AI Pro](https://gemini.google/us/subscriptions/?hl=en)는 Docs, Sheets, Drive, Slides 안의 Gemini를 적어요. Claude Pro는 Microsoft 365 연동을 적으니, Microsoft 중심이라면 Claude도 시험해 보세요. | 깊은 도구 모음 연동은 한 제공사에 묶이게 해요. |
| 가격 | 가장 싼 유료 진입은 Google AI Plus, 약 $20대는 Claude Pro나 Google AI Pro | Google은 AI Plus를 월 $4.99, AI Pro를 월 $19.99로 적어요(미국 페이지). Claude는 Pro를 월 결제 $20, 연 결제 시 월 $17로 적어요. | ChatGPT 가격은 가져온 페이지에 표시되지 않아서 가격으로 순위를 매길 수 없어요. 지역별 가격도 달라요(지역 없이 연 Google 요금제 페이지 [gemini.google/subscriptions](https://gemini.google/subscriptions/)는 열었을 때 VND 가격을 보여 줬어요). |

표 활용법: 가장 중요한 필요를 찾아 그 추천의 무료 또는 월 결제 요금제를 시작하고, 연 결제를 하기 전에 아래 3가지 작업 테스트를 해 보세요. 두 필요가 서로 다른 방향을 가리키면 일상에서는 보통 생태계 행이 이겨요.

## 3가지 작업 나란히 테스트

약 한 시간이면 되고, 의견을 근거로 바꿔 줘요.

1. 내 업무에서 실제 작업 세 가지를 고르세요. 글쓰기 하나, 분석이나 요약 하나, 내 파일이나 긴 입력을 쓰는 하나예요.
2. 작업마다 프롬프트를 하나씩 쓰고 모든 도우미에게 똑같이 쓰세요([프롬프트 작성법](@guide:prompts) 참고).
3. 실제로 결제할 요금제로 각 도우미에서 실행하고 결과를 저장하세요.
4. 각 결과에 1~5점을 매기세요. 가능하면 블라인드로, 친구가 파일을 섞어 어느 도우미의 답인지 모르게 하세요.
5. "더 짧고 격식 있게 바꿔 줘" 같은 후속 요청으로 한 번 더 반복해 수정 요청 처리를 보세요.

| 기준 (1~5점) | 도우미 A | 도우미 B | 도우미 C |
| --- | --- | --- | --- |
| 내용의 정확성 | | | |
| 내 지시를 따르는 정도 | | | |
| 문체와 어조의 적합성 | | | |
| 내 파일이나 분량 처리 | | | |
| 속도와 사용 편의성 | | | |
| 개인정보 안심도 | | | |
| 비용 적합성 | | | |

어떤 결과물이든 사실은 직접 확인하세요. 자신 있는 답이 반드시 옳은 답은 아니에요. 이유는 [AI 환각](@guide:hallucination)에서 설명해요.

## 더 깊이 알아보기: 비용 계산과 편향 함정

### 비용 계산 예시 (가정 명시)

API로 보고서를 요약한다고 해 볼게요. 가정은 이래요. 보고서 한 건당 입력 15,000토큰과 출력 1,000토큰, 월 100건, 가격은 입력 100만 토큰당 $2와 출력 100만 토큰당 $10이에요. Anthropic [가격 페이지](https://platform.claude.com/docs/en/about-claude/pricing)가 Claude Sonnet 5.5에 대해 게시한 가격이고, 2026-12-06에 확인했어요. 입력은 15,000 x 100 = 150만 토큰이라 $3.00, 출력은 1,000 x 100 = 10만 토큰이라 $1.00이므로 합계는 월 약 $4예요. 후보마다 해당 제공사 페이지의 최신 가격과 내 실제 토큰 수로 바꿔 계산하세요([토큰이란](@guide:tokens) 참고). 가볍게 쓴다면 API가 구독보다 쌀 수 있고, 대화형으로 많이 쓴다면 정액제가 유리할 수 있어요.

### 비교를 왜곡하는 함정

- 도우미마다 다른 프롬프트나 다른 모델 등급으로 테스트하는 경우
- 첫 답변만 보고 후속 수정 요청은 보지 않는 경우
- 답변 길이를 품질로 착각하는 경우
- 한 제품의 무료 등급과 다른 제품의 유료 등급을 비교하는 경우
- 제품이 바뀐다는 점을 잊는 경우: 점수 옆에 날짜와 요금제를 적어 두세요.

직장에서 왜 그 도구를 골랐는지 물으면, 자율 지침인 [NIST AI 위험 관리 프레임워크](https://www.nist.gov/itl/ai-risk-management-framework)가 설명에 쓸 용어를 줘요.

**이 조언이 맞지 않는 경우:** 회사가 이미 특정 도구를 지정했거나 내 데이터에는 한 제품만 승인돼 있다면 비교는 의미가 없어요. 일주일에 몇 번만 대화하는 정도라면, 한 시간짜리 테스트는 선택의 무게에 비해 과해요.

다시 쓸 수 있는 비교 점수표가 필요한가요? 무료 [비교 체크리스트](@res:free-workflow)를 내려받아 같은 프롬프트로 두 도우미를 시험해 보세요.

## 핵심 정리

- 순위와 기능표는 금방 낡지만, 기준과 내 테스트는 그렇지 않아요.
- 작업 적합성, 컨텍스트 크기, 개인정보 설정, 요금 방식, 생태계의 다섯 가지를 판단하세요.
- 똑같은 프롬프트로 내 실제 작업 세 가지를 나란히 테스트하고 점수를 매기세요.
- 한도, 요금제, 데이터 정책은 각 제공사의 최신 문서에서 확인하세요.
- 어떤 도우미를 쓰든 사실을 확인하고, 설정을 이해하지 못했다면 민감한 데이터를 붙여 넣지 마세요.

**출처 (2026-12-02 확인, 요금제·가격 페이지는 2026-12-06 확인)**

- [Claude plans and pricing](https://claude.com/pricing)
- [Claude API pricing, Anthropic docs](https://platform.claude.com/docs/en/about-claude/pricing)
- [ChatGPT plans](https://chatgpt.com/pricing)
- [Google AI plans (Gemini)](https://gemini.google/us/subscriptions/?hl=en)

- [Claude models overview and pricing, Anthropic docs](https://platform.claude.com/docs/en/about-claude/models/overview)
- [OpenAI models, API docs](https://developers.openai.com/api/docs/models)
- [Gemini models](https://aistudio.google.com/docs/models)
- [Data controls FAQ, OpenAI Help](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [Is my data used for model training? Anthropic privacy center](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## 자주 묻는 질문 (FAQ)

### 어떤 AI 도우미가 가장 좋은가요?

"가장 좋은" 것은 작업, 예산, 개인정보 요구에 따라 달라서 하나의 정답은 없어요. "필요별 추천" 표에서 필요마다 제공사 페이지에 근거한 출발점을 고른 뒤, 내 업무로 3가지 작업 테스트를 해 보고 점수가 말해 주게 하세요.

### 유료 요금제는 가치가 있나요?

먼저 무료 요금제를 써 보며 메시지 수 제한이나 파일 크기 같은 어떤 한계에 걸리는지 기록하세요. 그 한계가 실제 업무를 막는다면 유료 요금제가 맞을 수 있어요. 결정 전에 제공사의 최신 요금제 내용을 확인하세요.

### 나중에 다른 도우미로 옮길 수 있나요?

가능해요. 가장 좋은 프롬프트를 문서에 저장해 두면 어디서든 다시 쓸 수 있어요. 지난 대화를 내보내거나 삭제하는 방법은 제품마다 다르니 설정을 확인하세요.

### 컨텍스트 윈도우가 크면 답변도 더 좋아지나요?

꼭 그렇지는 않아요. 더 많은 자료를 넣을 수 있다는 뜻일 뿐이고, 매우 긴 입력은 비용이 더 들며 처리가 덜 안정적일 수 있어요. 작업에 필요한 크기만 쓰세요.

### 업무 문서를 붙여 넣어도 안전한가요?

제품, 요금제, 조직의 규칙에 따라 달라요. 데이터와 개인정보 설정을 읽고, 직장의 정책을 따르고, 확실하지 않을 때는 민감한 내용을 지우세요.
