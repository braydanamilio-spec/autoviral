---
id: agents
title: AIエージェントは要る？分岐図で判断する
description: AIエージェント、固定ワークフロー、普通のプロンプトのどれを選ぶか。分岐図、実行できる上限つきループ、トークンと信頼性の計算、設定すべき安全上の制限を解説します。
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: 台本どおりに動く代役モデルで、承認ゲート、同じ呼び出しの停止、トークン予算が作動する様子を確かめられる実行可能なエージェントループと、私たちが実際に計算したトークンの増え方とステップの信頼性の数値。
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Anthropicのエンジニアリングチームは、自社のデータでは、エージェントは通常のチャットのやり取りの約4倍のトークンを使い、マルチエージェントのシステムはチャットの約15倍を使うと報告しています（[マルチエージェント研究システム](https://www.anthropic.com/research/multi-agent-research-system)）。これは自律性の代償の一部です。だから最初に問うべきは「エージェントをどう作るか」ではなく、「そもそも要るのか」です。このページでは、あなたの状況から結論までを案内し、そのあと小さなエージェントのガードレールが実際に働く様子を見てもらいます。

## まず、エージェントとは何か

チャットボットは、メッセージに答えます。**AIエージェント**は、複数のステップにわたってゴールに向かって動きます。モデルが次の行動を選び、あなたのソフトウェアが**ツール**（検索、ファイルの読み取り、データベースの照会、メール）を実行し、モデルが結果を読んでまた判断します。これを、終わるか止められるまで繰り返します。

Anthropicの[Building effective agents](https://www.anthropic.com/research/building-effective-agents)は、役に立つ線を引いています。**ワークフロー**では、モデルとツールはあらかじめ決めたコードの道筋に従います。**エージェント**では、モデル自身が進め方とツールの使い方を動的に決めます。同じ記事は、できるだけ単純な解決策を勧めています。それは、エージェント的なシステムをまったく使わないことかもしれません。

## 分岐図

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| 状況 | 使うもの | 理由 |
| --- | --- | --- |
| 答えが自社の文書に基づく必要がある | [RAG](@guide:rag) | 1回の検索は、たいてい固定の手順で済む |
| バグを直し、テストを走らせ、繰り返す | [Claude Code](@guide:claude-code)のようなコーディングエージェント | テストが結果を確かめ、差分は人が確認する |
| 毎朝、問い合わせを表に振り分ける | ワークフロー | 手順が変わらない |
| 「うちのマーケティングを良くして」 | どちらでもない | 確かめる方法がない。ゴールを書き直す |

分岐2をノーコードで作るなら、[初心者向けの自動化](@guide:automation)を見てください。具体的な事例は[AIエージェントの活用例](@guide:ai-agents-examples)にあります。

## ガードレールが働く様子を見る

下のループは**シミュレーション**です。`scripted` が決まったツール呼び出しのリストでモデルの役を演じるので、オフラインで実行でき、どこにも何も送られません。本題はガードのほうです。ステップの上限、トークン予算、読み取り以外のツールへの承認、同じ呼び出しが繰り返されたときの停止です。トークン量は仮定で、最初の呼び出しが3,000、1ステップごとに1,000ずつ増えるとしています。

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

2回目の実行では、Webページに仕込まれた指示にモデルが従うように台本を書きました。承認ゲートは、攻撃を見抜く必要もなくメールを止めました。最後の実行では、ステップの上限より先に予算が作動しました。だから両方が必要なのです。

本物にするには、`scripted` をモデルの呼び出しに置き換えます。Claudeなら、[ツール利用のドキュメント](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)にやり取りの流れがあります。モデルが `tool_use` ブロックを返し、あなたのコードが処理を実行して `tool_result` を送り返します。

## 作るなら

終わりがはっきりした、狭い仕事を1つ選びます。読み取り専用のツールから始めます。ゴール、使ってよいツール、迷ったときにどうするか、いつ人に聞くかを書きます。呼び出しはすべてログに残します。小さなテスト課題のセットを用意し、モデルを変える前に、成功率、コスト、失敗の種類を記録します。エージェントを複数にするとコストと調整の手間が増えるので、まず1つで試してください。

## 深掘り

**同じ仮定から見たトークンの増え方。** もう1つ計算があります。各ステップが確率pで独立に成功するなら、nステップの連鎖が成功する確率はpのn乗です。実際のステップは独立ではなく、エージェントは誤りから立ち直ることもあるので、予測ではなく直感の目安として扱ってください。

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

この例では、ステップを10から20に倍にすると、入力トークンは3倍を超えます。[プロンプトキャッシュ](@guide:caching)を使えば、繰り返される先頭部分の料金を下げられます。使用量の数え方は[トークン](@guide:tokens)で説明しています。

**このパターンの出どころ。** [ReActの論文](https://arxiv.org/abs/2210.03629)は、推論と行動を交互に行う方法を研究しました。今日のほとんどのエージェントループはこの形をしています。

**セキュリティ。** ツールの出力はデータとして扱います。[OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)は、プロンプトインジェクションを確実に防ぐ方法があるかどうかは不明だと述べ、最小権限と、特権的な操作への人の承認を勧めています。[MCP](@guide:mcp)の接続については、[仕様](https://modelcontextprotocol.io/specification)が、ホストはツールを呼び出す前にユーザーの明示的な同意を得なければならず、信頼できるサーバーから来たものでない限り、ツールの説明は信頼できないものとして扱うべきだとしています。

**このシミュレーションが単純すぎる点。** ツールの*名前*を信用しています。任意のURLを取りに行く「読み取り」ツールでも、リクエスト先のアドレスを通じてデータを漏らせるので、引数も制限してください。また、短く[わかりやすく書いた指示](@guide:prompts)は役に立ちますが、セキュリティの境界にはなりません。

**当てはまらない場合。** 手順が変わらないなら、そもそもループは要りませんでした。ホスト型のエージェント製品は制限を管理してくれますが、何に触れられるかは確認してください。

作る前や導入する前に、無料のエージェント設計チェックリスト（@res:agents）を使ってください。

**参考資料（2026-12-04 確認）**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## よくある質問（FAQ）

### AIエージェントはチャットボットと同じですか？

違います。チャットボットは返信します。エージェントは複数のステップを踏み、ツールを使って行動します。エージェント機能を備えたチャットアプリもあります。

### ファイルやメールをエージェントに任せても安全ですか？

自分で管理できる制限がある場合に限ります。アクセスは必要最小限にし、まず読み取り専用から始め、送信や削除の前には承認を挟みます。

### 使うのにコーディングは必要ですか？

既製の製品なら必要ありません。自分で作る場合は、通常はコードか、ビジュアルな自動化ツールが必要です。

### MCPとは何ですか？

Model Context Protocolは、AIアプリケーションをツールやデータソースにつなぐためのオープンな標準です。
