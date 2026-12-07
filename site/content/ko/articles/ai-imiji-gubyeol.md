---
id: spot-ai-images
title: 이미지가 AI 생성물인지 구별하는 방법(과 한계)
seo_title: AI 생성 이미지 구별법
description: 이미지의 AI 생성 여부 확인: 출처, 콘텐츠 자격 증명, IPTC 표시, 워터마크 탐지, 눈에 보이는 단서, 그리고 미탐지 결과가 증명하지 못하는 것.
order: 218
category: workflows
tags: AI 이미지|콘텐츠 출처 정보|검증
tagkeys: ai-images|content-provenance|verification
flow: 출처 찾기>출처 정보 읽기>워터마크 확인>픽셀 살피기>결정
glance: 가장 좋은 첫 단계=출처 찾기|탐지 없음이 증명하는 것=거의 없음|확신이 없으면=공유하지 않기
anchors: AI 생성 이미지 구별법|AI 이미지 판별|이 사진 AI인가|Content Credentials 확인
sources: C2PA: explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verify AI-generated content in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: photo metadata user guide|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative AI and fraud|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: 초급
value: 확인 방법별 "탐지됨"과 "탐지 안 됨"의 의미표와, 출처 표식을 찾는 오프라인 스크립트(한계까지 명시).
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

눈으로 보기만 해서는 이미지가 AI로 생성됐는지 믿을 만하게 알 수 없어요. 가장 쓸모 있는 방법은 네 가지 확인을 이 순서로 결합하는 거예요. **이미지의 출처를 찾고**, 파일에 있는 **출처 정보(provenance) 데이터를 읽고**, 사용됐을 법한 도구를 다루는 **워터마크 탐지기에 물어본** 다음, 그제야 **시각적 결함을 살펴보세요**. 믿을 만한 신호에서 양성이 나오면 알 수 있는 것이 있어요. 음성 결과는 이미지가 진짜라는 증명이 거의 되지 않아요.

그래서 "이거 AI야?"에 대한 솔직한 답은 흔히 "알 수 없다"예요. 그것도 쓸모가 있어요. 어떤 사진이 돈을 내거나, 퍼뜨리거나, 당황하게 만들려는 것이라면, 확인할 수 없다는 것만으로도 기다릴 이유가 충분해요.

## 각 확인으로 알 수 있는 것과 없는 것

| 확인 | 탐지됐다면 | 탐지되지 않았다면 |
| --- | --- | --- |
| 원출처 | 책임질 수 있는 누군가가 맥락과 함께 게시 | 아직 못 찾았을 뿐 |
| 콘텐츠 자격 증명(Content Credentials) | 출처와 편집의 서명된 기록이 있음 | 아무것도 아님: 선택 사항이며 제거될 수 있음 |
| IPTC 소스 표시 | 파일이 AI 출처라고 선언 | 아무것도 아님: 표시는 없거나 삭제될 수 있음 |
| 워터마크 탐지기 | 탐지기가 아는 워터마크가 발견됨 | 그 워터마크가 탐지되지 않았다는 것뿐 |
| 육안 검사 | 의심할 이유 | 아무것도 아님: 깔끔한 사진도 생성물일 수 있음 |

오른쪽 열은 두 번 읽으세요. 실수는 대부분 거기서 생겨요.

## 1단계: 확대하기 전에 출처를 찾으세요

누가 처음, 언제 올렸고, 무엇을 보여 준다고 하는지 물으세요. 평소 쓰는 검색 엔진에서 이미지 역검색을 해 보세요. 더 오래된 사본, 더 큰 원본, 또는 책임을 지고 게재한 언론사나 공식 계정을 찾으세요.

이 단계는 어떤 AI 탐지기도 잡지 못하는 문제도 잡아내요. **거짓 설명이 붙은 진짜 사진**이에요. 예전 홍수 사진을 오늘의 홍수라고 보여 주면 합성은 전혀 아니지만 사람을 속여요.

주장이 중요한 것이라면 글 답변에 쓰는 것과 같은 습관을 적용하세요. [AI 팩트체크 체크리스트](@res:hallucination)가 짧게 정리해 놓은 목록이에요.

## 2단계: 출처 정보를 읽으세요

일부 카메라, 편집기, 생성 도구는 C2PA 표준에 기반한 **콘텐츠 자격 증명**을 붙여요. [C2PA 설명 문서](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html)는 이를 자산의 출처를 암호학적으로 결합한 기록이라고 설명해요. 기록과 파일 사이의 연결을 깨는 변경은 탐지할 수 있어요.

같은 문서는 한계도 분명히 해요.

