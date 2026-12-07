---
id: prompts
title: 프롬프트 템플릿 해부: 약한 프롬프트에서 강한 프롬프트로
description: 약한 프롬프트 하나를 뜯어 보고, 여섯 줄 템플릿과 일곱 가지 습관으로 다시 만들어요. 증상과 해결책 표로 약한 AI 답변을 진단하는 법도 배워요.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: 프롬프트 | 프롬프트 템플릿 | 프롬프트 엔지니어링 | AI 글쓰기 | 문제 해결
value: 어떤 변경이 어떤 증상을 고치는지 보여 주는 실제 전후 프롬프트 해부, 그리고 다시 쓸 수 있는 여섯 줄 템플릿이에요.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: 한 줄짜리 약한 프롬프트와 개선된 프롬프트를 나란히 비교하고, 가장 중요한 네 가지 변경점을 보여 주는 그림
---

약한 AI 답변은 대부분 모델이 약해서가 아니라 프롬프트가 빈약해서 나와요. "우리 새 앱에 대한 글을 써 줘"는 일곱 단어뿐이라서, 모델이 독자, 분량, 말투, 기능을 모두 짐작해야 해요. 이 페이지는 그 프롬프트 하나를 뜯어 보고, 네 단계로 다시 만들고, 각 단계가 무엇을 고치는지 보여 줘요.

![한 줄 프롬프트를 네 단계로 다시 만들기|전후 비교예요. 오른쪽 프롬프트는 사실, 독자, 형식, 그리고 빠진 정보를 위한 탈출구를 제공해요.](/img/resources/prompt-template-cheat-sheet.svg)

## 해부

### 전

```
Write a post about our new app.
```

모델이 짐작해야 하는 것: 누가 읽는지, 앱이 무엇을 하는지, 글이 얼마나 긴지, 어떤 말투를 쓸지, 어떤 주장을 해도 되는지. 짐작해야 하는 모델은 길고 일반적인 글을 쓰면서 여러분이 만들지도 않은 기능을 넣는 경우가 많아요. 이건 프롬프트 문제라서 도구를 바꾸지 않고도 고칠 수 있어요.

### 후

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

이 페이지를 위해 직접 쓴 예시예요. 이 프롬프트는 약 100단어라서 한 줄짜리보다 몇백 토큰이 더 들어요. 세는 방법은 [토큰 가이드](@res:tokens)를 보세요.

### 무엇이 왜 바뀌었나

| 변경 | 보이는 곳 | 도움이 되는 이유 |
| --- | --- | --- |
| 사실을 제공함 | "Facts" 블록 | 모델은 여러분의 제품을 알 수 없어요. 사실이 없으면 지어내요. |
| 독자를 밝힘 | "small shops, not technical" | 단어 선택, 분량, 세부 수준이 독자를 따라가요. |
| 형식과 제한 | "90 words, three bullets" | 몇 초 만에 확인할 수 있는 결과를 얻어요. |
| 빠진 사실을 위한 탈출구 | "write UNKNOWN" | 모델에게 지어내는 것 말고 안전한 선택지가 생겨요. |

역할 줄은 이 목록에서 가장 작은 변경이에요. 말투에는 조금 도움이 돼요. 힘든 일은 사실과 탈출구가 해요.

