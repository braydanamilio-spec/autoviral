---
id: function-calling
title: Function Calling（ツール利用）をPythonで解説
description: モデルは関数を実行しません。呼び出しを要求し、あなたのコードが実行して結果を返します。安全チェック付きで動くstdlibのツールループ。
order: 208
category: agents-tools
tags: Function Calling|ツール利用|AIエージェント
tagkeys: function-calling|tool-use|ai-agent
flow: ツールを説明する>モデルが呼び出しを要求>要求をチェック>コードを実行>結果を返す
glance: コードを実行するのは=あなたのアプリ|呼び出しと結果の対応=呼び出しID|必須=チェックとターン上限
anchors: Function Callingとは|LLM ツール利用|Function Callingの仕組み|AI 関数呼び出し
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: 中級者
value: 並列呼び出し、未知のツール、検索失敗、拒否された書き込み操作を扱うテスト済みのオフライン版ツールループと、3つのAPIのフィールド名の対応表。
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function Calling（ツール利用、tool use）は、言語モデルがあなたのプログラムに関数の実行を**要求**できる仕組みです。モデル自身が実行できるようになるわけではありません。あなたが関数を説明し、モデルは名前と引数を返し、実行するかどうかはあなたのコードが決め、モデルが回答を仕上げられるように結果を送り返します。

この違いは重要です。モデルは提案し、あなたのアプリが行動し、起きたことの責任はアプリが負います。

## 往復の流れをやさしく

顧客がサポートボットに、注文A100はどこかと尋ねたとします。モデルはあなたのデータベースを一度も見ていません。やり取りはこう進みます。

1. アプリが、質問と`get_order`ツールの説明を送る。
2. モデルは、要するに「`order_id`をA100にして`get_order`を呼んで」と返す。
3. あなたのコードが注文を調べる。
4. アプリが、それまでのメッセージと結果を含む新しいリクエストを送る。
5. モデルが回答を書くか、別のツールを求める。

手順2〜4は繰り返されることがあります。モデルが要求をやめるまで続くループは、多くの[AIエージェント](@guide:agents)の中核です。

これは[構造化されたJSON出力](@guide:structured-output)とは異なります。構造化出力は受け取る**回答**の形を整えるものです。Function Callingは、会話の途中での**行動の要求**です。

## ツール定義に含まれるもの

定義は3つの部分からなります。名前、説明、パラメータのスキーマです。Claude APIではこれらは`name`、`description`、`input_schema`で、[ドキュメント](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)は、詳しい説明がツールの性能を左右する圧倒的に重要な要素だとしています。

弱い説明は「注文を取得する」です。役立つ説明は、何を返すか、いつ使うか、いつ使わないか、各引数がどんな形かを述べます。たとえば次のとおりです。

```text
get_order: 注文ID（英字1文字と数字）で注文を1件調べる。
状況と配送先の都市を返す。ユーザーが特定の注文について
尋ねたときに使う。顧客名では検索できず、何も変更しない。
```

アシスタント全体の振る舞いのルールはシステムプロンプトに、1つの関数に関するルールはその関数の説明に書きます。

## 同じ考え方、3通りの名前

これらの名前は2026-12-05に公式ページから読み取りました。コピーする前にページを確認してください。

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| モデルの要求 | `tool_use`ブロック | `function_call`アイテム | `function_call`ステップ |
| 引数 | `input`オブジェクト | `arguments`（パースが必要なJSON文字列） | `arguments` |
| 呼び出しID | `id` | `call_id` | `id` |
| あなたの返答 | `tool_use_id`付きの`tool_result` | `call_id`付きの`function_call_output` | `call_id`付きの`function_result` |

Claude APIでは、クライアントツールを求める応答は`stop_reason: "tool_use"`になります。結果は、アシスタントのメッセージの直後に来る`user`メッセージに入れ、すべての呼び出しに1つずつ結果を用意し、結果ブロックはテキストより前に置きます。

Claudeには、Web検索のようにAnthropic側で実行される**サーバーツール**もあります。この記事は、あなたのコードで実行するツールについてです。

## 実行できるツールループ

このスクリプトはPythonの標準ライブラリだけを使い、キーもネットワークも不要です。台本どおりに動く代役がモデルを演じ、Claude形式のブロックを使います。一度に2件の検索、次にキャンセル、次に存在しないツールを要求します。

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

`tool_loop.py`として保存し、`python3 tool_loop.py`を実行します。2026-12-05に私たちが実行した結果は次のとおりです。

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

出力を1行ずつ読みます。

- `t1`は成功したので、データは通常の結果として返されます。
- `t2`は失敗しました。ループは落ちません。理由を`is_error`付きで返すので、モデルは自分で直すか、ユーザーに伝えられます。
- `t3`はデータを変更するもので、`approve`関数が拒否しました。何もキャンセルされていないことを、最後の`assert`が確認します。
- `t4`は一覧にありません。登録した名前だけが実行できます。

これはループとそのガードをテストするもので、特定のモデルの判断力を試すものではありません。本物のAPIを使うには、`lambda`を、`messages`とツール定義を送り、応答の`content`と`stop_reason`を返す関数に置き換えます。このサンプルは最初のブロックを最終テキストとして読み、`LookupError`だけを処理します。実際のコードではテキストブロックを探し、他の停止理由を扱い、関数が実際に送出しうるエラーを捕捉してください。

