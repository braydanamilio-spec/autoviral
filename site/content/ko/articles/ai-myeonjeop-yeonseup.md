---
id: ai-interview-practice
title: AI로 면접 연습하기: 미니 프로젝트
seo_title: AI로 취업 면접 연습하기 미니 프로젝트
description: AI로 취업 면접을 예행연습해요. 경험 사례집을 만들고, 한 번에 한 질문씩 모의 면접을 하고, 작은 오프라인 파이썬 스크립트로 답변을 점검해요.
order: 233
category: workflows
tags: 모의 면접|AI 면접 연습|구직
tagkeys: interview-practice|mock-interview|job-search
flow: 채용 공고 읽기>실제 경험 쓰기>모의 면접>답변 점검>소리 내어 반복
glance: 시간=저녁 한 번 정도|필요한 것=채용 공고와 실제 사례 4개|위험=외운 답이나 지어낸 답
anchors: AI로 면접 연습|AI 모의 면접|면접 연습 프롬프트|STAR 기법 연습
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: 초급
value: 복사해 쓰는 모의 면접관 프롬프트와, 빠진 STAR 요소, 영어 "we"에 치우친 답, 증명할 수 없는 숫자를 표시하는 실행 가능한 오프라인 점검 도구.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

면접이 며칠 남았는데 연습을 도와줄 사람은 없고, 답변이 뒤죽박죽 나올 것 같은 기분이 들어요. **AI로 면접 연습**은 이렇게 하면 돼요. 채용 공고를 주고, 면접관이 되어 한 번에 질문 하나씩 하게 하고, 소리 내어 답한 다음에야 피드백을 요청하세요. 실제 경험만 쓰세요. AI는 연습 상대일 뿐, 합격 여부를 판단하는 심판이 아니에요.

이 미니 프로젝트는 저녁 한 번이면 돼요. 끝나면 작은 사례집, 모의 면접 대화 기록 하나, 글로 쓴 답변을 점검하는 스크립트가 생겨요.

## 만들 것

| 구성 요소 | 무엇인가 | 완료 기준 |
| --- | --- | --- |
| 질문 목록 | 채용 공고에서 뽑은 질문 | 각 질문이 요구 사항과 연결됨 |
| 사례집 | 내 삶의 실제 사례 네 개 | 각각 짧은 요소 네 개가 있음 |
| 모의 면접 | 한 번에 한 질문씩 하는 대화 | 다섯 질문에 소리 내어 답함 |
| 점검 도구 | 오프라인 파이썬 스크립트 | 모든 표시를 고쳤거나 설명할 수 있음 |

이력서는 별도의 일이에요. 아직 손봐야 한다면 먼저 [정직한 AI 이력서 편집](@guide:ai-resume-builder) 가이드로 하세요. 여기서는 이미 사실인 것을 말하는 연습만 해요.

## 1단계: 채용 공고를 질문으로 바꾸기

채용 공고를 새 대화에 다음 요청과 함께 붙여 넣으세요.

```text
다음은 채용 공고야. 가장 분명하게 요구하는 역량 다섯 가지를 나열해 줘.
각각 공고의 문구를 인용하고, 그 역량을 확인할 면접 질문을 하나씩 줘.
요구 사항을 지어내지 마.
```

인용문은 직접 공고와 대조하세요. 모델은 그럴듯하지만 공고에 없는 요구 사항을 덧붙일 수 있는데, 이것이 [AI 환각](@guide:hallucination)의 한 형태예요. 기본 질문도 더하세요. 왜 이 직무인지, 왜 그만두는지 또는 공백이 있는지, 그리고 상대에게 무엇을 묻고 싶은지요.

## 2단계: 대화하기 전에 사례집 쓰기

많은 면접 질문은 사례를 요구해요. 흔히 쓰는 구조가 STAR예요. [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method)는 이렇게 설명해요.

- **상황(Situation):** 마주한 맥락.
- **과제(Task):** 내가 책임졌던 일.
- **행동(Action):** 내가 취한 구체적인 단계.
- **결과(Result):** 무슨 일이 일어났고 무엇을 배웠는지.