## 템플릿을 한 줄씩

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **역할(Role).** 무엇인가: 모델이 누구처럼 행동해야 하는지 짧게 설명한 것. 이유: 어휘와 수준이 정해져요. 확인 방법: 답변의 첫 두 문장을 읽어 보세요. 그 사람처럼 들리나요?
- **목표(Goal).** 무엇인가: 결과물의 목적. 이유: "알리기 위해"와 "설득하기 위해"는 서로 다른 초안으로 이어져요. 확인 방법: 출력이 무엇을 위한 것인지 한 문장으로 말할 수 있나요?
- **컨텍스트(Context).** 무엇인가: 모델이 알 수 없는 사실과 자료. 이유: 짐작을 여러분의 데이터로 바꿔요. 확인 방법: 답변의 주장마다 형광펜을 긋고 컨텍스트에서 찾아보세요.
- **작업(Task).** 무엇인가: 해야 할 단 하나의 일. 이유: 섞인 작업은 섞인 결과를 내요. 확인 방법: 답변이 정확히 한 가지 일만 하나요?
- **형식(Format).** 무엇인가: 구조, 분량, 말투. 이유: 출력을 확인하고 재사용할 수 있게 돼요. 확인 방법: 단어와 글머리 기호를 세어 보세요.
- **품질 기준(Quality bar).** 무엇인가: 규칙, 그리고 "모른다"고 말해도 된다는 허락. 이유: 지어낸 사실이 줄어요. 확인 방법: 사실 하나를 일부러 빼고 테스트해서 답변이 UNKNOWN이라고 하는지 확인하세요.

## 일곱 가지 습관

1. **목표와 독자를 밝히세요.** 없으면 모델은 특정한 누구도 아닌 사람을 위해 써요.
2. **모델이 알 수 없는 컨텍스트를 더하세요.** 이름, 숫자, 정책, 붙여 넣은 원문 같은 것들이에요.
3. **정확한 출력 형식과 분량을 설명하세요.** "세 열짜리 표", "150단어"처럼요.
4. **스타일이 중요하면 예시를 한두 개 넣으세요.** 예문 하나가 형용사보다 말투를 빨리 가르쳐요.
5. **큰 작업은 단계로 나누세요.** 먼저 개요, 그다음 초안, 마지막에 편집이에요. 다음 단계로 가기 전에 각 단계를 확인하세요.
6. **좋은 결과가 어떤 모습인지 정의하세요.** "확실하지 않으면 말해 줘"를 포함하세요.
7. **구체적인 피드백으로 반복하세요.** "두 번째 글머리 기호를 줄이고 '혁명적'이라는 단어를 빼 줘"가 "다시 해 줘"보다 나아요. [프롬프트 엔지니어링 가이드](@guide:prompt-engineering-guide)에서 더 깊이 다뤄요.

## 약한 답변 진단하기

| 증상 | 해결 |
| --- | --- |
| 너무 일반적이에요 | 독자와 구체적인 상황을 더하세요 |
| 형식이 틀려요 | 구조와 분량을 지정하세요 |
| 너무 길어요 | 단어 수나 항목 수를 정하세요 |
| 지어낸 사실이 있어요 | 원문 텍스트를 제공하고 "모른다"를 허용하세요 |
| 규칙을 무시해요 | 규칙을 끝에, 짧고 명확하게 넣으세요 |
| 일관성이 없어요 | 예시와 체크리스트를 더하세요 |

## 흔한 실수

- 긴 문서를 붙여 넣고 그 문서에 대해 모호하게 묻기.
- 프롬프트 하나에 목표를 다섯 개 주기.
- 스타일을 형용사로만("전문적이면서 재미있게") 설명하고 예시는 없음.
- 모델이 알 수 없는 사실을 물어보고 그 답을 믿기.
- 프롬프트를 바꾸지 않고 같은 프롬프트를 계속 다시 돌리기.
- 운 좋은 답변 하나를 증거로 여기기. 프롬프트를 믿기 전에 몇 번 돌려 보세요.

## 더 깊이 알아보기

**순서가 중요해요.** 긴 원문을 먼저 놓고 질문을 그 뒤에 두면 반대보다 더 잘 되는 경우가 많아요. Anthropic의 [prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)는 명확한 지시, 예시, 구조화된 태그 같은 패턴의 기본 참고 자료예요.

**재사용하는 지시는 시스템 프롬프트에 넣으세요.** 같은 역할과 규칙을 매번 붙여 넣는다면 시스템 프롬프트로 옮기세요. 시스템 프롬프트 설명 글을 참고하세요. 변하지 않는 텍스트는 캐시할 수도 있어요. [프롬프트 캐싱](@guide:caching)을 보세요.

