---
id: ai-writing-detectors
title: AI 글 감지기의 신뢰성: 점수가 증명할 수 있는 것
seo_title: AI 글 감지기는 얼마나 믿을 수 있을까?
description: AI 글 감지기는 증거가 아니라 추정치를 줄 뿐이에요. 공개된 테스트 결과, 오탐이 중요한 이유, 표시된 글을 공정하게 검토하는 방법을 정리했어요.
order: 235
category: basics
tags: AI 감지기|오탐|학업 윤리
tagkeys: ai-detectors|false-positives|academic-integrity
flow: 점수 확인>단서로만 보기>다른 증거 모으기>글쓴이와 대화>공정하게 결정
glance: 점수의 의미=증거가 아닌 추정|가장 큰 위험=실제 글쓴이를 의심|더 나은 증거=초안, 출처, 대화
anchors: AI 글 감지기|AI 감지기 정확도|AI 감지기 오탐|AI 텍스트 판별 신뢰성
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: 초급
value: 가정한 오류율에서 표시된 글 중 몇 건이 실제 글쓴이에게 돌아가는지 보여주는 실행 가능한 기저율 계산기와 공정한 검토 체크리스트.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26%와 9%. OpenAI가 영어 테스트 세트에서 자사 분류기에 대해 공개한 수치예요. 이 분류기는 AI가 쓴 글의 26%를 "likely AI-written"(AI가 썼을 가능성이 높음)으로 표시했고, 사람이 쓴 글의 9%에도 같은 표시를 붙였어요. OpenAI는 낮은 정확도를 이유로 2023년 7월 20일에 이 도구를 철회했어요.

이는 오래된 도구 하나의 이야기라서 지금의 모든 제품을 설명하는 수치는 아니에요. 그래도 교훈은 그대로예요. **AI 글 감지기**는 글에 대한 추측을 돌려줄 뿐이에요. 누가 썼는지 지켜본 것이 아니에요. 점수는 더 살펴볼 이유로만 쓰고, 증거 그 자체로 삼지 마세요.

## 감지기가 알 수 있는 것과 알 수 없는 것

감지기는 완성된 글을 읽고, 그 패턴을 예시에서 배운 패턴과 비교해요. 글이 쓰이는 현장에 없었고, 초안이나 메모, 글쓴이를 볼 수 없어요.

| 결과가 시사할 수 있는 것 | 결과가 보여 주지 않는 것 |
|---|---|
| 표현이 도구가 기계 생성으로 보는 글과 비슷함 | 누가 그 단어들을 입력했는지 |
| 이 부분은 다시 볼 만할 수 있음 | 규칙을 어겼다는 것 |
| 이 버전의 글에 대한 도구의 추정 | 이 과제에서 AI 도움이 허용됐는지 |
| 점수가 낮아도 확실한 것은 없음 | 사람이 썼다는 것 |

마지막 두 줄은 잊기 쉬워요. 학생이 허용된 도구를 쓰고 그 사실을 밝혔을 수도 있어요. 낮은 점수도 증명서가 아니에요.

## 공개된 테스트에서 드러난 것

- **여러 도구를 비교한 테스트.** Weber-Wulff 연구팀은 ChatGPT 시대의 글로 공개 도구 12개와 상용 시스템 2개를 시험했어요. 도구들이 정확하지도 신뢰할 만하지도 않다고 결론 내렸고, 글을 사람이 쓴 것으로 표시하는 경향이 있었어요.
- **영어가 모국어가 아닌 글쓴이.** Liang 연구팀은 널리 쓰이는 감지기 여러 개를 시험했어요. 영어가 모국어가 아닌 사람의 글은 일관되게 AI 생성물로 잘못 분류된 반면, 원어민의 글은 정확히 식별됐어요. 저자들은 평가나 교육 현장에서 주의하라고 권했어요.
- **ChatGPT를 만든 회사.** 교육자를 위한 OpenAI 도움말은 자체 연구에서 감지기가 학생에 대한 판단에 쓸 만큼 신뢰할 수 있다고 나타나지 않았다고 밝혀요. 사람의 글이 AI 생성물로 표시되는 경우가 있다고도 경고해요.
- **짧거나 특이한 입력.** OpenAI는 자사 분류기가 짧은 글에서 신뢰할 수 없고, 영어 이외의 언어에서는 더 나쁘며, 코드에서도 신뢰할 수 없다고 보고했어요.

