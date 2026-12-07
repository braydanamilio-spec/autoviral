---
id: ai-regex
title: AIで正規表現を書き、使う前に必ずテストする
seo_title: AIで正規表現を作り、使う前にテストする方法
description: AIへの正しい正規表現の頼み方と、標準ライブラリだけのPythonハーネスによるテスト。一致と不一致の例、隠れた落とし穴、遅いパターンのタイムアウトを扱います。
order: 224
category: prompting
tags: 正規表現|AIコーディング|AI品質
tagkeys: regex|ai-coding|ai-testing
flow: 形式を説明する>例を並べる>パターンを頼む>テストを実行>最悪ケースを計測
glance: 頼み方=一致する例としない例|確認方法=re.fullmatch|注意点=遅いバックトラック
anchors: AI 正規表現 作成|正規表現 生成AI|正規表現 テスト|プロンプトから正規表現
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: 初心者
value: もっともらしい正規表現が、除外すべき2つの入力を受け入れてしまう様子を示す実行可能な標準ライブラリのハーネスと、暴走するパターンを捕まえるタイムアウトテスト。
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

この1行は、`ORD-2026-0042`のような注文コードに使える正しいパターンに見えます。しかしPythonの`re.match`で使うと、後ろに改行が付いたコードや、アラビア・インド数字で入力されたコードも受け入れてしまいます。つまり、**AIで正規表現を書くには**どうするかへの短い答えはこうです。正確な形式と、一致すべき例・一致してはいけない例をAIに渡し、使う言語向けのパターンを頼み、パターンが本物のデータに触れる前にその例をテストとして実行します。さらに、ほぼ一致する長い入力で時間も計ります。

このガイドでは、そのテストをPythonファイル1つにまとめます。標準ライブラリだけを使い、ネットワークは不要です。

## AIが作った正規表現にテストが必要な理由

正規表現は密度の高い記法です。1文字で受け入れる範囲が変わり、間違ったパターンはたいていエラーを出しません。悪いデータを通すか、良いデータを落とすだけです。AIアシスタントは、読んだ感じは自然なのにあなたのルールを外したパターンを作ることがあります。[自信を持って誤った事実を述べる](@guide:hallucination)のと同じです。伝えていないルールは知りようがありません。

よい点は、正規表現がもっとも検証しやすいものの一つだということです。どの入力にも答えは「はい」か「いいえ」です。パターンに付いてくる説明を信じる必要はありません。必要なのはテストケースです。

## ステップ1：プロンプトの前にルールを書く

少し時間を取って、形式を普通の文で書き出します。注文コードの場合は次のとおりです。

- 大文字の`ORD`で始まる。
- 続いてハイフン、数字4桁、ハイフン、数字4桁。
- 数字は0から9のみ。
- 前後には、空白や改行を含め、何も付いてはいけない。

次に、両側の例を並べます。重要なのは不一致の例です。何でも受け入れるパターンは、一致すべき例をすべて通過してしまうからです。

| 入力 | 一致すべきか | 確かめるルール |
| --- | --- | --- |
| `ORD-2026-0042` | はい | 通常のケース |
| 空の文字列 | いいえ | 何も入力されていない |
| `ORD-2026-42` | いいえ | 桁が少ない |
| `ORD-2026-00421` | いいえ | 桁が多い |
| `ord-2026-0042` | いいえ | 小文字 |
| `ORD-2026-0042`の後に空白 | いいえ | 末尾の余分な文字 |
| `ORD-2026-0042`の後に改行 | いいえ | 末尾の改行 |
| アラビア・インド数字 | いいえ | 「数字」が0-9より広い |

## ステップ2：AIに頼む

正規表現には方言があるので、パターンを実行する言語やツールを伝えます。JavaScript向けに書かれたパターンは、Python、データベース、テキストエディタでは違う動きをすることがあります。

```text
re.fullmatchで使う、Python 3用の正規表現を書いてください。
形式：ORD、ハイフン、4桁の数字、ハイフン、4桁の数字。数字はASCIIの0-9のみ。
一致すべき：ORD-2026-0042、ORD-1999-0000
一致してはいけない：ORD-2026-42、ord-2026-0042、"ORD-2026-0042 "（末尾に空白）
入れ子の繰り返しは避けてください。各部分を1行で説明してください。
その後、あなたのパターンを破るかもしれない入力をさらに5つ挙げてください。
```

[Anthropicのプロンプトガイド](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)は、例を出力を導く最も確実な方法の一つとして説明し、テスト基準に照らして回答を確認するようモデルに頼むことを勧めています。それは役立ちますが、モデルの自己確認はテストではありません。プロンプトの最後の行は、追加のケースのアイデアを得るためのものにすぎません。それぞれの期待値は自分で決めてください。依頼の組み立て方は[よいプロンプトの書き方](@guide:prompts)を参照するか、[プロンプトビルダー](/ja/apps/prompt-builder/)で下書きを作ってください。

本物の顧客レコードを例として貼り付けないでください。[安全なAI利用チェックリスト](@res:safety)が個人情報全般について勧めるように、同じ形の架空の値を作ります。

## ステップ3：テストを実行する

下のファイルの`DRAFT`は、**もっともらしい最初の回答を示すために手で書かれた**パターンです。どのモデルが生成したものでもなく、特定の製品について何かを示すものではありません。アシスタントが返したものに置き換えてください。`regex_test.py`として保存し、`python3 regex_test.py`を実行します。

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

次のように表示されます。

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

危険なパターンはタイムアウトで止められるため、実行には約2秒かかります。

## ステップ4：2つの失敗を読み解く