**프롬프트도 코드처럼 테스트하세요.** 실제 입력 다섯 개와 기대하는 출력을 보관하세요. 프롬프트를 고칠 때마다 다시 돌려 보세요. 한 사례를 고친 변경이 다른 사례를 깨뜨릴 수 있는데, 고정된 테스트 세트가 있어야만 그걸 알 수 있어요.

**이 조언이 맞지 않는 경우:** 짧은 사실 질문에는 템플릿이 필요 없어요. "이 오류가 무슨 뜻이에요?" 같은 빠른 질문에는 평범한 한 문장이면 충분해요. 지나치게 세세하게 지정하면 출력이 뻣뻣해질 수도 있으니, 도움이 되지 않는 줄은 빼세요.

## 자주 묻는 질문 (FAQ)

### 역할 줄이 매번 필요한가요?

아니요. 말투에는 자주 도움이 되지만, 보통은 사실, 형식, 빠진 정보를 위한 탈출구가 더 중요해요.

### 프롬프트는 얼마나 길어야 하나요?

사실과 제약을 담는 데 필요한 만큼, 그 이상은 아니에요. 위의 예시는 약 100단어예요.

### 제가 주지 않은 사실을 모델이 왜 계속 덧붙이나요?

모델은 기본적으로 빈틈을 채워요. "위의 사실만 사용해"라고 말하고 UNKNOWN을 허용하세요. 그리고 중요한 주장은 직접 확인하세요. 왜 이런 일이 생기는지는 [환각 가이드](@guide:hallucination)에서 설명해요.

### 같은 템플릿을 어떤 AI 도구에서든 쓸 수 있나요?

네, 일반 텍스트이니까요. 도구마다 긴 입력과 지시를 조금씩 다르게 다루니, 실제 예시로 테스트하세요.

### 회사 데이터를 프롬프트에 붙여 넣어도 안전한가요?

항상 그렇지는 않아요. 비공개 내용을 붙여 넣기 전에 도구가 대화를 어떻게 쓰는지 확인하세요. 기본 사항은 [안전 가이드](@guide:safety)에서 다뤄요.

## 출처 (2026-12-02 확인)

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## 함께 보면 좋은 글

- [더 나은 프롬프트 쓰는 법](@guide:prompts)
- [프롬프트 엔지니어링 가이드](@guide:prompt-engineering-guide)
- 시스템 프롬프트 설명
- [토큰에 대한 오해와 세는 법](@res:tokens)
- [AI 환각 쉽게 이해하기](@guide:hallucination)

## 인쇄용 체크리스트 {#print}

### 빈칸 채우기 템플릿

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### 일곱 가지 습관

- [ ] 목표와 독자를 밝혔어요.
- [ ] 모델이 알 수 없는 컨텍스트를 더했어요.
- [ ] 정확한 출력 형식과 분량을 설명했어요.
- [ ] 스타일이 중요해서 예시를 한두 개 넣었어요.
- [ ] 큰 작업을 단계로 나눴어요.
- [ ] "확실하지 않으면 말해 줘"를 포함해 좋은 결과가 어떤 모습인지 정의했어요.
- [ ] "다시 해 줘"만 말하지 않고 구체적인 피드백으로 반복할 거예요.

### 약한 답변 진단하기

- [ ] 너무 일반적이에요: 독자와 구체적인 상황을 더했어요.
- [ ] 형식이 틀려요: 구조와 분량을 지정했어요.
- [ ] 너무 길어요: 단어 수나 항목 수를 정했어요.
- [ ] 지어낸 사실이 있어요: 원문 텍스트를 제공하고 "모른다"를 허용했어요.
- [ ] 규칙을 무시해요: 규칙을 끝에, 짧고 명확하게 넣었어요.
- [ ] 일관성이 없어요: 예시와 체크리스트를 더했어요.

### 보내기 전에

- [ ] 비밀번호, 비공개 고객 데이터, 기밀 파일이 없어요.
- [ ] 이 도구가 내 대화를 어떻게 쓰는지 알아요.
- [ ] 중요한 사실은 직접 확인할 거예요.
