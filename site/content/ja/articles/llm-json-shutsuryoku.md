---
id: structured-output
title: LLMから確実にJSONを受け取る方法
description: スキーマで制約した構造化出力を使い、コード側で検証する方法。再試行付きで実行できるPythonの検証コードと、対処すべき失敗パターンを解説します。
order: 204
category: prompting
tags: 構造化出力|JSON|プロンプト
tagkeys: structured-output|json|prompting
flow: スキーマを定義>構造化出力を使う>停止理由を確認>コードで検証>エラーを添えて再試行
glance: 最善の方法=APIが強制するスキーマ|それでも必要=自分のコードでの確認|注意=拒否と途中切れ
anchors: LLM 構造化出力|LLMからJSONを取得|JSONスキーマ LLM|AIにJSONを返させる
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: 中級
value: Pythonが標準では受け入れてしまう入力を拒否する、テスト済みの標準ライブラリ製の検証コードと再試行ループ、そして症状から対処を引ける表。
format: troubleshooting
opening: answer-first
date: 2027-01-07
publish_at: 2027-01-07T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

LLMから確実にJSONを受け取るには、3つのことを行います。第一に、「JSONで返して」という一文だけに頼らず、JSON Schemaを使うプロバイダーの**構造化出力**機能を使います。第二に、返答がなぜ止まったのかを確認します。第三に、**自分のコードで結果を検証**し、正確なエラー内容を送り返して回数を限って再試行します。スキーマは回答の形を固定します。値が正しいことは証明しません。

## 「JSONで返してください」が壊れる理由

プロンプトはお願いであって、制約ではありません。返答はチャット画面では問題なく見えても、パーサーを落とすことがあります。典型的な症状と対処は次のとおりです。

| 症状 | 考えられる原因 | 対処 |
| --- | --- | --- |
| JSONの前に文章がある | モデルが会話調になっている | 構造化出力を使う。使えなければ拒否して再試行 |
| JSONがコードブロックで囲まれる | チャットの書式の癖 | 外側の囲みを1つだけ外す。それ以上はしない |
| 途中で終わる | 出力トークンの上限 | 停止理由を確認し、上限を上げる |
| 数値が文字列で届く | 型を指定していない | スキーマに型を書き、確認する |
| 勝手に作られたカテゴリ | 自由記述の項目 | `enum`を使う |
| 形は正しいが値が違う | モデルの推測 | 業務ルールの確認と人による確認 |

最初の数行は形式の問題です。最後の行は[ハルシネーション](@guide:hallucination)の問題で、どんなパーサーでも解決できません。

## 制御の3段階

**レベル1：プロンプトのみ。** 項目を説明し、例を1つ示し、オブジェクトだけを返すよう伝えます。チャットアプリを含めどこでも使えますが、何も保証されません。[分かりやすいプロンプトの書き方](@guide:prompts)が役立ち、指示文の下書きには[Prompt Builder](/ja/apps/prompt-builder/)が使えます。

