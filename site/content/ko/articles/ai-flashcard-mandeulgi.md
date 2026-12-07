---
id: ai-flashcards
title: AI로 암기 카드와 학습 계획 만드는 방법
seo_title: AI로 암기 카드와 학습 계획 만들기
description: 노트를 검증된 AI 암기 카드로 바꿔 Anki용으로 내보내고, 오프라인에서 실행되는 짧은 파이썬 스크립트로 간격을 둔 학습 계획을 세워 보세요.
order: 225
category: workflows
tags: 암기 카드|공부|학생
tagkeys: flashcards|study|students
flow: 노트 고르기>인용 포함 카드 요청>카드마다 확인>가져오기>복습 일정 잡기
glance: 카드마다 필요=노트에서 뽑은 인용|형식=탭으로 구분한 텍스트|계획=복습을 나누고 떠올리기
anchors: AI로 플래시카드 만들기|AI 암기 카드 생성|AI 학습 계획|노트를 Anki 카드로
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: 초급
value: 노트에 근거가 없는 AI 카드를 걸러내고, Anki 텍스트 파일을 내보내고, 시험일 전에 복습 회차를 배치하는 실행 가능한 스크립트.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI가 노트 더미를 믿고 쓸 수 있는 암기 카드로 바꿔 줄 수 있을까요? AI의 결과물을 초안으로 대하면 가능해요. **AI로 플래시카드를 만드는** 간단한 방법은 이래요. 내 노트만 주고, 카드 한 장에 사실 하나와 그것을 뒷받침하는 문장 그대로를 요청한 다음, 그 문장이 노트에 없는 카드는 모두 버리고, 나머지는 직접 읽은 뒤, 시험 전 날짜들에 복습을 나눠 배치하세요. AI는 타이핑 수고를 덜어 줘요. 기억하는 일은 여전히 내 몫이에요.

이 가이드는 카드와 복습 달력만 다뤄요. 학교에서 무엇이 허용되는지, 어디서는 AI가 대신 생각하면 안 되는지는 먼저 [학생용 AI 도구](@guide:ai-tools-for-students)를 읽어 보세요.

## 카드 학습에 관한 연구 결과

