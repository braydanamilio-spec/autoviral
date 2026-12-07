---
id: srt-subtitles
title: 무료로 SRT 자막 만들고 고치는 방법
seo_title: 무료 SRT 자막 만들기와 수정하는 방법
description: 브라우저의 음성 인식으로 SRT 자막을 무료로 만든 다음, 틀린 단어와 긴 줄, 타이밍을 실행 가능한 Python 검사기로 고치는 방법을 단계별로 정리했어요.
order: 205
category: workflows
tags: SRT 자막|음성 인식|영상
tagkeys: subtitles|speech-to-text|video
flow: 받아쓰기>단어 고치기>줄 길이 고치기>타이밍 고치기>점검>업로드
glance: 비용=무료, 브라우저에서 실행|파일=일반 UTF-8 .srt|필수=모든 줄 직접 읽기
anchors: SRT 자막 만들기|무료 SRT 생성기|자막 타이밍 수정|음성 인식 자막
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: 초급
value: 겹침과 읽기 어려운 자막을 찾고 타이밍을 옮기는, 테스트를 마친 표준 라이브러리 스크립트와 증상별 수리 표.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-31
publish_at: 2026-12-31T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

SRT 자막을 무료로 만들려면 [자막 스튜디오](/ko/apps/subtitle-studio/)를 열고, "오디오·영상에서 자동 자막"에 영상이나 오디오를 넣고, 말하는 언어를 고른 뒤 **자막 만들기**를 누르고, 입력 상자의 글을 고친 다음 `.srt` 파일을 내려받으면 돼요. 음성 인식(Whisper)은 브라우저에서 실행돼요. 모델을 내려받을 뿐 녹음 파일은 업로드되지 않아요. 그래도 초안은 사람이 읽어 봐야 해요.

## SRT 파일 안에는 무엇이 있나

SRT 파일은 일반 텍스트예요. 자막 하나(큐)마다 번호, 시간 범위, 한 줄 이상의 글, 그리고 빈 줄이 있어요.

```text
1
00:00:01,000 --> 00:00:03,500
안녕하세요, 반갑습니다.

2
00:00:03,600 --> 00:00:06,000
오늘은 자막을 만들어요.
```

