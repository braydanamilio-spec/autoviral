---
id: clean-csv
title: 지저분한 CSV를 AI와 파이썬으로 정리하는 방법
description: 정리 규칙은 AI가 제안하고 적용은 파이썬이 해요. 거부된 행을 보이게 남기고 모든 레코드를 세는, 실행 가능한 표준 라이브러리 스크립트예요.
order: 223
category: workflows
tags: CSV|데이터 정리|Python
tagkeys: csv|data-cleaning|python
flow: 원본 파일 복사>안전하게 표본 뽑기>AI가 규칙 제안>파이썬이 적용>건수 맞추기
glance: AI의 일=규칙 제안|파이썬의 일=매번 똑같이 적용|절대 금지=말없이 버리거나 추측하기
anchors: 지저분한 CSV 정리|파이썬 CSV 정리|AI 데이터 정제|CSV 정리 스크립트
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: 중급
value: 날짜와 소수점 규칙을 명시하고, 거부 행 보고서, 레코드 대조, 스프레드시트 수식 보호를 갖춘 테스트된 표준 라이브러리 정리 도구.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

지저분한 CSV를 AI와 파이썬으로 정리할 때는 파일 전체를 챗봇에 붙여 넣고 깨끗한 사본을 달라고 하지 마세요. 열 이름과 익명 처리한 행 몇 개를 보여 주고 **규칙을 제안**해 달라고 한 뒤, 그 규칙을 직접 확인하고 적용은 스크립트에 맡기세요. 스크립트는 5,000번째 행을 5번째 행과 똑같이 다루고, 거부한 레코드를 모두 사유와 함께 남기며, 다음 달에 다시 실행할 수 있어요. 이 미니 프로젝트에서는 표준 라이브러리만으로 그 스크립트를 만들어요.

## 지저분한 파일과 목표

예제는 흔한 문제를 담은 작은 주문 내보내기 파일이에요.

- 맨 앞에 바이트 순서 표시(BOM)가 있고, 쉼표 대신 세미콜론을 써요.
- 날짜 형식이 두 가지이고, 존재하지 않는 날짜가 하나 있어요.
- 이름에 불필요한 공백이 있어요.
- 같은 카테고리가 두 가지로 표기돼 있고, 알 수 없는 카테고리도 하나 있어요.
- 같은 주문이 두 번 입력됐고, 짧은 행이 하나, `=`로 시작하는 셀이 하나 있어요.

목표는 문제가 전혀 없는 파일이 아니에요. 깨끗한 파일**과** 정리할 수 없었던 항목의 목록이 목표이고, 정상 + 거부 + 중복의 합이 입력 레코드 수와 같아야 해요. 빈 줄은 무시해요.

## 1단계: 원본 보호하기

원본 파일은 읽기 전용으로 두고 결과는 새 파일에 쓰세요. 데이터에 이름, 이메일, 계정 정보가 있다면 온라인 어시스턴트에게 무엇이든 보여 주기 전에 지어낸 값으로 바꾸고, 회사 규정을 따르세요. [AI 안전하게 쓰기](@guide:safety)와 [안전한 사용 체크리스트](@res:safety)를 참고하세요.

## 2단계: AI에게 데이터가 아니라 규칙을 요청하기

```text
CSV 내보내기의 열 이름과 지어낸 행 8개예요.
보이는 데이터 품질 문제를 모두 나열해 주세요.
각 문제마다 규칙을 제안해 주세요. 무엇을 바꿀지, 무엇을 거부할지, 무엇을 판단할 수 없는지.
행을 다시 쓰지 마세요. 날짜 순서와 소수점 기호가 확실하지 않으면 저에게 물어보세요.
```

마지막 문장이 중요해요. `05/12/2026`은 어떤 관례에서는 12월 5일이고 다른 관례에서는 5월 12일인데, 그 값 하나만으로는 어느 쪽인지 알 수 없어요. `1.250`은 천이백오십일 수도 있고 일과 사분의 일일 수도 있어요. 이는 파일을 내보낸 시스템에 관한 사실이에요. 직접 알아내고, 누구도 추측하게 두지 마세요. 카테고리도 마찬가지예요. 어시스턴트는 두 표기가 한 그룹이라고 제안할 수 있고, 결정은 여러분이 해요. 여기서는 [더 좋은 프롬프트](@guide:prompts)가 도움이 되고, 규칙을 데이터 형태로 돌려받고 싶다면 [LLM에서 안정적으로 JSON 받기](@guide:structured-output)를 보세요.

| 결정 사항 | 결정하는 쪽 | 두는 곳 |
| --- | --- | --- |
| 날짜 순서, 소수점 기호 | 원본 시스템을 보고 여러분 | `RULES` |
| 어떤 표기가 한 카테고리인지 | AI가 제안, 여러분이 승인 | `RULES` |
| 무엇을 중복으로 볼지 | 여러분 | 스크립트 |
| 규칙 적용 | 파이썬 | 스크립트 |

## 3단계: 파이썬으로 규칙 적용하기

스크립트에는 Python 3.9 이상이 필요해요. 네트워크도 키도 쓰지 않아요.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

`clean_csv.py`로 저장하고 `python3 clean_csv.py`를 실행하세요. 2026-12-05에 실행한 출력이에요.

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

레코드 여섯 개가 들어갔고, 두 개는 깨끗하게 나왔고, 세 개는 거부됐고, 하나는 중복이었어요. 레코드 번호는 헤더를 1로 하여 비어 있지 않은 레코드를 센 값이에요. 빈 줄이나 필드 안의 줄바꿈이 있으면 편집기의 줄 번호와 다를 수 있어요.

## 4단계: 스크립트가 이렇게 동작하는 이유

