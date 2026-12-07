---
id: ocr-text
title: 무료 OCR: 사진이나 스캔 PDF에서 글자 추출하기
seo_title: 무료 OCR: 사진과 스캔 PDF에서 텍스트 복사
description: 사진이나 스캔 PDF를 텍스트로 바꾸는 무료 방법: 휴대폰, Windows, Google Docs, Tesseract, OCRmyPDF와 OCR 오류를 잡는 Python 점검.
order: 214
category: workflows
tags: OCR|스캔 PDF|무료 도구
tagkeys: ocr|pdf|free-tools
flow: 깨끗한 이미지 준비>도구 선택>텍스트 추출>숫자와 이름 확인>원본과 함께 저장
glance: 사진 한 장=휴대폰이나 Windows 텍스트 도구|스캔 PDF=OCRmyPDF|항상 확인=숫자, 이름, 표
anchors: 무료 OCR|이미지에서 글자 복사|스캔 PDF 검색 가능하게|OCR 오류 확인
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: 초급
value: 무료 OCR 경로를 고르는 결정표와, 문자 오류율, 글자와 숫자가 섞인 단어, 합계 재계산으로 틀린 숫자를 찾는 실행 가능한 Python 점검.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

사진이나 스캔에 있는 글자를 다시 타이핑하지 않고 가져오고 싶나요? 이미 가진 것을 쓰세요. 사진 한 장이면 휴대폰이나 컴퓨터의 텍스트 도구를 쓰세요. 업로드해도 되는 이미지나 작은 PDF는 Google Drive에서 Google Docs로 여세요. 비공개로 두면서 검색 가능하게 만들고 싶은 스캔 PDF는 내 컴퓨터에서 **OCRmyPDF**를 실행하세요. 그런 다음 OCR은 조용히 실수하므로 모든 숫자와 이름을 원본과 대조하세요.

OCR은 광학 문자 인식이에요. 소프트웨어가 글자 그림을 보고 어떤 글자인지 추측해요. "추측"이라는 말이 중요해요. 내 눈에 완벽해 보이는 스캔도 7을 1로 바꿀 수 있어요.

## 표 하나로 방법 고르기

| 가진 자료 | 무료 방법 | 기기에 남나요? | 주의할 점 |
| --- | --- | --- | --- |
| iPhone에 저장한 사진 | Live Text | Apple 개인정보 약관 확인 | 모든 언어와 지역에서 되지는 않음 |
| Windows 11 화면의 내용 | Snipping Tool, Text actions | 네, Microsoft에 따르면 | 복사해 붙여 넣은 뒤 확인 |
| 노트 안의 그림 | OneNote, Copy Text from Picture | 동기화 설정에 따라 다름 | 인식에 시간이 걸릴 수 있음 |
| 이미지나 작은 PDF | Google Drive에서 Google Docs로 열기 | 아니요, 업로드됨 | 표와 단 구성이 자주 사라짐 |
| 여러 쪽의 스캔 PDF | OCRmyPDF | 네 | 설치와 터미널 필요 |
| 스크립트에서 이미지 하나씩 | Tesseract | 네 | 이미지 품질이 매우 중요 |

신분증, 의료 기록, 계약서를 어딘가에 업로드하기 전에 [개인정보 설정 체크리스트](@guide:ai-privacy-checklist)를 읽으세요. 내가 공유할 권한이 없는 문서라면 로컬에 두세요.

## 방법 1: 이미 가진 도구

**iPhone.** [Apple 안내](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios)는 이렇게 설명해요. Language & Region 설정에서 Live Text가 켜져 있는지 확인하고, 사진을 열고, 텍스트 감지 버튼을 누른 뒤, 텍스트를 선택해 복사해요. 메모에 붙여 넣으세요. Live Text는 모든 언어와 지역에서 제공되지는 않으니 내 환경이 지원되는지 확인하세요.

**Windows 11.** [Microsoft의 Snipping Tool 페이지](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b)에 따르면 화면을 캡처하고 **Text actions**를 선택한 다음 텍스트 일부 또는 전체를 복사해요. Microsoft는 이 인식이 기기에서 로컬로 실행된다고 밝혀요.

**OneNote.** 그림을 삽입하고 마우스 오른쪽 버튼으로 클릭한 뒤 **Copy Text from Picture**를 선택하세요. 여러 쪽 인쇄물은 한 쪽 또는 전체 쪽을 복사할 수 있어요. [Microsoft는](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) 그림이 아직 처리 중이면 명령이 바로 나타나지 않을 수 있다고 안내해요.

## 방법 2: Google Drive에서 Google Docs로

컴퓨터에서 파일을 Drive에 업로드하고 오른쪽 클릭한 뒤 **Open with**, 그다음 **Google Docs**를 선택하세요. 인식된 텍스트가 담긴 새 문서가 생겨요.