## 本物に触れさせる前のルール

スキーマは何を送るかをモデルに伝えます。それでもコード側のチェックは必要です。

- **名前は許可リストで。** 辞書で関数を引きます。モデルが選んだ文字列を`eval`、モジュールへの`getattr`、シェルに渡してはいけません。
- **引数を検証する。** 型、範囲、所有者を確認します。形式が正しい注文IDでも、別の顧客のものかもしれません。
- **本人確認はモデルではなくセッションから。** ユーザーIDはログイン機構から取得し、ツールの引数からは決して取りません。
- **書き込みには関門を。** 削除、支払い、送信には、人の確認かコード上の厳格なルールが必要です。
- **ターン数に上限を。** サンプルは5回で止まります。上限がないと、混乱したループが費用を使い続けます。
- **結果は小さく。** データベースの行全体ではなく、モデルに必要な項目だけを返します。

ツールの結果には、メールやWebページなど外部のテキストが含まれることがよくあります。Anthropicの指針は、モデル向けの指示が混じる可能性があるため、その内容を信頼できないものとして扱うことです。他人の文章を読むツールを、行動できるツールにつなぐ前に、[プロンプトインジェクション対策](@guide:prompt-injection)を読んでください。

設計時の確認事項を印刷して使いたい場合は、[エージェント設計チェックリスト](@res:agents)をご覧ください。

## 使うべきでないとき

どの関数を呼ぶかをプログラムがすでに知っているなら、直接呼びましょう。「注文を取得してから要約する」のような固定の手順にモデルの判断は不要です。検索は自分で実行し、結果をプロンプトに入れます。テストが安く済み、失敗の仕方も少なくなります。

ツール利用が真価を発揮するのは、人が何を書いたかによって選択が変わる場合です。同じツールを複数のAIアプリで共有したいなら、ツールを公開するためのプロトコルである[MCP](@guide:mcp)を検討してください。

## 深掘り

**定義にもトークンがかかる。** 名前、説明、スキーマは入力として送られ、呼び出しと結果のブロックも同様です。[トークンとは](@guide:tokens)を参照し、履歴を再送するループがどう膨らむかは[エージェント費用の見積もりツール](/ja/apps/agent-cost-estimator/)で確認できます。

**ツールが多すぎると選択が悪化する。** OpenAIは緩やかな目安として、ターン開始時に利用できる関数を20未満に保つことを勧めています。Geminiのページは、候補が増えると選択の精度が下がるとしています。似たものは統合し、まれにしか使わないツールは必要なときだけ読み込みます。

**strictスキーマ。** ClaudeもOpenAIも`strict: true`を提供しています。OpenAIのstrictモードでは、各オブジェクトに`additionalProperties: false`が必要で、すべてのプロパティを`required`に列挙します。任意の値は`null`を許可して表現します。strictモードが制約するのは形で、値が妥当かどうかではありません。手作業のデバッグ中に引数が壊れた文字列で届く場合は、[JSON修復ツール](/ja/apps/llm-json-fixer/)が原因の確認に役立ちます。

**選択の制御。** どのAPIにも`tool_choice`設定があり、自動、強制、なしを指定できます（表記はそれぞれ異なります）。Anthropicは、一部のモデルがツール利用の強制を拒否すると明記しているので、依存する前に確認してください。

**並列呼び出し。** 1回の応答に複数の呼び出しが含まれることがあります。すべて処理してください。読み取りはまとめて実行してもかまいませんが、書き込みを並列実行する前に順序を考えましょう。

**再試行。** モデルAPIはループの途中でリクエストを拒否することがあります。すでに実行したツールではなくAPIリクエストを再試行します。[429レート制限の扱い方](@guide:rate-limit-429)を参照してください。書き込みツールでは、実行した呼び出しIDを記録し、再起動で繰り返さないようにします。

**測定する。** 期待するツールと引数を付けた質問の一覧を用意し、どのツールも呼ぶべきでない質問も含めます。[初心者向けLLM評価](@guide:llm-eval)のように、説明やモデルを変えるたびに再実行してください。

## よくある質問（FAQ）

### モデルは私のコードを実行しますか？

あなたが定義したツールについては実行しません。モデルは要求を返し、実行するのはあなたのアプリです。ベンダーが提供するサーバーツールは例外で、ベンダーの基盤上で動きます。

### Function Callingはエージェントと同じですか？

いいえ。1回の呼び出しと1回の返答がFunction Callingです。エージェントは通常ループを繰り返し、目標か上限に達するまで、以前の結果から次の手順を選びます。

### ツールが失敗したら何を返すべきですか？

どのIDが見つからなかったかなど、短く具体的なエラーを返します。Claude APIでは`is_error`をtrueにします。スタックトレースや秘密情報は含めないでください。

### APIがツール結果を拒否するのはなぜですか？

Claude APIでよくある原因は、呼び出しの1つに対する結果がない、呼び出しと結果の間に別のメッセージがある、結果ブロックより前にテキストがある、などです。

### モデルが引数の値を作り出すことはありますか？

あります。Anthropicは、必須の値がリクエストに欠けているとモデルが推測することがあると述べています。検証し、重要な場面ではユーザーに確認してください。
