---
id: denoise-audio
title: 녹음의 배경 소음을 무료로 제거하는 방법
seo_title: 녹음 배경 소음 무료 제거
description: Audacity나 FFmpeg로 히스, 험, 실내 소음을 무료로 줄이고, 무엇이 바뀌었는지 측정하며, 깔끔히 없앨 수 없는 소음도 알아보세요.
order: 217
category: workflows
tags: 소음 제거|오디오|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: 원본 보관>소음 파악>샘플 추출>약하게 줄이기>들어 보기>내보내기
glance: 비용=무료|도구=Audacity 또는 FFmpeg|주의=물속 같고 속 빈 목소리
anchors: 녹음 배경 소음 제거|무료 노이즈 제거|ffmpeg afftdn|audacity 노이즈 프로파일
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: 초급
value: 증상별 표, 노이즈 플로어 설정이 중요한 이유를 보여 주는 afftdn 실측, 표준 라이브러리 노이즈 플로어 측정기.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

소음 감소는 원하는 소리 **뒤에** 깔린 원치 않는 소리를 낮추는 것이에요. 찌그러지거나 클리핑됐거나 마이크에서 멀리 녹음된 목소리를 복원하는 것과는 달라요. 일정한 소음을 무료로 없애려면 Audacity에서 소음만 있는 구간을 선택해 프로파일을 만든 뒤 Noise Reduction을 트랙 전체에 적용하거나, FFmpeg의 `afftdn` 필터를 실행하세요. 약하게 시작하고, 들어 보고, 원본은 보관하세요.

## 먼저 소음의 종류를 파악하세요

| 들리는 소리 | 종류 | 시도할 것 | 현실적인 결과 |
| --- | --- | --- | --- |
| 일정한 히스나 팬 소리 | 일정한 광대역 | Audacity Noise Reduction 또는 `afftdn` | 대개 확실히 좋아져요 |
| 낮은 웅웅거림, 거치대로 전해지는 책상 충격 | 저주파 | 하이패스 필터 | 목소리보다 낮은 웅웅거림에 도움 |
| 전원 험 노이즈나 휘파람 같은 소리 | 좁은 대역 | 먼저 노치 필터 | 배음에 따라 달라요 |
| 교통, 군중, 키보드, 클릭음 | 변하는 소음 | 수동 편집하거나 다시 녹음 | 프로파일 방식으로는 효과가 약해요 |
| 울리는 방 | 잔향 | 마이크에 가까이, 방에 흡음 처리 | 소음 감소 도구의 영역이 아니에요 |
| 지직거리는 왜곡 | 클리핑 | 입력 레벨을 낮춰 다시 녹음 | 소음 문제가 아니에요 |

