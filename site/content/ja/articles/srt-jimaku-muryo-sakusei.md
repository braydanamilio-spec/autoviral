---
id: srt-subtitles
title: SRT字幕を無料で作る方法と直し方
seo_title: SRT字幕を無料で作成する方法と修正のコツ
description: ブラウザの音声認識でSRT字幕を無料で作成し、誤字、長すぎる行、タイミングのずれを、実行できるPythonチェッカーを使って直す手順を解説します。
order: 205
category: workflows
tags: SRT字幕|音声文字起こし|動画
tagkeys: subtitles|speech-to-text|video
flow: 文字起こし>単語を直す>行の長さを直す>タイミングを直す>確認>アップロード
glance: 費用=無料、ブラウザで動作|ファイル=プレーンUTF-8の.srt|必須=全行を自分で読む
anchors: SRT字幕の作り方|無料SRT作成|字幕のタイミング修正|音声から字幕
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: 初心者
value: 重なりや読みにくい字幕を見つけてタイミングをずらす、動作確認済みの標準ライブラリのみのスクリプトと、症状ごとの修理表。
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-29
publish_at: 2026-12-29T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

SRT字幕を無料で作るには、[字幕スタジオ](/ja/apps/subtitle-studio/)を開き、「音声・動画から自動字幕」に動画か音声を追加し、話されている言語を選び、**字幕を作成**を押して、入力欄の文章を直してから`.srt`ファイルをダウンロードします。音声認識（Whisper）はブラウザ内で動きます。モデルがダウンロードされるだけで、録音はアップロードされません。下書きには、やはり人の目による確認が必要です。

## SRTファイルの中身

SRTファイルはプレーンテキストです。各字幕（「キュー」）は、番号、時間の範囲、1行以上の文章、そして空行で構成されます。

```text
1
00:00:01,000 --> 00:00:03,500
こんにちは、ようこそ。

2
00:00:03,600 --> 00:00:06,000
今日は字幕を作ります。
```

