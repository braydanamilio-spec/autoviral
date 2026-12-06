---
id: transcribe-audio
title: 録音を無料で文字起こしする方法
seo_title: 録音を無料で文字起こしする方法
description: ブラウザで動くWhisperで録音を無料でテキスト化し、生の下書きを点検します。誤り、固有名詞、数字、繰り返し、段落の欠落を確認する手順です。
order: 226
category: workflows
tags: 音声文字起こし|書き起こし|音声
tagkeys: speech-to-text|audio
flow: 録音>文字起こし>音声と照らして読む>数字と名前を直す>段落に分ける>保存
glance: 費用=ブラウザの無料ツール|アップロード=録音は端末内にとどまる|必須=下書きを音声と照合
anchors: 音声 文字起こし 無料|録音をテキストに変換|ブラウザ 無料 文字起こし|ボイスメモ テキスト化
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: type with your voice|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: 初心者
value: 生の文字起こし結果を部分ごとに分析し、確認すべき数字と繰り返しの文を列挙する、テスト済みの標準ライブラリのスクリプト。
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

録音を無料で文字にするには、[音声文字起こし](/ja/apps/speech-to-text/)を開き、音声か動画のファイルを追加し、話されている言語を選んで**文字起こし**を押し、テキストをコピーするか`.txt`としてダウンロードします。このツールはOpenAIのWhisperモデルをブラウザ内で実行します。モデルのファイルはダウンロードされますが、あなたの音声はアップロードされません。得られるのは下書きで、本当に役立つ作業はその確認です。

字幕ファイルが目的なら、[SRT字幕の作り方](@guide:srt-subtitles)を読んでください。通話の決定事項や行動項目が目的なら、[AI議事録](@guide:ai-meeting-notes)をご覧ください。このページが扱うのは一つだけ、読みやすく信頼できるテキストです。

## 最初の一回を実行する

1. [音声文字起こし](/ja/apps/speech-to-text/)を開きます。
2. モデルを選びます。tinyは約44 MB、baseは約80 MBと表示されています。2つのうちbaseのほうが高精度で、tinyのほうが高速です。
3. **話されている言語**を確認します。メニューは、ページの言語か前回の選択にすでに設定されていることがあります。実際に話されている言語に変更するか、自動判定を選んでください。
4. 音声か動画のファイルを追加します。ファイルが読めない場合、ページはMP3、WAV、M4A、MP4を提案します。**マイクで録音**を押すこともできます。
5. **文字起こし**を押します。初回はモデルとランタイムのファイルをダウンロードするので、データ通信量を気にせず使える回線にしてください。
6. テキストが表示されたら、ページを離れる前にコピーするかダウンロードします。新しく実行すると欄は消去されます。

マイクボタンは、ツールが文字起こしするためだけに録音します。その音声を保存するボタンはページにないので、残す必要があるなら先に別の録音ツールを使ってください。当サイトの[画面録画ツール](/ja/apps/screen-recorder/)には、ダウンロードボタンのあるマイクのみのモードがあります。

文字起こしが始まる前に、ブラウザは[ファイル全体](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)を読み込んでデコードする必要があります。そのため非常に長い録音は大量のメモリを必要とします。ページが苦しそうなら分割し、1時間分に取りかかる前に1分で試してください。

## 生の文字起こしを分析する

得られる下書きの例を、架空で示します。このガイドのために書いたもので、テストの出力ではありません。

```text
えーと会議は金曜の14:30に変更になります椅子が25脚必要ですご視聴ありがとうございました
ご視聴ありがとうございました予算はまだ承認されています12日までにLanさんに聞いてください
```

一つずつ分解していきます。

**かたまりの形。** ツールは文字起こし結果をひとかたまりのテキストとして表示します。見出しや話者名は付きません。句読点や大文字はモデル任せで、ばらつくことがあります。段落分けはあなたの仕事です。

**時刻と数量。** 「14:30」や「25」は正確そうに見えるため、つい信じてしまいます。その箇所を聞き直してください。誤った数字も、正しい数字と同じように滑らかに読めます。