시간은 시, 분, 초 다음에 **쉼표**와 밀리초가 와요. [YouTube 도움말](https://support.google.com/youtube/answer/2734698)은 SubRip(.srt)을 기본 형식 중 하나로 소개하고, 파일은 일반 UTF-8이어야 하며 스타일 마크업은 인식되지 않는다고 설명해요. WebVTT는 가까운 친척이지만 `WEBVTT` 줄로 시작하고 [밀리초 앞에 마침표](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format)를 써요. 그래서 `.vtt`를 `.srt`로 이름만 바꿔서는 변환되지 않아요.

## 첫 초안 만들기

우리의 무료 도구 두 개가 SRT를 만들 수 있어요. 다음에 할 일에 맞춰 고르세요.

| | [음성을 텍스트로](/ko/apps/speech-to-text/) | [자막 스튜디오](/ko/apps/subtitle-studio/) |
| --- | --- | --- |
| 입력 | 오디오 파일, 영상 파일 또는 마이크 | 오디오·영상 파일 또는 기존 .srt, .vtt, .ass |
| 타이밍 출처 | Whisper 구간 타임스탬프 | Whisper 단어 타임스탬프를 큐로 묶음 |
| 모델 | tiny(약 44 MB), base(약 80 MB) | tiny(약 41 MB), base(약 77 MB) |
| 내려받기 | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| 줄 길이 제어 | 없음 | 32, 37, 42자 또는 끄기, 1줄 또는 2줄 |
| 알맞은 용도 | 빠른 자막 파일이 딸린 받아쓰기 | 손볼 예정인 자막 |

자막 스튜디오 사용 순서예요.

1. 자동 자막 영역까지 내려가 파일을 추가하세요.
2. 모델을 고르세요. 기기가 감당하면 base를 먼저, 너무 느리면 tiny를 써 보세요.
3. 말하는 언어를 안다면 자동 감지 대신 직접 고르세요.
4. **자막 만들기**를 누르고 기다리세요. 처음 실행할 때는 모델을 내려받아요.
5. 큐가 입력 상자에 나타나요. 아래 출력 상자는 편집 내용을 따라가요.
6. **다운로드**를 누르세요.

음성을 텍스트로 도구에는 함정이 하나 있어요. `.srt`와 `.vtt` 버튼은 받아쓴 텍스트 상자가 **아니라** 인식된 구간으로 파일을 만들어요. 상자에서 고친 단어는 복사한 글과 `.txt` 파일에는 반영되지만 자막 파일에는 반영되지 않아요. 자막을 고치려면 SRT를 내려받아 자막 스튜디오에서 열고 거기서 편집하세요.

## 단어 고치기

[Whisper 모델 카드](https://github.com/openai/whisper/blob/main/model-card.md)는 모델이 말한 적 없는 글을 쓰거나 반복할 수 있고, 일부 언어, 억양, 방언에서는 정확도가 떨어진다고 경고해요. 그러니 영상을 재생하며 함께 읽으세요. 특히 다음을 살펴보세요.

- 이름, 제품명, 전문 용어
- 숫자, 가격, 날짜, 부정 표현("할 수 있다"와 "할 수 없다")
- 무음이나 음악 구간에 나타난 문장
- 같은 구절이 여러 번 반복된 부분

챗봇에게 문장 부호를 맡길 때는 숫자와 시간 범위를 바꾸지 말라고 말한 뒤, 아래 검사기를 실행하세요. 확인하지 않은 서비스에 비공개 녹음을 붙여 넣지 마세요.

## 줄 길이와 읽는 속도 고치기

Netflix는 자사 작품의 납품 규칙을 공개해요. 여러분 채널에 적용되는 법은 아니지만 쓸 만한 기준이에요. [일반 요건](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)은 최대 두 줄, 큐 표시 시간 6분의 5초에서 7초를 허용해요. [영어 스타일 가이드](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide)는 줄당 42자, 성인 프로그램은 초당 최대 20자를 정해요.

자막 스튜디오의 기본값은 42자, 2줄이에요. 들어가지 않는 큐는 여러 큐로 나뉘고, 단어 타이밍이 없으면 글자 수에 비례해 시간을 나눠요. 새로 끊긴 지점은 귀로 확인하세요. 너무 빨라 못 읽는 큐는 도구가 고쳐 주지 않아요. 문장을 줄이거나 표시 시간을 늘리세요.

## 타이밍 고치기

| 증상 | 가능한 원인 | 수리 |
| --- | --- | --- |
| 모든 줄이 같은 만큼 늦음 | 일정한 오프셋(예: 새 인트로를 삭제) | **이동**에 음수 |
| 모든 줄이 같은 만큼 빠름 | 앞부분에 무언가 추가됨 | **이동**에 양수 |
| 처음엔 괜찮다가 갈수록 나빠짐 | 프레임 레이트나 재생 속도 차이 | 모든 시간을 하나의 배율로 늘리기 |
| 컷 이후 한 구간이 어긋남 | 영상이 편집됨 | 컷부터 다시 맞추거나 다시 받아쓰기 |
| 두 큐가 동시에 표시 | 시간 겹침 | 다음이 시작하기 전에 앞 큐 종료 |
| 이상한 문자 | 잘못된 텍스트 인코딩 | UTF-8로 저장 |

**이동**은 초 단위예요. 플러스는 자막이 늦게, 마이너스는 빨리 나타나게 하며, 시간은 0 아래로 내려가지 않아요.

프레임 레이트 메뉴는 모든 시간에 고정 비율을 곱해요. "23.976 → 25" 항목은 약 1.0427을 곱해서 시간이 뒤로 밀려요. "25 → 23.976"은 약 0.959를 곱해요. 라벨만 믿지 마세요. 선택한 뒤 영상 **끝** 부근의 줄을 시험해 보세요. 어긋남이 두 배가 됐다면 반대 항목을 쓰세요.

## Python으로 파일 점검하기

위 도구들은 겹침이나 읽는 속도를 알려 주지 않아요. 이 스크립트는 표준 라이브러리만 쓰고 네트워크가 필요 없으며, 시간을 옮기거나 늘릴 수도 있어요.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

`srtcheck.py`로 저장하고 `python3 srtcheck.py`를 실행하세요. 이 블록을 실행했을 때 다음이 출력됐어요.

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

내 파일에 쓰려면 `SAMPLE`을 `open("video.srt", encoding="utf-8-sig").read()`로 바꾸고, `assert` 줄을 지운 뒤(샘플을 설명하는 줄이에요), `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`로 결과를 새 파일에 저장하세요. `encoding`이 없으면 일부 시스템(주로 Windows)은 악센트 문자에서 실패하거나 잘못된 인코딩으로 저장해요. 원본은 보관하세요.

파서는 일부러 엄격하게 만들었어요. 빈 줄이 빠졌거나 쉼표 대신 점이 쓰이면 멈춰요. 너그러운 판독기는 그런 큐를 조용히 건너뛸 수 있으니, 여기서는 요란한 오류가 더 유용해요. 보고의 큐 번호는 파일 맨 위부터 센 것이에요.

## YouTube에 업로드하기

YouTube 스튜디오에서 [공식 안내 순서](https://support.google.com/youtube/answer/2734796)는 다음과 같아요. **자막**(Subtitles)을 열고, 영상을 고르고, 언어를 추가하고, **추가**(Add)를 누르고, **파일 업로드**(Upload file)를 선택하고, **타이밍 포함**(With timing)을 고른 뒤 **계속**(Continue)을 누르고, 파일을 선택해 저장하세요. 그런 다음 자막을 켠 채 영상을 보세요.

영상 자체도 편집한다면 [무료 AI 영상 도구](@guide:free-ai-video-tools), [유튜브 크리에이터 AI 활용](@guide:ai-for-youtube-creators), [무료 AI 도구 활용법](@guide:free-workflow)을 참고하세요. 통화 녹음의 요약 쪽은 [AI 회의록](@guide:ai-meeting-notes)에서 다루고, 모델이 글을 조각으로 자르는 방식은 [AI 토큰](@guide:tokens)에서 설명해요.

## 더 깊이 알아보기

**타임스탬프가 생기는 방식.** 두 도구 모두 브라우저에서 오디오를 16 kHz로 디코딩하고, 겹침이 있는 30초 창 단위로 받아써요. 음성을 텍스트로 도구는 Whisper에 구간 타임스탬프를 요청해요. 자막 스튜디오는 단어 타임스탬프를 요청한 뒤, 잠깐 멈춘 곳, 문장 끝 부호 뒤, 최대 길이를 넘었을 때, 또는 글이 더는 들어가지 않을 때 새 큐를 시작해요. 이는 모델의 추정이라 큐가 목소리보다 약간 먼저나 나중에 시작할 수 있어요.

**단어 타이밍은 SRT에 남지 않아요.** SRT는 큐 범위만 저장해요. 자동 자막 이후 스튜디오는 입력 상자의 SRT 글로 작업하므로, 거기서 만든 노래방식 ASS는 단어별로 확인해야 해요.

**스테레오 파일.** 도구는 처음 두 채널의 평균을 내요. 한 화자가 아주 작게 녹음된 채널에 있다면 받아쓰기 전에 오디오 믹스를 고치세요.

**모델 선택.** [Whisper 저장소](https://github.com/openai/whisper)는 tiny와 base보다 큰 모델을 나열하며, 성능이 언어에 따라 크게 다르다고 말해요. 브라우저 도구는 작은 두 모델만 제공해요. 초안 품질이 나쁘면 설치와 메모리 비용을 감수하고 더 큰 모델을 로컬에서 실행하는 방법이 있어요.

**검사기의 한계.** 단어가 맞는지, 큐가 목소리와 일치하는지는 알 수 없어요. 글자를 Python 코드 포인트로 세므로, 분해된 악센트 문자는 먼저 정규화(NFC)하세요.

→ [프롬프트 해부: 약한 프롬프트 한 편을 줄별로 고치기](@guide:prompts) · [AI 회의록](@guide:ai-meeting-notes) · [무료 AI 도구 활용법](@guide:free-workflow)

## 자주 묻는 질문 (FAQ)

### 영상을 업로드하지 않고 자막을 만들 수 있나요?

네. 두 도구 모두 녹음은 여러분 기기에서 처리돼요. 모델과 실행 파일만 내려받아요.

### 자막이 화면에 새겨지나요?

아니요. 별도 파일을 받아요. 자막 스튜디오는 영상에 자막을 새길 수 없으니, 필요하면 영상 편집기에서 파일을 불러오세요.

### SRT와 VTT 중 무엇을 써야 하나요?

올릴 곳이 요구하는 것을 쓰세요. YouTube는 둘 다 받아요. HTML `track` 요소를 쓰는 웹페이지는 WebVTT를 사용해요.

### 자막을 번역할 수 있나요?

이 도구들은 말한 언어를 받아쓰며, 번역이 아니라 받아쓰기로 설정돼 있어요. 글은 따로 번역하고 시간은 그대로 둔 뒤, 그 언어를 아는 사람이 읽게 하세요.

### 얼마나 걸리나요?

녹음 길이, 모델, 기기에 따라 달라요. 수치는 안내하지 않으니 1분짜리 클립으로 먼저 시험해 보세요.
