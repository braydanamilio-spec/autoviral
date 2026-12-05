---
id: compress-video
title: 見た目の画質を落とさず動画を無料で圧縮する方法
seo_title: 画質劣化が目立たない動画圧縮の方法
description: FFmpegで動画を無料で小さくします。品質設定を選び、短いサンプルで試し、目とSSIMで比較して、元のファイルは必ず残します。
order: 216
category: workflows
tags: 圧縮|FFmpeg|動画
tagkeys: compression|ffmpeg|video
flow: 元を残す>サンプルで試す>品質を選ぶ>エンコード>比較する>共有する
glance: 費用=無料|ツール=libx264入りのFFmpeg|ルール=自分の目で判断する
anchors: 画質を落とさず動画圧縮|動画の容量を無料で小さくする|ffmpeg crf|動画を軽くする
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: 初心者
value: 同じCRFでもノイズ（粒状感）がファイルサイズとSSIMをどう変えるかを示す再現可能なテストと、サイズ上限に収めるための標準ライブラリだけのスクリプト。
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

これが手短な答えです。元のファイルを残し、映像を一定品質の設定（CRF）で再エンコードし、音声はコピーして、結果を実際に見て確認します。CRFの数値が大きいほどファイルは小さく、画質は低くなります。非可逆の再エンコードで数学的に劣化ゼロになるものはありません。ですから正直な目標は、実際に視聴する大きさで気づけない程度の劣化です。ここでの20という値はテストの出発点であり、万能の正解ではありません。

## 圧縮する前に：本当に必要ですか

圧縮は必ず何かを犠牲にします。まず次の点を確認してください。