**읽기.** 파이썬 [csv 문서](https://docs.python.org/3/library/csv.html)는 따옴표로 감싼 필드 안의 줄바꿈이 올바로 읽히도록 파일을 `newline=''`로 열라고 해요. 스크립트는 `io.StringIO`로 같은 일을 해요. [`utf-8-sig` 코덱](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig)은 앞쪽의 바이트 순서 표시를 제거해요. 그대로 두면 첫 번째 열 이름에 붙어 버려요. 다른 인코딩의 파일은 오류가 나요. 실제 인코딩을 알아내서 그 줄을 바꾸세요.

**구분자.** 스크립트는 첫 줄의 쉼표, 세미콜론, 탭 개수를 세요. 헤더에 다른 문자가 들어 있으면 실패하는 단순한 추측이므로, 알고 있다면 `delimiter=`를 넘기세요. 표준 라이브러리에는 `csv.Sniffer`도 있지만 그것 역시 휴리스틱이에요.

**구조.** 표준이 아니라 정보 제공용 설명인 [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180)은 각 줄의 필드 수가 같아야 하고 공백도 필드의 일부라고 해요. 실제 파일은 제각각이에요. 빠진 값이 중간에 있을 수도 있어서, 스크립트는 필드 수가 틀린 레코드를 채워 넣지 않고 거부해요. `strict=True`는 따옴표가 잘못된 입력에서 오류를 내게 해요.

**값.** 텍스트는 [unicodedata 문서](https://docs.python.org/3/library/unicodedata.html)에 설명된 대로 NFC로 정규화하고, 필드 안의 줄바꿈을 포함한 연속 공백은 하나의 공백이 돼요. 줄바꿈이 중요한 메모가 있다면 `tidy`를 바꾸세요. 금액은 `Decimal`과 엄격한 패턴을 써서, `1,2,3`은 123으로 읽히지 않고 거부되며, 점이 천 단위 구분자일 때 `0.500`도 거부돼요. `1.250` 같은 값은 여전히 `decimal_mark` 설정을 따르므로 그 설정이 맞아야 해요.

**중복.** 정리된 모든 열이 일치할 때만 중복이에요. 값이 똑같은 실제 구매 두 건도 합쳐지니, 가능하면 내보내기에 주문 ID를 포함하세요.

**수식.** `=SUM(A1:A9)` 같은 셀은 스프레드시트가 실행할 수 있어요. [OWASP의 CSV 인젝션 페이지](https://community.owasp.org/attacks/CSV_Injection)에 위험한 첫 문자 목록이 있어요. 스크립트는 앞에 작은따옴표를 붙이지만, OWASP는 Excel이 저장 후 다시 열면 이런 보호를 제거할 수 있고 모든 프로그램에 맞는 단일한 방법은 없다고 경고해요. 모르는 사람이 보낸 파일은 신뢰하지 마세요.

## 5단계: 내 파일에 실행하기

`RAW` 예제를 `open("orders.csv", "rb").read()`로 바꾸고, `RULES`를 수정하고, 예제의 건수에만 맞는 마지막 `assert`를 지운 뒤 결과를 쓰세요.

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

그다음 대조하세요. 레코드를 세고, 원본 시스템에서 알고 있는 합계와 비교하고, 무작위로 고른 깨끗한 행 열 개를 원본 옆에 놓고 확인하세요. 거부된 레코드는 모두 읽으세요. 같은 사유가 많다면 규칙이 빠진 것이니, 규칙을 추가하고 파일 전체를 다시 실행하세요. 출력을 손으로 고치지 마세요.

## 더 깊이 알아보기: 큰 파일과 반복 실행

이 버전은 파일 전체를 메모리에 올리는데, 적당한 크기의 내보내기에는 괜찮아요. 큰 파일은 레코드 단위로 읽고 쓰며, 중복 검사용 키 집합만 저장하세요. pandas 같은 라이브러리는 더 많은 도구를 주지만, 의존성이 늘고 직접 통제해야 하는 타입 추측이 따라와요.

규칙과 작은 테스트 파일을 스크립트 옆에 두세요. 새로운 유형의 지저분함이 나타나면 먼저 테스트 파일에 행을 추가한 다음 규칙을 바꾸세요. 작업이 스프레드시트에 있고 문제가 가져오기가 아니라 수식이라면 [엑셀 AI 활용법](@guide:ai-for-excel) 가이드를 보세요. AI가 제안한 규칙은 다른 [환각](@guide:hallucination)처럼 자신 있게 틀릴 수 있어요. [팩트체크 체크리스트](@res:hallucination)는 좋은 습관이에요.

## 자주 묻는 질문 (FAQ)

### CSV를 AI 도구에 올리고 정리해 달라고 하면 안 되나요?

아주 작고 민감하지 않은 파일이라면 시도할 수 있지만, 모든 행을 검증해야 해요. 스크립트를 쓰면 변경 내용을 확인하고 반복할 수 있어요.

### 잘못된 행은 왜 자동으로 삭제하지 않나요?

거부된 행은 오타가 있는 실제 주문일 수 있어요. 누군가 원본에서 고칠 수 있도록 사유와 함께 남겨 두세요.

### 형식이 섞인 날짜는 어떻게 정리하나요?

원본이 만들어 내는 것으로 알고 있는 형식을 순서대로 나열하세요. 같은 모양에 일-월 순서와 월-일 순서를 함께 넣지 마세요. 모호한 값은 먼저 적힌 쪽으로 읽혀 버려요.

### 스크립트가 원본 파일을 바꾸나요?

아니요. 예제는 문자열에서 바이트를 읽고, 파일 버전도 입력을 읽기만 해요. 다른 파일 이름으로 쓰세요.
