---
id: transcribe-audio
title: 녹음 파일을 무료로 텍스트로 받아쓰는 방법
seo_title: 녹음 파일을 무료로 텍스트로 받아쓰는 방법
description: 브라우저의 Whisper로 녹음을 무료로 텍스트로 바꾼 뒤 초안을 뜯어봐요. 오류, 이름, 숫자, 반복, 빠진 문단을 확인하는 방법이에요.
order: 226
category: workflows
tags: 음성 인식|받아쓰기|오디오
tagkeys: speech-to-text|audio
flow: 녹음>받아쓰기>음성과 대조하며 읽기>숫자와 이름 고치기>문단 나누기>저장
glance: 비용=브라우저의 무료 도구|업로드=녹음은 기기에 남음|필수=초안을 음성과 대조
anchors: 녹음 텍스트 변환 무료|녹음 파일 받아쓰기|브라우저 무료 전사|음성 메모 텍스트 변환
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: type with your voice|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: 초급
value: 받아쓴 원본 초안을 부분별로 분석하고, 확인할 숫자와 반복 문장을 나열하는 테스트된 표준 라이브러리 스크립트.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

녹음을 무료로 텍스트로 바꾸려면 [음성을 텍스트로](/ko/apps/speech-to-text/)를 열고, 오디오나 영상 파일을 추가하고, 말하는 언어를 고른 뒤 **받아쓰기**를 누르고, 텍스트를 복사하거나 `.txt`로 내려받으세요. 이 도구는 OpenAI의 Whisper 모델을 브라우저에서 실행해요. 모델 파일은 내려받지만 여러분의 오디오는 업로드되지 않아요. 얻는 것은 초안이고, 쓸모 있는 작업은 그것을 확인하는 일이에요.

자막 파일이 목표라면 [SRT 자막 만드는 방법](@guide:srt-subtitles)을 읽으세요. 통화에서 결정 사항과 할 일을 뽑는 것이 목표라면 [AI 회의록](@guide:ai-meeting-notes)을 보세요. 이 페이지가 다루는 것은 하나예요. 읽기 좋고 믿을 수 있는 텍스트예요.

## 첫 번째 실행

1. [음성을 텍스트로](/ko/apps/speech-to-text/)를 여세요.
2. 모델을 고르세요. tiny는 약 44 MB, base는 약 80 MB로 표시돼요. 둘 중 base가 더 정확하고 tiny가 더 빨라요.
3. **말하는 언어**를 확인하세요. 메뉴가 이미 페이지 언어나 지난번 선택으로 설정돼 있을 수 있어요. 실제 말하는 언어로 바꾸거나 자동 감지를 고르세요.
4. 오디오나 영상 파일을 추가하세요. 파일을 읽지 못하면 페이지가 MP3, WAV, M4A, MP4를 권해요. **마이크로 녹음**을 누를 수도 있어요.
5. **받아쓰기**를 누르세요. 첫 실행에서는 모델과 런타임 파일을 내려받으니, 데이터를 써도 괜찮은 연결을 사용하세요.
6. 텍스트가 나타나면 나가기 전에 복사하거나 내려받으세요. 새로 실행하면 칸이 지워져요.

마이크 버튼은 도구가 받아쓰기하기 위해서만 녹음해요. 그 오디오를 저장하는 버튼은 페이지에 없으니, 보관해야 한다면 먼저 녹음기를 쓰세요. 우리 [화면 녹화기](/ko/apps/screen-recorder/)에는 내려받기 버튼이 있는 마이크 전용 모드가 있어요.

받아쓰기가 시작되기 전에 브라우저가 [파일 전체](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)를 읽고 디코딩해야 해요. 그래서 아주 긴 녹음에는 메모리가 많이 필요해요. 페이지가 버거워하면 나누어 자르고, 한 시간 분량을 돌리기 전에 1분으로 시험해 보세요.

## 받아쓴 원본 초안 뜯어보기

받게 될 수 있는 초안의 지어낸 예시예요. 이 가이드를 위해 쓴 것이며 테스트 출력이 아니에요.