**改行：** [Pythonのドキュメント](https://docs.python.org/3/library/re.html)によると、`$`は文字列の末尾、または末尾の改行の直前に一致します。そのため`re.match`で使う`^...$`は、改行の付いたコードを受け入れます。`re.fullmatch`は文字列全体の一致を求めるもので、検証処理に必要なのはこちらです。

**数字：** 同じドキュメントによると、テキストのパターンでは`\d`は0から9だけでなく、Unicodeのあらゆる10進数字に一致します。後続のシステムが普通の数字を期待するなら、`[0-9]`と書くか、`re.ASCII`フラグを指定してください。

通常のケースだけを試していると、どちらの失敗も見えません。ケースの一覧がパターンではなくルールから書かれているからこそ、両方が現れます。

Unicodeの数字を本当に受け入れたいなら、ケース一覧の期待値を変えてください。テストはあなたの判断を記録するもので、代わりに判断するものではありません。

## ステップ5：最悪ケースの時間を計る

正しくても危険なパターンがあります。多くの正規表現エンジンはバックトラックで動きます。一致に失敗すると、テキストの別の分け方を試します。[OWASPのReDoSのページ](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS)は、ある種のパターンでは経路の数が入力の長さに対して指数関数的に増えると説明しています。警告のサインは、`(a+)+$`のように、中に別の繰り返しや重なり合う選択肢を含む、繰り返されるグループです。

`(\w+\s?)+`はこの形です。空白が省略できるため、英字の並びはグループの繰り返しの間で膨大な通りに分割できます。40文字の後に`!`を付けた入力では、許した2秒以内に照合が終わりませんでした。書き直した`\w+(?:\s\w+)*`は、新しい単語の前に必ず区切りを要求するので、あいまいさがなくなります。

2つのパターンは同一ではありません。危険なほうは末尾の空白を受け入れ、安全なほうは受け入れません。速度のためにパターンを置き換えたら、一致と不一致のケースを再実行して、ほかに何が変わったか確認してください。

タイムアウトのテストは、試した入力についての証拠であって、証明ではありません。パターンが繰り返す文字クラスごとに長い並びを試し、それぞれを失敗を強いる文字で終わらせてください。

## 新しい推測ではなく、修正を頼む

ケースが失敗したら、パターン、失敗した入力、起きたこと、期待したことを返送します。

```text
パターン：^ORD-\d{4}-\d{4}$  re.matchで使用
入力："ORD-2026-0042\n"  結果：一致  期待：不一致
これだけを直して、どの部分が原因かを説明してください。
```

修正後は、**すべての**ケースを再実行します。ある入力向けの修正が、別の入力を壊すことがあります。これは[プロンプトを変える前にテストする](@guide:llm-eval)のと同じ習慣で、採点が厳密な分、より低コストです。

ケースはコードのそばに置いてください。後で誰かがパターンを編集しても、以前のルールは引き続き確認されます。プロジェクト内でコーディングアシスタントを使うなら、[Claude Code初心者ガイド](@guide:claude-code)が、こうしたファイルを実行させる方法を示しています。ケースへの変更は、パターンへの変更と同じくらい注意して読んでください。

## 正規表現が不向きな場合

HTML、JSON、引用符つき項目のあるCSVのように、入力に入れ子構造や公開された文法があるなら、パーサーやライブラリを使ってください。日付の場合、パターンは形を確認できても、2月30日が存在しないことは分かりません。`datetime`で値を解析してください。メールアドレスは、非常に長いパターンより、ゆるい形式チェックと確認メールのほうが多くのことを教えてくれます。

## 深掘り

**エスケープ：** Pythonのパターンはraw文字列`r"..."`で書くと、バックスラッシュがそのまま正規表現エンジンに届きます。ユーザーのテキストからパターンを組み立てる場合は、そのテキストを`re.escape`に通してください。

**長さの制限：** 照合の前に入力の長さを確認します。遅いパターンがどこまで悪化するかを抑える安価な制限です。ただし40文字のケースが示すように、指数関数的なパターンは短い入力でも停滞することがあります。

**ランダム入力：** 手で選んだケースに加え、形式で使う文字から多数の文字列を生成し、正規表現の結果を`split`と`isdigit`で書いた素朴な別のチェックと比べます。`isdigit`はASCII以外の数字も受け入れるので、`isascii`も確認してください。

**他のエンジン：** このハーネスが確かめるのはPythonの動作だけです。パターンをブラウザやデータベースで実行するなら、同じケースをそちらでも実行してください。

## まとめ

- AIのパターンを読む前に、ルールと不一致のケースを書く。
- `re.fullmatch`で検証し、ASCII数字を意味するなら`[0-9]`を使う。
- 入れ子や重なり合う繰り返しがあれば、タイムアウトテストを実行する理由と考える。
- どんなに小さな変更でも、すべてのケースを再実行する。
- テストファイルは、パターンを使うコードのそばに置く。

## よくある質問（FAQ）

### AIが分かりやすく説明した正規表現は信用できますか？

説明だけでは信用できません。分かりやすい説明は、エンジンの動作ではなく、作者の意図を述べているだけかもしれません。ケースを実行してください。

### テストケースはいくつあれば十分ですか？

決まった数はありません。各ルールを、そのルールだけを破る入力で少なくとも1つ確かめ、さらに空の入力、両端の余分な文字、長いほぼ一致の入力を加えてください。

### データをプロンプトに貼り付けても安全ですか？

同じ形の架空の値を使ってください。本物を共有する前にサービスのデータ規約を読み、このサイトのAIの使い方は[AIコンテンツのページ](@page:ai)をご覧ください。

### Pythonを使わない場合は？

方法は同じです。期待する結果を付けた入力の一覧を、パターンを使うエンジンで実行します。

次の一歩：自分の仕事にある形式を1つ選んで練習しましょう。除外される各ケースがどのルールを守っているかを言えれば完了です。
