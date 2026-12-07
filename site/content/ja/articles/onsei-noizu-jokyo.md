---
id: denoise-audio
title: 録音の背景ノイズを無料で除去する方法
seo_title: 録音の背景ノイズを無料で除去する
description: AudacityかFFmpegで、ヒスノイズ、ハム音、部屋の雑音を無料で低減。何が変わったかを測定し、きれいに取れないノイズも解説します。
order: 217
category: workflows
tags: ノイズ除去|音声|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: 元を残す>ノイズを特定>サンプルを取る>控えめに下げる>聴いて確認>書き出す
glance: 費用=無料|ツール=AudacityかFFmpeg|注意=水っぽく中身のない声
anchors: 音声の背景ノイズ除去|無料ノイズ除去|ffmpeg afftdn|audacity ノイズプロファイル
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: 初心者
value: 症状別の表、ノイズフロア設定が重要な理由を示すafftdnの実測、標準ライブラリだけのノイズフロア測定スクリプト。
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ノイズ低減とは、聞かせたい音の**背後**にある不要な音を小さくすることです。歪んだ声、クリッピングした声、マイクから遠い声を修復することとは違います。一定のノイズを無料で取り除くには、Audacityでノイズだけの区間を選んでプロファイルを取り、Noise Reductionをトラック全体に適用するか、FFmpegの`afftdn`フィルターを実行します。控えめに始めて、聴いて確認し、元のファイルは残してください。

## まずノイズの種類を見極める

| 聞こえる音 | 種類 | 試すこと | 現実的な結果 |
| --- | --- | --- | --- |
| 一定のヒス音やファン | 定常的、広帯域 | AudacityのNoise Reductionか`afftdn` | はっきり改善することが多い |
| 低いうなり、スタンド経由の机の振動 | 低周波 | ハイパスフィルター | 声より下のうなりに有効 |
| 電源のハム音や口笛のような音 | 狭い帯域の音 | まずノッチフィルター | 倍音の状況による |
| 交通、群衆、キーボード、クリック音 | 変化する音 | 手作業で編集するか録り直す | プロファイル方式では効果が薄い |
| 反響する部屋 | 残響 | マイクに近づく、部屋に吸音材を置く | ノイズ低減の出番ではない |
| バリバリした歪み | クリッピング | 入力レベルを下げて録り直す | ノイズの問題ではない |