- 출처 정보만으로는 내용이 사실이거나 정확한지 알 수 없어요.
- 이력이 불완전할 수 있어요. 예를 들어 기록하지 않는 도구에서 편집한 뒤처럼요.
- 자격 증명은 선택 사항이라, 없다고 해서 사진을 믿을 수 없다는 뜻은 아니에요.

[C2PA FAQ](https://c2pa.org/faqs/)는 데이터가 파일에서 분리될 수 있다는 점도 말해요. 보이지 않는 워터마크나 지문이 복구를 도울 수 있지만, 모든 사진에서 기대해서는 안 돼요.

두 번째의 더 단순한 신호는 Digital Source Type이라는 메타데이터 필드예요. [IPTC 사진 메타데이터 가이드](https://www.iptc.org/std/photometadata/documentation/userguide/)는 AI 생성 미디어에 `trainedAlgorithmicMedia` 값을 써야 한다고 해요. 이는 파일에 적힌 선언이지 감식 결과가 아니에요.

## Python으로 하는 간단한 로컬 확인

이 스크립트는 파일에서 이런 텍스트 표식 몇 가지를 찾아요. 오프라인으로 동작하고, 표준 라이브러리만 쓰며, 아무것도 업로드하지 않아요. 비공개 사진이라면 이 점이 중요해요.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

`scan_marks.py`로 저장하세요. 내 파일에는 `python3 scan_marks.py photo.jpg`를 실행하고, 인수 없이 실행하면 자체 테스트가 돌아가며 다음을 출력해요.

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

탐지의 의미를 정확히 아세요. 이 스크립트는 **어떤 서명도 검증하지 않아요**. 특정 글자가 파일 어딘가에 있다는 것만 알아채요. 그 글자는 누구나 파일에 입력할 수 있고, 압축되었거나 다른 곳에 저장된 데이터는 놓쳐요. 탐지되면 제대로 된 검증기로 자격 증명을 살펴볼 이유로 여기세요.

가능하면 원본 파일로 확인하세요. 스크린샷은 화면을 새로 찍은 사진이라 원본의 메타데이터가 담겨 있다고 기대하면 안 돼요. 보낸 사람에게 파일 자체를 달라고 하세요.

## 3단계: 범위를 알고 워터마크 탐지기를 쓰세요

Google은 자사 AI 모델이 만든 콘텐츠에 SynthID라는 보이지 않는 워터마크를 넣고, Gemini 앱에서 확인할 수 있어요. [Google 도움말](https://support.google.com/gemini/answer/16722517)에 따르면:

- 워터마크 확인은 Google AI 도구로 만든 콘텐츠만 인식해요.
- SynthID가 탐지되지 않아도 다른 AI 시스템이 만들었을 수 있어요.
- 워터마크를 담을 만한 디테일이 부족하거나 편집이 아주 작은 경우처럼 결과가 판단 불가일 수 있어요.
- Gemini는 목록에 있는 제품의 버전 2.2 이상 콘텐츠 자격 증명도 읽을 수 있어요. 원격에 저장된 메타데이터는 지원되지 않아요.
- 파일 크기 제한과 일일 할당량이 있어요.

따라서 "Gemini가 SynthID를 찾지 못했다"는 좁은 의미의 진술이지 결백 증명이 아니에요. 업로드는 파일을 제3자에게 보내는 일이기도 해요. 신분증, 의료 영상, 다른 사람의 사적인 사진을 생각 없이 올리지 마세요. [AI 개인정보 설정 체크리스트](@guide:ai-privacy-checklist)를 보세요.

"AI 확률" 점수 하나를 약속하는 웹사이트는 조심해야 해요. 어떤 생성기로 시험했는지, 크기를 바꾸거나 다시 압축한 파일은 어떻게 처리하는지, 근거가 어디에 공개되어 있는지 물어보세요. 알 수 없다면 그 점수를 증거로 삼지 마세요.

## 4단계: 마지막으로 사진을 살펴보세요

[생성형 AI 사기에 관한 FBI 공지](https://www.ic3.gov/PSA/2024/PSA241203)는 일그러진 손이나 발, 비현실적인 치아나 눈, 이상한 얼굴, 어색한 액세서리, 부정확한 그림자, 워터마크, 영상 속 이상한 움직임 같은 결함을 살펴보라고 제안해요.

정지 이미지에 쓸 수 있는 실용적인 순서는 이래요.

1. 손, 귀, 치아, 눈.
2. 간판, 명찰, 포장의 글자.
3. 그림자와 반사: 빛의 위치가 서로 맞나요?
4. 머리카락, 안경, 장신구가 배경과 만나는 경계.
5. 군중이나 무늬에서 반복되거나 녹아내린 디테일.

이것들은 단서이지 검사가 아니에요. 진짜 사진도 움직임 흐림, 필터, 압축, 뷰티 설정 때문에 이상해 보일 수 있어요. 생성기는 변하므로, 한때 흔했던 결함이 다음에 보는 사진에는 없을 수 있어요. 이런 사진이 어떻게 만들어지는지 알고 싶다면 [무료 AI 이미지 생성 도구](@guide:free-ai-image-generators) 가이드를 읽어 보세요.

## 판단 예시

우리 동네 다리가 무너진 사진이 "지금 바로 공유해 달라"는 요청과 함께 전달됐다고 해 봐요.

- 검색해 보니 지역 당국이나 언론사의 보도가 없어요.
- 파일에 자격 증명이 없는데, 이는 아무것도 알려 주지 않아요.
- 워터마크 확인에서 아무것도 안 나오는데, 이는 그 확인이 볼 수 있는 범위만 배제해요.
- 난간 하나가 이상하게 휘어 보이는데, 파손일 수도, 압축일 수도, 생성일 수도 있어요.

올바른 결론은 **미확인**이에요. 공유하지 마세요. 전달하지 않기 위해 가짜라고 증명할 필요는 없어요.

## 돈이나 안전이 걸려 있을 때

가짜 사진은 흔히 사기의 한 부분이에요. 병원에 있다는 "친척", 파손 사진이 붙은 "택배", 만난 적 없는 사람의 프로필 같은 것이요. 이런 경우에는 픽셀 분석을 멈추고 이미 믿는 연락 수단으로 상대를 확인하세요. [AI 음성·딥페이크 사기 전화 가이드](@guide:voice-clone-scams)는 가족과 이런 확인 방법을 정하는 법을 설명해요.

AI 도구의 일상 습관은 [AI 안전하게 사용하기 가이드](@guide:safety)와 인쇄용 [안전한 AI 사용 체크리스트](@res:safety)가 좋은 길잡이예요. 직접 이미지를 게시한다면 AI가 만들었거나 바꾼 경우 그렇게 밝히세요. 우리 [AI 콘텐츠 고지](@page:ai)가 표시 방법의 한 예예요.

## 더 깊이 알아보기: 서명 검증과 추측

두 종류의 도구는 혼동하기 쉬워요. **출처 검증기**는 서명을 확인해요. 이 기록이 서명되었고 지금도 파일과 일치하는가? **탐지기**는 내용에서 무언가를 추정하거나 숨은 표식을 찾아요. 전자는 기록에 대해서는 확실할 수 있지만 기록이 없는 파일에는 아무 말도 못 해요. 후자는 메타데이터 없는 파일도 다룰 수 있지만, 그 방법이 닿는 범위까지만이에요.

유효한 서명이 있어도 질문은 남아요. 서명자를 믿는가, 그리고 정확히 무엇을 주장했는가? C2PA 설명 문서는 서명자에게는 특정하게 나열된 주장만 귀속되며, 신원은 핵심 규격만으로는 다루지 않는다고 해요. 배지만 보고 멈추지 말고 기록의 내용을 읽으세요.

## 핵심 정리

- 픽셀이 아니라 출처부터 시작하세요.
- 탐지됨은 정보를 줄 수 있지만, 탐지 안 됨은 거의 아무것도 증명하지 않아요.
- 탐지기가 어떤 생성기를 다루는지 아세요.
- 누군가 돈이나 긴급한 행동을 요구하면 사진이 아니라 사람을 확인하세요.

## 자주 묻는 질문 (FAQ)

### 사진이 진짜라고 확실히 말해 주는 도구가 있나요?

신호가 없다는 것만으로는 안 돼요. 신뢰하는 서명자의 유효한 출처 정보는 파일이 어디서 왔는지 뒷받침할 수 있어요. 그래도 장면이 설명이 주장하는 뜻이라는 것까지 증명하지는 않아요.

### 메타데이터를 지웠다면 뭔가 숨기는 건가요?

꼭 그렇지는 않아요. 평범한 복사, 스크린샷, 처리 과정에서도 메타데이터는 사라질 수 있어요. 없는 데이터는 그냥 없는 거예요.

### 얼굴은 내 눈으로 봐도 되나요?

눈은 결론을 내리는 데가 아니라 의심을 품는 데 쓰세요. 출처를 확인하고, 아는 사람의 요청이라면 저장해 둔 번호로 전화하세요.

### 판단할 수 없으면 뭐라고 써야 하나요?

"이 이미지는 확인할 수 없었어요"라고 하고 확인한 항목을 적으세요. 확신에 찬 추측보다 그게 더 유용해요.
