---
id: screen-recording
title: 목소리까지 담는 무료 화면 녹화 방법
seo_title: 목소리까지 담는 무료 화면 녹화 방법
description: 목소리와 함께 화면을 무료로 녹화하고 흔한 문제를 고쳐요. 소리 없음, 시스템 소리 없음, 권한 차단, 프레임 끊김, 낯선 파일 형식까지.
order: 227
category: workflows
tags: 화면 녹화|영상|오디오
tagkeys: video|audio
flow: 대상 선택>마이크 허용>짧은 테스트>녹화>소리 확인>내려받기
glance: 비용=무료, 시스템이나 브라우저에 내장|필요한 것=화면을 캡처할 수 있는 브라우저|필수=본 녹화 전 짧은 테스트
anchors: 화면 녹화 음성 무료|화면 녹화 소리 안 남|마이크 무료 화면 녹화기|화면과 소리 녹화
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: record the screen on Mac|https://support.apple.com/en-us/102618;;Apple Support: screen and system audio permission|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: record the screen on iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera and microphone permissions|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe documentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: 초급
value: 소리가 없거나 실패한 화면 녹화의 증상별 해결 목록과, 파일에서 오디오 트랙을 찾는 테스트된 표준 라이브러리 스크립트.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

설명할 수업이나 보여 줄 버그가 있어서 녹화를 눌러요. 그런데 재생하니 아무 소리가 없어요. 브라우저에서 목소리와 함께 화면을 무료로 녹화하려면 [화면 녹화기](/ko/apps/screen-recorder/)를 열고, **마이크 녹음**을 체크한 채 **녹화 시작**을 누르고, 화면, 창, 탭 중 하나를 고른 뒤 마이크를 허용하세요. 본 녹화 전에 10초를 녹화하고 **정지**를 눌러 재생해 보세요.

## 녹화 도구 고르기

