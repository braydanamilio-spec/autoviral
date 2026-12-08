---
id: caching
title: プロンプトキャッシュを45分で体験するミニ実践
description: プロンプトキャッシュをオフラインで再現し、先頭一致を壊す原因を探し、損益分岐点を計算して、実際のAPI呼び出しのusage欄でヒットを確認します。
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: 先頭部分キャッシュの料金をオフラインで再現するシミュレーター（保持5分と1時間、4種類のトラフィック）、読み出し倍率ごとの損益分岐点の表、先頭の差分を調べるツールを、すべて私たち自身で実行しました。
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic、Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI、Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API、Context caching|https://aistudio.google.com/docs/caching;;Anthropic、Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropicのドキュメントは、要するにこう述べています（以下は私たちによる要約です）。APIはプロンプトの保存済みの先頭部分から処理を再開でき、同じ内容をもう一度処理する必要がありません。しかも使用量のレポートには、書き込んだ量と読み出した量が表示されます。読んで頷くのは簡単です。難しいのは、*あなたの*トラフィックが本当に得をするのかという問いです。同じ機能が、請求額を下げることも上げることもあるからです。

そこでこのミニ実践は、オフラインから始めます。約45分で、キャッシュを再現し、損益分岐点を計算し、ヒットを妨げる原因を見つける小さなツールを作ります。そのうえで（任意ですが）数円を使って、実際のAPIで確認します。ステップ1〜3に必要なのはPython 3だけです。チャットアプリしか使わない場合、キャッシュを自分で制御することはできませんが、並べ方のルールは長いプロンプトを組み立てるうえで役に立ちます。

## 考え方を1段落で

モデルは、リクエストのたびに入力を処理します。何千もの[トークン](@guide:tokens)にもなる長い指示ブロックが、1日1,000件の質問すべてで同じなら、その処理は1,000回繰り返されます。プロンプトキャッシュは、処理済みの**先頭部分**を限られた時間だけ保持します。あとのリクエストが完全に同じ内容で始まっていれば、それを低い料金で読み戻します。キャッシュの書き込みは通常の入力より高くなることがあるため、誰も読まないキャッシュは損になります。回答の作られ方は変わりません。変わるのは処理と課金だけです。

## ステップ1：サーバーでコードを動かす前に損益分岐点を出す

先頭部分の価格を、基本の入力料金で1として考えます。Anthropicが公表している倍率（2026-12-04確認）は、5分保持の書き込みが1.25、1時間保持の書き込みが2、読み出しが0.1です。一部の新しいモデルでは、読み出しの料金がさらに低くなります（0.05と0.025）。最初のリクエスト以降はすべてヒットすると仮定して、何回目のリクエストからキャッシュのほうが安くなるかを数えます。

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

5分保持の書き込みなら、2回目のリクエストでもう元が取れます。1時間保持の書き込みでは3回目が必要です。これはキャッシュされる先頭部分だけの計算で、変わる部分や出力は含みません。

## ステップ2：自分のトラフィックを再現する

損益分岐点は、ヒットすることが前提です。実際のヒットは、リクエストの間隔で決まります。この**シミュレーション**はAnthropicのドキュメントにあるルールに従います。保持時間はエントリーが使われるたびに更新され、リクエストの開始時点から数えます。前提は次のとおりです。安定した先頭部分は1つ、リクエストは開始からの経過分で与える、各リクエストは記載した時刻ちょうどに始まる、ほかの理由での削除はない。

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

この表がそのまま判断材料になります。リクエストが密なら、どちらの保持時間でも機能し、書き込みが安いほうが勝ちます。8分に1回のリクエストでは、5分保持のキャッシュは20回書き込まれ、**キャッシュなしより高く**つきます。一方、1時間保持のキャッシュははるかに安くなります。90分に1回では、どちらも損です。リストの部分を、自分のログのタイムスタンプに置き換えてください。

## ステップ3：先頭一致を壊す原因を探す

一致の判定は一番最初から始まり、Anthropicは先頭部分をツール、system、messagesの順に組み立てます。前のほうに1か所でも違いがあると、その後ろはすべて台無しです。次のヘルパーは、2つのリクエストを比べて、どこから食い違うかを示します。

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

