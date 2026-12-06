---
id: get-api-key
title: Gemini API 키나 Claude 키를 안전하게 발급받는 방법
seo_title: Gemini API 키 발급 방법 (Claude 키 포함)
description: Google AI Studio에서 Gemini API 키를, Console에서 Claude 키를 발급받는 방법이에요. 공식 절차, 결제와 데이터 약관, 제한, 첫 점검을 정리했어요.
order: 239
category: workflows
tags: API 키|AI 보안|Gemini API
tagkeys: api-keys|ai-security
flow: 제공사 선택>약관 읽기>키 만들기>제한 걸기>변수 설정
glance: 만드는 곳=공식 콘솔만|Claude 채팅 요금제=API와 별도 청구|첫 번째 규칙=키를 채팅에 붙여 넣지 않기
anchors: Gemini API 키 발급 방법|Gemini API 키|Claude API 키|API 키 만들기
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: 초급
value: 두 제공사의 키 생성 절차를 나란히 놓고, 키를 만들기 전과 직후에 결정할 일을 함께 정리했어요.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T00:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini API 키를 받는 방법은 이래요. **Google AI Studio에 로그인해 [API 키 페이지](https://aistudio.google.com/apikey)를 열고, 키를 만든 뒤 제한을 걸고, 코드 바깥에 보관하세요**. Claude는 Claude Console에 로그인해 API 키 페이지를 열고, Create key를 선택해 만료 기간과 범위를 정한 다음 바로 복사하세요. 키는 한 번만 표시되기 때문이에요. 아래에서는 나중에 키 때문에 당황하지 않도록 도중에 무엇을 결정해야 하는지 설명해요.

버튼 이름과 화면은 바뀌어요. 이 글과 제공사의 페이지가 다르면 제공사를 따르세요.

## 키가 정말 필요한지부터 판단하세요

키는 프로그램이 모델을 호출할 수 있게 해 줘요. 직접 만든 스크립트를 실행하거나, 키를 요구하는 도구를 연결할 때 필요해요. 앱이나 웹사이트에서 대화할 때는 필요 없어요. 개념이 낯설다면 먼저 [API가 무엇인지](@guide:what-is-api) 읽어 보세요. Gemini를 채팅으로 써 보고 싶을 뿐이라면 [Gemini 초보자 가이드](@guide:gemini-beginner-guide)가 더 쉬운 출발점이에요.

| 질문 | Gemini API | Claude API |
| --- | --- | --- |
| 키를 만드는 곳 | Google AI Studio | Claude Console |
| 도구가 읽는 변수 | `GEMINI_API_KEY` 또는 `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| 결제 | 무료 등급 있음. 유료 등급은 결제 설정 필요 | Claude 채팅 요금제와 별도 |
| 키 제한 | Gemini API로 제한하고 출처별로도 제한 | 만료 기간과 워크스페이스 범위 |

## 클릭하기 전에 확인할 것

- **나이와 약관.** Google의 [Gemini API 약관](https://aistudio.google.com/docs/terms)은 사용자가 만 18세 이상이어야 한다고 정해요. 어느 제공사를 고르든 최신 약관을 읽으세요.
- **프롬프트가 어떻게 처리되는지.** 무료 Gemini 서비스에 대해 Google은 프롬프트와 응답을 제품 개선에 사용하고, 사람 검토자가 읽을 수 있으며, 민감 정보, 기밀 정보, 개인정보를 제출하지 말아야 한다고 밝혀요. 유료 서비스는 다르게 처리되고, 약관에는 EEA, 스위스, 영국 사용자를 위한 별도 규칙이 있어요. 또한 그 지역 사용자에게 앱이나 API 클라이언트를 제공할 때는 유료 서비스만 사용할 수 있다고 해요.
- **누가 비용을 내는지.** [Claude 고객센터](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console)는 API 사용료가 유료 채팅 요금제와 별도로 청구된다고 해요. 일부 요금제에는 API 크레딧이 포함될 수 있으니 본인 요금제의 내용을 확인하세요.
- **누구의 계정인지.** 회사나 학교 계정은 키 생성을 막거나 승인을 요구할 수 있어요. 업무 데이터에 개인 키를 쓰지 말고 먼저 물어보세요.

## Gemini API 키 발급받기

1. 주소를 직접 입력하거나 북마크로 Google AI Studio에 들어가 로그인해요.
2. API 키 페이지를 열어요. [공식 키 가이드](https://aistudio.google.com/docs/api-key)에 따르면 키는 여기에서 만들어요. 이미 Google Cloud 프로젝트가 있다면 먼저 AI Studio로 가져와야 할 수도 있어요.
3. 키를 만들고 프로젝트를 선택하거나 확인해요. 화면에서 가능하면 용도를 알 수 있는 이름을 붙여요.
4. 키를 비밀번호 관리자나 시크릿 관리 도구에 복사해요. 메모 앱, 이메일 임시보관함, 나와의 채팅에 두지 마세요.
5. 제한 설정을 확인해요.

Google의 가이드에 따르면 AI Studio에서 새로 만드는 키는 "auth key"로, 서비스 계정에 연결되고 기본적으로 Gemini API로 제한돼요. 제한이 없는 예전 방식의 키는 거부된다고도 해요. 오래된 키를 재사용하는데 호출이 실패한다면 가장 먼저 이 점을 확인하세요. 제한이 없는 키는 Gemini API로만 제한하는 방법이 가이드에 나와 있어요. Google Cloud 사용자 인증 정보 페이지에서 키를 쓸 수 있는 IP 주소나 애플리케이션을 추가로 제한할 수도 있어요.

비용에 대해서는 [결제 페이지](https://aistudio.google.com/docs/billing)에 새 계정은 특정 모델과 한도가 있는 무료 등급에서 시작한다고 되어 있어요. 유료 등급으로 가려면 결제 계정을 연결해야 하고, 확인 시점의 페이지에는 최소 미화 5달러 또는 그에 상당하는 금액의 선불이 안내돼 있었어요. 지출 상한도 설명하는데, 결제 데이터가 늦게 반영되기 때문에 프로젝트 상한을 넘어 요금이 발생할 수 있다고 해요. 상한은 벽이 아니라 지연이 있는 브레이크예요.

## Claude API 키 발급받기

1. [Claude Console](https://platform.claude.com/)에 로그인하거나 그곳에서 계정을 만들어요.
2. API 키 페이지를 열어요.
3. **Create key**를 선택해요. [공식 절차](https://platform.claude.com/docs/en/get-api-key)에 따르면 대화 상자에서 다른 연결 방법을 먼저 제안할 수 있어요.
4. 키 이름을 정하고, 유효 기간, 누구로서 동작할지, 어떤 워크스페이스를 대상으로 할지 선택해요.
5. 즉시 복사해요. Console은 전체 키를 한 번만 보여 줘요. 잃어버리면 새로 만드세요.

[키 참조 문서](https://platform.claude.com/docs/en/manage-claude/api-keys)에 따르면 만료 기간은 생성 후에 바꿀 수 없어요. 주말 실험이라면 짧게 잡으세요. 사람이 지켜보지 않는 작업이라면 만료 없음을 고르기 전에 누가 키를 교체할지 정하세요. 같은 문서는 나만 실행하는 도구에는 개인 키를, 공유하거나 무인으로 돌리는 작업에는 서비스 계정 키를 권장해요.

Create key 버튼이 없거나 회색이라면 역할에 권한이 없거나 조직 관리자가 키 생성을 꺼 놓았을 수 있어요. 관리자에게 물어보세요. 동료의 키를 빌리지 마세요.

수명이 긴 키가 아예 필요 없을 수도 있어요. [Anthropic의 인증 페이지](https://platform.claude.com/docs/en/manage-claude/authentication)는 내 컴퓨터에서는 키를 만드는 대신 명령줄 도구로 로그인할 수 있다고 해요. 다만 `ANTHROPIC_API_KEY`가 설정되어 있으면 이 로그인보다 우선한다는 점에 유의하세요.

## 프로그램에 키 넘기기

두 제공사 모두 환경 변수를 안내해요. bash나 zsh에서는 다음 명령이 값을 화면에 보이지 않고, 명령 기록에도 남기지 않고 읽어 들여요.

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

첫 줄을 실행한 뒤 키를 붙여 넣고 Enter를 누르세요. Claude는 두 줄 모두 `ANTHROPIC_API_KEY`를 쓰면 돼요. 변수는 해당 터미널 세션 동안만 유지되는데, 실험할 때는 오히려 좋아요. Windows에서는 환경 변수 설정에서 지정한 뒤 새 터미널을 여세요.

Gemini 쪽에는 함정이 하나 있어요. Google에 따르면 `GOOGLE_API_KEY`와 `GEMINI_API_KEY`가 둘 다 설정되어 있으면 `GOOGLE_API_KEY`가 우선해요. 거기에 오래된 값이 남아 있으면 새 키가 고장 난 것처럼 보일 수 있어요.

값을 출력하지 않고 변수가 있는지 확인하려면 다음을 실행하세요.

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

이것은 변수가 비어 있지 않다는 것만 증명해요. 키가 유효하다는 뜻은 아니에요. 유효성은 [Claude 시작하기](https://platform.claude.com/docs/en/get-started)처럼 제공사의 빠른 시작 문서를 따라 아주 작은 요청을 보내 확인하세요. 시스템을 깔끔하게 유지하려면 라이브러리는 [파이썬 가상 환경](@guide:python-venv) 안에 설치하세요.

세션보다 오래 키를 보관하기, `.env` 파일 사용하기, Git에 넣지 않기, 유출 대응은 별개의 주제예요. [API 키 안전하게 보관하는 법](@guide:api-key-safety)에서 단계별로 다뤄요. 첫 커밋 전에 읽어 보세요.

## 첫 호출이 실패할 때

| 보이는 현상 | 확인할 곳 |
| --- | --- |
| 인증 오류 | 변수가 비었음, 이름 오류, 불필요한 공백, 만료되었거나 비활성화된 키 |
| 권한 오류 | 역할, 워크스페이스, 키 제한 |
| 워크스페이스 헤더를 언급하는 오류 | 범위가 조직 전체인 Claude 키 |
| 요청이 너무 많음 | 등급의 속도 제한이나 할당량 |
| 결제 또는 크레딧 메시지 | 해당 프로젝트나 계정의 결제 설정 |

"요청이 너무 많음" 응답이 반복되면 [429 속도 제한과 백오프](@guide:rate-limit-429)를 참고하세요. 도움을 요청할 때는 오류 유형과 요청 ID를 보내고, 키는 절대 보내지 마세요.

## 더 깊이 알아보기

**용도마다 키 하나.** 테스트용과 실제용 키를 나누면 하나를 꺼도 다른 하나는 멀쩡해요. Anthropic의 [모범 사례 글](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure)은 이와 함께 사용량과 로그 페이지를 살펴보라고 권해요.

**서드파티 도구.** 남의 웹사이트나 앱에 키를 붙여 넣으면 상대가 내 계정으로 비용을 쓸 수 있게 돼요. Anthropic은 개발자를 신뢰할 때만 그렇게 하라고 조언해요. 낯선 사람이 무료나 싼 키를 주겠다고 하면 거절하고 물러나세요.

**앱에 키를 담아 배포하지 마세요.** Google의 가이드는 웹이나 모바일 앱에 키를 하드코딩하지 말라고 해요. 앱과 제공사 사이에 직접 만든 서버를 두세요.

**반복 실행 전에 추정하세요.** 재시도하거나 예약 실행되는 스크립트는 한 번의 테스트보다 훨씬 많이 쓸 수 있어요. [토큰이 어떻게 계산되는지](@guide:tokens)와 [에이전트 비용이 왜 불어나는지](@guide:agent-cost)를 알아 두세요. 무언가를 무인으로 두기 전에 계정에서 제공하는 지출 한도를 설정하세요.

**안 쓰는 것은 없애세요.** Claude Console에서는 키를 비활성화(되돌릴 수 있음)하거나 삭제(영구적)할 수 있어요. Google은 아직 사용 중인 오래된 키를 비활성화하기 전에 대체 키를 만들어 배포하라고 권해요. 키가 유출됐다면 가동 시간보다 신속한 대응을 우선하세요.

## 자주 묻는 질문 (FAQ)

### Gemini API 키는 무료인가요?

Google은 사용할 수 있는 모델과 속도 제한이 한정된 무료 등급을 안내해요. 한도와 자격은 바뀔 수 있으니 믿고 쓰기 전에 내 계정의 결제 페이지를 읽으세요.

### Claude 유료 채팅 요금제에 API 키가 포함되나요?

API는 유료 채팅 요금제와 별도로 청구돼요. 키는 Claude Console에서 만들어요. 요금제에 API 크레딧이 포함되는지 확인하세요.

### Claude 키를 복사하지 않고 창을 닫았어요. 다시 볼 수 있나요?

아니요. 전체 키는 한 번만 표시돼요. 쓰지 않은 키는 삭제하고 새로 만드세요.

### 같은 키를 컴퓨터 두 대에서 써도 되나요?

기술적으로는 동작하지만 키를 나누면 추적과 차단이 쉬워요. 사람마다 자기 키를 주세요.

### 코드를 디버깅하려고 챗봇에 키를 붙여 넣어도 되나요?

안 돼요. 자리표시자로 바꾸세요. 이미 붙여 넣었다면 새 키를 만들고 기존 키를 폐기하세요.
