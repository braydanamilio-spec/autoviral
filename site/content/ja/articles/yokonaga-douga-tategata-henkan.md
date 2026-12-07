---
id: vertical-video
title: 横長動画を無料で縦型9:16に変換する方法
seo_title: 横長動画を縦型9:16に無料変換
description: 16:9の動画をShorts、Reels、TikTok向けの9:16に無料で変換。ブラウザかFFmpegで、切り抜き、ぼかし背景、黒帯から選びます。
order: 213
category: workflows
tags: 縦型動画|ショート動画|動画
tagkeys: vertical-video|shorts|video
flow: 構図を選ぶ>クリップを切り出す>構図を作り直す>字幕を付ける>スマホで確認
glance: 費用=無料|一般的な出力=1080 × 1920|代償=切り抜きで残る幅は約3分の1
anchors: 横長動画を縦型に変換|16:9を9:16に|長尺動画からShorts作成|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: 初心者
value: 切り抜き・ぼかし・レイアウトを選ぶ判断表、テスト済みのFFmpegコマンド、切り抜き範囲と失われる映像の割合を計算する標準ライブラリのスクリプト。
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

手元に良いワイド画面の動画があり、スマートフォンで縦向きに見せたい。無料の方法は2つあります。被写体が一か所にとどまるなら9:16の枠に**切り抜く**、端も重要なら映像全体をぼかした背景の上に**収める**方法です。[縦型クリップ作成](/ja/apps/vertical-clipper/)は、ファイルをアップロードせずにブラウザ内でどちらもできます。FFmpegならコマンドラインでどちらもできます。一般的な出力サイズは1080 × 1920です。

## まず構図を選ぶ

スマートフォンの形に合わせるのは、単なるサイズ変更ではありません。16:9のフレームの高さをそのままに9:16へ切ると、残る幅は約31.6%だけです。何を失ってもよいかを決めてください。

| 素材 | 使う方法 | 理由 |
| --- | --- | --- |
| 1人で、あまり動かない | 切り抜き | 顔が画面いっぱいになる |
| 2か所を行き来する話し手 | 切り抜き、複数のクリップに分割 | クリップごとに位置を決められる |
| 画面収録、スライド、グラフ | ぼかし背景で全体を収める | 切ると文字が消える |
| 離れて座る2人 | 全体を収めるか、話し手ごとに別クリップ | 狭い枠1つに2人は入らない |
| 読ませる必要がある小さな文字 | 縦型で撮り直すか作り直す | 縮小した文字はスマホで読めないことがある |

手早く決める手順は次のとおりです。

1. いくつかの場面で一時停止し、幅の3分の1ほどの縦長の枠を描く（または想像する）。
2. 重要なものがすべて1つの枠の位置に収まりますか。それなら切り抜きます。
3. 特定の時点で枠を移動すれば収まりますか。その時点で動画を分割します。
4. それ以外は映像全体を収め、余白をタイトルや字幕に使います。

## 各プラットフォームの説明

2026-12-05に確認しました。プラットフォームのページは変更されます。