이 연구들은 2023년의 것이에요. 이후 도구와 모델은 양쪽 방향으로 모두 변했어요. 결과는 현재 순위가 아니라 알려진 실패 유형의 증거로 보세요. 검토 중인 도구가 있다면, 정확도 주장이 어떤 언어, 글 길이, 글쓴이 집단에서 시험됐는지 물어보세요.

## 작은 오류율도 사람에게 피해를 주는 이유

중요한 숫자는 두 개예요. **오탐률**(거짓 양성률)은 사람이 쓴 글 중 표시되는 비율이에요. **탐지율**은 AI 글 중 표시되는 비율이에요. 둘 중 어느 것도 표시된 특정 글이 정말 AI가 쓴 것일 확률을 알려 주지 않아요. 그 확률은 전체 글 중 AI 글이 얼마나 흔한지에도 달려 있어요.

밴더빌트 대학교는 2023년 Turnitin의 AI 감지기를 끄면서 이 점을 지적했어요. Turnitin이 주장한 1% 오탐률을 언급했는데, 대학이 2022년에 제출한 75,000건의 과제에 적용하면 약 750건이 잘못 표시됐을 수 있다는 계산이에요.

아래 짧은 스크립트로 직접 가정을 넣어 볼 수 있어요. 모든 입력값은 설명용으로 지어낸 것이고, 어떤 제품도 측정한 값이 아니에요.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

출력은 다음과 같아요.

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

세 줄 모두 도구는 똑같고, AI 글의 비율만 바뀌었어요. 마지막 줄에서는 표시된 글쓴이의 절반 이상이 아무 잘못도 하지 않았어요. 현실에서는 이 비율을 알기 어렵기 때문에, 한 사람에 대한 확률은 계산할 수 없어요.

## 표시가 나왔을 때 공정하게 처리하는 방법

교사, 편집자, 관리자에게 표시는 절차의 끝이 아니라 시작이어야 해요.

1. 사용한 도구, 날짜, 검사한 글, 결과의 정확한 문구를 기록하세요.
2. 적용되는 규칙을 확인하세요. AI 도움이 금지였나요, 제한적 허용이었나요, 밝히면 허용이었나요?
3. 인용된 출처를 열어 보세요. 지어낸 참고문헌은 직접 확인할 수 있어요. [AI가 없는 것을 지어내는 이유](@guide:hallucination)를 참고하세요.
4. 초안, 메모, 버전 기록을 요청하되, 모두가 보관하지는 않는다는 점을 기억하세요.
5. 주장과 그것을 어떻게 쌓았는지 글쓴이와 이야기하세요. 어떤 결정을 내리기 전에 답할 기회를 주세요.
6. 이의 제기를 포함해 공개된 절차를 따르세요. 점수만으로 판정하지 마세요.

시드니 대학교의 학생 안내 페이지는 학업 윤리 사안에서 감지기 점수만이 증거로 쓰이지는 않는다고 밝혀요. 다른 기관은 각자의 절차가 있으니 소속 기관의 것을 읽으세요.

개인정보도 생각하세요. 누군가의 글을 제3자 웹사이트에 붙여 넣으면 그 회사에 보내는 것이에요. 밴더빌트는 불분명한 데이터 처리도 우려 사항으로 꼽았어요. 먼저 기관이 승인한 도구와 [AI 개인정보 체크리스트](@guide:ai-privacy-checklist)를 확인하세요.

