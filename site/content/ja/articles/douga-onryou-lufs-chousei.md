---
id: audio-loudness
title: 動画の音量（LUFS）とは？無料でノーマライズする方法
seo_title: 動画の音量を無料でノーマライズする（LUFS）
description: LUFSの意味、実際に公開されている目標値、そしてFFmpegやAudacityで動画の音を無料で測定してノーマライズする方法を解説します。
order: 212
category: workflows
tags: LUFS|音声|動画
tagkeys: loudness|audio|video
flow: 測定>目標を選ぶ>ピークを確認>ノーマライズ>もう一度測定
glance: 費用=無料ツール|単位=LUFS（インテグレーテッド）|注意=トゥルーピークとサンプルレート
anchors: 音量 ノーマライズ|LUFSとは|ffmpeg loudnorm 2パス|動画の音が小さい
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: 初心者
value: 検証済みの標準ライブラリ製ラウドネスメーターとゲイン計算、さらに実測した2パスのFFmpeg実行結果（モードやサンプルレートが黙って変わる場合も含む）。
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotifyは楽曲を[-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/)で再生すると述べ、Appleはポッドキャスト制作者に[約-16 LKFS](https://podcasters.apple.com/support/893-audio-requirements)を保つよう勧めています。自分の動画を無料でノーマライズする手順は、インテグレーテッドラウドネスを測定し、配信先が実際に公開している目標値を選び、FFmpegの`loudnorm`フィルターを2回実行し（またはAudacityのLoudness Normalizationを使い）、映像には手を付けず、結果をもう一度測定する、というものです。

## LUFSをやさしく

LUFSは「フルスケールを基準にしたラウドネス単位」という意味です。波形の高さではなく、番組全体がどれくらい大きく**聞こえる**かを表す数値です。通常のファイルではすべて負の値で、ゼロに近いほど大きい音です。-14は-23より大きく聞こえます。LKFSは同じ単位の別名です。

測定方法は[ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770)で定義されています。確認した時点で有効とされていた版はBS.1770-5でした。簡単に言うと、信号を人の聴こえ方に似せてフィルター処理し、短いブロックごとに平均し、無音区間で数値が下がらないように非常に静かなブロックは無視します。

混同しやすい数値が3つあります。

- **インテグレーテッドラウドネス（LUFS）：**ファイル全体を1つの値で表したもの。目標値はこれを指します。
- **トゥルーピーク（dBTP）：**サンプル間で起こる値も含めた、再構成された波形の最大レベル。
- **サンプルピーク（dBFS）：**保存されている中で最大のサンプル。トゥルーピークより低いことがあります。

## どの目標値を使うべきか

ファイルを受け取る側が公開している数値を使います。2026-12-05に公式ページで確認できたものは次のとおりです。

| 公開元 | 対象 | ラウドネス | ピーク |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | 放送番組 | -23.0 LUFS | 制作時 -1 dBTP |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | ポッドキャスト音声 | 約-16 LKFS、±1 dB | トゥルーピークは-1 dB FS以下 |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | 音楽マスターと再生 | -14 LUFS | トゥルーピーク-1 dB未満。-14より大きい場合は-2 |

**YouTube、TikTok、Reelsはどうでしょうか。**数値は示しません。確認した[YouTubeのアップロード推奨エンコード設定のページ](https://support.google.com/youtube/answer/1722171)には、音声コーデック、チャンネル、サンプルレート、ビットレートは載っていますが、ラウドネスの目標値はありません。これらのプラットフォームについてブログで繰り返される数字は、こちらでは確認できないものです。クライアントやプラットフォームが書面で目標値を示す場合は、それを使ってください。誰も指定しないなら、値を1つ選んで全動画で使い、自分が聞きやすいと感じる動画と並べて聞き比べます。これは規則ではなく、自分なりのハウススタイルです。

## 変える前に測定する

一番手早い方法はインストール不要です。当サイトの[動画チェッカー](/ja/apps/video-checker/)は、動画や音声ファイルをアップロードせずにブラウザー内で読み込み、インテグレーテッドラウドネスとサンプルピークを表示します。限界も知っておきましょう。

- 測定だけを行い、ファイルは変更しません。
- 目標欄の初期値-14は規則ではなく一般的な参考値なので、自分の値を入力してください。
- 表示するのはトゥルーピークではなく**サンプルピーク**です。
- ブラウザーが48 kHzに再サンプリングしたあとの音声を、15分と500 MBまでしか測定しません。

FFmpegをインストールしていれば、次のコマンドで次の手順に必要な数値が表示され、ファイルは書き出されません。

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

ここの-16は例にすぎません。自分の目標値に置き換えてください。ログの最後に`input_i`、`input_tp`、`input_lra`、`input_thresh`、`target_offset`が出力されます。

## FFmpegで2パスのノーマライズ

[loudnormのドキュメント](https://ffmpeg.org/ffmpeg-filters.html)は、1パスと2パスの使い方を説明しています。完成したファイルには2パスを使い、測定値を戻して指定します。

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

この数値ではなく、**自分が**測定した数値を使ってください。`-c:v copy`は再エンコードせずに[映像ストリームをコピー](https://ffmpeg.org/ffmpeg.html)するので、処理されるのは音声だけです。`TP=-1.5`は-1より少し余裕を持たせた値で、この余裕は当サイトの判断です。zshでシェル変数を使って入力する場合は、引用符の中で`${VAR}`と書いてください。zshでは`$VAR:l`が特別な意味を持つためです。

### 実行した結果

10秒ごとにレベルが変わる997 Hzの合成音を使った40秒のテスト動画を作り、FFmpeg 8.1.2を使いました。次のコマンドで作成できるので、テストを再現できます。

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

これは合成音で話し声ではないため、結果は挙動の実演として扱ってください。各ファイルは上の測定コマンド（`input_i`と`input_tp`）で測り、2パス目は`I=`だけを変えて目標ごとに1回実行しました。FFmpegのバージョンが違うと、数値が少し異なる場合があります。

| 実行 | 表示されたモード | 再測定したラウドネス | 再測定したトゥルーピーク |
| --- | --- | --- | --- |
| 処理前 | なし | -21.57 LUFS | -17.88 dBTP |
| 目標 -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| 目標 -5（意図的に極端な値） | Dynamic | -5.24 LUFS | -1.50 dBTP |

教訓は2つあります。1つ目は「Normalization Type」の行を読むことです。ドキュメントによると、リニアモードには4つの測定値すべて、元より低くない目標ラウドネスレンジ、そしてトゥルーピークが上限を超えないゲインが必要です。そうでない場合は、時間とともにレベルを変える**ダイナミック**モードに切り替わります。2つ目は、ダイナミックモードは極端な目標にぴったりとは合わなかったことです。目標-5に対して出力は-5.24 LUFSで、トゥルーピークは上限の-1.5でした。出力ファイルは必ず測定してください。

また、`-ar 48000`を付けずに-16で1パス実行すると、出力音声は**96000 Hz**になりました。ドキュメントには、ダイナミックモードはトゥルーピーク検出のために192 kHzへアップサンプリングすると説明があり、出力レートを明示するよう書かれています。

## Audacityでノーマライズする

ボタン操作が好みで音声ファイルを扱うなら、[Audacityのマニュアル](https://manual.audacityteam.org/man/loudness_normalization.html)では**Effect > Volume and Compression > Loudness Normalization**にあります。知覚ラウドネスを選んで目標値を入力します。初期値は-23 LUFSです。「dual mono」オプションに注意してください。初期状態でオンになっていて、モノラルトラックの測定方法が変わるため、別のメーターとは約3 LUずれることがあります。このガイドではAudacityを実行していません。この段落はマニュアルに基づいています。書き出した音声は、編集ソフトで動画に戻してください。

## Pythonで計算を確かめる

このスクリプトは標準ライブラリだけで動き、FFmpegは不要です。48 kHzの測定を実装したうえで、「目標まで単純に音量を上げたら、ピークはまだ収まるか」を調べます。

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

`loudness.py`として保存し、`python3 loudness.py`を実行してください。実行結果は次のとおりでした。

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

2つの信号は同じ大きさに聞こえますが、一方は単純には音量を上げられません。たった1回のクリックがすでにフルスケール近くにあるからです。ゲインは引き算（目標値から測定値を引く）で、すべてのピークが同じ量だけ動きます。収まらない場合は、クリックを修復するか、ピークを制限するか、低い目標値を受け入れる必要があります。

自分のファイルを測るには、48 kHz・16ビットのWAVを書き出し（`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`）、`lufs(read_wav("a.wav"))`を呼びます。上のテストファイルでは、このスクリプトは-21.44 LUFS、FFmpegの`ebur128`フィルターは元のAACに対して-21.4を示しました。無音ファイルでは`lufs`は`None`を返します。純粋なPythonなので長いファイルでは遅くなります。

## ノーマライズでは直せない問題

- **音楽が声をかき消す。**1つのゲイン値は両方を一緒に動かします。先に編集ソフトで音楽を下げてください。
- **ある話者だけ極端に小さい。**全体をノーマライズする前に、その区間やトラックを調整します。
- **ノイズも大きくなる。**小さい録音を持ち上げると、ヒスノイズも同じ量だけ上がります。
- **クリップした録音。**ファイルにすでにある歪みはそのまま残ります。

## ほかのツールとの関係

[台本から動画スタジオ](/ja/apps/script-to-video-studio/)は、生成するAIナレーションのレベルを**RMS**でそろえます（目標-16 dBFS、ピークは-1 dBFS以下）。RMSはLUFSではないので、ラウドネスの要件があるなら書き出した動画を測定してください。[縦型クリップ作成](/ja/apps/vertical-clipper/)には音量調整がありません。先に素材のレベルを整えてから、横長動画を縦型に変換する方法を確認してください。

作業全体の流れは、[無料のAI動画ツール](@guide:free-ai-video-tools)、[YouTuber向けAI活用](@guide:ai-for-youtube-creators)、[SRT字幕の作り方](@guide:srt-subtitles)、[無料AIワークフローのチェックリスト](@res:free-workflow)をご覧ください。動画にAI音声を使う場合は、当サイトがどのように表示しているかを[AIコンテンツ開示](@page:ai)で確認できます。

## 深掘り

**ゲーティング。**メーターは75%重なる400 msのブロックを使います。-70 LKFS以下のブロックを除き、次に残りの平均より10 LU以上低いブロックを除きます。スクリプトの最後の確認で無音を追加しても結果がほとんど動かないのはこのためです。

**チャンネル。**同じモノラル信号を2チャンネルにすると、1チャンネルより約3 LU高く測定されます。ツールを比べる前に、どちらを測るのかを決めてください。

**ラウドネスレンジ。**LRAはラウドネスがどれだけ変化するかを表します。当サイトのテストでは、測定LRAが0.00の一定の音は、すべての測定値と`linear=true`を与え、目標が-16でもダイナミックモードのままでした。この音は`ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`で作りました。このような場合は、リニアモードだと思い込まず、サマリーを読んでください。

**再生時のノーマライズは自分のノーマライズとは別物です。**Spotifyは再生中にゲインを適用し、ヘッドルームの関係で静かな曲をどこまで上げるかを制限する場合があると述べています。ほかのサービスは挙動が異なる可能性があり、確認していないサービスについては何も主張しません。

**スクリプトの限界。**対応するのは1または2チャンネル、48 kHzの係数のみ、サンプルピークのみで、示した検証を超える公式テスト信号での認証は受けていません。

## よくある質問（FAQ）

### 音は大きいほど良いのですか

いいえ。サービス側が大きいファイルを下げるなら、余分な音量は何の得にもならず、強いリミッティングで品質が落ちることもあります。

### ピークノーマライズと同じですか

いいえ。ピークノーマライズは最大ピークに合わせて拡大縮小します。ピークが同じ2つのファイルでも、聞こえる大きさは大きく違うことがあります。

### ノーマライズすると画質は落ちますか

`-c:v copy`を使えば映像は再エンコードされません。このコマンドでは音声はAACに再エンコードされるので、元のファイルは残しておいてください。

### スマートフォンでもできますか

モバイルブラウザーがファイルをデコードできれば、動画チェッカーで測定できます。上のFFmpegを使う方法はパソコン向けです。

### 2つのメーターの値が違うのはなぜですか

それぞれがどのファイルを読んだか、トゥルーピークかサンプルピークか、再サンプリング、モノラルの扱いを確認してください。