```text
그래서 회의는 금요일 14:30으로 옮겨요 의자 25개가 필요해요 시청해 주셔서 감사합니다
시청해 주셔서 감사합니다 예산은 아직 승인됐어요 12일 전에 Lan에게 물어보세요
```

한 조각씩 뜯어볼게요.

**덩어리 모양.** 도구는 받아쓴 내용을 한 덩어리 텍스트로 보여 줘요. 제목이나 화자 이름은 붙이지 않아요. 문장 부호와 대문자는 모델이 정하며 고르지 않을 수 있어요. 문단 나누기는 여러분 몫이에요.

**시간과 개수.** "14:30"과 "25"는 정확해 보여서 믿기 쉬워요. 그 부분을 다시 재생하세요. 틀린 숫자도 맞는 숫자만큼 매끄럽게 읽혀요.

**엉뚱한 문장.** "시청해 주셔서 감사합니다"는 회의에 어울리지 않아요. [Whisper 모델 카드](https://github.com/openai/whisper/blob/main/model-card.md)는 출력에 실제로 말하지 않은 텍스트가 들어갈 수 있고, 반복된 텍스트가 생길 수 있다고 해요. 그 지점을 들어 보세요. 아무도 말하지 않았다면 두 개 모두 지우세요.

**뒤집힌 의미.** "예산은 아직 승인됐어요"는 이상해요. 화자는 아마 "안 됐어요"라고 말했을 거예요. 짧은 한 글자가 결정을 뒤집으니, 모든 부정 표현을 귀로 확인하세요.

**이름.** 모델은 사람이나 제품 이름의 철자를 추측할 수만 있어요. 올바른 철자 목록을 옆에 두고 하나씩 검색하세요.

**화자.** "Lan에게 물어보세요"를 누가 말했는지는 아무것도 알려 주지 않아요. 같은 모델 카드는 화자 분류와 화자 분리(diarization)가 충분히 평가되지 않았다고 해요. 이름은 직접, 확실한 곳에만 넣으세요.

## 무료 방법 비교

| 방법 | 파일을 받나요? | 오디오가 가는 곳 | 알아둘 점 |
| --- | --- | --- | --- |
| [음성을 텍스트로](/ko/apps/speech-to-text/) | 예, 오디오 또는 영상 | 기기에서 처리 | 작은 모델 두 개, 화자 표시 없음 |
| [Google 문서 음성 입력](https://support.google.com/docs/answer/4492226) | 도움말은 실시간 마이크 음성만 설명 | Google 약관 확인 | Chrome, Edge, Safari 필요 |
| [Word 받아쓰기(Transcribe)](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | 예: WAV, MP4, M4A, MP3 | OneDrive에 저장 | Microsoft 365 구독이 필요해서, 이미 있을 때만 무료 |

Word는 화자를 "Speaker 1", "Speaker 2" 식으로 구분하며, 해당 페이지에는 업로드 오디오의 월간 한도가 적혀 있어요. 요금제는 바뀌니 의존하기 전에 링크한 페이지를 읽으세요. 파일을 스피커로 재생해 음성 입력 칸에 받게 하는 것도 시도할 수는 있지만, 주변 소음이 섞이므로 권하지 않아요.

## 다시 실행하기 전에 오디오 개선하기

초안이 형편없으면 단어 하나하나 고치는 것이 입력을 고치는 것보다 느릴 수 있어요.

- 일정한 치직거림이나 웅웅거림은 [배경 소음 제거](@guide:denoise-audio) 방법으로 없앤 뒤 귀로 비교하세요.
- 아주 작게 녹음된 파일은 [음량 조절](@guide:audio-loudness) 단계를 따라 키우세요.
- tiny를 썼다면 base 모델을 써 보세요.
- 자동 감지가 틀렸다면 말하는 언어를 직접 설정하세요.
- 한 사람이 마이크에서 멀리 앉았다면 그 사람의 발언에 오류가 더 많다고 보고 먼저 확인하세요.

[Whisper 저장소](https://github.com/openai/whisper)는 언어에 따라 성능이 크게 다르다고 밝혀요. 한 녹음의 좋은 결과는 다른 녹음에 대해 거의 알려 주지 않아요.

## 확인할 곳을 파이썬으로 나열하기

이 스크립트는 표준 라이브러리만 쓰며 네트워크가 필요 없어요. 문장을 문단으로 묶고, 확인할 숫자를 나열하고, 두 번 이상 나오는 문장을 알려 줘요. 문장 끝 부호에 의존하니, 초안에 없다면 먼저 마침표를 넣으세요.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

`review.py`로 저장하고 `python3 review.py`를 실행하세요. 이 블록을 실행했을 때 다음이 출력됐어요.

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

자신의 받아쓰기 결과에는 `SAMPLE`을 `open("transcript.txt", encoding="utf-8").read()`로 바꾸고 `assert` 줄을 지우세요. 스크립트는 확인할 곳을 가리킬 뿐이에요. 무엇을 말했는지는 알 수 없고, 글자로 쓴 숫자는 나열되지 않아요.

## 마무리하고 보관하기

오디오를 재생하면서 텍스트 전체를 한 번 읽으세요. 알아들을 수 없는 부분은 추측하지 말고 "[불분명 12:40]"처럼 표시하세요. 텍스트가 받아들여질 때까지 원본 녹음을 보관하세요.

공용 컴퓨터에서는, 이 사이트가 지난 작업을 보여 주기 위해 결과의 처음 80자를 브라우저의 로컬 저장소에도 저장한다는 점에 유의하세요. 신경 쓰인다면 사이트 데이터를 지우세요.

녹음 속 사람들을 생각하세요. 녹음하거나 받아쓰기 전에 허락을 받으세요. 텍스트를 다듬으려고 챗봇에 붙여 넣을 계획이라면 [안전한 AI 사용 체크리스트](@res:safety)와 [AI 개인정보 설정 가이드](@guide:ai-privacy-checklist)를 확인하세요. 이름과 숫자는 바꾸지 말라고 요청한 뒤, [팩트체크 체크리스트](@res:hallucination)로 초안과 비교하세요. 이 사이트가 데이터를 어떻게 다루는지는 [개인정보 처리방침](@page:privacy)에 설명돼 있어요.

## 더 깊이 알아보기

**오디오는 어떻게 처리되나.** 도구는 브라우저에서 16 kHz로 디코딩해요. 채널이 둘 이상인 파일은 처음 두 채널의 평균을 내요. 그런 다음 백그라운드 워커에서 30초 창, 5초 스트라이드로 받아써요. 세 번째 채널의 화자는 빠지게 돼요.

**내려받기마다 담기는 것.** `.txt` 파일은 여러분의 수정 사항을 포함해 받아쓰기 칸의 내용을 그대로 가져가요. `.srt`와 `.vtt` 버튼은 인식된 구간으로 만들기 때문에 칸에서 수정한 내용이 반영되지 않아요.

**번역이 아니라 받아쓰기.** 도구는 받아쓰기로 설정돼 있어요. 말한 언어와 다른 언어를 고르는 것은 믿을 만한 번역 방법이 아니에요.

## 자주 묻는 질문 (FAQ)

### 녹음이 업로드되나요?

아니요. 모델과 런타임 파일은 내려받고, 오디오는 기기에서 처리돼요.

### 화자를 구분할 수 있나요?

아니요. 도구는 화자 표시 없는 텍스트를 돌려 줘요. 들으면서 직접 추가하세요.

### 영상 파일을 쓸 수 있나요?

예. 파일 선택기는 오디오와 영상을 받아요. 특정 파일이 디코딩되는지는 브라우저에 따라 달라요.

### 얼마나 정확한가요?

수치는 제시하지 않아요. 녹음, 언어, 목소리, 모델에 따라 달라요. 짧은 구간을 시험해 직접 오류를 세어 보세요.