時間は時、分、秒のあとに**カンマ**とミリ秒が続きます。[YouTubeのヘルプページ](https://support.google.com/youtube/answer/2734698)はSubRip（.srt）を基本形式の一つに挙げ、ファイルはプレーンUTF-8でなければならず、スタイル用のマークアップは認識されないと説明しています。WebVTTは近い仲間ですが、`WEBVTT`という行で始まり、[ミリ秒の前にピリオド](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format)を使います。そのため、`.vtt`を`.srt`に改名しても変換にはなりません。

## 最初の下書きを作る

当サイトの無料ツールのうち2つがSRTを出力できます。次に何をしたいかで選んでください。

| | [音声文字起こし](/ja/apps/speech-to-text/) | [字幕スタジオ](/ja/apps/subtitle-studio/) |
| --- | --- | --- |
| 入力 | 音声ファイル、動画ファイル、マイク | 音声・動画ファイル、または既存の.srt、.vtt、.ass |
| タイミングの元 | Whisperの区間タイムスタンプ | Whisperの単語タイムスタンプをキューにまとめる |
| モデル | tiny（約44 MB）、base（約80 MB） | tiny（約41 MB）、base（約77 MB） |
| ダウンロード形式 | .txt、.srt、.vtt | SRT、WebVTT、ASS |
| 行の長さの調整 | なし | 32、37、42文字またはオフ、1行か2行 |
| 向いている用途 | 手早く字幕ファイルも欲しい文字起こし | 手直しする予定の字幕 |

字幕スタジオでの手順は次のとおりです。

1. 自動字幕の欄までスクロールしてファイルを追加します。
2. モデルを選びます。端末が対応できるならまずbaseを、遅すぎる場合はtinyを試します。
3. 話されている言語が分かるなら、自動判定ではなく言語を選びます。
4. **字幕を作成**を押して待ちます。初回はモデルがダウンロードされます。
5. キューが入力欄に表示されます。下の出力欄は編集に追従します。
6. **ダウンロード**を押します。

音声文字起こしには落とし穴があります。`.srt`と`.vtt`のボタンは、文字起こし欄では**なく**、認識された区間からファイルを作ります。その欄で直した単語は、コピーしたテキストと`.txt`ファイルには反映されますが、字幕ファイルには反映されません。字幕を直すには、SRTをダウンロードし、字幕スタジオで開いて編集してください。

## 単語を直す

[Whisperのモデルカード](https://github.com/openai/whisper/blob/main/model-card.md)は、実際には話されていない文章を書くことや、繰り返しが起きることがあり、一部の言語、アクセント、方言では精度が下がると警告しています。ですから、動画を再生しながら読み合わせてください。特に次の点を確認します。

- 人名、製品名、専門用語
- 数字、価格、日付、否定表現（「できる」と「できない」）
- 無音や音楽の部分に現れる文
- 同じ言い回しの何度もの繰り返し

句読点の手直しをチャットボットに手伝ってもらう場合は、数字と時間の範囲を変えないように指示し、その後で下のチェッカーを実行します。確認していないサービスに非公開の録音を貼らないでください。

## 行の長さと読む速さを直す

Netflixは自社作品向けの納品ルールを公開しています。あなたのチャンネルの法律ではありませんが、目安として役立ちます。[一般要件](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)では最大2行、1つのキューの表示は6分の5秒から7秒までです。[英語版スタイルガイド](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide)では1行42文字、大人向け番組は毎秒20文字までとしています。

字幕スタジオの初期設定は42文字、2行です。収まらないキューは複数のキューに分けられ、単語のタイミングがない場合は文字数に比例して時間が配分されます。新しい区切り位置は耳で確認してください。速すぎて読めないキューは、このツールでは直りません。文を短くするか、表示時間を延ばします。

## タイミングを直す

| 症状 | 考えられる原因 | 直し方 |
| --- | --- | --- |
| すべての行が同じだけ遅い | 一定のずれ（例：新しいイントロを削除した） | **ずらす**に負の数 |
| すべての行が同じだけ早い | 冒頭に何か追加された | **ずらす**に正の数 |
| 最初は合っていて、後ほど悪化 | フレームレートや再生速度の違い | 全時刻を1つの係数で伸縮 |
| カット後の一部がずれる | 動画が編集された | カット以降を打ち直すか、再度文字起こし |
| 2つのキューが同時に表示 | 時間の重なり | 次が始まる前に前を終わらせる |
| 文字化け | 文字コードの誤り | UTF-8で保存 |

**ずらす**の単位は秒です。プラスは字幕を遅く、マイナスは早く表示し、時刻はゼロより小さくなりません。

フレームレートのメニューは、すべての時刻に固定の比率を掛けます。「23.976 → 25」と書かれた項目は約1.0427を掛けるので、時刻は後ろにずれます。「25 → 23.976」は約0.959を掛けます。ラベルだけを信じないでください。選んだあと、動画の**終わり**近くの行を試します。ずれが倍になったら、逆の項目を使います。

## Pythonでファイルを確認する

上のツールは重なりや読む速さを知らせません。次のスクリプトは標準ライブラリだけを使い、ネットワーク不要で、時刻をずらしたり伸縮したりもできます。

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

`srtcheck.py`として保存し、`python3 srtcheck.py`を実行します。このブロックを実行したところ、次のように出力されました。

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

自分のファイルで使うには、`SAMPLE`を`open("video.srt", encoding="utf-8-sig").read()`に置き換え、`assert`の行を削除し（これらはサンプル用の確認です）、`open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`で新しいファイルに結果を保存します。`encoding`がないと、一部の環境（多くはWindows）はアクセント付きの文字で失敗したり、誤った文字コードで保存したりします。元のファイルは残してください。

パーサーはわざと厳格にしています。空行の欠落や、カンマの代わりにドットがあると停止します。寛容な読み込みはそうしたキューを黙って飛ばすことがあるため、ここでは大きなエラーのほうが役立ちます。報告のキュー番号はファイルの先頭から数えたものです。

## YouTubeにアップロードする

YouTube Studioでの[公式の手順](https://support.google.com/youtube/answer/2734796)は次のとおりです。**字幕**（Subtitles）を開き、動画を選び、言語を追加し、**追加**（Add）を押し、**ファイルをアップロード**（Upload file）を選び、**タイムコードあり**（With timing）を選んで**続行**（Continue）を押し、ファイルを選択して保存します。そのあと、字幕を表示して動画を見てください。

動画そのものも編集するなら、無料のAI動画ツール、[YouTuber向けAI活用](@guide:ai-for-youtube-creators)、[無料AIツール活用チェックリスト](@guide:free-workflow)を参照してください。通話の録音には、要約の面を[AI議事録](@guide:ai-meeting-notes)で扱っており、モデルが文章をどう区切るかは[AIのトークン](@guide:tokens)で説明しています。

## 深掘り

**タイムスタンプの仕組み。** どちらのツールもブラウザ内で音声を16 kHzにデコードし、重なりのある30秒単位で文字起こしします。音声文字起こしはWhisperに区間タイムスタンプを求めます。字幕スタジオは単語タイムスタンプを求め、間（ポーズ）、文末の句読点の後、最大表示時間を超えた時点、または文章が収まらなくなった時点で新しいキューを始めます。これらはモデルの推定なので、キューが声より少し早くまたは遅く始まることがあります。

**単語のタイミングはSRTに残りません。** SRTが保存するのはキューの範囲だけです。自動字幕の後、スタジオは入力欄のSRTテキストをもとに作業するため、そこから作ったカラオケASSは単語ごとに確認してください。

**ステレオファイル。** ツールは最初の2チャンネルを平均します。ある話者の声が非常に小さいチャンネルにある場合は、文字起こしの前に音声のミックスを直してください。

**モデルの選択。** [Whisperのリポジトリ](https://github.com/openai/whisper)にはtinyやbaseより大きいモデルが載っており、言語によって性能が大きく異なるとしています。ブラウザのツールで使えるのは小さい2つだけです。下書きの出来が悪い場合は、導入の手間とメモリはかかりますが、より大きなモデルをローカルで動かす選択肢があります。

**チェッカーの限界。** 単語が正しいか、キューが声と合っているかは判定できません。文字数はPythonのコードポイントで数えるため、分解されたアクセント付き文字は先に正規化（NFC）してください。

→ [プロンプト添削：弱い1本を1行ずつ直す](@guide:prompts) · [無料AIツールおすすめの選び方](@guide:best-free-ai-tools) · [AI議事録](@guide:ai-meeting-notes)

## よくある質問（FAQ）

### 動画をアップロードせずに字幕を作れますか？

はい。どちらのツールも録音は端末上で処理されます。ダウンロードされるのはモデルと実行用のファイルだけです。

### 字幕は映像に焼き込まれますか？

いいえ。別ファイルとして受け取ります。字幕スタジオは動画への焼き込みができません。必要なら動画編集ソフトにファイルを読み込んでください。

### SRTとVTTのどちらがよいですか？

出力先が求める形式を使ってください。YouTubeは両方を受け付けます。HTMLの`track`要素を使うウェブページはWebVTTを使います。

### 字幕の翻訳はできますか？

これらのツールは話された言語を文字起こしするもので、翻訳ではなく文字起こしに設定されています。文章は別に翻訳し、時刻はそのままにして、その言語が分かる人に読んでもらってください。

### どのくらい時間がかかりますか？

録音の長さ、モデル、端末によります。数値は示しません。まず1分のクリップで試してください。