- **YouTube：** [Shortsのヘルプページ](https://support.google.com/youtube/answer/15424877)によると、記載された日付以降にアップロードされた**正方形または縦長**で**最長3分**の動画は、Shortsに分類されます。別の[ヘルプページ](https://support.google.com/youtube/answer/10059070)では、Shortsの最大解像度は1080pとされています。
- **TikTok広告：** [インフィードのオークション広告仕様](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads)は、縦型9:16と、Spark以外の広告では少なくとも540 × 960を推奨しています。これは広告の仕様であり、通常の投稿のルールではありません。
- **APIによるInstagram Reels：** [公開用リファレンス](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media)は、切れや余白を避けるために9:16、23〜60 FPSを推奨しています。アプリからのアップロードには別の制限がある場合があります。

「セーフゾーン」のピクセル値は掲載しません。ボタンやキャプションが画面を覆う場所はアプリや形式によって違うので、実機のスマートフォンで確認してください。

## 方法1：ブラウザの縦型クリップ作成を使う

1. [縦型クリップ作成](/ja/apps/vertical-clipper/)を開き、端末の動画ファイルを選びます。YouTubeやSNS投稿のリンクは使えません。
2. クリップの**開始（秒）**と**終了（秒）**を設定します。最初は先頭30秒で、クリップは20本まで作れます。
3. **構図**で**全面に切り抜く**を選んで横の位置、縦の位置、拡大（最大4倍）を調整するか、**全体表示＋ぼかし背景**を選びます。
4. 必要ならSRTまたはWebVTTファイルを添付します。字幕の時刻はクリップの先頭から数えるため、ファイルが動画全体に合わせてある場合はずれ（オフセット）を指定します。
5. 出力サイズを720 × 1280（既定）か1080 × 1920から選び、**このクリップを書き出す**または**すべて書き出す**を押します。
6. 各ファイルをダウンロードして再生確認します。

始める前に知っておくこと：

- 書き出しは**実時間**で行われます。1分のクリップは約1分かかり、タブは表示したままにする必要があります。
- 切り抜き位置はクリップごとに固定で、顔を追いかけません。
- 動画は再エンコードされるため、多少の画質劣化があります。
- 出力はブラウザによってMP4かWebMになります。送り先が受け付けるか確認してください。
- 点線のセーフエリア枠はこのツールの大まかな目安で、プラットフォームの仕様ではなく、書き出しには含まれません。

## 方法2：FFmpegを使う

次の3つのコマンドは、FFmpeg 8.1.2と1920 × 1080の人工テスト動画で実行し、いずれも1080 × 1920のファイルができました。使用している各フィルターは[フィルター文書](https://ffmpeg.org/ffmpeg-filters.html)で説明されています。

**中央を切り抜く：**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**黒帯を付けて全体を表示：**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**ぼかしたコピーの上に全体を表示：**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

映像は再エンコードが必要です。`-c:a copy`は[音声ストリームをそのまま](https://ffmpeg.org/ffmpeg.html)残します。音声形式がMP4に入らない場合は`-c:a aac`に置き換えてください。1分の位置から30秒を書き出すには、出力ファイル名の前に`-ss 60 -t 30`を追加します。

## 中央にいない被写体の切り抜き位置を計算する

話し手が中央より左にいる場合は、位置を0（左端）から1（右端）の数値で指定します。標準ライブラリだけのこのスクリプトは、切り抜き範囲を計算してコマンドを表示します。実行にFFmpegは不要で、動画を開くこともありません。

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

`vertical.py`として保存し、`python3 vertical.py`を実行します。私たちの実行結果は次のとおりです。

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

この数値は画質への警告として読んでください。720pからの切り抜きは2.67倍、1080pからは1.78倍に拡大され、4Kは縮小されます。拡大しても細部は増えません。全体を収める方法では、映像は縦型フレームの31.6%しか占めないため、中の文字は小さくなります。

## 確認すべき落とし穴

- 元映像に**焼き込まれた字幕**は、切り抜きで切れることがあります。字幕のないマスターから始め、構図を作り直した後に字幕を追加してください。[SRT字幕の作り方](@guide:srt-subtitles)を参照してください。
- 端にある**ロゴやテロップ**は消えるか半分になります。
- **速い動き**は枠から外れることがあります。サムネイルだけでなくクリップ全体を見てください。
- **音声**は構図を変えても良くなりません。[音量ガイド](@guide:audio-loudness)で確認してください。
- **権利：** 自分が所有するか使用を許可された映像と音楽だけを再利用してください。

良いクリップには、単独で意味が通じる始まりも必要です。企画については[YouTuber向けAI活用](@guide:ai-for-youtube-creators)、[無料のAI動画ツール](@guide:free-ai-video-tools)、[無料AIワークフローのチェックリスト](@res:free-workflow)をお読みください。合成音声や合成画像を含むものを公開する前に、当サイトの[AIコンテンツ開示](@page:ai)の扱い方もご覧ください。

## 深掘り

**偶数にする理由。** このスクリプトはサイズとオフセットを偶数に切り下げます。一般的な4:2:0の画素形式にとって安全な選択です。そのため切り抜き幅は厳密な607.5ではなく606ピクセルになり、1080 × 1920へ拡大するとごくわずかに引き伸ばされます。

**サンプルアスペクト比。** `setsar=1`は画素を正方形として記録するので、プレーヤーが映像を引き伸ばしません。私たちの切り抜きテストでは、解析ツールは9:16の表示比率を報告しました。

**ブラウザツールの録画方法。** ファイルを再生し、各フレームをキャンバスに描き、そのキャンバスを音声と一緒にMediaRecorderで録画します。要求値は1080pで8 Mbps、720pで5 Mbpsです。実際のエンコードはブラウザが決めます。

**動く被写体。** ここで紹介した方法はどちらも顔を追跡しません。クリップに分割するのが手作業での代わりになります。連続した動きには、キーフレームが使える動画編集ソフトを使ってください。

**テストの限界。** 人工映像で出力の寸法を確認しただけです。画質の比較、回転情報のあるスマホ動画やHDR素材のテスト、プラットフォームへのアップロードは行っていません。

## よくある質問（FAQ）

### Shortsは1:1の正方形でも大丈夫ですか？

YouTubeのページでは、最長3分の正方形または縦長の動画が対象です。ただし正方形は縦長のスマホ画面を埋めません。

### 720 × 1280と1080 × 1920のどちらで書き出すべきですか？

素材に十分な細部があり、端末がなめらかに録画できるなら1080 × 1920を使い、そうでなければ720 × 1280を試してください。

### 縦型クリップ作成に動画はアップロードされますか？

いいえ。ブラウザのタブ内で読み込み、再生し、録画します。

### 代わりに動画を90度回転させてもいいですか？

視聴者にはすべてが横向きに見えます。縦で撮影して横向きに保存された映像の場合だけ回転してください。

### 文字を打たずに字幕を付けられますか？

[字幕スタジオ](/ja/apps/subtitle-studio/)は、ブラウザ内で音声から下書きを作れます。焼き込む前に必ず読み直してください。
