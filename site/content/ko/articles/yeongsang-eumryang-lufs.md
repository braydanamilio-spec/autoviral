---
id: audio-loudness
title: 영상 음량(LUFS)이란? 무료로 노멀라이즈하는 방법
seo_title: 영상 음량 무료 노멀라이즈 (LUFS)
description: LUFS의 뜻, 실제로 공개된 목표값, 그리고 FFmpeg나 Audacity로 영상 소리를 무료로 측정하고 노멀라이즈하는 방법을 알려 드려요.
order: 212
category: workflows
tags: LUFS|오디오|영상
tagkeys: loudness|audio|video
flow: 측정>목표 선택>피크 확인>노멀라이즈>다시 측정
glance: 비용=무료 도구|단위=LUFS(통합)|주의=트루 피크와 샘플레이트
anchors: 음량 노멀라이즈|LUFS란|ffmpeg loudnorm 2패스|영상 소리가 너무 작음
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: 초급
value: 검증한 표준 라이브러리 라우드니스 측정기와 게인 계산기, 그리고 직접 측정한 2패스 FFmpeg 실행 결과(모드나 샘플레이트가 조용히 바뀌는 경우 포함).
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify는 트랙을 [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/)로 재생한다고 밝히고, Apple은 팟캐스트 제작자에게 [약 -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements)를 유지하라고 권해요. 내 영상을 무료로 노멀라이즈하려면, 통합 라우드니스를 측정하고, 업로드 대상이 실제로 공개한 목표를 고르고, FFmpeg의 `loudnorm` 필터를 두 번 실행하고(또는 Audacity의 Loudness Normalization을 쓰고), 화면은 건드리지 않고, 결과를 다시 측정하세요.

## 쉽게 풀어 쓴 LUFS

LUFS는 "풀 스케일 대비 라우드니스 단위"라는 뜻이에요. 파형이 얼마나 높은지가 아니라 프로그램 전체가 얼마나 크게 **들리는지**를 나타내는 숫자예요. 일반적인 파일에서 값은 모두 음수이고 0에 가까울수록 커요. -14는 -23보다 커요. LKFS는 같은 단위의 다른 이름이에요.

측정 방법은 [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770)에 정의돼 있어요. 확인 당시 유효하다고 표시된 버전은 BS.1770-5였어요. 간단히 말해 신호를 사람의 청각에 가깝게 필터링하고, 짧은 블록 단위로 평균을 내며, 쉬는 구간이 숫자를 끌어내리지 않도록 아주 조용한 블록은 무시해요.

헷갈리기 쉬운 숫자가 세 가지 있어요.

- **통합 라우드니스(LUFS):** 파일 전체를 하나의 값으로 나타낸 것. 목표값은 이걸 말해요.
- **트루 피크(dBTP):** 샘플 사이에서 일어나는 것까지 포함한, 복원된 파형의 최고 레벨.
- **샘플 피크(dBFS):** 저장된 샘플 중 최댓값. 트루 피크보다 낮을 수 있어요.

## 어떤 목표를 써야 할까요?

파일을 받는 곳이 공개한 수치를 쓰세요. 2026-12-05에 공식 페이지에서 확인할 수 있었던 값은 이래요.

| 발표 주체 | 적용 대상 | 라우드니스 | 피크 |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | 방송 프로그램 | -23.0 LUFS | 제작 시 -1 dBTP |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | 팟캐스트 오디오 | 약 -16 LKFS, ±1 dB | 트루 피크 -1 dB FS 이하 |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | 음악 마스터와 재생 | -14 LUFS | 트루 피크 -1 dB 미만, -14보다 크면 -2 |