같은 페이지는 사례를 직무 설명에 맞추고, 일, 가정, 봉사 활동의 경험을 활용하라고 해요. [MIT 진로 센터](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews)는 상황에 맞게 바꿔 쓸 수 있는 사례를 세 개에서 다섯 개 준비하라고 해요. 또 답변 대부분을 내 행동에 쓰되 대략 60%를 기준으로 삼고, 내 몫은 "나는"으로 말하라고 해요.

사례는 대본이 아니라 짧은 메모 네 개로 쓰세요. 유급 근무 경험이 없다면 수업 프로젝트, 동아리, 가족 안에서 맡은 일을 쓰세요. 결과에 숫자가 없으면 무엇이 달라졌는지 말로 설명하세요. 절대 지어내지 마세요.

## 3단계: 모의 면접 진행하기

새 대화에 이것을 붙여 넣고, 채용 공고와 메모를 더하세요.

```text
아래 채용 공고의 면접관처럼 행동해.
규칙:
1. 질문을 하나만 하고, 멈춰서 내 답을 기다려.
2. 내 답 뒤에 약한 부분을 파고드는 후속 질문을 하나 해.
3. 내가 FEEDBACK이라고 입력하기 전에는 칭찬, 고쳐 쓰기, 점수 매기기를 하지 마.
4. 내 경험에 사실을 덧붙이지 마.
5. 질문 다섯 개 뒤에 피드백해: 내 말을 인용하고,
   불분명했던 점을 짚고, 무엇이 빠졌는지 물어봐.
채용 공고: [붙여 넣기]
내 사례 메모: [이름을 지우고 붙여 넣기]
```

역할을 주고 명확하고 구체적으로 지시하는 것은 [Anthropic의 프롬프트 조언](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)을 따른 것이고, 이 생각은 다른 어시스턴트에도 통해요. 어떤 채팅 어시스턴트든 시도할 수 있어요. 그래도 한 번에 질문을 세 개 한다면 규칙 1을 다시 말하세요. 문구가 행동을 바꾸는 이유는 [더 좋은 프롬프트 쓰는 법](@guide:prompts)을 보세요.

타이머를 켜고 소리 내어 답한 뒤, 말한 내용을 대략 입력하거나 받아쓰기하세요. 화면의 다듬은 답을 읽으면 엉뚱한 능력을 훈련하게 돼요. 도구에 음성 모드가 있으면 도움이 되지만, 개인정보 설정은 따로 확인하세요.

## 4단계: 답변을 오프라인으로 점검하기

스크립트는 이야기가 설득력 있는지 알 수 없어요. 하지만 아무것도 외부로 보내지 않고 기계적인 빈틈은 잡아낼 수 있어요. 이것을 `interview_check.py`로 저장하고 `python3 interview_check.py`를 실행하세요. 예시 사례는 **코드를 보여 주려고 지어낸 것**이에요. 자신의 것으로 바꾸세요. 참고로 이 스크립트의 `[a-z0-9']` 패턴과 영어 "I"/"we"만 세는 검사는 한국어에서는 작동하지 않아서(단어 수가 거의 0이 돼요), 한국어 답변에는 길이, 빈약한 행동 부분, 주어 표시를 믿을 수 없어요.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

출력은 이래요.

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

분당 130단어라는 말하기 속도와 2분 제한은 이 연습을 위한 가정일 뿐 기준이 아니에요. 한 번 직접 재 보고 바꾸세요. 40% 선은 MIT 안내보다 일부러 느슨하게 잡아서, 분명히 빈약한 행동 부분만 표시해요.

## 5단계: 쓸모 있는 피드백 요청하기

FEEDBACK을 입력한 뒤 구체적으로 더 요청하세요.

```text
내 답변마다: 불분명했던 문장 하나를 인용하고,
질문의 어느 부분에 답하지 않았는지 말하고,
답하면 답변이 더 탄탄해질 질문을 하나 해 줘.
모범 답안은 쓰지 마.
```

모범 답안 대신 질문을 요청하면 말이 내 것으로 남아요. 그래도 어시스턴트가 고쳐 쓴다면 한 줄씩 비교하고, 내가 주지 않은 주장은 모두 지우세요.

