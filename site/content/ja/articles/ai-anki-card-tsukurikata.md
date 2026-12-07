---
id: ai-flashcards
title: AIで暗記カードと学習計画を作る方法
seo_title: AIで暗記カードと学習計画を作る
description: ノートを確認済みのAI暗記カードに変え、Anki用に書き出し、オフラインで動く短いPythonスクリプトで間隔を空けた学習計画を立てます。
order: 225
category: workflows
tags: 暗記カード|勉強|学生
tagkeys: flashcards|study|students
flow: ノートを選ぶ>引用付きでカードを依頼>1枚ずつ確認>取り込む>復習を予定に入れる
glance: 各カードに必要=ノートからの引用|形式=タブ区切りテキスト|計画=復習を分散して思い出す
anchors: AIで暗記カードを作る|AI 単語カード 作成|AIで学習計画|ノートからAnkiカード
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: 初心者
value: ノートに根拠のないAIカードを除外し、Anki用テキストファイルを書き出し、試験日前に復習の回を配置する実行可能なスクリプト。
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

大量のノートを、AIで信頼できる暗記カードに変えられるでしょうか。AIの出力を下書きとして扱えば、できます。**AIで暗記カードを作る**手短な方法は次のとおりです。自分のノートだけを渡し、1枚につき1つの事実と、それを裏付ける文をそのまま添えるよう頼みます。その文がノートにないカードはすべて除外し、残りは自分で読み、試験前の日々に復習を分散させます。AIは入力の手間を省いてくれます。覚えるのはやはり自分自身です。

このガイドで扱うのはカードと復習カレンダーだけです。学校で何が許されるか、どこでAIに考えさせてはいけないかについては、先に[学生向けAIツール](@guide:ai-tools-for-students)を読んでください。

## カード学習について研究が示すこと