**YouTube, TikTok, Reels는요?** 숫자를 제시하지 않을게요. 확인한 [YouTube 업로드 인코딩 페이지](https://support.google.com/youtube/answer/1722171)에는 오디오 코덱, 채널, 샘플레이트, 비트레이트는 있지만 라우드니스 목표는 없어요. 이 플랫폼들에 대해 블로그에서 반복되는 수치는 우리가 확인할 수 있는 것이 아니에요. 클라이언트나 플랫폼이 문서로 목표를 주면 그것을 쓰세요. 아무도 주지 않으면 값 하나를 정해 모든 영상에 쓰고, 편안하다고 느끼는 영상들과 나란히 들어 보세요. 이건 규칙이 아니라 나만의 하우스 스타일이에요.

## 바꾸기 전에 먼저 측정하기

가장 빠른 방법은 설치가 필요 없어요. 우리 [영상 검사기](/ko/apps/video-checker/)는 영상이나 오디오 파일을 업로드하지 않고 브라우저에서 읽어 통합 라우드니스와 샘플 피크를 보여 줘요. 한계도 알아 두세요.

- 측정만 하고 파일은 바꾸지 않아요.
- 목표 칸의 기본값 -14는 규칙이 아니라 흔한 참고값이니 직접 입력하세요.
- 트루 피크가 아니라 **샘플 피크**를 알려 줘요.
- 브라우저가 48 kHz로 리샘플링한 뒤의 오디오를 최대 15분, 500 MB까지만 측정해요.

FFmpeg가 설치돼 있다면 다음 명령이 다음 단계에 필요한 숫자를 출력하고 파일은 쓰지 않아요.

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

여기서 -16은 예시일 뿐이에요. 내 목표로 바꾸세요. 로그 끝에 `input_i`, `input_tp`, `input_lra`, `input_thresh`, `target_offset`이 나와요.

## FFmpeg로 2패스 노멀라이즈

[loudnorm 문서](https://ffmpeg.org/ffmpeg-filters.html)는 1패스와 2패스 사용법을 설명해요. 완성된 파일에는 2패스를 쓰고, 측정값을 다시 넣어 주세요.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

이 숫자가 아니라 **직접** 측정한 숫자를 쓰세요. `-c:v copy`는 재인코딩 없이 [영상 스트림을 복사](https://ffmpeg.org/ffmpeg.html)하므로 소리만 처리돼요. `TP=-1.5`는 -1보다 약간 더 여유를 두는 값이고, 이 여유는 우리의 선택이에요. zsh에서 셸 변수를 넣어 입력한다면 따옴표 안에 `${VAR}`로 쓰세요. zsh에서는 `$VAR:l`에 특별한 의미가 있기 때문이에요.

### 실행해 보니 어땠나

10초마다 레벨이 바뀌는 997 Hz 합성음이 담긴 40초짜리 테스트 영상을 만들고 FFmpeg 8.1.2를 사용했어요. 테스트를 재현할 수 있도록 만드는 명령을 적어 둘게요.

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

말소리가 아니라 단일 톤이므로 결과는 동작을 보여 주는 예시로 보세요. 각 파일은 위의 측정 명령(`input_i`와 `input_tp`)으로 쟀고, 2패스는 `I=`만 바꿔 목표마다 한 번씩 실행했어요. FFmpeg 버전이 다르면 숫자가 조금 달라질 수 있어요.

| 실행 | 표시된 모드 | 다시 측정한 라우드니스 | 다시 측정한 트루 피크 |
| --- | --- | --- | --- |
| 처리 전 | 없음 | -21.57 LUFS | -17.88 dBTP |
| 목표 -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| 목표 -5(일부러 극단적으로) | Dynamic | -5.24 LUFS | -1.50 dBTP |

교훈은 두 가지예요. 첫째, "Normalization Type" 줄을 읽으세요. 문서에 따르면 선형(linear) 모드에는 측정값 네 개 모두, 원본보다 낮지 않은 목표 라우드니스 범위, 그리고 트루 피크가 한도를 넘지 않는 게인이 필요해요. 그렇지 않으면 시간에 따라 레벨을 바꾸는 **다이내믹** 모드로 돌아가요. 둘째, 다이내믹 모드는 극단적인 목표에 정확히 맞추지 못했어요. 목표 -5에 대해 출력은 -5.24 LUFS였고 트루 피크는 -1.5 한도에 걸렸어요. 출력 파일은 항상 측정하세요.

`-ar 48000` 없이 -16으로 1패스도 실행했더니 출력 오디오가 **96,000 Hz**로 나왔어요. 문서는 다이내믹 모드가 트루 피크를 감지하려고 192 kHz로 업샘플링한다고 설명하며, 출력 레이트를 명시하라고 해요.

## Audacity로 노멀라이즈하기

버튼 조작이 편하고 오디오 파일로 작업한다면, [Audacity 설명서](https://manual.audacityteam.org/man/loudness_normalization.html)에는 이 기능이 **Effect > Volume and Compression > Loudness Normalization**에 있어요. 지각 라우드니스를 고르고 목표를 입력하세요. 기본값은 -23 LUFS예요. "dual mono" 옵션에 주의하세요. 기본으로 켜져 있고 모노 트랙의 측정 방식을 바꾸기 때문에 다른 측정기와 약 3 LU 차이가 날 수 있어요. 이 가이드를 위해 Audacity를 실행하지는 않았어요. 이 단락은 설명서를 따른 거예요. 내보낸 오디오는 편집기에서 영상에 다시 넣으세요.

## Python으로 계산 확인하기

이 스크립트는 표준 라이브러리만 필요하고 FFmpeg는 필요 없어요. 48 kHz 측정을 구현한 뒤 이렇게 물어요. 그냥 목표까지 볼륨을 올리면 피크가 여전히 들어맞을까?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

`loudness.py`로 저장하고 `python3 loudness.py`를 실행하세요. 실행 결과는 이랬어요.

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

두 신호는 똑같이 크게 들리지만 하나는 그냥 올릴 수 없어요. 클릭 하나가 이미 풀 스케일에 가깝기 때문이에요. 게인은 뺄셈(목표 - 측정값)이고 모든 피크가 같은 만큼 움직여요. 들어맞지 않으면 클릭을 고치거나, 피크를 제한하거나, 더 낮은 목표를 받아들여야 해요.

내 파일을 측정하려면 48 kHz 16비트 WAV로 내보내고(`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`) `lufs(read_wav("a.wav"))`를 호출하세요. 위 테스트 파일에서 이 스크립트는 -21.44 LUFS, FFmpeg의 `ebur128` 필터는 AAC 원본에 대해 -21.4를 보고했어요. 무음 파일은 `lufs`가 `None`을 반환해요. 순수 Python이라 긴 파일에서는 느려요.

## 노멀라이즈로 해결할 수 없는 문제

- **음악이 목소리를 덮어요.** 게인 값 하나는 둘을 함께 움직여요. 편집기에서 먼저 음악을 줄이세요.
- **한 화자만 훨씬 작아요.** 전체를 노멀라이즈하기 전에 그 구간이나 트랙을 조절하세요.
- **잡음도 커져요.** 작은 녹음을 키우면 히스 잡음도 같은 만큼 커져요.
- **클리핑된 녹음.** 파일에 이미 있는 왜곡은 그대로 남아요.

## 다른 도구는 어디에 쓰일까

[대본으로 영상 만들기 스튜디오](/ko/apps/script-to-video-studio/)는 생성한 AI 내레이션을 **RMS** 기준으로 맞춰요(목표 -16 dBFS, 피크는 -1 dBFS 이하). RMS는 LUFS가 아니므로, 라우드니스 요건이 있다면 내보낸 영상을 측정하세요. [세로 클립 만들기](/ko/apps/vertical-clipper/)에는 음량 조절이 없어요. 원본 레벨을 먼저 맞춘 다음 가로 영상을 세로로 바꾸는 방법을 확인하세요.

나머지 작업 과정은 [무료 AI 영상 도구](@guide:free-ai-video-tools), [유튜브 크리에이터 AI 활용](@guide:ai-for-youtube-creators), [SRT 자막 만들기](@guide:srt-subtitles), [무료 AI 도구 워크플로 체크리스트](@res:free-workflow)를 읽어 보세요. 영상에 AI 음성이 들어간다면 우리가 어떻게 표시하는지 [AI 콘텐츠 고지](@page:ai)를 확인하세요.

## 더 깊이 알아보기

**게이팅.** 측정기는 75% 겹치는 400 ms 블록을 써요. -70 LKFS 이하 블록을 버린 다음, 남은 평균보다 10 LU 넘게 낮은 블록을 버려요. 스크립트의 마지막 확인에서 무음을 덧붙여도 결과가 거의 움직이지 않는 이유예요.

**채널.** 같은 모노 신호를 두 채널로 하면 한 채널보다 약 3 LU 높게 측정돼요. 도구를 비교하기 전에 어느 쪽을 재는지 정하세요.

**라우드니스 범위.** LRA는 라우드니스가 얼마나 변하는지를 나타내요. 우리 테스트에서 측정 LRA가 0.00인 일정한 톤은, 측정값을 모두 넣고 `linear=true`를 지정해도 목표 -16에서조차 다이내믹 모드에 머물렀어요. 이 톤은 `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`로 만들었어요. 이런 경우 선형 모드라고 가정하지 말고 요약을 읽으세요.

**재생 시 노멀라이즈는 내 노멀라이즈가 아니에요.** Spotify는 재생 중에 게인을 적용하며, 헤드룸 때문에 조용한 트랙을 올리는 정도를 제한할 수 있다고 밝혀요. 다른 서비스는 다르게 동작할 수 있고, 확인하지 않은 서비스에 대해서는 아무 주장도 하지 않아요.

**스크립트의 한계.** 1채널 또는 2채널만 처리하고, 48 kHz 계수만 있으며, 샘플 피크만 재고, 보여 준 검증 외에 공식 테스트 신호로 인증받지 않았어요.

## 자주 묻는 질문 (FAQ)

### 소리는 클수록 좋은가요?

아니요. 서비스가 큰 파일을 줄인다면 추가 음량은 얻는 것이 없고, 심한 리미팅은 품질을 떨어뜨릴 수 있어요.

### 피크 노멀라이즈와 같은 건가요?

아니요. 피크 노멀라이즈는 가장 높은 피크에 맞춰 조정해요. 피크가 같은 두 파일도 체감 음량은 크게 다를 수 있어요.

### 노멀라이즈하면 화질이 떨어지나요?

`-c:v copy`를 쓰면 영상은 재인코딩되지 않아요. 우리 명령에서는 오디오가 AAC로 다시 인코딩되므로 원본을 보관하세요.

### 휴대폰에서도 할 수 있나요?

휴대폰 브라우저가 파일을 디코딩할 수 있다면 영상 검사기로 측정할 수 있어요. 위의 FFmpeg 방법은 컴퓨터용이에요.

### 두 측정기 값이 왜 다른가요?

각각 어떤 파일을 읽었는지, 트루 피크인지 샘플 피크인지, 리샘플링, 모노 처리 방식을 확인하세요.