[Audacityのマニュアル](https://manual.audacityteam.org/man/noise_reduction.html)は、この効果はクリック音、ポップ音、交通や聴衆のような不規則なノイズには向かないと述べています。また、ノイズが大きいか変動する場合や、話し声がノイズよりあまり大きくない場合は、期待外れの結果になることがあると注意しています。

## 方法1：Audacity

マニュアルに沿った手順です（このガイドではAudacityは実行していません）。

1. 録音のコピーを開きます。
2. 話し始める前の間など、**ノイズだけ**の部分を選びます。マニュアルは最低2048サンプルを求めています。長いほど良好です。
3. **Effect > Noise Removal and Repair > Noise Reduction**を開き、**Get Noise Profile**を押します。
4. 処理したい音声を選び、もう一度効果を開きます。
5. 調整して**Preview**で試聴し、適用します。
6. 新しいファイルとして書き出します。

マニュアルには3つの調整項目があります。ノイズ低減量（dB）、感度、周波数の平滑化です。許容できる結果が得られる最小の値を勧めています。**Residue**オプションは、取り除かれる側の音を再生します。そこに言葉が聞こえたら、声まで削っています。

## 方法2：FFmpeg

録音ファイルや動画ファイルの場合は次のとおりです。

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy`は映像に手を加えません。[ストリームコピー](https://ffmpeg.org/ffmpeg.html)はデコードもエンコードもしないためです。音声ファイルの場合は`ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`を使います。

[フィルター文書](https://ffmpeg.org/ffmpeg-filters.html)は、`afftdn`について次のように説明しています。

- `nr`: 低減量（dB）。既定値は12、範囲は0.01〜97。
- `nf`: 推定ノイズフロア。既定値は-50、範囲は-80〜-20。
- `tn`: 変化するノイズフロアを追跡。既定ではオフ。
- `om`: 出力モード。`om=n`は除去されたノイズだけを出力し、聴いて確認するのに便利です。

`highpass`フィルターは、カットオフより低い成分を取り除きます。文書上の既定値は3000 Hzで、話し声が台無しになるため、必ず`f`を自分で指定してください。ここで使う80 Hzは慎重な出発値です。低い声は聴いて確認してください。

FFmpegには、ノンローカルミーンを使う広帯域ノイズ向けの`anlmdn`と、ニューラルネットワークによる音声ノイズ除去の`arnndn`もあります。`arnndn`には自分で用意するモデルファイルが必要です。信頼できる入手元のものだけを使ってください。どちらもテストしていません。

## 実際に実行した結果

FFmpeg 8.1.2で人工ファイルを作りました。最初の2秒はホワイトノイズのみ、その後は同じノイズに300 Hzの純音が重なります。純音は声の代役で、話し声ではありません。次を空のフォルダに`n.sh`として保存し、`bash n.sh`を実行してください。

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

私たちの実行では次のように出力されました。

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

値はdBFSで表したRMSレベルです。マイナスが大きいほど静かです。

| 設定 | ノイズのみの部分が静かになった量 | 純音部分の変化 |
| --- | --- | --- |
| 80 Hzのハイパス | ほぼなし | ほぼなし |
| `afftdn`、既定のフロア | 約1 dB | ほぼなし |
| `nf=-40`、`nr=12` | 約9 dB | 0.1 dB未満 |
| `nf=-40`、`nr=24` | 約12 dB | 0.1 dB未満 |

ここからわかることは次のとおりです。既定のフロア-50では、ノイズが-39付近だったため、フィルターはほとんど働きませんでした。フロアの位置を教えることが何よりも重要でした。また、`nr`を2倍にしても効果は2倍になりませんでした。純音は声よりはるかに保ちやすいため、話し声がどれだけ自然に聞こえるかについては、この結果からは何も言えません。

## 自分のノイズフロアを測る

標準ライブラリだけのこのスクリプトは、16ビットWAVファイルの中で最も静かな0.5秒と最も大きい0.5秒を見つけ、`nf`の出発値を提案します。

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

`python3 floor.py`を実行します。スクリプトは自前のテスト信号を作り、次を出力しました。

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

自分の録音の場合は、`ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`で変換してから、次を実行します。

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

このスクリプトは、ファイルに話し声のない部分が0.5秒以上あることを前提にしています。そうでない場合、「フロア」は実際には小さな話し声になり、提案値が高すぎます。完全なデジタル無音を含むファイルでは、非現実的に低いフロアが表示されます。数値は最初の目安として扱ってください。

## 批評家のように聴く

ヘッドホンを使い、同じ10秒を処理の前後で比べてください。やりすぎの兆候は次のとおりです。

- 声が水中のように、または金属的に聞こえる。
- 語尾や弱い子音が消える。
- 言葉の合間に背景音が大きくなったり小さくなったりする。
- 無音があまりに完全で、カットした箇所が目立つ。

これらが聞こえたら、低減量を下げてください。多少の一定のヒス音が残るほうが、傷んだ声より聴きやすいのが普通です。これは私たちの編集上の好みです。

## 次回は予防する

マイクを口に近づけ、安全ならファンを止め、窓を閉め、柔らかい家具や布を置き、最初に数秒の部屋の音を録っておきます。当サイトの[画面録画ツール](/ja/apps/screen-recorder/)でマイクを使って録音すると、ブラウザにエコーキャンセルとノイズ抑制を要求します。これは要求にすぎません。[MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression)によると、単なる`true`は希望の指定であり、対応は限定的です。すでにあるファイルを掃除する機能はなく、当サイトのブラウザツールにもその機能はありません。

## 作業の流れの中でのノイズ低減

先にノイズを掃除してから音量を調整します。録音の音量を上げるとノイズも大きくなるからです。[音量のノーマライズ](@guide:audio-loudness)を参照してください。次に[字幕を作り](@guide:srt-subtitles)、最後に[動画を圧縮](@guide:compress-video)します。通話の記録には[AI議事録](@guide:ai-meeting-notes)、より広いツール類には[無料のAI動画ツール](@guide:free-ai-video-tools)と[無料ワークフローチェックリスト](@res:free-workflow)があります。[公開前の動画チェックツール](/ja/apps/video-checker/)は仕上がりの音量を測れますが、ノイズは測定しません。

## 深掘り

**ノイズのサンプルが役立つ理由。** プロファイル方式は、周波数ごとにノイズがどんな姿かを推定し、それに似た部分を下げます。声とノイズが同じ周波数を共有していると、片方を下げればもう片方にも影響します。

**FFmpeg内でのサンプル取得。** `afftdn`には、入力からプロファイルの学習を開始・停止する`sample_noise`コマンドがあります。文書では`asendcmd`と組み合わせて示されています。ここでは使っていません。

**ステレオ。** チャンネルごとにノイズが違う場合は、両方を確認してください。このスクリプトは最初のチャンネルしか読みません。

## よくある質問（FAQ）

### ノイズは完全に消せますか

残したい音を傷めずに消すことは、通常できません。気にならない程度を目指してください。

### 文字起こしの前にノイズ除去すべきですか

両方試して文章を比べてください。効果があるかどうかは測定していません。

### 声の後ろの音楽を消せますか

それは音源分離で、ここで扱う方法とは別の作業です。

### 動画の画質は落ちますか

`-c:v copy`を使えば落ちません。音声は再エンコードされるので、元のファイルは残してください。

### オンラインのノイズ除去に録音をアップロードしても安全ですか

誰が処理し、何を保存するのかを確認し、録音された人の同意を得てください。上の2つの方法は自分のパソコンで動きます。
