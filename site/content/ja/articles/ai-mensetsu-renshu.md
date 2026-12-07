---
id: ai-interview-practice
title: AIで就職面接を練習する｜ミニプロジェクト
seo_title: AIで就職面接を練習するミニプロジェクト
description: AIで面接をリハーサルします。エピソード集を作り、1問ずつの模擬面接を行い、小さなオフラインのPythonスクリプトで回答を点検します。
order: 233
category: workflows
tags: 模擬面接|AI面接練習|就職活動
tagkeys: interview-practice|mock-interview|job-search
flow: 求人票を読む>本当のエピソードを書く>模擬面接をする>回答を点検>声に出して繰り返す
glance: 所要時間=一晩ほど|必要なもの=求人票と本当のエピソード4つ|リスク=丸暗記や作り話の回答
anchors: AIで面接練習|AI模擬面接|面接練習のプロンプト|STAR法の練習
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: 初心者
value: 写して使える模擬面接官プロンプトと、STARの欠けた要素、英語の"we"に偏った回答、裏づけられない数字を指摘する実行可能なオフライン点検ツール。
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

数日後に面接があるのに、練習の相手をしてくれる人がおらず、話す順番がばらばらになりそうで不安だ。そんなときは、次のように**AIで就職面接を練習**できます。求人票を渡し、面接官になって質問を1つずつ出すよう頼み、声に出して答え、そのあとで初めてフィードバックを求めます。使うのは本当のエピソードだけにしてください。AIは練習相手であり、採用されるかどうかを判断する審査員ではありません。

このミニプロジェクトは一晩ほどでできます。終わるころには、小さなエピソード集、模擬面接の記録1件、書いた回答を点検するスクリプトが手元に残ります。

## 作るもの

| 部品 | 内容 | 完了の目安 |
| --- | --- | --- |
| 質問リスト | 求人票から引き出した質問 | それぞれが応募要件に結びつく |
| エピソード集 | 自分の経験からの本当の例4つ | それぞれに短い要素が4つある |
| 模擬面接 | 1問ずつ尋ねるチャット | 5問に声で答えた |
| 点検ツール | オフラインのPythonスクリプト | すべての指摘を直したか説明できる |

履歴書や職務経歴書は別の作業です。まだ手直しが必要なら、先に[正直なAI履歴書編集](@guide:ai-resume-builder)ガイドで仕上げてください。ここでは、すでに事実であることを話す練習だけをします。

## ステップ1：求人票を質問に変える

求人票を、次の依頼とともに新しいチャットに貼り付けます。

```text
次は求人票です。最もはっきり求められている5つのスキルを挙げてください。
それぞれについて求人票の文言を引用し、そのスキルを確かめる
面接の質問を1つ示してください。要件を作り出さないでください。
```

引用は自分で求人票と照らし合わせてください。モデルは、よくありそうでも実際には書かれていない要件を足すことがあります。これは[AIのハルシネーション](@guide:hallucination)の一種です。基本的な質問も加えます。なぜこの職種なのか、なぜ退職するのか（または離職期間があるのか）、そして相手に何を尋ねたいか。

## ステップ2：チャットの前にエピソード集を書く

多くの面接の質問は具体例を求めます。よく使われる構成がSTARです。[National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method)は次のように説明しています。

- **状況（Situation）：** 直面した背景。
- **課題（Task）：** 自分が責任を負っていたこと。
- **行動（Action）：** 実際に取った具体的な手順。
- **結果（Result）：** 何が起き、何を学んだか。

同じページは、例を仕事内容に合わせること、仕事、家庭、ボランティアの経験を使うことを勧めています。[MITのキャリア部門](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews)は、応用の利くエピソードを3つから5つ用意することを勧めています。また、回答の大部分（目安として約60%）を自分の行動に充て、自分が担った部分は「私」を主語にすることも勧めています。

エピソードは台本ではなく、短いメモ4つとして書きます。有給の仕事の経験がなければ、授業のプロジェクト、サークル、家族の中での役割を使ってください。結果に数字がない場合は、何が変わったかを言葉で述べます。数字を作ってはいけません。

## ステップ3：模擬面接を行う

次の文を新しいチャットに貼り、求人票と自分のメモを加えます。

```text
下の求人票の面接官として振る舞ってください。
ルール：
1. 質問は1つだけして、そこで止まり、私の回答を待つ。
2. 回答の後、弱い点を掘り下げる追加質問を1つする。
3. 私がFEEDBACKと入力するまで、褒めたり、書き直したり、採点したりしない。
4. 私の経歴に事実を付け加えない。
5. 5問の後にフィードバックする。私の言葉を引用し、
   分かりにくかった点を挙げ、何が欠けているかを尋ねる。
求人票：[貼り付け]
エピソードのメモ：[名前を消して貼り付け]
```

役割を与え、明確で具体的な指示を出すのは[Anthropicのプロンプトの助言](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)に沿ったやり方で、この考え方はほかのアシスタントにも通用します。どのチャット型アシスタントでも試せます。それでも一度に3問聞いてくる場合は、ルール1を繰り返してください。言い回しで挙動が変わる理由は[よいプロンプトの書き方](@guide:prompts)を参照してください。