말투나 자신감에 대한 평은 조심해서 받아들이세요. 텍스트 채팅은 내 목소리를 들은 적이 없어요. 휴대폰로 녹음해 속도, 군말, 흐려지는 끝맺음을 한 번 들어 보세요.

## 6단계: 더 어려운 형태로 반복하기

다음을 바꿔 두 번째 라운드를 하세요.

1. 메모를 안 보이게 치우세요.
2. AI에게 질문 순서를 섞어 달라고 하세요.
3. 내가 한 실수에 대한 질문을 하나 요청하세요.
4. 답할 수 없는 질문을 하나 요청하고, 정직하게 모른다고 말하는 연습을 하세요.
5. 마지막에 직무에 대한 내 질문 두 개를 하며 끝내세요.

"모르겠어요"라고 말할 때는 단순한 틀이 통해요. 모르는 것, 그와 가까운 것 중 아는 것, 그리고 어떻게 알아낼지를 말하세요.

## 개인정보 지키기

붙여 넣기 전에 주소, 전화번호, 신분증 번호, 다른 사람의 이름을 지우세요. 현재나 이전 고용주가 기밀로 여길 만한 내용은 빼세요. ChatGPT의 경우 [OpenAI의 데이터 관리 페이지](https://help.openai.com/en/articles/7730893-data-controls-faq)에 새 대화가 학습에 쓰이지 않게 하는 설정과 임시 채팅 기능이 설명돼 있어요. 다른 도구는 다르니 하나씩 확인하세요. 나머지는 [개인정보 설정 체크리스트](@guide:ai-privacy-checklist)와 [안전한 AI 사용 체크리스트](@res:safety)가 다뤄요.

## 더 깊이 알아보기

**깐깐한 면접관을 요청하세요.** 친절한 모델은 모호한 답을 받아 줄 수 있어요. 행동이 불분명할 때마다 "정확히 무엇을 했나요?"라고 묻게 하세요.

**두 번의 연습을 비교하세요.** 같은 질문 다섯 개를 하루 간격으로 써 보세요. 어떤 후속 질문에 여전히 걸리는지 적으세요.

**면접 언어로 연습하세요.** 제2언어로 진행한다면 그 언어로 답하고, 교정은 라운드 중간이 아니라 끝난 뒤에 요청하세요.

**한계를 아세요.** AI는 이 고용주의 채점 기준을 모르고, AI가 말하는 회사 공개 정보는 오래됐거나 틀릴 수 있어요. 회사 자체 페이지에서 확인하세요. 친구, 멘토, 진로 상담사는 대화창이 못 보는 것을 알아챌 수 있어요.

## 핵심 정리

- 실제 사례를 먼저 쓰고, 그다음 AI가 질문하게 하세요.
- 한 번에 질문 하나, 소리 내어 답하고, 피드백은 나중에.
- 증명할 수 없는 숫자는 지우세요.
- 답이 외운 것처럼 들리기 전에 멈추세요.

모의 면접에서 역량의 빈틈이 드러났다면 [30일 학습 로드맵](@guide:ai-learning-roadmap)으로 계획하세요. 다시 쓸 수 있는 프롬프트 형태는 [프롬프트 템플릿 치트시트](@res:prompts)를 보세요.

## 자주 묻는 질문 (FAQ)

### AI가 면접 합격 여부를 알려 줄 수 있나요?

아니요. 다른 지원자도, 고용주의 결정 방식도 몰라요. 불분명한 답을 찾는 데 쓰세요.

### AI로 연습하는 것은 부정행위인가요?

미리 예행연습하는 것은 준비예요. 실제 면접 중에 몰래 도움을 받는 것은 다른 일이니, 고용주의 규칙을 따르세요.

### 가장 좋은 답을 외워야 하나요?

아니요. National Careers Service는 자연스럽게 말하라고 하고, MIT는 외운 대본을 피하라고 해요. 문장이 아니라 요점을 기억하세요.

### 경력이 거의 없으면 어떻게 하나요?

학업, 봉사, 가정의 실제 사례를 쓰고, 어디서 나온 경험인지 솔직하게 말하세요.