文字数は代用品です。プロバイダーが照合するのは文字ではなく、トークンまたはコンテンツブロックです。大事なのは結果の形です。実際のプロジェクトでは、この順序を守ってください。

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## ステップ4（任意）：実際のAPIで確認する

この部分は私たちは**実行していません**（自分のAPIキーが必要なためです）。Anthropicのドキュメントにあるリクエストの形に従っています。`anthropic`をインストールし、環境変数に`ANTHROPIC_API_KEY`を設定し、プレースホルダーの部分を現在のモデル名に置き換えて、5分以内に2回実行してください。

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

1回目は最初の数字が大きく、次の実行では2番目の数字が大きくなるはずです。ドキュメントによれば、`input_tokens`は最後のブレークポイントより後ろの分だけを数えるので、入力の本当の合計は3つすべての合計です。

読み出しがゼロのままなら、次を確認してください。

1. 先頭部分がモデルの最小値を超えていますか。Anthropicはモデルによって512〜4,096トークンとしており、それより短いプロンプトは、キャッシュされずに、エラーも出ずに処理されます。
2. ステップ3の差分チェックを、実際の2つのリクエストに対して実行してください。
3. ツールの名前、説明、パラメーターが変わっていませんか。変わるとキャッシュ全体が無効になります。
4. 呼び出しの間に、保持時間より長い時間が経っていませんか。
5. リクエストを並列で送っていませんか。エントリーが使えるようになるのは、最初のレスポンスが始まってからです。
6. `cache_control`は、変わらない最後のブロックについていますか。変わるブロックについていないでしょうか。

## 深掘り

**意外な制限。**Anthropicではブレークポイントを最大4つまで設定でき、検索は各ブレークポイントから最大20ブロックまでしかさかのぼりません。そのため、書き込みの間に会話がそれ以上伸びると、ヒットを逃すことがあります。キャッシュは組織間で共有されません。

**ほかのプロバイダー（2026-12-04確認）。**OpenAIの[ガイド](https://developers.openai.com/api/docs/guides/prompt-caching)には、GPT-5.6以降で最小1,024トークン、既定の保持30分に対して書き込み料金1.25倍、モデルにより0.1倍または0.05倍の読み出し、そしてusageの`cached_tokens`が記載されています。Googleの[Geminiのドキュメント](https://aistudio.google.com/docs/caching)は、書き込みの追加料金がない暗黙的キャッシュ、Gemini 3と4のモデルでの最小4,096トークンを説明し、保持はベストエフォートで、節約は保証されないと明記しています。

**位置づけ。**キャッシュは数ある手段の1つです。プロンプトを短くする、文書全体の代わりに[検索](@guide:rag)を使う、履歴を要約する、といった工夫も送る量を減らします。キャッシュされたトークンも[コンテキストウィンドウ](@guide:context)を占めます。よくある構成は、キャッシュした[システムプロンプト](@guide:system-prompts)のあとに、変わる素材を続ける形です。[Claude Code](@guide:claude-code)のようなコーディングツールも、先頭が安定していることに依存しています。

**プライバシー。**キャッシュされた内容も、あなたのデータです。保持に関する規約を読み、ユーザーごとの秘密情報を共有の先頭部分に入れないでください。

**これが当てはまらない場合。**最小値に満たないプロンプト、1回きりのリクエスト、間隔が大きく空いたトラフィックです。私たちは待ち時間を測定していないため、待ち時間について独自の主張はしません。

出荷前にプロンプトを点検するには、無料の[プロンプトキャッシュのチェックリスト](@res:caching)を使ってください。

**参考資料（2026-12-04 確認）**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## よくある質問（FAQ）

### プロンプトキャッシュで回答は変わりますか？

変わるのは入力の処理と課金の仕方であり、モデルに何を尋ねるかは変わりません。

### キャッシュされたプロンプトはどれくらい保持されますか？

プロバイダーとモデルによります。Anthropicでは5分または1時間で、ほかでは既定値が異なります。最新のドキュメントを確認してください。

### キャッシュは、モデルが自分を覚えていることと同じですか？

いいえ。同じ内容に対する一時的な最適化であり、あなたを覚えているわけではありません。

### キャッシュで請求額が増えることはありますか？

あります。書き込みに追加料金がかかり、誰かが読む前にエントリーが期限切れになる場合です。上の8分の行がその例です。