| 사용 환경 | 무료 방법 | 음성 |
| --- | --- | --- |
| 데스크톱 브라우저 | [화면 녹화기](/ko/apps/screen-recorder/) | 마이크 체크란, 기본으로 켜짐 |
| Mac | [스크린샷 도구 막대](https://support.apple.com/en-us/102618), Shift-Command-5 | Options(옵션)에서 마이크 선택 |
| Windows | [캡처 도구(Snipping Tool)](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Windows 키 + Shift + R | 우리가 읽은 도움말에는 오디오 설정 설명이 없으니 테스트하세요 |
| iPhone | [제어 센터의 화면 기록](https://support.apple.com/en-us/102653) | 기록 버튼을 길게 누르고 마이크 켜기 |

메뉴는 시스템 버전에 따라 달라요. 다르게 보이면 링크한 페이지를 따르세요. 이 웹 도구는 iPhone이나 iPad의 화면을 캡처할 수 없어요. 해당 브라우저들이 웹 페이지에 화면 캡처를 제공하지 않기 때문이에요.

## 브라우저 도구로 녹화하기

1. **녹화 대상**을 화면, 창 또는 탭으로 설정하세요.
2. 목소리를 담으려면 **마이크 녹음**을 체크한 채 두세요.
3. **화면 또는 탭 오디오 녹음**도 체크되어 있어요. 목소리만 원하면 해제하세요.
4. 구석에 얼굴을 넣고 싶으면 **웹캠 오버레이**를 체크하고 위치, 크기, 모양을 고르세요.
5. 3초 카운트다운을 그대로 두거나 다른 값을 고르세요.
6. **녹화 시작**을 누르고, 공유할 대상을 고르고, 권한 요청을 허용하세요.
7. **정지**를 누르고, 결과를 재생한 뒤 **내려받기**를 누르세요.

브라우저 자체의 컨트롤로 공유를 중지해도 녹화가 끝나요. 녹화물은 메모리에 있으니 페이지를 닫기 전에 내려받으세요. **예제 사용해 보기**는 권한 요청 없이, 그려진 애니메이션과 신호음으로 짧은 녹화를 만들어요. 브라우저가 녹화를 할 수 있기는 한지 알 수 있어요.

## 해결: 목소리가 없을 때

- 시작을 누르기 전에 **마이크 녹음**이 체크되어 있었는지 확인하세요. 녹화 중에는 이 칸이 잠겨요.
- 브라우저의 사이트 권한을 확인하세요. Chrome에서 [문서에 안내된 경로](https://support.google.com/chrome/answer/2693767)는 설정, 개인정보 보호 및 보안, 사이트 설정, 마이크 순서예요.
- 시스템이 지금 말하고 있는 마이크를 사용하는지 확인하세요. 연결한 헤드셋이나 웹캠 마이크가 선택되어 있을 수 있어요.
- 장치를 점유하고 있을 수 있는 통화 앱을 닫고 다시 시도하세요.
- 액세스가 차단됐다고 나오면 허용한 뒤 시작을 다시 누르세요. 마이크를 찾을 수 없다고 나오면 연결하세요.

도구는 에코 제거와 소음 억제를 켠 상태로 마이크를 요청해요. 이는 브라우저에 대한 요청이며, 무엇을 적용할지는 브라우저가 결정해요.

## 해결: 컴퓨터 소리가 없을 때

목소리와 컴퓨터에서 나는 소리는 별개의 두 음원이에요. 두 번째를 제공할 수 있는지는 브라우저가 결정해요. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)에 따르면 오디오 트랙은 공유하기로 고른 대상에서 오디오가 지원되고 사용 가능할 때만 포함돼요.

그러니 공유 창에서 오디오 공유 스위치를 찾아보세요. 소리가 웹 페이지에서 난다면 전체 화면 대신 브라우저 탭을 공유해 보세요. 공유 오디오가 들어오지 않으면 도구가 녹화에 그 소리가 포함되지 않는다는 경고를 보여 줘요. 20분 동안 말하기 전에 그 경고를 읽으세요.

브라우저가 두 음원을 섞지 못하면 도구는 마이크만 녹음하고 그렇게 알려 줘요. 섞을 수 있으면 둘을 한 트랙으로 합쳐요. 나중에 균형을 다시 맞출 수 없으니, 목소리가 또렷하게 남도록 다른 소리의 볼륨을 충분히 낮추세요.

## 해결: 시작되지 않을 때

| 증상 | 가능한 원인 | 시도할 것 |
| --- | --- | --- |
| "취소되었거나 차단되었습니다" 메시지 | 공유 창을 닫았거나 시스템이 차단함 | 시작을 다시 누르고 시스템 권한 확인 |
| Mac에서 고를 것이 없음 | 브라우저에 화면 권한이 없음 | Apple 메뉴, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| 시작 버튼이 회색 | 브라우저에 필요한 기능이 없음 | 컨트롤 위의 안내를 읽고 다른 최신 브라우저 시도 |
| 웹캠 오버레이 거부됨 | 캔버스 녹화나 카메라를 쓸 수 없음 | 오버레이를 해제하고 화면만 녹화 |
| "카메라나 마이크를 찾을 수 없습니다" | 장치 없음 | 장치를 연결하거나 해당 옵션 해제 |

화면 공유는 클릭으로 시작해야 하고 매번 허용해야 해요. 이는 브라우저 인터페이스가 그렇게 설계된 것이지 오류가 아니에요.

## 해결: 영상이 끊기거나 이상할 때

웹캠 오버레이를 쓰면 도구가 두 화면을 초당 약 30번 캔버스에 그려요. 숨겨지거나 최소화된 탭은 프레임이 빠질 수 있으니, 실제로 쓸 창으로 짧게 테스트하세요. 오버레이가 없으면 캔버스 단계도 없어요. 오버레이가 있으면 합쳐진 화면은 가장 긴 변이 1920픽셀로 제한되기도 해요.

파일은 WebM이나 MP4일 수 있어요. 도구는 WebM을 먼저 두는 정해진 순서로 형식을 시도하고, 브라우저가 지원한다고 답한 첫 번째를 사용해요. [지원한다는 답이 보장은 아니에요](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static). 녹화가 실패할 수도 있어요. 방금 녹화한 파일에서는 탐색이 안 되는 플레이어도 있어요. 편집기가 파일을 거부하면 변환하거나 [영상을 압축](@guide:compress-video)하는 것이 도움이 될 수 있어요. 원본은 보관하세요.

## 파일에 오디오 트랙이 있는지 확인하기

무음에는 두 가지 뜻이 있어요. 파일에 오디오 트랙이 아예 없거나, 트랙은 있는데 아무것도 녹음되지 않은 경우예요. 이 표준 라이브러리 스크립트는 WebM과 MP4 파일에서 트랙 표시를 찾아요. [Matroska 코덱 ID](https://www.matroska.org/technical/codec_specs.html)와 [MP4 핸들러 코드](https://mp4ra.org/registered-types/handlers) `vide`, `soun`을 사용해요.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

`tracks.py`로 저장하고 `python3 tracks.py`를 실행하세요. 이 블록을 실행했을 때 다음이 출력됐어요.

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

자신의 파일에는 예제 주석부터 아래 전체를 `print(report(open("recording.webm", "rb").read()))`로 바꾸세요. 파일 전체를 메모리에 읽어요. 완전한 파서가 아니라 표시를 빠르게 찾는 방식이라, 다른 코덱을 놓치거나 우연히 바이트가 일치할 수 있어요. 철저한 답이 필요하면 [`-show_streams` 옵션의 ffprobe](https://ffmpeg.org/ffprobe.html)가 각 스트림을 나열해요.

오디오 트랙이 없으면 음원이 아예 캡처되지 않은 거예요. 권한과 체크란으로 돌아가세요. 트랙이 있는데 조용하면 잘못된 마이크나 음소거된 마이크를 의심하세요.

## 본 녹화 전에

알림과 개인적인 것은 모두 닫으세요. 전체 화면 녹화는 나타나는 모든 것을 담으니, 창이나 탭 하나를 고르는 편이 좋아요. 비밀번호나 키를 보여 주지 마세요. 목소리나 얼굴이 녹화되는 사람에게는 알리세요. 이 사이트에 대해서는 [개인정보 처리방침](@page:privacy)에서 다루며, 나중에 파일을 AI 서비스에 보낼 거라면 [안전한 AI 사용 체크리스트](@res:safety)가 도움이 돼요.

녹화 후에는 [음량 고르게 하기](@guide:audio-loudness), [배경 소음 줄이기](@guide:denoise-audio), [녹음을 텍스트로 받아쓰기](@guide:transcribe-audio)를 할 수 있어요. 게시하려면 [유튜브 크리에이터 AI 활용](@guide:ai-for-youtube-creators)과 [무료 워크플로 체크리스트](@res:free-workflow)를 보세요.

## 더 깊이 알아보기

**타이머가 계속 도는 이유.** 숨겨진 탭에서는 페이지 타이머가 느려지기 때문에, 도구는 타이머와 오버레이 그리기를 백그라운드 워커에서 구동해요. 도움은 되지만 최대 프레임 속도를 보장하지는 않아요.

**메모리.** 녹화기는 매초 데이터를 모아 마지막에 파일 하나를 만들어요. 긴 녹화에는 메모리가 더 필요해요. 중요한 것은 나누어 녹화하세요.

**기억되는 것.** 도구는 체크란과 메뉴 선택을 기기에 저장해요. 녹화물은 거기에 저장하지 않아요.

## 자주 묻는 질문 (FAQ)

### 화면 녹화가 업로드되나요?

아니요. 내려받을 때까지 페이지의 메모리에 있어요.

### 목소리만 녹음할 수 있나요?

예. **녹화 대상**을 마이크만으로 설정하세요.

### 일시정지할 수 있나요?

브라우저의 녹화 기능이 지원하면 가능해요. **일시정지**를 누른 뒤 **다시 시작**을 누르세요.

### 이 페이지로 휴대폰 화면을 녹화할 수 있나요?

iPhone이나 iPad에서는 안 되고, 다른 많은 모바일 브라우저도 화면 캡처를 제공하지 않아요. 휴대폰의 기본 녹화 기능을 쓰세요.
