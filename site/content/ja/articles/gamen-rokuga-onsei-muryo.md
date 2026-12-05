---
id: screen-recording
title: 音声付きで画面録画を無料でする方法
seo_title: 音声付きで画面録画を無料でする方法
description: 声を入れた画面録画を無料で行い、よくある問題を解決します。音が出ない、システム音声がない、権限がブロックされる、コマ落ち、扱いにくい形式。
order: 227
category: workflows
tags: 画面録画|動画|音声
tagkeys: video|audio
flow: 対象を選ぶ>マイクを許可>短い試し録り>録画>音を確認>ダウンロード
glance: 費用=無料、OSやブラウザに内蔵|必要なもの=画面を取り込めるブラウザ|必須=本番前の短い試し録り
anchors: 画面録画 音声 無料|画面録画 音が出ない|マイク付き 無料 画面録画ツール|画面と音声を録画
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: record the screen on Mac|https://support.apple.com/en-us/102618;;Apple Support: screen and system audio permission|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: record the screen on iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera and microphone permissions|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe documentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: 初心者
value: 無音や失敗した画面録画の症状別の対処一覧と、ファイル内の音声トラックを探すテスト済みの標準ライブラリのスクリプト。
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

説明したい授業や見せたい不具合があって、録画ボタンを押します。ところが再生すると無音です。ブラウザで声を入れた画面録画を無料で行うには、[画面録画ツール](/ja/apps/screen-recorder/)を開き、**マイクを録音**にチェックを入れたまま**録画開始**を押し、画面、ウィンドウ、タブを選んでマイクを許可します。本番の前に10秒録画し、**停止**を押して再生してください。

## 録画ツールを選ぶ