- **不要な部分を切り落とす。** 冒頭の長い無音を取り除けば、残りに一切触れずに容量を節約できます。
- **解像度を確認する。** [公開前の動画チェックツール](/ja/apps/video-checker/)は、ファイルをアップロードせずに、ブラウザ内で解像度と長さを表示します。
- **送り先が何を受け付けるかを調べる。** プラットフォーム側でアップロード後に再エンコードする場合があるため、極端に小さいファイルを送ると劣化が2回重なることがあります。
- **コンテナ（入れ物）を変えるだけですか。** その場合はストリームコピーを使います。[FFmpegのドキュメント](https://ffmpeg.org/ffmpeg.html)によると、パケットをデコードもエンコードもせずコピーするため、画質の劣化はなく、サイズもほとんど、またはまったく減りません。

```bash
ffmpeg -i in.mov -c copy out.mp4
```

変換先のコンテナがファイル内のコーデックを収められない場合、このコマンドは失敗します。当サイトのブラウザツールには動画の圧縮ツールはありません。[画像圧縮ツール](/ja/apps/image-compressor/)は画像専用です。動画については、このガイドではパソコン上のFFmpegを使います。

## ファイルを小さくする3つの方法

| 方法 | 調整できるもの | 向いている場面 | 弱点 |
| --- | --- | --- | --- |
| 一定品質（CRF） | 品質レベル | 見た目を保ちたいとき | 最終サイズは事前に分からない |
| 目標ビットレート | おおよそのサイズ | アップロード上限が厳格なとき | 難しい場面は見た目が悪くなることがある |
| 解像度を下げる | 画素数 | 視聴者が小さい画面を使うとき | 細部や小さな文字が損なわれる |

[FFmpegのコーデック文書](https://ffmpeg.org/ffmpeg-codecs.html)では、`crf`は一定品質モードの品質を指定するもの、`preset`と`tune`はエンコードのプリセットとチューニングを指定するものと説明されています。遅いプリセットほど、圧縮に多くの計算時間をかけます。自分の素材でどれだけ節約できるかを決めつけず、同じサンプルで2つのプリセットを試してください。

## コマンドをオプションごとに解説

- `-c:v libx264`は、広くサポートされているH.264でエンコードします。[YouTubeのアップロード推奨ページ](https://support.google.com/youtube/answer/1722171)は、MP4に入れたH.264、4:2:0のクロマ、撮影時と同じフレームレートを推奨しています。
- `-crf 20`が品質のつまみです。
- `-preset slow`は、時間をかけて圧縮効率を上げます。
- `-pix_fmt yuv420p`は4:2:0の動画を出力します。
- `-c:a copy`は音声をそのまま残します。MP4にその音声コーデックを入れられない場合は、`-c:a aac -b:a 192k`を使います。
- `-movflags +faststart`は、[フォーマット文書](https://ffmpeg.org/ffmpeg-formats.html)に説明があるとおり、エンコード後にインデックスをファイルの先頭へ移します。YouTubeのページもこれを求めています。

意図してフレームレートを変える場合を除き、`-r`は付けないでください。

## まず短いサンプルで試す

長い動画をエンコードしてから見た目が悪いと分かるのは時間の無駄です。最も難しい素材を含む20秒を切り出してください。速い動き、暗い部分、粒状ノイズ、木の葉、紙吹雪、小さな文字などです。

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

たとえば18、23、28のように数値をいくつか変えて繰り返します。そして全画面、通常速度、視聴者が使う画面で見てください。それぞれ同じフレームで一時停止します。元の映像と見分けがつかないもののうち、最も大きい数値を採用します。

## 実際に実行した結果

FFmpeg 8.1.2で4秒の人工的な720p動画を2本作りました。きれいなテストパターンと、同じパターンにランダムな粒状ノイズを加えたものです。次の内容を空のフォルダに`c.sh`として保存し、`bash c.sh`を実行してください。`clean.mp4`、`grainy.mp4`、`out.mp4`は上書きされます。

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

私たちの実行では次のように出力されました。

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

サイズの単位はバイトです。SSIMは出力を元と比較する指標で、1はその尺度では同一という意味です。ビルドやマシンが違えば数値は変わる可能性があります。

ここから3つのことが読み取れます。第一に、同じCRFでもサイズが大きく異なりました。18では、ノイズ入りのファイルはきれいなファイルの約10倍でした。第二に、ノイズ入りのファイルは18から23の間で急激に小さくなり、同じ段階でSSIMも大きく下がりました。捨てられたものの多くはノイズでした。第三に、これは人工的なノイズを加えた人工的な映像です。示しているのは挙動であり、あなたが得る数値ではありません。

SSIMはふるい分けのための数値であって、最終判定ではありません。視聴者が何を重視するかは分かりません。FFmpegには、ビルドに含まれていればVMAF指標用の[libvmafフィルター](https://ffmpeg.org/ffmpeg-filters.html)もありますが、ここでは使っていません。

## サイズの上限が厳格な場合

フォームやチャットが一定サイズを超えるファイルを受け付けない場合は、逆算します。サイズを長さで割ると全体のビットレートになります。そこから音声分を引いた残りが映像分です。このスクリプトは標準ライブラリだけを使います。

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

`python3 budget.py`を実行します。私たちの出力は次のとおりです。

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

100 MBはあくまで例です。実際の上限を使い、1メガバイトを1,000,000バイトと数えるのか1,048,576バイトと数えるのかを確認してください。スクリプトはコンテナのオーバーヘッド用に3%の余裕を取っていますが、これは私たちの仮定です。1画素あたりのビット数が下がるほど目に見える劣化が起きやすくなるので、解像度を下げることも検討してください。

次に、2458をあなたの数値に置き換えて2パスでエンコードします（macOSとLinuxの書き方です。Windowsでは`/dev/null`の代わりに`NUL`と書きます）。

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

終わったら実際のサイズを確認してください。エンコーダーは平均値を目標にするだけで、保証はしません。

解像度も下げる場合は、両方のパスに`-vf "scale=-2:720"`を追加します。`-2`は、幅を偶数にしながら縦横比を保つ指定です。

## よくある失敗

- すでに圧縮した書き出しファイルを何度も再圧縮する。元のファイルに戻ってください。
- 元ファイルを上書きする。
- 確認せずにHDR映像でこれらのコマンドを実行する。8ビット動画が書き出され、HDRからSDRへのトーンマッピングは行われないため、色がおかしく見えることがあります。先にサンプルで試してください。
- 視聴者がテレビで見るのに、スマートフォンサイズのプレビューで判断する。
- 質の低い素材のビットレートを上げて、細部が戻ることを期待する。
- 編集前に圧縮する。編集が先、圧縮は最後です。

問題が音にある場合、圧縮では直りません。[背景ノイズの除去](@guide:denoise-audio)と[音量のノーマライズ](@guide:audio-loudness)をご覧ください。画角については[横長動画を縦型にする方法](@guide:vertical-video)、字幕は[SRT字幕の作り方](@guide:srt-subtitles)を参照してください。[無料のAI動画ツール](@guide:free-ai-video-tools)、[YouTuber向けAI活用](@guide:ai-for-youtube-creators)、[無料ワークフロー・チェックリスト](@res:free-workflow)で、残りの工程もカバーできます。

## 深掘り

**粒状ノイズが高くつく理由。** 動画エンコーダーは、フレーム内やフレーム間で似ている部分を再利用して容量を節約します。ランダムなノイズはフレームごとに違うため、再利用できるものがほとんどありません。エンコード前にノイズ除去をするとファイルは小さくなりますが、映像が変わります。これは表現上の判断です。

**公平な比較。** SSIMは、解像度とフレームの位置合わせが同じファイル同士でのみ実行してください。出力を縮小した場合は、比較前に元の大きさへ拡大し、そうしたことを明記してください。

**新しいコーデック。** お使いのFFmpegにはH.265やAV1のエンコーダーが含まれているかもしれません。それらのCRF値はH.264の値と互換性がなく、対象の端末で再生できるか確認する必要があります。ここではテストしていません。

**テストの限界。** 4秒の人工映像、プリセット1つ、マシン1台です。正式な視聴テストは行っていません。

## よくある質問（FAQ）

### まったく劣化させずに圧縮できますか

意味のある削減を得ながらは、まれです。ストリームコピーは何も失いませんが、サイズはほとんど変わりません。非可逆の再エンコードは容量を節約する代わりに何かを失います。

### CRFはいくつにすればよいですか

自分のサンプルで同じに見える中で最も大きい数値です。映像の違いが大きすぎて、ひとつの答えは出せません。

### ファイルが逆に大きくなったのはなぜですか

元ファイルが、指定した設定よりすでに強く圧縮されていた可能性が高いです。元のファイルを使うか、より大きいCRFを試してください。

### `-c:a copy`は音質に影響しますか

いいえ。音声パケットは変更されずにそのまま渡されます。

### 無料のオンライン圧縮サービスを使っても大丈夫ですか

問題ない場合もありますが、ファイルを他者へアップロードすることになります。先にプライバシー条項を読んでください。FFmpegは自分のパソコン上で動きます。