[Audacity 설명서](https://manual.audacityteam.org/man/noise_reduction.html)는 이 효과가 클릭음, 팝 소리, 교통이나 청중 같은 불규칙한 소음에는 적합하지 않다고 해요. 또 소음이 크거나 변화가 심할 때, 또는 말소리가 소음보다 그리 크지 않을 때는 결과가 실망스러울 수 있다고 경고해요.

## 방법 1: Audacity

설명서를 따른 절차예요(이 가이드를 위해 Audacity를 실행하지는 않았어요).

1. 녹음의 복사본을 여세요.
2. 말하기 전의 쉼처럼 **소음만** 있는 부분을 선택하세요. 설명서는 최소 2048 샘플을 요구하며, 길수록 좋아요.
3. **Effect > Noise Removal and Repair > Noise Reduction**을 열고 **Get Noise Profile**을 누르세요.
4. 정리할 오디오를 선택하고 효과를 다시 여세요.
5. 조절하고 **Preview**로 들은 뒤 적용하세요.
6. 새 파일로 내보내세요.

설명서에는 세 가지 조절 항목이 있어요. dB 단위의 소음 감소량, 감도, 주파수 스무딩이에요. 받아들일 만한 결과를 내는 가장 낮은 값을 권해요. **Residue** 옵션은 제거될 소리를 들려줘요. 거기서 말이 들리면 목소리까지 깎고 있는 거예요.

## 방법 2: FFmpeg

녹음 파일이나 영상 파일이라면 이렇게 하세요.

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy`는 화면을 건드리지 않아요. [스트림 복사](https://ffmpeg.org/ffmpeg.html)는 디코딩도 인코딩도 하지 않으니까요. 오디오 파일에는 `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`를 쓰세요.

[필터 문서](https://ffmpeg.org/ffmpeg-filters.html)는 `afftdn`에 대해 다음과 같이 설명해요.

- `nr`: dB 단위 감소량, 기본값 12, 범위 0.01~97.
- `nf`: 추정 노이즈 플로어, 기본값 -50, 범위 -80~-20.
- `tn`: 변하는 노이즈 플로어 추적, 기본은 꺼짐.
- `om`: 출력 모드. `om=n`은 제거된 소음만 출력해 들어 보며 확인할 때 유용해요.

`highpass` 필터는 차단 주파수 아래의 성분을 제거해요. 문서상 기본값이 3000 Hz라 말소리를 망치므로, `f`는 항상 직접 지정하세요. 여기서 쓴 80 Hz는 조심스럽게 잡은 시작값이에요. 낮은 목소리는 들어 보고 확인하세요.

FFmpeg에는 비국소 평균을 사용하는 광대역 소음용 `anlmdn`과 신경망 음성 노이즈 제거기 `arnndn`도 있어요. `arnndn`은 직접 준비해야 하는 모델 파일이 필요해요. 신뢰하는 출처의 것만 사용하세요. 둘 다 시험하지 않았어요.

## 직접 실행해 본 결과

FFmpeg 8.1.2로 합성 파일을 만들었어요. 처음 2초는 백색 소음만, 이후에는 같은 소음에 300 Hz 톤을 섞었어요. 톤은 목소리를 대신하는 것일 뿐 말소리가 아니에요. 아래를 빈 폴더에 `n.sh`로 저장하고 `bash n.sh`를 실행하세요.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

우리가 실행한 결과예요.

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

값은 dBFS 단위의 RMS 레벨이며, 음수가 클수록 조용해요.

| 설정 | 소음만 있는 구간이 조용해진 정도 | 톤 구간의 변화 |
| --- | --- | --- |
| 80 Hz 하이패스 | 거의 없음 | 거의 없음 |
| `afftdn`, 기본 플로어 | 약 1 dB | 거의 없음 |
| `nf=-40`, `nr=12` | 약 9 dB | 0.1 dB 미만 |
| `nf=-40`, `nr=24` | 약 12 dB | 0.1 dB 미만 |

교훈은 이래요. 기본 플로어 -50에서는 우리 소음이 -39 근처라 필터가 거의 일을 하지 않았어요. 플로어가 어디인지 알려 주는 것이 무엇보다 중요했어요. 또 `nr`을 두 배로 해도 효과는 두 배가 되지 않았어요. 순수한 톤은 목소리보다 훨씬 보존하기 쉬우므로, 이 결과로는 말소리가 얼마나 자연스럽게 들릴지 알 수 없어요.

## 내 노이즈 플로어 측정하기

표준 라이브러리만 쓰는 이 스크립트는 16비트 WAV 파일에서 가장 조용한 0.5초와 가장 큰 0.5초를 찾고, `nf`의 시작값을 제안해요.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

`python3 floor.py`를 실행하세요. 자체 테스트 신호를 만들어 다음을 출력했어요.

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

내 녹음이라면 `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`로 변환한 뒤 다음을 실행하세요.

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

이 스크립트는 파일에 말소리 없는 구간이 최소 0.5초 있다고 가정해요. 그렇지 않으면 "플로어"는 사실 작은 말소리이고 제안값이 너무 높아요. 디지털 무음이 있는 파일은 비현실적으로 낮은 플로어를 보고해요. 숫자는 첫 추정치로만 여기세요.

## 비평가처럼 들어 보기

헤드폰을 쓰고 같은 10초를 처리 전후로 비교하세요. 너무 많이 줄였다는 신호는 이래요.

- 목소리가 물속 같거나 금속성으로 들려요.
- 단어 끝이나 약한 자음이 사라져요.
- 단어 사이에서 배경음이 커졌다 작아졌다 해요.
- 무음이 지나치게 죽어 있어 잘라 붙인 곳이 티 나요.

이런 소리가 들리면 감소량을 낮추세요. 일정한 히스가 조금 남는 편이 손상된 목소리보다 보통 듣기 편해요. 이는 우리의 편집 취향이에요.

## 다음에는 예방하기

마이크를 입에 가까이 두고, 안전하다면 팬을 끄고, 창문을 닫고, 부드러운 가구나 천을 두고, 시작할 때 몇 초간 실내 소리를 녹음해 두세요. 우리 [화면 녹화기](/ko/apps/screen-recorder/)로 마이크를 켜고 녹화하면 브라우저에 에코 제거와 소음 억제를 요청해요. 이것은 요청일 뿐이에요. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression)에 따르면 단순한 `true`는 선호 표시이며 지원이 제한적이에요. 이미 가진 파일을 정리해 주지는 않고, 우리 브라우저 도구 중 어느 것도 그 기능은 없어요.

## 작업 순서에서 소음 감소의 위치

소음을 먼저 정리한 다음 레벨을 맞추세요. 녹음 음량을 올리면 소음도 커지니까요. [음량 노멀라이즈](@guide:audio-loudness)를 보세요. 그다음 [자막을 만들고](@guide:srt-subtitles), 맨 마지막에 [영상을 압축](@guide:compress-video)하세요. 통화나 회의라면 [AI 회의록](@guide:ai-meeting-notes), 더 넓은 도구 모음은 [무료 AI 영상 도구](@guide:free-ai-video-tools)와 [무료 워크플로 체크리스트](@res:free-workflow)를 참고하세요. [게시 전 영상 확인 도구](/ko/apps/video-checker/)는 결과물의 음량을 측정하지만 소음은 측정하지 않아요.

## 더 깊이 알아보기

**소음 샘플이 도움이 되는 이유.** 프로파일 방식은 소음이 주파수별로 어떤 모습인지 추정한 뒤, 그와 비슷한 부분을 낮춰요. 목소리와 소음이 같은 주파수를 공유하면 한쪽을 낮출 때 다른 쪽도 영향을 받아요.

**FFmpeg 안에서 샘플 추출.** `afftdn`에는 입력에서 프로파일 학습을 시작하고 멈추는 `sample_noise` 명령이 있고, 문서에서는 `asendcmd`와 함께 보여 줘요. 여기서는 쓰지 않았어요.

**스테레오.** 채널마다 소음이 다르면 둘 다 확인하세요. 스크립트는 첫 번째 채널만 읽어요.

## 자주 묻는 질문 (FAQ)

### 소음을 완전히 없앨 수 있나요?

남기려는 소리를 해치지 않고는 대개 어려워요. 거슬리지 않는 수준을 목표로 하세요.

### 받아쓰기 전에 노이즈를 제거해야 하나요?

둘 다 해 보고 글을 비교하세요. 도움이 되는지는 측정하지 않았어요.

### 목소리 뒤의 음악을 없앨 수 있나요?

그것은 음원 분리로, 여기 방법들과는 다른 작업이에요.

### 영상 화질이 떨어지나요?

`-c:v copy`를 쓰면 떨어지지 않아요. 오디오는 다시 인코딩되니 원본을 보관하세요.

### 온라인 소음 제거 서비스에 녹음을 올려도 안전한가요?

누가 처리하고 무엇을 보관하는지 확인하고, 녹음된 사람들의 동의를 받으세요. 위의 두 방법은 내 컴퓨터에서 실행돼요.