[Google 도움말 페이지](https://support.google.com/drive/answer/176692?hl=en)에는 도구 탓을 하기 전에 알아 둘 조건이 있어요.

- 파일은 2 MB 이하여야 해요.
- 글자 높이는 최소 10픽셀이어야 해요.
- 페이지가 똑바로 서 있어야 하니 먼저 회전하세요.
- 조명이 고르고 대비가 뚜렷한 선명한 이미지와 흔한 글꼴이 가장 잘 돼요.
- 굵게, 기울임, 줄 바꿈은 유지될 가능성이 높아요. 목록, 표, 단, 각주는 유지되지 않을 가능성이 높아요.

PDF가 더 크면 나누거나 아래의 로컬 방법을 쓰세요.

## 방법 3: 스캔 PDF를 로컬에서 비공개로

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html)는 오픈 소스예요. Tesseract 엔진을 써서 스캔 PDF에 텍스트 레이어를 추가하므로, 페이지는 스캔 그대로 보이면서 검색과 복사가 가능해져요. 설치한 뒤(시스템별 방법은 문서를 따르세요) 기본 명령은 이래요.

```bash
ocrmypdf -l eng input.pdf output.pdf
```

[쿡북](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html)의 유용한 옵션이에요.

- 여러 언어가 섞였다면 `-l eng+fra`. 각 언어 팩이 설치돼 있어야 해요. `-l`이 없으면 영어로 간주해요.
- `--deskew`는 살짝 기울어진 페이지를 바로잡아요.
- `--rotate-pages`는 옆으로 누웠거나 뒤집힌 페이지를 고쳐요.
- `--sidecar output.txt`는 인식한 텍스트를 일반 파일로도 써요.

PDF에 이미 텍스트가 있으면 기본적으로 오류를 내고 멈춰요. OCR이 아예 필요 없을 수 있다는 신호예요. 먼저 PDF 뷰어에서 글자를 선택해 보세요.

이미지 하나라면 [Tesseract 명령줄](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html)에서 출력 이름을 `-`로 하면 텍스트가 화면에 출력돼요.

```bash
tesseract page.png - -l eng
```

[언어 목록](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html)에는 언어마다 코드가 있어요. 예를 들어 베트남어는 `vie`예요. 명령 끝에 `tsv`를 붙이면 인식한 단어별 신뢰도를 담은 `conf` 열이 있는 표가 나와요. 값이 낮은 곳부터 확인하세요. 값이 높다고 정확하다는 증거는 아니에요.

## 결과가 엉망일 때

도구를 바꾸기 전에 이미지부터 고치세요. [Tesseract 품질 가이드](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)는 흔한 원인을 정리해요.

| 증상 | 가능한 원인 | 시도할 것 |
| --- | --- | --- |
| 곳곳에 틀린 글자가 많음 | 낮은 해상도 | 300 DPI 이상으로 다시 스캔 |
| 줄이 합쳐지거나 뒤섞임 | 기울어진 페이지 | 기울기 보정 또는 정면에서 다시 촬영 |
| 가장자리에 이상한 기호 | 어두운 스캐너 테두리 | 잘라내기 |
| 바짝 자른 이미지에서 결과가 비거나 나쁨 | 여백이 없거나 너무 큼 | 작은 테두리 남기기 |
| 점 얼룩이 문장부호로 인식 | 노이즈 | 더 좋은 조명, 깨끗한 스캔 |
| 표의 값이 뒤섞임 | 레이아웃을 이해하지 못함 | 열별로 자르거나 표를 직접 입력 |

휴대폰으로 찍을 때는 페이지와 평행하게 들고, 반사를 피하도록 옆에서 빛을 비추고, 페이지가 화면을 채우게 하세요.

손글씨는 별개의 문제예요. OCRmyPDF 문서는 손글씨를 인식할 수 없다고 해요. 또 여러 단의 읽기 순서가 틀릴 수 있고 알 수 없는 글자를 내놓을 수 있다고 경고해요.

## 훑어보지 말고 오류를 확인하기

훑어보면 정작 돈이 걸린 오류를 놓쳐요. 간단한 점검 세 가지를 쓰세요.

1. 표본으로 **측정**하기: 몇 줄을 직접 입력해 비교해요.
2. `B1ue`처럼 글자와 숫자가 섞인 **의심 단어 표시**하기.
3. 계산이 있는 것(항목 금액과 합계)은 **다시 계산**하기.

아래를 `check_ocr.py`로 저장하고 `python3 check_ocr.py`를 실행하세요. 표준 라이브러리만 써요. 영수증은 방법을 보여 주려고 **손으로 만든 가상의 것**이며 어떤 OCR 엔진의 출력도 아니에요.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

출력은 이래요.

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

