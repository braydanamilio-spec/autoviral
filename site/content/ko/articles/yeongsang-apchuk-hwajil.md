---
id: compress-video
title: 눈에 띄는 화질 저하 없이 영상을 무료로 압축하는 방법
seo_title: 화질 저하 없이 보이는 영상 압축
description: FFmpeg로 영상 용량을 무료로 줄여요. 품질 설정을 고르고, 짧은 샘플로 시험하고, 눈과 SSIM으로 비교한 뒤 원본은 꼭 보관하세요.
order: 216
category: workflows
tags: 압축|FFmpeg|영상
tagkeys: compression|ffmpeg|video
flow: 원본 보관>샘플 시험>품질 선택>인코딩>비교>공유
glance: 비용=무료|도구=libx264가 포함된 FFmpeg|원칙=내 눈으로 판단
anchors: 화질 저하 없이 영상 압축|무료 영상 용량 줄이기|ffmpeg crf|동영상 작게 만들기
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: 초급
value: 같은 CRF에서 입자 노이즈가 파일 크기와 SSIM을 어떻게 바꾸는지 보여 주는 재현 가능한 테스트와, 용량 제한에 맞추는 표준 라이브러리 스크립트.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

짧게 답하면 이래요. 원본을 보관하고, 화면은 일정 품질 설정(CRF)으로 다시 인코딩하고, 소리는 복사한 다음, 결과를 직접 보세요. CRF 숫자가 클수록 파일은 작아지고 품질은 낮아져요. 손실 재인코딩 가운데 수학적으로 무손실인 것은 없어요. 그러니 솔직한 목표는 실제로 시청할 크기에서 알아볼 수 없는 정도의 손실이에요. 여기서 쓴 20은 시험을 시작하는 값일 뿐, 어디에나 통하는 정답이 아니에요.

## 압축하기 전에: 정말 필요한가요?

압축은 항상 무언가를 포기하는 일이에요. 먼저 다음을 확인하세요.

