---
id: ai-translation
title: AI로 문서 번역하기: 용어를 일관되게 유지하는 법
description: 용어집을 먼저 정하고, 섹션마다 용어집을 붙여 번역한 뒤, 용어와 숫자를 코드로 확인하세요. 오프라인 검사 스크립트를 함께 드려요.
order: 222
category: workflows
tags: AI 번역|AI 용어|문서
tagkeys: ai-translation|glossary|documents
flow: 텍스트 추출>용어집 합의>섹션별 번역>코드로 검사>사람 검토
glance: 핵심 도구=승인된 용어집|검사=용어, 숫자, 자리표시자|여전히 필요=대상 언어 독자
anchors: AI 문서 번역|AI 번역 용어집|용어 일관성 번역|AI 문서 번역 방법
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: 초급
value: 용어집부터 시작하는 절차와, 겹치는 용어를 처리하고 누락된 용어, 바뀐 숫자, 사라진 자리표시자를 알려 주는 검증된 표준 라이브러리 검사기.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

가장 흔한 실수는 단어 목록 없이 긴 문서를 채팅창에 붙여 넣고 번역을 요청하는 거예요. **AI로 문서를 번역**하면서 용어를 일관되게 유지하려면 네 가지를 하세요. 시작 전에 용어집을 합의하고, 관련 용어집을 모든 섹션과 함께 보내고, 출력의 용어와 숫자를 코드로 확인하고, 대상 언어를 읽는 사람이 검토하게 하세요. 사람들이 건너뛰는 부분이 용어집인데, 바로 그것이 제품 기능 하나가 세 가지 이름으로 나타나는 것을 막아 줘요.

## 실수 1: 용어집 없이 시작하기

모델은 매번 그럴듯한 단어를 골라요. 그럴듯한 것과 똑같은 것은 달라요. 특히 문서를 여러 번 나눠 번역할 때 그래요. 달라지면 안 되는 용어를 적어 두세요.

- 원어 그대로 두는 것을 포함한 제품, 기능, 메뉴 이름.
- "owner"와 "administrator" 같은 직함과 역할.
- 조직에서 대응어를 합의한 법률, 의료, 기술 용어.
- 의도한 뜻을 함께 적은 모호한 단어.

두 열이면 충분해요. 원문 용어와 번역 용어예요. 사람과 프로그램이 모두 읽을 수 있게 CSV로 보관하세요. 원문에서 후보 용어를 모델에게 제안받을 수는 있지만, 분야를 아는 사람이 줄마다 승인해야 해요. 잘못된 용어집 항목은 어디서나 충실하게 반복돼요.

| 원문 용어 | 승인된 프랑스어 | 비고 |
| --- | --- | --- |
| workspace | espace de travail | 책상이 아니라 공유 영역 |
| billing account | compte de facturation | "compte"로 줄이지 않기 |
| workspace owner | propriétaire de l'espace de travail | 추가 권한이 있는 역할 |

## 실수 2: 요청 하나에 다 넣거나, 문장을 하나씩 따로 보내기

요청 하나에 다 넣으면 확인하기 어렵고 출력 한도에 걸릴 수 있어요. [토큰이란 무엇인지](@guide:tokens)와 [컨텍스트 윈도우의 작동](@guide:context)을 참고하세요. 문장 하나씩 보내면 "it"이나 "charge"의 뜻을 결정하는 문맥을 잃어요. 제목이나 섹션 단위로 나누고, 문단 구분을 유지하고, 파일에 번호를 매기세요.