暗記カードが役立つのは、答えを読み返すのではなく、思い出すことを求めるからです。[研究レビューをまとめたAmerican Educator誌の記事](https://www.aft.org/ae/fall2013/dunlosky)で、John Dunloskyは練習テストと分散学習（学習を時間的に分けること）を最も効果的な方法に数え、再読の効果は一貫しないと報告しています。[Ankiのマニュアル](https://docs.ankiweb.net/background.html)も同じ2つの考え方に基づいており、これをアクティブリコール（能動的想起）と間隔反復と呼んでいます。

この研究は人の学び方に関するものです。AIが書いたカードについての研究ではなく、成績を約束するものでもありません。

## ステップ1：小さな教材を選ぶ

講義1回分か、章の一節を選びます。短い教材は確認が楽で、時間がかかるのはその確認の作業です。自分のノートか、アップロードが許可されている資料を使ってください。氏名、学籍番号、他人の情報は取り除きます。詳しくは[AIの安全な使い方チェックリスト](@res:safety)にあります。サイトが個人データをどう扱うかはそのサイトのポリシーに書かれています。当サイトの場合は[プライバシーのページ](@page:privacy)です。

教材が長いPDFなら、[AIでの要約](@guide:ai-summarize-documents)がどの部分が重要かの判断に役立ちます。ただし、誤りが積み重ならないよう、カードは要約ではなく原文から作ってください。

## ステップ2：確認できるカードを頼む

```text
区切り線の間のノートから暗記カードを作ってください。それ以外は使わないでください。
ルール:
- 1枚につき事実は1つ。答えは15語以内。
- 3つ目の項目として、答えを裏付けるノートの文をそのまま引用してください。
- ノートに書かれていないことは飛ばしてください。空白を埋めないでください。
- 次の形式で1行ずつ出力: 質問 | 答え | 引用
ノート開始
（ここにノートを貼り付ける）
ノート終了
```

重要なのは引用です。「これは本当か」という問いが、「この文はノートにあるか、そしてそう言っているか」に変わります。前半はスクリプトで確認できます。後半は人の目での確認が必要です。

教材に基づくツールを使う方法もあります。[Googleのヘルプページ](https://support.google.com/gemininotebook/answer/16958963?hl=en)によると、Gemini Notebook（旧NotebookLM）はアップロードした資料から暗記カードを生成でき、難易度の設定やカードの削除ができ、CSVのダウンロードも用意されています。制限のある一部の資料ではダウンロードできないことがあります。[NotebookLMの使い方](@guide:notebooklm-guide)を参照してください。資料に基づかせれば[作り話](@guide:hallucination)のリスクは狭まりますが、確認作業がなくなるわけではありません。

## ステップ3：カードを確認し、書き出し、復習を計画する

次のコードを`cards.py`として保存し、`python3 cards.py`を実行します。標準ライブラリだけを使います。ノートと6枚の下書きカードは**手で書いたサンプルデータ**で、モデルが生成したものではありません。自分の回答は、質問、答え、引用の組（タプル）として`DRAFT`にコピーしてください。

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

出力は次のとおりです（質問と答えの間のタブは空白で表示しています）。

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

残るのは3枚です。カード4はノートに存在しない文を引用しています。カード5は質問が重複しています。カード6は1つの答えに詰め込みすぎです。

## スクリプトでは見つけられないこと

ノートを完璧に引用していても、間違ったカードはあり得ます。引用が答えを裏付けていないかもしれず、質問があいまいかもしれず、ノート自体に誤りがあるかもしれません。残ったカードを1枚ずつ読み、次の点を確認してください。

- 引用は本当にこの質問への答えになっていますか。
- 妥当な答えは1つだけですか。
- 1か月後、講義資料を開かずに質問の意味が分かりますか。
- 5項目の一覧ではなく、1つの事実になっていますか。
- 数式、日付、人名は教科書と一致していますか。

| 弱いカード | 問題 | 改善したカード |
| --- | --- | --- |
| 「トークンについて説明して」 | はっきりした答えがない | 「トークンとは何か」 |
| 「埋め込みは数値の並びですか」 | はい・いいえで当てられる | 「埋め込みは何でできているか」 |
| 「コンテキストウィンドウの性質をすべて挙げて」 | 事実が多すぎる | 性質ごとに1枚 |

## ステップ4：暗記カードアプリに取り込む

スクリプトの出力は、ヘッダー行が2つあるタブ区切りのテキストファイルです。ディスクに書き出すには、`to_anki(good)`の結果をUTF-8で保存します。たとえば`open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`です。

[Ankiマニュアルのテキスト取り込みの項](https://docs.ankiweb.net/importing/text-files.html)は、プレーンなUTF-8テキストファイルを使うよう述べ、Anki 2.1.54以降で使える`#separator`や`#html`などのヘッダー行を説明しています。また、Ankiは最初のフィールドで重複を検出し、既定では同じタイプの一致するノートを更新するとも書かれています。特にすでにデッキがある場合は、確定する前に取り込みオプションを確認してください。

紙でもかまいません。表に質問、裏に答えを書きます。

## ステップ5：学習計画を立てる

`plan`関数は、各トピックに4回分の復習を割り当てます。2回目以降は、直前の回から少なくとも1日後、次に3日後、次に7日後となり、1日の項目は最大3つです。**この間隔は例として選んだもので、研究結果ではありません。**自分の予定に合わせて変えてください。上の資料が支持しているのは、復習を分散させ、思い出す作業を含めるという点です。

試験が近すぎる場合、この関数は収まらないものを隠さず一覧にします。そのうえで、トピックを減らすか、回数を減らすか、1日の項目を増やすかを決めてください。日はトピック一覧の順に埋まるので、最も難しいトピックや配点の大きいトピックを先頭に置きます。

独自の間隔反復スケジューラーを持つアプリを使うなら、個々のカードのタイミングはアプリに任せます。カレンダーは新しい教材と過去問だけに使いましょう。

アシスタントに計画の下書きを頼むこともできます。ただし事実を伝え、後で計算を確認してください。

```text
試験日: <日付>。勉強できる日と分数: <一覧>。
トピックと自己評価（1〜5）: <一覧>。
各トピックを別々の日に繰り返し、思い出す作業から始める計画の下書きを作ってください。
収まらないものは列挙してください。追加の時間があると仮定しないでください。
```

## カードを上手に使う勉強の進め方

1. 質問を読み、裏返す前に答えを声に出すか書きます。
2. 正直に記録します。「分かったはず」は不正解に数えます。
3. 間違えたら、元のノートの引用された文の箇所を開きます。
4. 紛らわしかったカードは、言い回しを暗記せずに書き直します。
5. 最後に、カードを使わずに問題を1つ解くか、考えを1つ説明します。

カードが扱うのは小さな事実なので、最後の手順が大切です。論述、証明、問題解決は、それぞれの形式で練習する必要があります。

## 深掘り

**Unicodeと空白。** スクリプトは引用を比較する前にテキストを正規化し、大文字小文字と連続する空白を無視します。それでも句読点が変わった引用は除外されます。これは意図どおりです。判定を緩めるのではなく、そのカードを見直してください。

**先頭の`#`。** Ankiのマニュアルによると、`#`で始まる行はコメントとして扱われます。質問がこの文字で始まる場合は、書き出す前に言い換えてください。

**短い引用。** 1語だけの引用はテストを通りますが、ほとんど何も証明しません。よく見かけるなら、最小の長さを必須にしましょう。

**両方向。** 語彙の場合は、用語から定義と、定義から用語の両方が欲しいかもしれません。逆向きの組は確認後に追加し、逆向きの質問も答えが1つに定まることを確かめてください。

**出典の目印を残す。** 後で該当箇所を探せるよう、各カードに章やページを加えます。

**授業のルール。** 講義資料をオンラインサービスにアップロードすることを制限している授業もあります。アップロード前に確認してください。当サイト自身の表示方法は[AIコンテンツの開示](@page:ai)をご覧ください。

## まとめ

- AIにはノートだけを渡し、すべてのカードに裏付けの引用を求めます。
- 根拠のないカードはスクリプトで除外し、残りは自分で読みます。
- 1枚につき事実は1つ、答えは明確に1つにします。
- 復習は数日に分け、見る前に答えます。
- 復習の間隔はルールではなく、調整できる値と考えます。

## よくある質問（FAQ）

### AIが作った暗記カードは正確ですか

自動的に正確とは限りません。資料を誤って伝えたり、書かれていないことを加えたりすることがあります。引用チェックは出典の欠如を見つけ、あなたが読むことで誤りを見つけます。

### カードは何枚作ればよいですか

決まった数はありません。確認でき、実際に復習できる枚数にしてください。授業で必要のない細かな知識を問うカードは削除します。

### Ankiは必須ですか

いいえ。どの暗記カードアプリでも、スプレッドシートでも、紙でもかまいません。ここで作るテキストファイルは、Ankiの公開されている取り込み形式に従っています。

### 試験勉強全体の計画もAIに任せられますか

下書きは作れます。実際に使える時間と苦手分野を知っているのはあなたなので、編集し、模擬テストのたびに作り直してください。

次の一歩として、最新のノートから10文を選び、5枚のカードを作ってみましょう。印刷できるシートも欲しい場合は、[指導案・ワークシート作成ツール](/ja/apps/worksheet-maker/)で、確認済みの問題を文書に入力できます。
