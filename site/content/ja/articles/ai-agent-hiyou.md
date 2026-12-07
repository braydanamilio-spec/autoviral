---
id: agent-cost
title: AIエージェントの費用：なぜ膨らみ、どう見積もるか
description: ステップ数から1回のエージェント実行を値付けする式とPythonスクリプト。2026-12-06時点のClaude API料金で、プロンプトキャッシュの有無を比較します。
order: 202
category: agents-tools
tags: AIエージェント|API料金|プロンプトキャッシュ
tagkeys: ai-agent|cost|prompt-caching
flow: 固定トークンを数える>1ステップ分を数える>ステップ数を決める>キャッシュ有無で値付け>上限を設定
glance: 根本原因=履歴を毎ステップ再送|20ステップ=入力595,000トークン（仮定）|最初の対策=ステップ数に上限
anchors: AIエージェント 費用|AIエージェント 運用コスト|Claude API 料金計算|プロンプトキャッシュ 節約
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: 中級者
value: ステップ数で見る実行可能なコストモデル、Claudeの3モデルについてキャッシュ有無の比較表、効果の順に並べた対策。
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5の料金は、入力100万トークンあたり2ドル、出力100万トークンあたり10ドルです（[料金ページ](https://platform.claude.com/docs/en/about-claude/pricing)、2026-12-06確認）。安く聞こえます。ところが下の仮定で20ステップのエージェントを実行すると、**入力595,000トークン**を読み、費用はキャッシュなしで約**1.29ドル**、ありで**0.29ドル**になります。1日100回実行すると、差は約100ドルです。

これは仮定を明示した計算で、実際の請求書ではありません。自分の数字を入れられるように、下に式を示します。手早く試したいなら[エージェント費用の見積もりツール](/ja/apps/agent-cost-estimator/)を使ってください。

## 請求がステップ数より速く増える理由

APIは代わりに覚えていてくれません。[エージェント](@guide:agents)は各ステップで、システムプロンプト、ツール定義、それまでのすべてのツール呼び出しと結果を再送します。ステップ20では、それ以前の19ステップで積み上がった分すべてに料金がかかります。

`S`を固定部分、`H`を1ステップごとに履歴に足される量、`n`をステップ数とします。入力トークンの合計は次のとおりです。

```text
n × S + H × n × (n − 1) / 2
```

第2項は2乗で増えます。`S` = 6,000、`H` = 2,500の場合、5ステップで55,000トークン、20ステップで595,000、40ステップで2,190,000を読みます。ステップを20から40へ倍にすると、入力は約3.7倍になります。

## 前提

| 設定 | 値 | 実際の数値の調べ方 |
| --- | --- | --- |
| システムプロンプトとツール | 6,000トークン | 送信前の[トークンカウント](https://platform.claude.com/docs/en/build-with-claude/token-counting) |
| 1ステップのツール結果 | 2,000トークン | トークンカウント、またはステップ間の総入力の増分から直前の出力を引く |
| 1ステップの出力 | 500トークン | `usage`フィールド |
| キャッシュ | 5分の書き込み、全ステップが5分以内 | `usage`のキャッシュ読み取り・書き込みフィールド |

ツール定義も入力トークンです。料金ページには、APIが追加するツール利用のシステムプロンプトも載っています。たとえばSonnet 5.5の`auto`では286トークンです。ここでは6,000に含めて数えます。

## 使用した料金

100万トークンあたりのUSD。2026-12-06時点の[Anthropicの料金ページ](https://platform.claude.com/docs/en/about-claude/pricing)より。

| モデル | 入力 | 5分キャッシュ書き込み | キャッシュ読み取り | 出力 |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5（プロンプト100,000トークンまで） | 0.10 | 0.125 | 0.01 | 0.50 |
| Claude Sonnet 5.5 | 2 | 2.50 | 0.10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0.20 | 20 |

キャッシュ読み取りの料金は、料金ページによると、Sonnet 5.5とOpus 5.5では入力料金の0.05倍、Haiku 5.5では0.1倍です。Haiku 5.5は、100,000トークンを超えるプロンプトに上位の料金区分があります（入力0.50ドル、出力2.50ドル）。長いエージェント実行は簡単に超えます。

## 実際に計算する

`agent_cost.py`として保存し、`SYSTEM`、`PER_STEP`、`OUT`と、`(5, 20, 40)`ループのステップ数を編集してから`python3 agent_cost.py`を実行します。

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

実行結果（1回の実行あたりUSD）は次のとおりです。

| モデル | 5ステップ | 20ステップ | 40ステップ |
| --- | --- | --- | --- |
| Haiku 5.5、キャッシュなし / あり | 0.0067 / 0.0036 | 0.0645 / 0.0171 | 100,000トークン超、別の区分 |
| Sonnet 5.5、キャッシュなし / あり | 0.135 / 0.069 | 1.290 / 0.288 | 4.580 / 0.667 |
| Opus 5.5、キャッシュなし / あり | 0.270 / 0.138 | 2.580 / 0.576 | 9.160 / 1.335 |

Sonnet 5.5の40ステップでは、キャッシュを使うと7倍近く安くなります。5ステップでは約2倍にとどまります。読み戻す量が少ないからです。

## 対策（効く順）

1. **ステップ数に上限を設ける。**ループに`max_steps`を入れます。行き詰まったエージェントが止まります。
2. **[プロンプトキャッシュ](@guide:caching)を有効にする。**プロンプトの先頭を変えないことです。指示の冒頭にタイムスタンプがあるだけで壊れます。最小の長さと有効期間は[ドキュメント](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)を参照してください。
3. **ツール結果を削る。**ファイル全体ではなく、関係する20行を返します。`H`は2乗の項に入っています。
4. **古い履歴を要約する。**[コンテキストウィンドウ](@guide:context)が埋まってきたら行います。その後キャッシュが書き直されることは受け入れます。
5. **タスクに合うモデルを選ぶ。**分類や抽出は、品質を測ったうえで安いモデルに回せる場合があります。モデルの選び方を参照してください。

対策3を式で簡単に確かめると、20ステップでツール結果を2,000から500トークンに減らせば、入力は595,000から310,000へ、半分近くになります。

## 信じる前に測る

すべてのAPI応答には`usage`フィールドがあります。実行ごとに、ステップ数、入力トークン、キャッシュ書き込み、キャッシュ読み取り、出力トークンを記録します。2ステップ目以降のキャッシュ読み取りがゼロなら、キャッシュは効いていません。

実際の実行が20〜50回たまったら、ログと見積もりを比べます。平均よりばらつきが重要です。60ステップの実行が数回あるだけで、請求の大半になることがあります。

## 深掘り

この試算モデルには省いた点があります。1時間キャッシュの書き込みは高く、サーバー側ツールには追加料金があり（料金ページではウェブ検索は1,000回あたり10ドル、別途トークン）、エラー後の再試行もあります。さらに[思考トークン](https://platform.claude.com/docs/en/build-with-claude/thinking)は、この3モデルでは既定で有効で、出力として課金されます（1ステップ500の出力トークンに含める必要があります）。ステップの間隔がキャッシュの有効期間を超えると、書き込み料金が再びかかります。

関連記事：[トークンとは](@guide:tokens)、[エージェントは必要か](@guide:agents)、[プロンプトキャッシュ計算ツール](/ja/apps/prompt-caching-calculator/)。

## よくある質問（FAQ）

### サブスクリプションアプリ内のエージェントも同じ費用ですか

いいえ。この記事は従量課金のAPIを値付けしています。サブスクリプションのプランには独自の上限とルールがあります。

### 入力と出力、どちらが重要ですか

上のモデルでは出力の単価は入力の5倍ですが、複数ステップのエージェントは大量に読みます。キャッシュなしのSonnet 20ステップ実行では、入力が1.19ドル、出力が0.10ドルです。

### キャッシュを使うと回答の質は落ちますか

キャッシュは処理済みのプロンプト文章を再利用するもので、送る内容は変わりません。必要なのは先頭部分を同一に保つことです。

### 想定外の請求を避けるには

コードでステップとトークンの上限を設定し、APIコンソールで利用上限を設定し、1回の実行が自分で決めたしきい値を超えたら通知します。