틀린 글자 세 개면 문자 오류율이 겨우 3.4%라 괜찮게 들려요. 하지만 합계는 틀렸어요. 세 번째 오류, 57,000을 51,000으로 읽은 것은 글자와 숫자가 섞이지 않아 계산 점검만이 잡아내요. 점수 하나로는 부족한 이유예요.

`check_sums`의 패턴을 내 레이아웃에 맞게 고치고, `TRUTH`와 `OCR`을 내 텍스트로 바꾸세요. 예시 결과를 고정하는 `assert` 줄은 수정하거나 지우세요.

## AI 도우미로 정리하기

채팅 도우미는 깨진 줄 바꿈을 고치거나 줄을 표로 바꿀 수 있어요. 동시에 숫자를 조용히 "고치거나" 빠진 단어를 지어낼 수도 있어요. [환각](@guide:hallucination)의 한 형태예요. 내가 승인하지 않는 한 모든 글자를 그대로 두고, 읽을 수 없는 부분은 `[?]`로 표시해 달라고 하세요. 그리고 출력을 기억이 아니라 OCR 텍스트와 비교하세요.

긴 문서는 [AI로 PDF 요약하는 법](@guide:ai-summarize-documents)을 보고, OCR을 먼저 실행하세요. 표를 스프레드시트로 옮기려면 [엑셀 AI 활용법](@guide:ai-for-excel)을 읽으세요. 인용할 수치는 [사실 확인 체크리스트](@res:hallucination)를 곁에 두고 확인하세요.

## 더 깊이 알아보기

**문자 오류율과 단어 오류율.** 스크립트는 편집 거리(삽입, 삭제, 치환)를 기준 텍스트 길이로 나눠요. 단어 오류율은 단어 단위로 같은 계산을 하며, 글자 하나가 틀리면 단어 전체가 망가지므로 더 엄격해요. 둘 다 사람이 입력한 믿을 만한 기준이 필요해요.

**악센트가 있는 언어에서는 Unicode가 중요해요.** 같은 악센트 글자를 코드 포인트 하나로 저장할 수도, 글자와 기호로 저장할 수도 있어요. 스크립트는 먼저 두 텍스트를 한 형식으로 정규화하므로 똑같아 보이는 글자가 오류로 세어지지 않아요.

**문제가 생기는 곳에서 표본을 뽑으세요.** 긴 보관 자료는 첫 페이지만이 아니라 상태가 가장 나쁜 스캔의 페이지를 확인하세요. 법률, 의료, 금융 자료는 오류율이 어떻게 나오든 모든 수치를 확인하세요.

**원본을 보관하세요.** OCR 결과는 편의용 사본이에요. 증거는 여전히 스캔이므로 둘 다 저장하고 비슷한 이름을 붙이세요.

## 이 조언이 맞지 않는 경우

장식 글꼴, 글자 위의 도장, 흐려진 감열지, 손글씨, 빽빽한 다단 레이아웃은 무료 도구가 자주 실패해요. 그런 경우에는 고치는 것보다 직접 입력하는 편이 빠를 수 있어요. 계산 점검은 숫자가 서로 맞아야 하는 곳에서만 도움이 돼요. 틀린 계좌 번호나 잘못 읽은 이름은 검증하지 못해요.

## 핵심 정리

- 그림 한 장은 휴대폰이나 Windows의 기본 도구를 쓰세요.
- 스캔 PDF가 컴퓨터 밖으로 나가면 안 될 때는 OCRmyPDF를 쓰세요.
- 도구를 바꾸기 전에 이미지를 개선하세요.
- 숫자와 이름을 확인하고 합계를 다시 계산하세요.
- 원본 스캔을 텍스트 옆에 보관하세요.

## 자주 묻는 질문 (FAQ)

### 무료 OCR로 청구서 처리가 충분한가요?

초안으로는 대개 괜찮지만, 확인 없이는 절대 안 돼요. 합계를 다시 계산하고 식별 번호는 한 글자씩 비교하세요.

### PDF가 스캔본인지 어떻게 알 수 있나요?

뷰어에서 문장을 선택해 보세요. 페이지 전체가 그림으로만 선택된다면 아마 스캔본이에요.

### OCR이 표 레이아웃을 유지할 수 있나요?

기대하지 마세요. Google은 표와 단이 감지되지 않을 가능성이 높다고 하고, Tesseract 가이드도 별도의 레이아웃 작업 없이는 표가 어렵다고 해요.

### OCR을 위해 문서를 업로드해도 안전한가요?

문서와 서비스에 따라 달라요. 민감한 자료는 로컬 도구를 우선하고 서비스의 데이터 약관을 읽으세요.

다음 단계: [추출한 텍스트를 AI로 요약하기](@guide:ai-summarize-documents).