**場違いな文。** 「ご視聴ありがとうございました」は会議には属しません。[Whisperのモデルカード](https://github.com/openai/whisper/blob/main/model-card.md)は、出力に実際には話されていないテキストが含まれる可能性や、テキストの繰り返しが起こる可能性を述べています。その箇所を聞いてください。誰も言っていなければ、両方とも削除します。

**逆になった意味。** 「予算はまだ承認されています」は不自然です。話者はおそらく「承認されていません」と言っています。短い語尾一つで決定が逆になるので、否定表現はすべて耳で確認してください。

**固有名詞。** 人名や製品名の表記は、モデルには推測しかできません。正しい表記の一覧を手元に置き、一つずつ検索してください。

**話者。** 「Lanさんに聞いて」と言ったのが誰かは示されません。同じモデルカードは、話者の分類と話者分離（diarization）は十分に堅牢な評価がされていないと述べています。名前は自分で、確信がある箇所にだけ追加してください。

## 無料の方法を比較する

| 方法 | ファイルを使える？ | 音声の行き先 | 知っておきたいこと |
| --- | --- | --- | --- |
| [音声文字起こし](/ja/apps/speech-to-text/) | はい、音声か動画 | 端末内で処理 | 小さなモデル2種類。話者ラベルなし |
| [Googleドキュメントの音声入力](https://support.google.com/docs/answer/4492226) | ヘルプページはマイクのリアルタイム音声のみを説明 | Googleの規約を確認 | Chrome、Edge、Safariが必要 |
| [Wordのトランスクリプション](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | はい：WAV、MP4、M4A、MP3 | OneDriveに保存 | Microsoft 365のサブスクリプションが必要なので、すでに契約している場合のみ無料 |

Wordは話者を「Speaker 1」「Speaker 2」のように区別し、ページにはアップロード音声の月間上限が記載されています。プランは変わるので、頼る前にリンク先を読んでください。ファイルをスピーカーで再生して音声入力欄に拾わせる方法も試せますが、部屋の雑音が加わるのでおすすめしません。

## 再実行の前に音声を改善する

下書きの質が低い場合、一語ずつ直すより入力を直すほうが早いことがあります。

- 一定のヒスノイズやハム音は、[背景ノイズの除去](@guide:denoise-audio)の方法で取り除き、耳で聞き比べます。
- 音がとても小さい録音は、[音量調整](@guide:audio-loudness)の手順で持ち上げます。
- tinyを使ったなら、baseモデルを試します。
- 自動判定が誤っていたら、話されている言語を手動で設定します。
- マイクから遠い人がいる場合、その人の発言は誤りが多いと考え、先に確認します。

[Whisperのリポジトリ](https://github.com/openai/whisper)は、性能が言語によって大きく異なると述べています。ある録音で良い結果が出ても、別の録音についてはほとんど何も分かりません。

## 確認すべき箇所をPythonで列挙する

このスクリプトは標準ライブラリだけを使い、ネットワークは不要です。文を段落にまとめ、確認すべき数字を列挙し、2回以上現れる文を報告します。文末の句読点に依存するので、下書きにない場合は先に入れてください。ただし、文が区切られるのは「.」「!」「?」「…」の後に空白がある箇所だけなので、「。」で終わる日本語の文は分割されません。

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

`review.py`として保存し、`python3 review.py`を実行します。このブロックを実行したときの表示は次のとおりです。

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

自分の文字起こし結果を使うには、`SAMPLE`を`open("transcript.txt", encoding="utf-8").read()`に置き換え、`assert`の行を削除します。このスクリプトは確認すべき場所を示すだけです。何が話されたかは分からず、言葉で書かれた数は列挙されません。

## 仕上げて保管する

音声を再生しながら、テキスト全体を一度読み通します。聞き取れない箇所は推測せず、「[聞き取り不可 12:40]」のように印を付けます。テキストが受け入れられるまで、元の録音は残しておいてください。

共有パソコンでは、このサイトが前回の作業内容を表示するために、結果の先頭80文字をブラウザのローカルストレージにも保存する点に注意してください。気になる場合はサイトデータを消去してください。

録音に含まれる人のことも考えましょう。録音や文字起こしの前に許可を得てください。整形のためにテキストをチャットボットに貼り付ける予定なら、[安全なAI利用チェックリスト](@res:safety)と[AIのプライバシー設定ガイド](@guide:ai-privacy-checklist)を確認してください。名前と数字を変えないよう頼み、その後[ファクトチェック・チェックリスト](@res:hallucination)を使って下書きと比較します。このサイトのデータの扱いは[プライバシーポリシー](@page:privacy)で説明しています。

## 深掘り

**音声の処理。** ツールはブラウザ内で16 kHzにデコードします。2チャンネル以上のファイルでは、最初の2つを平均します。その後、バックグラウンドのワーカーで、30秒の窓を5秒のストライドで文字起こしします。3番目のチャンネルの話者は対象外になります。

**各ダウンロードの中身。** `.txt`ファイルは、あなたの修正を含め、文字起こし欄の内容をそのまま取ります。`.srt`と`.vtt`のボタンは認識された区間から作るため、欄での編集は反映されません。

**翻訳ではなく文字起こし。** このツールは文字起こしに設定されています。話されているのと違う言語を選んでも、確実な翻訳方法にはなりません。

## よくある質問（FAQ）

### 録音はアップロードされますか？

いいえ。モデルとランタイムのファイルはダウンロードされ、音声は端末内で処理されます。

### 話者を区別できますか？

いいえ。このツールは話者ラベルのないテキストを返します。聞きながら追加してください。

### 動画ファイルは使えますか？

はい。ファイル選択では音声と動画を受け付けます。個々のファイルをデコードできるかはブラウザによります。

### どのくらい正確ですか？

数値は示しません。録音、言語、声、モデルによって異なります。短い一部分を試して、自分で誤りを数えてください。
