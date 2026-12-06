---
id: vertical-video
title: 가로 영상을 무료로 세로 9:16으로 바꾸는 방법
seo_title: 가로 영상 세로 9:16 무료 변환
description: 16:9 영상을 Shorts, Reels, TikTok용 9:16으로 무료 변환해요. 브라우저나 FFmpeg로 자르기, 흐린 배경, 검은 여백 중에서 고르세요.
order: 213
category: workflows
tags: 세로 영상|쇼츠|영상
tagkeys: vertical-video|shorts|video
flow: 구도 고르기>클립 자르기>구도 다시 잡기>자막 넣기>휴대폰에서 확인
glance: 비용=무료|흔한 출력=1080 x 1920|대가=자르면 너비의 약 3분의 1만 남음
anchors: 가로 영상 세로로 바꾸기|16:9를 9:16으로|긴 영상으로 Shorts 만들기|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: 초급
value: 자르기, 흐린 배경, 레이아웃을 고르는 결정표, 시험을 마친 FFmpeg 명령, 자르기 영역과 잃는 화면 비율을 계산하는 표준 라이브러리 스크립트.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

잘 찍은 와이드 화면 영상이 있는데 휴대폰에서 세로로 보여 주고 싶으시죠. 무료 방법은 두 가지예요. 피사체가 한 영역에 머무른다면 9:16 창으로 **자르기**, 가장자리도 중요하다면 흐린 배경 위에 전체 화면을 **맞춰 넣기**예요. [세로 클립 만들기](/ko/apps/vertical-clipper/)는 파일을 업로드하지 않고 브라우저에서 두 가지를 모두 해 주고, FFmpeg는 명령줄에서 두 가지를 모두 해 줘요. 흔히 쓰는 출력 크기는 1080 x 1920이에요.

## 먼저 구도를 고르세요

휴대폰 모양에 맞추는 것은 단순한 크기 변경이 아니에요. 16:9 프레임의 높이를 그대로 두고 9:16으로 자르면 너비의 약 31.6%만 남아요. 무엇을 잃어도 되는지 정하세요.

| 내 영상 | 사용할 방법 | 이유 |
| --- | --- | --- |
| 한 사람, 비교적 고정 | 자르기 | 얼굴이 화면을 채워요 |
| 두 지점을 오가는 발표자 | 자르기, 여러 클립으로 나누기 | 클립마다 위치를 따로 잡아요 |
| 화면 녹화, 슬라이드, 차트 | 흐린 배경에 맞춰 넣기 | 자르면 글자가 사라져요 |
| 멀리 떨어진 두 사람 | 맞춰 넣기 또는 화자별 클립 | 좁은 창 하나에 둘 다 담을 수 없어요 |
| 꼭 읽어야 하는 작은 글씨 | 세로로 다시 녹화하거나 새로 제작 | 줄어든 글씨는 휴대폰에서 안 읽힐 수 있어요 |

빠른 결정 순서는 이래요.

1. 몇 군데에서 일시정지하고, 너비의 3분의 1 정도 되는 좁은 창을 그려 보세요(또는 상상해 보세요).
2. 중요한 것이 모두 한 창 위치 안에 들어오나요? 자르세요.
3. 특정 시점에 창을 옮겨야만 들어오나요? 그 시점에서 영상을 나누세요.
4. 그 밖에는 전체 화면을 맞춰 넣고, 남는 공간에 제목이나 자막을 넣으세요.

## 플랫폼은 뭐라고 하나요

2026-12-05에 확인했으며, 플랫폼 페이지는 바뀔 수 있어요.