## 내 글이 표시됐다면

당황하지 말고, 아무것도 지어내지 마세요. 어떤 도구를 썼는지, 결과가 무엇이었는지, 다른 증거는 무엇인지 물어보세요. 초안, 메모, 출처, 파일 기록을 모으고, 자신의 생각 과정을 말로 설명하세요. 어떤 식으로든 AI를 썼다면 정확히 어떻게 썼는지 말하세요.

감지기를 이것저것 돌려 가며 점수가 떨어질 때까지 글을 고치지 마세요. 증거를 바꿔 버릴 뿐이고, 누가 썼는지에 대해 아무것도 알려 주지 않아요. 앞으로는 수업 규칙을 익히고 기록을 남기세요. [학교 규칙을 지키며 에세이에 AI 쓰는 법](@guide:ai-essay-rules)에 정리되어 있어요.

## 더 깊이 알아보기

**정확도는 숫자 하나가 아니에요.** 도구는 표시를 줄이도록 조정할 수 있어요. 그러면 실제 글쓴이를 의심하는 일은 줄지만 AI 글을 더 많이 놓쳐요. 한쪽 수치만 말하는 판매사는 이야기의 절반만 하는 거예요.

**혼합 저작.** 많은 글은 일부는 사람이, 일부는 도구가 쓴 거예요. 여기엔 문법 제안, 저기엔 번역한 문장 하나처럼요. "이걸 AI가 썼나?"에는 예/아니요 답이 없을 수 있어요. 허용되는 도움을 명확히 정한 정책이 문체에 대한 판정보다 잘 작동해요.

**평가 설계.** 단계별 초안, 짧은 구두 후속 질문, 수업 활동과 연결된 문제는 학습의 직접적인 증거가 돼요. 학생에게 미리 알려 줄 수 있어요.

**챗봇에게 판정 맡기기.** ChatGPT에게 어떤 구절을 자기가 썼는지 묻는 것은 검사가 아니에요. OpenAI는 그런 답에는 믿을 만한 근거가 없고 지어낸 것일 수 있다고 말해요.

**이미지는 별개의 문제예요.** 글 감지기는 그림에 대해 아무것도 말해 주지 않아요. [이미지가 AI 생성물인지 구별하는 방법](@guide:spot-ai-images)을 참고하세요. 일상 습관은 [AI 안전하게 사용하기](@guide:safety), 학습 도움은 [학생용 AI 도구](@guide:ai-tools-for-students)를 읽어 보세요.

## 자주 묻는 질문 (FAQ)

### AI 감지기로 누군가 AI를 썼다는 것을 증명할 수 있나요?

아니요. 글만 보고 추정할 뿐이에요. 증명이나 공정한 판정에는 공개된 절차에 따른 본인의 설명, 초안, 확인 가능한 오류 같은 다른 증거가 필요해요.

### 내가 쓴 글이 왜 표시됐나요?

많은 도구가 결과를 설명하지 않아서 대개는 알 수 없어요. 공개된 연구에 따르면 영어가 모국어가 아닌 사람의 영어 글이 더 자주 잘못 분류됐어요. OpenAI는 정형화되거나 매우 간결한 글도 원인이 될 수 있다고 언급해요.

### 유료 감지기가 무료보다 정확한가요?

가격만으로는 알 수 없어요. 2023년의 여러 도구 비교 연구에는 상용 시스템 2개도 포함됐지만 전체 결론은 비판적이었어요. 내 글과 비슷한 글로 한 독립 검증을 요청하세요.

### 베트남어나 다른 언어에서도 감지기가 작동하나요?

그렇다고 가정하지 마세요. OpenAI는 자사 분류기가 영어 이외의 언어에서 성능이 낮았다고 보고했어요. 다른 도구도 믿기 전에 해당 언어로 검증한 자료를 찾아보세요.