가져다 고쳐 쓸 수 있는 프롬프트예요.

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[원문의 한 섹션]
</document>
이 문서를 기업 고객용 프랑스어로 번역해 주세요.
원문의 모든 용어에는 용어집의 번역어를 사용하고, 성·수 일치 같은 문법 조정만 하세요.
문단 구분, 숫자, 날짜, {중괄호} 안의 텍스트는 의미를 바꾸지 말고 유지하세요.
문장이 모호하거나 용어집에 없는 용어가 있으면 번역 뒤에 목록으로 적어 주세요.
```

[Anthropic의 프롬프트 안내](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)는 지시와 입력을 구분하는 XML 형식 태그, 긴 문서를 앞쪽에 두기, 지시의 이유 설명을 권해요. 더 자세한 것은 [명확한 프롬프트 쓰기](@guide:prompts)를 보세요. API로 모델을 호출한다면 상시 규칙은 [시스템 프롬프트](@guide:system-prompts)에 넣으세요.

## 실수 3: 도구의 용어집이 생각대로 동작한다고 가정하기

전문 번역 서비스에는 용어집 기능이 있고, 먼저 읽어 둘 규칙이 있어요. 아래 내용은 2026-12-05에 공식 페이지에 있던 것이에요.

| 서비스 | 해당 페이지의 설명 |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | 용어집은 언어 쌍마다 사전(dictionary)을 하나씩 담으며 `glossary_id`로 선택해요. 용어집을 쓰는 문서 번역에는 `source_lang`이 필요해요. 최대 크기는 10 MiB이고, 태국어는 용어집을 지원하지 않아요. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | 매칭은 기본적으로 대소문자를 구분하며 끌 수 있어요. 단방향 CSV 또는 TSV 용어집은 두 열이고 머리글 행이 없어요. 1024바이트보다 긴 용어는 무시되고, 일부 불용어도 무시돼요. |

이것들은 개발자용 API예요. 같은 회사의 일반 사용자용 앱이나 웹사이트는 기능이 다를 수 있으니 실제로 쓰는 제품의 도움말을 확인하세요. 요금제, 가격, 지원 언어는 바뀌어요.

## 실수 4: 눈으로 읽는 것만으로 확인하기

매끄러운 번역도 문장을 빠뜨리거나, 30일을 60일로 바꾸거나, 역할 이름을 뒤바꿀 수 있어요. 스크립트는 문체를 판단할 수 없지만 셀 수 있는 것은 비교할 수 있어요. 아래 스크립트는 Python 3.9 이상만 있으면 되고 네트워크도 키도 필요 없어요. 하는 일은 이래요.

1. 두 열 용어집을 읽고 중복이나 빈 셀을 거부해요.
2. 긴 용어를 먼저 세어 "workspace owner" 안의 "workspace"가 두 번 세지지 않게 해요.
3. 숫자와 `{placeholders}`를 비교해요.
4. 문단 수가 맞는지 확인한 뒤 문단별로 검사해요.

악센트 문자는 한 글자로도, 글자에 부호를 더한 형태로도 저장될 수 있어서 텍스트를 먼저 정규화해요. 여기서 쓰는 NFC 형식은 [Python의 unicodedata 페이지](https://docs.python.org/3/library/unicodedata.html)에 설명돼 있어요.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

`check_terms.py`로 저장하고 `python3 check_terms.py`를 실행하세요. 2026-12-05 실행 결과예요.

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

내 파일에 쓰려면 예시 문자열 세 개를 용어집, 원문 섹션, 번역 섹션 내용으로 바꾸고, 샘플만 시험하는 `assert` 두 줄을 지우세요.

### 스크립트가 잡지 못하는 것

단어 형태가 정확히 같을 때만 일치로 봐요. 복수형, 격 어미, 그 밖의 활용형은 맞더라도 누락으로 보고되니, 예상 형태를 나열하거나 보고서를 확인 목록으로 여기세요. 일본어, 중국어, 태국어처럼 단어 사이에 띄어쓰기가 없는 언어에는 동작하지 않아요. 숫자 비교는 1,000.5와 1.000,5가 일치하도록 점과 쉼표를 무시하니까 1.5와 15도 같게 보여요. 글자로 쓴 숫자, 환산한 단위, 형식을 바꾼 날짜는 사람이 확인해야 해요.

## 실수 5: 사람 검토와 개인정보 질문 건너뛰기

검토자에게는 오류 비용이 큰 곳을 보게 하세요. 부정문, 금액, 기한, 의무("may"와 "must"), 이름, 제목이에요. 결과를 모델에게 다시 번역시키면 사라진 "not"이 드러날 수 있지만, 역번역이 잘 읽힌다고 번역이 맞다는 증명은 아니에요. 모델은 내용을 덧붙이거나 매끄럽게 뭉갤 수도 있는데, [AI 환각](@guide:hallucination)에서 설명하는 문제예요. 이 단계에는 [팩트체크 체크리스트](@res:hallucination)가 쓸 만해요.

무엇이든 올리기 전에 그 문서가 조직 밖으로 나가도 되는지 물어보세요. 계약서, 인사 파일, 환자 정보는 안 되는 경우가 많아요. [AI 안전하게 쓰기](@guide:safety)를 보고 [안전 사용 체크리스트](@res:safety)를 곁에 두세요.

원본이 스캔본이면 [이미지를 텍스트로 바꾸고](@guide:ocr-text) 그 텍스트를 먼저 교정하세요. 번역이 아니라 요지만 필요하다면 [문서 요약](@guide:ai-summarize-documents)이 다르고 더 작은 작업이에요.

## 더 깊이 알아보기: 버전이 바뀌어도 일관성 유지하기

용어집을 소스 코드처럼 다루세요. 버전을 매기고, 변경마다 누가 승인했는지 기록하고, 번역 파일별로 어떤 버전을 썼는지 남기세요. 원본 문서가 개정되면 바뀐 섹션만 번역하되, 예전 섹션도 새 용어집과 비교되도록 검사기는 문서 전체에 실행하세요.

파일이 많으면 현재 섹션에 원문 용어가 나오는 용어집 줄만 보내세요. 요청이 짧아지고 어떤 규칙이 적용됐는지 검토자가 보기 쉬워요. 어려운 문단 몇 개의 승인된 번역 쌍을 보관해 두고, 모델이나 프롬프트를 바꿀 때 [AI 답변 테스트하기](@guide:llm-eval)의 방식으로 다시 실행하세요.

이 방법으로 부족한 경우도 있어요. 공증, 선서, 규제 대상 번역은 자체 요건이 있고 AI 초안만으로는 충족되지 않아요. 제출받는 기관에 무엇을 인정하는지 확인하세요.

## 자주 묻는 질문 (FAQ)

### AI가 PDF 전체를 레이아웃을 유지하며 번역할 수 있나요?

문서 파일을 직접 번역하는 서비스도 있지만 결과는 형식과 제품에 따라 달라요. 의존하기 전에 표, 각주, 머리글이 있는 페이지 몇 장을 확인하고 숫자를 원본과 비교하세요.

### 용어집은 얼마나 커야 하나요?

달라지면 실제로 혼란이 생길 용어부터 시작하세요. 아무도 확인하지 않은 긴 목록보다 사람이 관리하는 짧은 승인 목록이 더 유용해요.

### 왜 모델이 용어집 용어를 무시하나요?

용어집이 긴 프롬프트에 묻혔거나, 용어가 다른 문법 형태로 나왔거나, 두 항목이 충돌할 수 있어요. 관련 항목만 적게 보내고, 필수라고 밝히고, 출력을 코드로 확인하세요.

### 일반 챗봇과 번역 서비스 중 어느 쪽이 낫나요?

언어 쌍과 글에 따라 달라요. 대표적인 페이지 하나를 둘 다로 번역한 뒤, 대상 언어를 읽는 사람이 어느 쪽이 어느 결과인지 모르는 상태에서 비교하게 하세요.