タイマーを使って声に出して答え、そのあとで話した内容をおおよそ入力するか音声入力します。画面の整った回答を読み上げると、身につく力がずれてしまいます。お使いのツールに音声モードがあれば役立ちますが、そのプライバシー設定は別に確認してください。

## ステップ4：回答をオフラインで点検する

スクリプトには、エピソードに説得力があるかは分かりません。それでも、どこにも何も送らずに、機械的な抜けを見つけることはできます。次を`interview_check.py`として保存し、`python3 interview_check.py`を実行してください。サンプルのエピソードは**コードの動作を示すための作り話**です。ご自身のものに置き換えてください。なお、このスクリプトの`[a-z0-9']`というパターンと英語の"I"/"we"だけを数える判定は日本語では機能せず（語数がほぼゼロになります）、長さ、行動の薄さ、主語の指摘は日本語の回答には使えません。

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

出力は次のとおりです。

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

毎分130語という話す速さと2分の上限は、この練習のための仮定であり、基準ではありません。一度自分で測って変えてください。40%という線は、MITのガイドよりわざと緩くしてあるので、明らかに薄い行動の部分だけを指摘します。

## ステップ5：使えるフィードバックを求める

FEEDBACKと入力し、そのあとで具体性を求めます。

```text
私の回答それぞれについて、分かりにくかった文を1つ引用し、
質問のどの部分に答えていないかを述べ、答えると回答が
強くなる質問を1つしてください。
模範回答は書かないでください。
```

模範回答ではなく質問を求めることで、言葉は自分のものに保てます。それでもアシスタントが書き直した場合は、1行ずつ比べ、自分が与えていない主張をすべて削除してください。

口調や自信についての指摘は慎重に受け止めてください。テキストのチャットは、あなたの声を聞いていません。スマートフォンで自分を録音し、速さ、つなぎ言葉、尻すぼみになる語尾を一度聞き直してください。

## ステップ6：より難しい形で繰り返す

次の変更を加えて2回目を行います。

1. メモを見えないところに置く。
2. AIに質問の順番を混ぜてもらう。
3. 自分の失敗についての質問を1つ頼む。
4. 答えられない質問を1つ頼み、正直にそう言う練習をする。
5. 最後に、職務について自分の質問を2つする。

「分かりません」には、簡潔な型が使えます。分からないこと、それに近いことで知っていること、どう調べるかを述べます。

## プライバシーを守る

貼り付ける前に、住所、電話番号、各種ID番号、他人の名前を消してください。現在や以前の勤務先が機密とみなしそうなことは入れないでください。ChatGPTについては、[OpenAIのデータ管理ページ](https://help.openai.com/en/articles/7730893-data-controls-faq)に、新しいチャットを学習に使わないようにする設定と、一時チャットの機能が説明されています。ほかのツールは異なるので、それぞれ確認してください。残りは[プライバシー設定チェックリスト](@guide:ai-privacy-checklist)と[安全なAI利用チェックリスト](@res:safety)でカバーできます。

## 深掘り

**懐疑的な面接官を頼む：** 愛想のよいモデルは、あいまいな回答を受け入れることがあります。行動が不明瞭なときは必ず「具体的に何をしましたか」と尋ねるように指示してください。

**2回の練習を比べる：** 同じ5問を1日あけて使います。どの追加質問にまだつまずくかを書き留めます。

**面接で使う言語で練習する：** 第二言語で行う面接なら、その言語で答え、添削は途中ではなく一巡した後に頼みます。

**限界を知る：** AIはこの雇用主の採点基準を知りません。AIが述べる企業の公開情報は、古かったり間違っていたりすることがあります。企業自身のページで確認してください。友人、メンター、キャリアアドバイザーは、チャットでは気づけないことに気づけます。

## まとめ

- まず本当のエピソードを書き、そのあとAIに質問させる。
- 質問は1つずつ、声で答え、フィードバックは後で。
- 裏づけられない数字は消す。
- 回答が丸暗記に聞こえる前にやめる。

模擬面接でスキルの不足が見つかったら、[30日間の学習ロードマップ](@guide:ai-learning-roadmap)で計画してください。再利用できるプロンプトの型は[プロンプトテンプレートのチートシート](@res:prompts)にあります。

## よくある質問（FAQ）

### AIは面接に受かるかどうかを教えてくれますか

いいえ。ほかの応募者も、雇用主の決め方も知りません。分かりにくい回答を見つけるために使ってください。

### AIで練習するのは不正ですか

事前のリハーサルは準備です。本番の面接中に隠れて助けを使うのは別の話なので、雇用主のルールに従ってください。

### 最良の回答を暗記すべきですか

いいえ。National Careers Serviceは自然に話すことを勧め、MITは丸暗記の台本を避けるよう勧めています。文ではなく要点を覚えてください。

### 職務経験が少ない場合はどうすればよいですか

学業、ボランティア、家庭での本当の例を使い、どこでの経験かをはっきり述べてください。