- **필요 없는 부분은 잘라 내세요.** 앞부분의 긴 무음을 없애면 나머지에 손대지 않고 용량을 줄일 수 있어요.
- **해상도를 확인하세요.** [게시 전 영상 확인 도구](/ko/apps/video-checker/)는 파일을 업로드하지 않고 브라우저에서 해상도와 길이를 보여 줘요.
- **받는 쪽이 무엇을 허용하는지 알아보세요.** 플랫폼이 업로드한 파일을 어차피 다시 인코딩할 수 있어서, 아주 작은 파일을 보내면 손실이 두 번 생길 수 있어요.
- **컨테이너만 바꾸는 건가요?** 스트림 복사를 쓰세요. [FFmpeg 문서](https://ffmpeg.org/ffmpeg.html)에 따르면 패킷을 디코딩하거나 인코딩하지 않고 복사하므로 화질 손실이 없고, 용량도 거의 또는 전혀 줄지 않아요.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

대상 컨테이너가 파일의 코덱을 담을 수 없으면 이 명령은 실패해요. 저희 브라우저 도구 중에는 영상 압축기가 없어요. [이미지 압축 도구](/ko/apps/image-compressor/)는 사진 전용이에요. 영상은 이 가이드에서 컴퓨터의 FFmpeg를 사용해요.

## 파일을 줄이는 세 가지 방법

| 방식 | 조절하는 것 | 적합한 경우 | 약점 |
| --- | --- | --- | --- |
| 일정 품질(CRF) | 품질 수준 | 보기 좋게 유지하고 싶을 때 | 최종 크기를 미리 알 수 없어요 |
| 목표 비트레이트 | 대략적인 크기 | 업로드 제한이 엄격할 때 | 어려운 장면은 더 나빠 보일 수 있어요 |
| 해상도 낮추기 | 픽셀 수 | 시청자가 작은 화면을 쓸 때 | 미세한 디테일과 작은 글씨가 손상돼요 |

[FFmpeg 코덱 문서](https://ffmpeg.org/ffmpeg-codecs.html)는 `crf`를 일정 품질 모드에서 품질을 정하는 값으로, `preset`과 `tune`을 인코딩 프리셋과 튜닝을 정하는 옵션으로 설명해요. 느린 프리셋일수록 압축에 계산 시간을 더 써요. 내 영상에서 얼마나 줄어들지 짐작하지 말고, 같은 샘플에 두 프리셋을 시험해 보세요.

## 명령어를 옵션별로 보기

- `-c:v libx264`는 널리 지원되는 H.264로 인코딩해요. [YouTube 업로드 안내](https://support.google.com/youtube/answer/1722171)는 4:2:0 크로마의 H.264를 MP4에 담고, 녹화한 것과 같은 프레임 레이트를 쓰라고 권장해요.
- `-crf 20`은 품질 조절 손잡이예요.
- `-preset slow`는 시간을 더 쓰고 효율을 얻어요.
- `-pix_fmt yuv420p`는 4:2:0 영상을 만들어요.
- `-c:a copy`는 소리를 그대로 둬요. MP4에 해당 오디오 코덱을 담을 수 없으면 `-c:a aac -b:a 192k`를 쓰세요.
- `-movflags +faststart`는 [포맷 문서](https://ffmpeg.org/ffmpeg-formats.html)의 설명대로 인코딩 후 인덱스를 파일 앞부분으로 옮겨요. YouTube 안내 페이지도 이것을 요구해요.

일부러 바꾸려는 것이 아니라면 프레임 레이트를 바꾸는 `-r`은 넣지 마세요.

## 먼저 짧은 샘플로 시험하기

긴 영상을 다 인코딩하고 나서 화질이 나쁜 걸 알게 되면 시간 낭비예요. 가장 까다로운 부분이 담긴 20초를 잘라 내세요. 빠른 움직임, 어두운 영역, 입자 노이즈, 나뭇잎, 색종이 조각, 작은 글씨 같은 것이요.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

예를 들어 18, 23, 28처럼 몇 가지 숫자로 반복하세요. 그런 다음 시청자가 쓰는 화면에서 전체 화면, 정상 속도로 보세요. 각 결과를 같은 프레임에서 일시정지해 비교하세요. 원본과 구별할 수 없는 결과 가운데 가장 큰 숫자를 고르면 돼요.

## 직접 실행해 본 결과

FFmpeg 8.1.2로 4초짜리 합성 720p 영상 두 개를 만들었어요. 깨끗한 테스트 패턴과, 같은 패턴에 무작위 입자 노이즈를 더한 것이에요. 아래 내용을 빈 폴더에 `c.sh`로 저장하고 `bash c.sh`를 실행하세요. `clean.mp4`, `grainy.mp4`, `out.mp4`는 덮어써져요.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

저희 실행 결과는 이랬어요.

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

크기 단위는 바이트예요. SSIM은 출력과 원본을 비교하는 값으로, 1이면 이 척도에서 동일하다는 뜻이에요. 빌드나 컴퓨터가 다르면 숫자가 다를 수 있어요.

여기서 세 가지를 알 수 있어요. 첫째, 같은 CRF인데도 크기가 크게 달랐어요. 18에서 노이즈 파일은 깨끗한 파일의 약 열 배였어요. 둘째, 노이즈 파일은 18과 23 사이에서 급격히 줄었고, 같은 구간에서 SSIM도 크게 떨어졌어요. 버려진 것의 상당 부분이 노이즈였어요. 셋째, 이것은 인공 노이즈를 넣은 인공 영상이에요. 동작 방식을 보여 줄 뿐, 여러분이 얻을 숫자는 아니에요.

SSIM은 걸러 보는 용도의 숫자이지 최종 판정이 아니에요. 시청자가 무엇을 중요하게 보는지는 몰라요. FFmpeg에는 빌드에 포함되어 있다면 VMAF 측정용 [libvmaf 필터](https://ffmpeg.org/ffmpeg-filters.html)도 있어요. 여기서는 쓰지 않았어요.

## 용량 제한이 엄격할 때

양식이나 채팅에서 일정 크기를 넘으면 거절한다면 거꾸로 계산하세요. 크기를 길이로 나누면 전체 비트레이트가 나와요. 여기서 오디오를 빼면 남는 것이 영상 몫이에요. 이 스크립트는 표준 라이브러리만 사용해요.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

`python3 budget.py`를 실행하세요. 저희 출력은 다음과 같았어요.

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

100 MB는 예시일 뿐이니 실제 제한값을 쓰고, 1메가바이트를 1,000,000바이트로 세는지 1,048,576바이트로 세는지 확인하세요. 스크립트는 컨테이너 오버헤드로 3% 여유를 두는데, 이는 저희의 가정이에요. 픽셀당 비트가 낮아질수록 눈에 띄는 손상이 생기기 쉬우니 해상도를 낮추는 것도 고려하세요.

그런 다음 2458을 여러분의 값으로 바꿔 2패스로 인코딩하세요(macOS와 Linux 문법이에요. Windows에서는 `/dev/null` 대신 `NUL`을 쓰세요).

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

끝난 뒤 실제 크기를 확인하세요. 인코더는 평균을 목표로 할 뿐 보장하지는 않아요.

해상도까지 줄이려면 두 패스 모두에 `-vf "scale=-2:720"`을 추가하세요. `-2`는 너비를 짝수로 맞추면서 화면비를 유지해요.

## 흔한 실수

- 이미 압축해 내보낸 파일을 계속 다시 압축하기. 원본으로 돌아가세요.
- 원본 파일 덮어쓰기.
- 확인 없이 HDR 영상에 이 명령 실행하기. 8비트 영상으로 저장되고 HDR에서 SDR로의 톤 매핑을 하지 않아 색이 이상해 보일 수 있어요. 먼저 샘플로 시험하세요.
- 시청자는 TV로 보는데 휴대폰 크기 미리보기로 판단하기.
- 품질이 낮은 원본의 비트레이트를 올리고 디테일이 돌아오길 기대하기.
- 편집 전에 압축하기. 편집이 먼저이고 압축은 마지막이에요.

문제가 소리에 있다면 압축으로는 해결되지 않아요. [배경 소음 제거](@guide:denoise-audio)와 [음량 노멀라이즈](@guide:audio-loudness)를 보세요. 화면 구도는 [가로 영상을 세로로 바꾸기](@guide:vertical-video), 자막은 [SRT 자막 만들기](@guide:srt-subtitles)를 참고하세요. [무료 AI 영상 도구](@guide:free-ai-video-tools) 가이드, [유튜브 크리에이터 AI 활용](@guide:ai-for-youtube-creators), [무료 워크플로 체크리스트](@res:free-workflow)가 나머지 작업 과정을 다뤄요.

## 더 깊이 알아보기

**입자 노이즈가 비싼 이유.** 영상 인코더는 프레임 안과 프레임 사이의 비슷한 부분을 재사용해 용량을 줄여요. 무작위 노이즈는 프레임마다 달라서 재사용할 것이 거의 없어요. 인코딩 전에 노이즈를 제거하면 파일은 작아지지만 화면이 달라져요. 이것은 창작상의 결정이에요.

**공정하게 비교하기.** SSIM은 해상도와 프레임 정렬이 같은 파일에서만 실행하세요. 출력을 줄였다면 비교 전에 다시 키우고, 그렇게 했다고 밝히세요.

**최신 코덱.** 여러분의 FFmpeg에는 H.265나 AV1 인코더가 있을 수 있어요. 이들의 CRF 숫자는 H.264 숫자와 서로 바꿔 쓸 수 없고, 대상 기기에서 재생되는지 확인해야 해요. 여기서는 시험하지 않았어요.

**테스트의 한계.** 4초, 합성 콘텐츠, 프리셋 하나, 컴퓨터 한 대예요. 정식 시청 평가는 하지 않았어요.

## 자주 묻는 질문 (FAQ)

### 영상을 손실 없이 압축할 수 있나요?

의미 있게 줄이면서 그러기는 드물어요. 스트림 복사는 아무것도 잃지 않지만 크기가 거의 변하지 않아요. 손실 재인코딩은 용량을 줄이는 대신 무언가를 잃어요.

### CRF는 몇으로 해야 하나요?

내 샘플에서 여전히 똑같아 보이는 가장 큰 숫자예요. 영상마다 차이가 커서 하나의 답은 없어요.

### 파일이 왜 더 커졌나요?

원본이 이미 설정값이 요구하는 것보다 더 많이 압축되어 있었을 가능성이 커요. 원본을 그대로 쓰거나 더 높은 CRF를 시험해 보세요.

### `-c:a copy`는 음질에 영향을 주나요?

아니요. 오디오 패킷은 바뀌지 않고 그대로 전달돼요.

### 무료 온라인 압축기를 써도 되나요?

괜찮을 수도 있지만, 파일을 다른 곳에 업로드하게 돼요. 먼저 개인정보 처리 조건을 읽으세요. FFmpeg는 내 컴퓨터에서 동작해요.