| 使う環境 | 無料の選択肢 | 音声 |
| --- | --- | --- |
| パソコンのブラウザ | [画面録画ツール](/ja/apps/screen-recorder/) | マイクのチェック欄は初期状態でオン |
| Mac | [スクリーンショットのツールバー](https://support.apple.com/en-us/102618)、Shift-Command-5 | Options（オプション）でマイクを選ぶ |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b)、Windowsキー + Shift + R | 読んだヘルプページに音声設定の説明はないので、試してください |
| iPhone | [コントロールセンターの画面収録](https://support.apple.com/en-us/102653) | 収録ボタンを長押しして、マイクをオン |

メニューはシステムのバージョンによって異なります。違って見える場合はリンク先に従ってください。このWebツールはiPhoneやiPadの画面を取り込めません。これらのブラウザはWebページに画面キャプチャを提供していないためです。

## ブラウザのツールで録画する

1. **録画する対象**を、画面、ウィンドウ、タブのいずれかに設定します。
2. 自分の声を入れるには、**マイクを録音**にチェックを入れたままにします。
3. **画面やタブの音声を録音**もオンになっています。自分の声だけがよければチェックを外します。
4. 顔を隅に表示したい場合は**Webカメラを重ねる**にチェックを入れ、位置、大きさ、形を選びます。
5. 3秒のカウントダウンはそのままにするか、別の値を選びます。
6. **録画開始**を押し、共有するものを選び、権限の確認を許可します。
7. **停止**を押し、結果を再生して**ダウンロード**を押します。

ブラウザ側の共有停止操作でも録画は終了します。録画はメモリ上にあるので、ページを閉じる前にダウンロードしてください。**例を試す**は、権限の確認なしで、描画されたアニメーションと音の短い録画を作ります。お使いのブラウザがそもそも録画できるかが分かります。

## 対処：声が入らない

- 開始を押す前に**マイクを録音**がオンだったか確認します。録画中はこの欄はロックされます。
- ブラウザのサイト権限を確認します。Chromeでは、[公式に案内されている手順](https://support.google.com/chrome/answer/2693767)は、設定、プライバシーとセキュリティ、サイトの設定、マイクです。
- 話しかけているマイクをシステムが使っているか確認します。接続したヘッドセットやWebカメラのマイクが選ばれているかもしれません。
- 機器を使用している可能性のある通話アプリを閉じて、もう一度試します。
- アクセスがブロックされたと表示されたら、許可して開始を押し直します。マイクが見つからないと表示されたら接続してください。

このツールは、エコーキャンセルとノイズ抑制を有効にした状態でマイクを要求します。これはブラウザへのリクエストで、何を適用できるかはブラウザが決めます。

## 対処：パソコンの音が入らない

あなたの声と、パソコンから出る音は別々の音源です。後者を提供できるかはブラウザが決めます。[MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)によると、音声トラックは、共有対象に対して音声がサポートされ利用可能な場合にのみ含まれます。

共有ウィンドウで音声共有のスイッチを探してください。音がWebページから出ているなら、画面全体ではなくブラウザのタブを共有してみます。共有音声が届かない場合、ツールは録画にその音が含まれないという警告を表示します。20分話し始める前に、その警告を読んでください。

ブラウザが2つの音源を混ぜられない場合、ツールはマイクだけを録音し、そのことを知らせます。混ぜられる場合は1つのトラックにまとめます。後からバランスは調整できないので、声がはっきり聞こえるよう、他の音の音量は低めにしてください。

## 対処：開始できない

| 症状 | 考えられる原因 | 試すこと |
| --- | --- | --- |
| 「キャンセルまたはブロックされました」という表示 | 共有ウィンドウを閉じたか、システムがブロックしている | もう一度開始を押し、システムの権限を確認 |
| Macで選べるものがない | ブラウザに画面収録の権限がない | Appleメニュー、System Settings、Privacy & Security、[Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| 開始ボタンがグレー表示 | ブラウザに必要な機能がない | 操作部の上の注意書きを読み、別の最新ブラウザを試す |
| Webカメラの重ね表示が拒否される | キャンバス録画かカメラが使えない | 重ね表示のチェックを外し、画面だけを録画 |
| 「カメラやマイクが見つかりません」 | 機器がない | 接続するか、そのオプションのチェックを外す |

画面共有はクリックから始める必要があり、毎回許可しなければなりません。これはブラウザのインターフェースの設計であって、不具合ではありません。

## 対処：映像がカクつく、または変

Webカメラを重ねる場合、ツールは両方の映像を毎秒約30回キャンバスに描画します。非表示や最小化されたタブではコマ落ちすることがあるので、実際に使うウィンドウで短く試してください。重ね表示がなければキャンバスの処理はありません。重ね表示がある場合、合成した映像は長辺1920ピクセルにも制限されます。

ファイルはWebMかMP4になります。ツールはWebMを最初に、決まった順で形式を試し、ブラウザが対応していると答えた最初のものを使います。[対応しているという回答は保証ではありません](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static)。録画が失敗する可能性はあります。録画したばかりのファイルは、シークできないプレーヤーもあります。編集ソフトに拒否される場合は、変換や[動画の圧縮](@guide:compress-video)が役立つかもしれません。原本は残してください。

## ファイルに音声トラックがあるか確認する

無音には2つの意味があります。ファイルに音声トラックがまったくない場合と、トラックはあるが何も録音されていない場合です。この標準ライブラリのスクリプトは、WebMとMP4ファイル内のトラックの目印を探します。[MatroskaのコーデックID](https://www.matroska.org/technical/codec_specs.html)と、[MP4のハンドラーコード](https://mp4ra.org/registered-types/handlers)の`vide`と`soun`を使います。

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

`tracks.py`として保存し、`python3 tracks.py`を実行します。このブロックを実行したときの表示は次のとおりです。

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

自分のファイルを調べるには、サンプルのコメントから下をすべて`print(report(open("recording.webm", "rb").read()))`に置き換えます。ファイル全体をメモリに読み込みます。完全なパーサーではなく目印の簡易検索なので、他のコーデックを見落としたり、偶然バイトが一致したりすることがあります。徹底的に調べるなら、[`-show_streams`を付けたffprobe](https://ffmpeg.org/ffprobe.html)が各ストリームを一覧表示します。

音声トラックがないなら、音源はそもそも取り込まれていません。権限とチェック欄を見直してください。トラックがあるのに無音なら、違うマイクかミュートされたマイクが疑われます。

## 本番の前に

通知と、見せたくないものはすべて閉じます。画面全体の録画は映るものを何でも取り込むので、1つのウィンドウやタブにするのがおすすめです。パスワードやキーは表示しないでください。声や顔が録画される人には伝えてください。このサイトについては[プライバシーポリシー](@page:privacy)で説明しています。後でファイルをAIサービスに送るなら、[安全なAI利用チェックリスト](@res:safety)が役立ちます。

録画後は、[音量をそろえる](@guide:audio-loudness)、[背景ノイズを減らす](@guide:denoise-audio)、[録音を文字起こしする](@guide:transcribe-audio)といった作業をするとよいかもしれません。公開するなら、[YouTuber向けAI活用](@guide:ai-for-youtube-creators)と[無料ワークフロー・チェックリスト](@res:free-workflow)をご覧ください。

## 深掘り

**タイマーが動き続ける理由。** 非表示のタブではページのタイマーが遅くなるため、ツールはタイマーと重ね表示の描画をバックグラウンドのワーカーから駆動しています。これは助けになりますが、完全なフレームレートを約束するものではありません。

**メモリ。** 録画機能は毎秒データを集め、最後に1つのファイルを作ります。長い録画ほど多くのメモリが必要です。重要なものは分割して録画してください。

**記憶されるもの。** ツールはチェック欄とメニューの選択を端末に保存します。録画そのものは保存しません。

## よくある質問（FAQ）

### 画面録画はアップロードされますか？

いいえ。ダウンロードするまで、ページのメモリ内にとどまります。

### 声だけを録音できますか？

はい。**録画する対象**をマイクのみに設定してください。

### 一時停止できますか？

ブラウザの録画機能が対応していれば可能です。**一時停止**を押し、その後**再開**を押します。

### このページでスマートフォンの画面を録画できますか？

iPhoneやiPadではできません。ほかの多くのモバイルブラウザも画面キャプチャに対応していません。端末内蔵の録画機能を使ってください。