- **YouTube:** [Shorts 도움말](https://support.google.com/youtube/answer/15424877)에 따르면, 명시된 날짜 이후 업로드한 **정사각형 또는 세로** 화면비의 **최대 3분** 영상은 Shorts로 분류돼요. 다른 [도움말 페이지](https://support.google.com/youtube/answer/10059070)는 Shorts 최대 해상도를 1080p로 안내해요.
- **TikTok 광고:** [인피드 경매 광고 사양](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads)은 세로 9:16, Spark가 아닌 광고는 최소 540 x 960을 권장해요. 광고 사양일 뿐 일반 게시물의 규칙은 아니에요.
- **API를 통한 Instagram Reels:** [게시 참조 문서](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media)는 잘림이나 빈 공간을 피하려면 9:16, 23~60 FPS를 권장해요. 앱에서 올릴 때는 다른 제한이 적용될 수 있어요.

"안전 영역" 픽셀 수치는 공개하지 않아요. 버튼과 캡션이 화면을 가리는 위치는 앱과 형식마다 다르니 실제 휴대폰에서 미리 보세요.

## 방법 1: 브라우저에서 세로 클립 만들기

1. [세로 클립 만들기](/ko/apps/vertical-clipper/)를 열고 기기의 영상 파일을 고르세요. YouTube나 SNS 게시물 링크는 받지 않아요.
2. 클립의 **시작(초)**과 **끝(초)**을 정하세요. 처음에는 앞 30초로 설정되고, 클립은 최대 20개까지 만들 수 있어요.
3. **화면 맞춤**에서 **꽉 차게 자르기**를 골라 가로 위치, 세로 위치, 확대(최대 4배)를 조절하거나 **전체 화면 + 흐린 배경**을 고르세요.
4. 원하면 SRT 또는 WebVTT 파일을 첨부하세요. 자막 시간은 클립 시작부터 세므로, 파일이 전체 영상 기준이라면 오프셋을 사용하세요.
5. 출력 크기를 720 x 1280(기본값) 또는 1080 x 1920 중에서 고르고 **이 클립 내보내기**나 **모두 내보내기**를 누르세요.
6. 파일을 하나씩 내려받아 확인하세요.

시작하기 전에 알아 두세요.

- 내보내기는 **실시간**이에요. 1분 클립은 약 1분이 걸리고 탭이 계속 보여야 해요.
- 자르기 위치는 클립마다 고정되며 얼굴을 따라가지 않아요.
- 영상은 다시 인코딩되므로 화질이 일부 손실돼요.
- 결과물은 브라우저에 따라 MP4 또는 WebM이에요. 올릴 곳에서 받는지 확인하세요.
- 점선 안전 영역 상자는 도구의 대략적인 안내선일 뿐 플랫폼 규격이 아니며, 내보내기에 포함되지 않아요.

## 방법 2: FFmpeg 사용

아래 세 명령은 FFmpeg 8.1.2에서 1920 x 1080 합성 테스트 영상으로 실행했고, 모두 1080 x 1920 파일을 만들었어요. 사용한 필터는 [필터 문서](https://ffmpeg.org/ffmpeg-filters.html)에 모두 설명되어 있어요.

**가운데 자르기:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**검은 여백과 함께 전체 화면:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**흐린 복사본 위에 전체 화면:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

화면은 다시 인코딩해야 해요. `-c:a copy`는 [오디오 스트림을 그대로](https://ffmpeg.org/ffmpeg.html) 유지해요. 오디오 형식이 MP4에 들어갈 수 없으면 `-c:a aac`로 바꾸세요. 1분 지점부터 30초를 내보내려면 출력 파일 이름 앞에 `-ss 60 -t 30`을 추가하세요.

## 가운데가 아닌 피사체의 자르기 위치 계산

발표자가 중앙보다 왼쪽에 있다면 위치를 0(왼쪽 끝)에서 1(오른쪽 끝) 사이 숫자로 알려 주세요. 표준 라이브러리만 쓰는 이 스크립트는 자르기 창을 계산하고 명령어를 출력해요. 실행하는 데 FFmpeg가 필요 없고, 영상을 열지도 않아요.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

`vertical.py`로 저장하고 `python3 vertical.py`를 실행하세요. 저희 실행 결과예요.

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

이 숫자는 화질 경고로 읽으세요. 720p에서 자르면 2.67배, 1080p에서는 1.78배 확대되고, 4K는 축소돼요. 확대해도 디테일은 늘지 않아요. 맞춰 넣기를 하면 전체 화면이 세로 프레임의 31.6%만 차지하므로 그 안의 글씨가 작아져요.

## 확인해야 할 함정

- 원본에 **입혀진 자막**은 자르면서 잘릴 수 있어요. 자막 없는 원본에서 시작해 구도를 바꾼 뒤 자막을 넣으세요. [SRT 자막 만드는 방법](@guide:srt-subtitles)을 보세요.
- 가장자리의 **로고와 하단 자막띠**는 사라지거나 반쯤 잘려요.
- **빠른 움직임**은 화면을 벗어날 수 있어요. 섬네일만 보지 말고 클립 전체를 보세요.
- **소리**는 구도를 바꿔도 좋아지지 않아요. [음량 가이드](@guide:audio-loudness)로 확인하세요.
- **권리.** 내가 소유하거나 사용 허락을 받은 영상과 음악만 다시 사용하세요.

좋은 클립은 그것만 봐도 이해되는 도입부도 필요해요. 기획은 [유튜브 크리에이터 AI 활용](@guide:ai-for-youtube-creators), [무료 AI 영상 도구](@guide:free-ai-video-tools), [무료 AI 워크플로 체크리스트](@res:free-workflow)를 읽어 보세요. 합성 음성이나 이미지가 포함된 것을 게시하기 전에는 저희가 [AI 콘텐츠 고지](@page:ai)를 어떻게 다루는지 확인하세요.

## 더 깊이 알아보기

**왜 짝수인가.** 스크립트는 크기와 오프셋을 짝수로 내림해요. 흔한 4:2:0 픽셀 형식에 안전한 선택이에요. 그래서 창은 정확한 607.5가 아니라 606픽셀이 되고, 1080 x 1920으로 확대할 때 아주 약간 늘어나요.

**샘플 화면비.** `setsar=1`은 픽셀을 정사각형으로 표시해 플레이어가 결과물을 늘이지 않게 해요. 자르기 테스트에서 분석 도구는 9:16 표시 비율을 보고했어요.

**브라우저 도구의 녹화 방식.** 파일을 재생하면서 프레임마다 캔버스에 그리고, 그 캔버스를 소리와 함께 MediaRecorder로 녹화해요. 요청 값은 1080p에서 8 Mbps, 720p에서 5 Mbps예요. 실제 인코딩은 브라우저가 결정해요.

**움직이는 피사체.** 여기 나온 두 방법 모두 얼굴을 추적하지 않아요. 클립을 나누는 것이 수동 대안이에요. 연속적인 움직임에는 키프레임이 있는 영상 편집기를 쓰세요.

**테스트의 한계.** 합성 영상으로 출력 크기만 확인했어요. 화질 비교, 회전 정보가 있는 휴대폰 파일이나 HDR 원본 시험, 플랫폼 업로드는 하지 않았어요.

## 자주 묻는 질문 (FAQ)

### Shorts에는 1:1 정사각형으로도 충분한가요?

YouTube 페이지는 최대 3분의 정사각형 또는 세로 영상을 인정해요. 다만 정사각형은 긴 휴대폰 화면을 채우지 못해요.

### 720 x 1280과 1080 x 1920 중 무엇으로 내보낼까요?

원본에 디테일이 충분하고 기기가 매끄럽게 녹화할 수 있으면 1080 x 1920을, 그렇지 않으면 720 x 1280을 써 보세요.

### 세로 클립 만들기에 제 영상이 업로드되나요?

아니요. 브라우저 탭 안에서 읽고, 재생하고, 녹화해요.

### 대신 영상을 90도 돌려도 되나요?

시청자가 모든 것을 옆으로 보게 돼요. 세로로 찍은 영상이 옆으로 저장된 경우에만 돌리세요.

### 직접 입력하지 않고 자막을 만들 수 있나요?

[자막 스튜디오](/ko/apps/subtitle-studio/)가 브라우저에서 음성으로 초안을 만들어 줘요. 영상에 입히기 전에 꼭 읽어 보세요.