**レベル2：JSONモード。** 一部のAPIには、スキーマは強制せずに、正しい形式のJSONを出力するモードがあります。[OpenAIのガイド](https://developers.openai.com/api/docs/guides/structured-outputs)はこの違いを明確にしています。JSONモードもStructured Outputsも正しいJSONを返しますが、スキーマに従うのは後者だけで、可能な限りStructured Outputsを使うよう勧めています。

**レベル3：スキーマで制約した出力。** リクエストと一緒にJSON Schemaを送ります。まず選ぶべき標準の方法です。

## 各プロバイダーでの呼び方

以下の名称は2026-12-05に公式ページで確認したものです。変わるので、コピーする前にページを開いてください。

| プロバイダー | スキーマの指定場所 | 知っておきたい点 |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`、type は `json_schema` | オブジェクトには`additionalProperties: false`が必要。生のスキーマでは数値や文字列長の制限は非対応 |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`、type は `json_schema`、`strict: true` | 拒否と不完全な返答は別途処理が必要 |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `mime_type: application/json` と `schema` を持つ `response_format` | JSON Schemaの一部のみ対応。強制されないキーワードもある |

いずれもJSON Schemaの**一部**に対応しており、対応範囲はそれぞれ異なります。Claude APIでは、SDKのヘルパーが非対応の制約を送信内容から取り除き、元の制約での検証も行えます。生のスキーマで非対応の機能を使うと400エラーになります。

モデルに回答させるのではなく関数を呼び出させたい場合は、ツール呼び出し（tool calling）を使います。[AIエージェント](@guide:agents)や[MCP](@guide:mcp)の構成ではこれが普通です。

## モデルが埋められるスキーマを設計する

- 項目名は意味が分かるものにする。`d1`ではなく`delivery_date`。
- 選択肢が決まっているものは`enum`を使う。モデルが嘘をつかずに済むよう、`other`や`unknown`の値を加える。
- 入力にないかもしれない情報は`null`を許可する。
- 入れ子は浅くする。Geminiのページは、非常に大きい、または深く入れ子になったスキーマは拒否される場合があると注意しています。
- あいまいな項目には`description`を書く。

作業のルールはシステムプロンプトに、形はスキーマに書きます。同じ項目の説明を2か所で別々に管理しないでください。

## 検証して再試行する（実行可能）

このスクリプトに必要なのはPython 3.9以降だけです。ネットワークもキーも使いません。偽のモデルが固定の返答を3つ返します。1つは余計な前置き付き、1つは型の誤り、1つはコードブロックで囲まれているが正しいものです。

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

`check_json.py`として保存し、`python3 check_json.py`を実行します。2026-12-05に私たちが実行した出力は次のとおりです。

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

これはモデルではなく、検証コードとループをテストするものです。実際に使うには、lambdaをプロバイダーを呼び出して`(text, stop_reason)`を返す関数に置き換えます。理由の文字列`refusal`と`max_tokens`はClaudeが使うものです。他社の値はこれに対応付けてください。

返答が途中で切れた場合、同じ上限で再試行してもおそらくまた失敗します。`ask`関数の中で出力上限を上げてください。上限の数え方は[トークンとは何か](@guide:tokens)をご覧ください。

## スキーマがあっても残る落とし穴

**拒否と打ち切り。** [Anthropicのページ](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)によると、拒否の場合はステータス200と`stop_reason: "refusal"`が返り、本文はスキーマに合わない可能性があります。`max_tokens`で止まると不完全になることがあります。OpenAIは`refusal`フィールドと`incomplete`ステータスを説明しています。

**enumの大文字・小文字。** 同じClaudeのページには、`enum`と`const`の文字列の大文字・小文字は保証されないとあります。その場合は区別せずに比較してから、正式な値に対応付けてください。上のサンプルは意図的に厳格にしています。

**Pythonは寛容。** [jsonモジュールのドキュメント](https://docs.python.org/3/library/json.html)によると、`json.loads`は`NaN`や`Infinity`を受け入れ、重複したキーは最後の値だけを残します。スクリプトの2つのフックは両方を拒否します。`1e999`のような巨大な数値リテラルは無限大として解析され、400桁の整数は受け付けられるものの浮動小数点数に変換するには大きすぎます。そのため`price`に上限を設けています（値は自分で決めてください）。

**Pythonでは`True`は整数。** `isinstance(True, int)`は真になるため、スクリプトは`type(...) is int`を使っています。

**信頼できない入力。** メールから抽出した正しい形式のJSONにも、攻撃者が仕込んだ値が入っているかもしれません。自動で処理する前に[プロンプトインジェクション対策](@guide:prompt-injection)を読んでください。

## この方法が向かない場合

人が回答を読むなら、普通の文章の方がたいてい適しています。出力が長い文章の場合、全体を1つのJSON文字列に入れるとエスケープの失敗の危険が増え、得るものはほとんどありません。また、ルールや正規表現で項目を正確に抽出できるなら、そもそもモデルは不要かもしれません。

## さらに詳しく

制約付きデコード（constrained decoding）は、出力がスキーマから作られた文法に合うように、モデルが生成できるトークンを制限します。Anthropicは、あらかじめ考慮すべき影響を文書化しています。スキーマの初回使用時にはコンパイルによる遅延が加わり、コンパイル済みの文法は最後の使用から24時間キャッシュされ、複雑なスキーマは400エラーで拒否されることがあります。省略可能な項目やユニオン型は複雑さを増します。

順序も関係することがあります。Claude APIでは、必須のプロパティが先に、省略可能なものが後に出力されます。パーサーがキーの順序に依存しないようにしてください。

JSONスキーマ自体はメッセージとは別にキャッシュされる場合があるため、プロパティ名やenumの値に個人情報や秘密情報を入れないでください。

最後に、自分のデータで測定します。実際の入力と期待される出力をまとめたファイルを用意し、プロンプト、スキーマ、モデルを変更するたびに実行して、2つの数を別々に数えます。検証で失敗した返答と、検証は通ったが内容が誤っている返答です。

## よくある質問（FAQ）

### 構造化出力なら正しい回答が保証されますか？

いいえ。制約されるのは形です。Geminiのドキュメントも、アプリケーション側で必ず値を検証するよう勧めています。

### APIを使わず、チャットアプリからJSONを得られますか？

項目の一覧と例を示して頼むことはできます。結果は未検証として扱い、使う前にパーサーに通してください。

### 壊れたJSONはコードで自動修復すべきですか？

慎重にしてください。外側のコードブロックを1つ外すのは低リスクです。足りない括弧を推測で補うと、途中で切れた回答が、完全に見える誤ったデータになることがあります。代わりに再試行してください。

### 再試行は何回まで許すべきですか？

小さな固定の回数にします。サンプルでは3回です。失敗が続く場合は入力を記録して人に回してください。スキーマかプロンプトに手直しが必要な可能性があります。