암기 카드가 유용한 이유는 답을 다시 읽는 대신 떠올리게 만들기 때문이에요. [연구 검토를 요약한 American Educator 기사](https://www.aft.org/ae/fall2013/dunlosky)에서 John Dunlosky는 연습 시험과 분산 학습(공부를 시간에 걸쳐 나누기)을 가장 효과적인 전략에 꼽고, 다시 읽기는 효과가 일관되지 않다고 보고해요. [Anki 매뉴얼](https://docs.ankiweb.net/background.html)도 같은 두 가지 아이디어를 바탕으로 하며, 이를 능동적 회상과 간격 반복이라고 불러요.

이 연구는 사람이 공부하는 방식에 관한 것이에요. AI가 쓴 카드에 관한 것이 아니고, 성적을 약속하지도 않아요.

## 1단계: 작은 자료 고르기

강의 한 번이나 장의 한 절을 고르세요. 자료가 짧아야 확인하기 쉽고, 시간이 걸리는 건 바로 확인이에요. 내 노트나 업로드가 허용된 자료를 쓰세요. 이름, 학번, 다른 사람의 정보는 지우세요. [AI 안전 사용 체크리스트](@res:safety)에서 이 내용을 다뤄요. 사이트가 개인 데이터를 어떻게 처리하는지는 그 사이트의 정책에 나와 있어요. 이 사이트는 [개인정보 처리방침](@page:privacy)에 있어요.

자료가 긴 PDF라면 [AI로 요약하기](@guide:ai-summarize-documents)가 어느 부분이 중요한지 정하는 데 도움이 돼요. 다만 오류가 겹치지 않도록 카드는 요약본이 아니라 원문으로 만드세요.

## 2단계: 확인할 수 있는 카드 요청하기

```text
'노트 시작'과 '노트 끝' 사이의 노트로 암기 카드를 만들어 주세요. 그 밖의 것은 쓰지 마세요.
규칙:
- 카드 한 장에 사실 하나. 답은 15단어 이하.
- 세 번째 항목으로, 답을 뒷받침하는 노트의 문장을 그대로 인용.
- 노트에 없는 내용은 건너뛰기. 빈틈을 채우지 말기.
- 다음 형식으로 한 줄씩 출력: 질문 | 답 | 인용
노트 시작
(여기에 노트를 붙여 넣기)
노트 끝
```

핵심은 인용이에요. 인용은 "이게 사실일까?"를 "이 문장이 내 노트에 있고, 그 말을 하고 있을까?"로 바꿔 줘요. 앞부분은 스크립트가 확인할 수 있어요. 뒷부분은 직접 판단해야 해요.

자료에 근거해 답하는 도구를 쓰는 방법도 있어요. [Google 도움말](https://support.google.com/gemininotebook/answer/16958963?hl=en)에 따르면 Gemini Notebook(이전 이름 NotebookLM)은 업로드한 자료로 암기 카드를 만들 수 있고, 난이도를 설정하고 카드를 삭제할 수 있으며, CSV 다운로드를 제공해요. 일부 제한된 자료는 다운로드가 막힐 수 있어요. [NotebookLM 사용법](@guide:notebooklm-guide)을 참고하세요. 자료에 근거를 두면 [지어낸 내용](@guide:hallucination)의 위험은 줄지만 검토가 필요 없어지지는 않아요.

## 3단계: 카드 확인, 내보내기, 복습 계획

아래 코드를 `cards.py`로 저장하고 `python3 cards.py`를 실행하세요. 표준 라이브러리만 써요. 노트와 카드 초안 여섯 장은 **손으로 직접 쓴 샘플 데이터**이며, 모델이 만든 것이 아니에요. 여러분이 받은 답변은 질문, 답, 인용의 튜플로 `DRAFT`에 복사하세요.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

출력은 다음과 같아요(질문과 답 사이의 탭은 공백으로 표시했어요).

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

카드 세 장이 살아남아요. 4번 카드는 노트에 없는 문장을 인용해요. 5번 카드는 질문이 중복돼요. 6번 카드는 답 하나에 너무 많이 담았어요.

## 스크립트가 잡지 못하는 것

카드가 노트를 완벽하게 인용하고도 틀릴 수 있어요. 인용이 답을 뒷받침하지 않을 수도, 질문이 모호할 수도, 노트 자체에 실수가 있을 수도 있어요. 남은 카드를 하나씩 읽고 다음 목록으로 점검하세요.

- 인용이 정말 이 질문에 답하나요?
- 합당한 답이 하나뿐인가요?
- 한 달 뒤에 강의 자료를 펴지 않고도 질문이 이해되나요?
- 다섯 개짜리 목록이 아니라 사실 하나인가요?
- 공식, 날짜, 이름이 교재와 일치하나요?

| 약한 카드 | 문제 | 더 나은 카드 |
| --- | --- | --- |
| "토큰에 대해 말해 줘" | 분명한 답이 없음 | "토큰이란 무엇인가?" |
| "임베딩은 숫자 목록인가?" | 예/아니요로 찍을 수 있음 | "임베딩은 무엇으로 이루어지나?" |
| "컨텍스트 윈도우의 모든 속성을 나열해 줘" | 사실이 너무 많음 | 속성마다 카드 한 장 |

## 4단계: 암기 카드 앱으로 가져오기

스크립트의 출력은 헤더 두 줄이 있는 탭 구분 텍스트 파일이에요. 디스크에 저장하려면 `to_anki(good)`의 결과를 UTF-8 인코딩으로 저장하세요. 예를 들면 `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`예요.

[Anki 매뉴얼의 텍스트 가져오기 항목](https://docs.ankiweb.net/importing/text-files.html)은 일반 UTF-8 텍스트 파일을 쓰라고 안내하고, Anki 2.1.54 이상에서 쓰는 `#separator`와 `#html` 같은 헤더 줄을 설명해요. 또 Anki는 첫 번째 필드로 중복을 찾고, 기본적으로 같은 유형의 일치하는 노트를 업데이트한다고 해요. 특히 이미 덱이 있다면 확정하기 전에 가져오기 옵션을 확인하세요.

종이도 괜찮아요. 앞면에 질문, 뒷면에 답을 적으세요.

## 5단계: 학습 계획 세우기

`plan` 함수는 주제마다 네 번의 회차를 배정해요. 이후 회차는 직전 회차에서 최소 1일, 그다음 3일, 그다음 7일 뒤에 오며, 하루 항목은 최대 세 개예요. **이 간격은 임의로 고른 예시이지 연구 결과가 아니에요.** 자신의 일정에 맞게 바꾸세요. 위 자료들이 뒷받침하는 것은 복습을 나누고 떠올리기를 포함한다는 점이에요.

시험이 너무 가까우면 함수는 들어가지 않는 항목을 숨기지 않고 알려 줘요. 그러면 주제를 줄일지, 회차를 줄일지, 하루 항목을 늘릴지 정하세요. 주제 목록 순서대로 날짜를 채우므로 가장 어렵거나 배점이 큰 주제를 앞에 두세요.

자체 간격 반복 스케줄러가 있는 앱을 쓴다면 개별 카드의 시점은 앱에 맡기세요. 달력은 새 자료와 기출문제에만 쓰세요.

어시스턴트에게 계획 초안을 부탁해도 되지만, 사실 정보를 주고 계산은 직접 확인하세요.

```text
시험일: <날짜>. 공부 가능한 날과 시간(분): <목록>.
주제와 1~5점 자기 평가: <목록>.
각 주제를 서로 다른 날에 다시 보고 떠올리기로 시작하는 계획 초안을 만들어 주세요.
들어가지 않는 것은 나열해 주세요. 추가 시간이 있다고 가정하지 마세요.
```

## 카드를 잘 활용하는 공부 시간

1. 질문을 읽고 뒤집기 전에 답을 말하거나 적어요.
2. 솔직하게 표시해요. "알았을 텐데"는 틀린 것으로 쳐요.
3. 틀렸다면 원래 노트에서 인용된 문장을 찾아 열어요.
4. 헷갈리게 한 카드는 문구를 외우지 말고 다시 써요.
5. 마지막에는 카드 없이 문제 하나를 풀거나 개념 하나를 설명해요.

카드는 작은 사실만 다루기 때문에 마지막 단계가 중요해요. 에세이, 증명, 문제 풀이는 각자의 형태로 연습해야 해요.

## 더 깊이 알아보기

**유니코드와 공백.** 스크립트는 인용을 비교하기 전에 텍스트를 정규화하고 대소문자와 반복 공백을 무시해요. 그래도 문장 부호가 바뀐 인용은 거부해요. 의도한 동작이에요. 검사를 느슨하게 하지 말고 그 카드를 살펴보세요.

**앞에 오는 `#`.** Anki 매뉴얼에 따르면 `#`로 시작하는 줄은 주석으로 처리돼요. 질문이 이 문자로 시작하면 내보내기 전에 바꿔 쓰세요.

**짧은 인용.** 한 단어짜리 인용은 검사를 통과하지만 증명하는 것이 거의 없어요. 자주 보인다면 최소 길이를 요구하세요.

**양방향.** 어휘 학습이라면 용어에서 정의로, 정의에서 용어로 둘 다 원할 수 있어요. 뒤집은 짝은 확인한 뒤에 추가하고, 뒤집은 질문도 답이 하나인지 확인하세요.

**출처 태그 남기기.** 나중에 해당 부분을 찾을 수 있도록 카드마다 장이나 쪽수를 적어 두세요.

**수업 규정.** 일부 수업은 강의 자료를 온라인 서비스에 업로드하는 것을 제한해요. 올리기 전에 문의하세요. 우리가 AI 사용을 어떻게 표시하는지는 이 사이트의 [AI 콘텐츠 고지](@page:ai)를 보세요.

## 핵심 정리

- AI에게는 내 노트만 주고, 모든 카드에 근거 인용을 요청하세요.
- 근거 없는 카드는 스크립트로 걸러내고 나머지는 직접 읽으세요.
- 카드 한 장에 사실 하나, 명확한 답 하나를 지키세요.
- 복습을 여러 날에 나누고, 보기 전에 먼저 답하세요.
- 복습 간격은 규칙이 아니라 조정할 수 있는 값으로 여기세요.

## 자주 묻는 질문 (FAQ)

### AI가 만든 암기 카드는 정확한가요?

저절로 정확해지지는 않아요. 자료를 잘못 옮기거나 자료에 없는 말을 덧붙일 수 있어요. 인용 검사는 출처 없는 내용을 잡고, 직접 읽으면 틀린 내용을 잡아요.

### 카드는 몇 장 만들어야 하나요?

정해진 숫자는 없어요. 확인할 수 있고 실제로 복습할 수 있는 만큼 만드세요. 수업에 필요 없는 사소한 지식을 묻는 카드는 지우세요.

### Anki가 꼭 필요한가요?

아니요. 어떤 암기 카드 앱이든, 스프레드시트나 종이든 괜찮아요. 여기서 만드는 텍스트 파일은 Anki가 문서화한 가져오기 형식을 따라요.

### AI가 시험 대비 전체를 계획해 줄 수 있나요?

초안은 만들 수 있어요. 실제 가용 시간과 약한 주제는 여러분이 알고 있으니 수정하고, 모의시험을 볼 때마다 다시 짜세요.

다음 할 일: 최근 노트에서 문장 열 개를 골라 카드 다섯 장을 만들어 보세요. 인쇄용 자료도 원한다면 [수업 지도안·학습지 만들기](/ko/apps/worksheet-maker/) 도구에서 확인한 질문들을 문서로 입력할 수 있어요.
