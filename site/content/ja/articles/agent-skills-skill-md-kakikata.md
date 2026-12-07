---
id: agent-skills
title: Agent Skills（エージェントスキル）とは？最初のSKILL.mdの書き方
seo_title: Agent Skillsとは？SKILL.mdの書き方入門
description: エージェントスキルは、AIエージェントが必要なときだけ読み込む手順のフォルダです。SKILL.mdの形式、弱い下書きの直し方、Pythonでの確認とテスト。
order: 243
category: agents-tools
tags: エージェントスキル|SKILL.mdファイル|AIエージェント開発
tagkeys: agent-skills|skill-md|ai-agents
flow: 繰り返す作業を見つける>説明文を書く>手順を書く>ファイルを検査する>起動をテストする
glance: スキルとは=SKILL.mdを含むフォルダ|必須項目=nameとdescription|読み込み=段階的で必要なときだけ
anchors: Agent Skillsとは|SKILL.md 書き方|エージェントスキル 入門|Claude Skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: 中級者
value: 弱いSKILL.mdを1行ずつ直す例、frontmatterの規則を確かめる標準ライブラリだけの検査スクリプト、起動すべき場合とすべきでない場合のテスト表。
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

プロンプトは、**今回**何をするかをモデルに伝えます。エージェントスキル（agent skill）は、**合うタスクが出てきたときにいつでも**エージェントが使える、保存された手順です。具体的には、`SKILL.md`というファイルを持つフォルダがスキルです。先頭に短い名前と説明があり、続いてMarkdownで書いた指示があり、必要に応じてスクリプトや参照ファイルを加えます。エージェントはまず名前と説明だけを見て、残りはタスクに必要なときにだけ開きます。

この形式はAnthropicが開発し、複数のエージェント製品が対応する[オープン標準](https://agentskills.io/home)として公開されました。個々の機能への対応は製品ごとに異なるので、使うツールのドキュメントを確認してください。

## スキルの中身

[仕様](https://agentskills.io/specification)が必須としているのは`SKILL.md`だけです。ほかのフォルダは慣習です。

```text
weekly-report/
├── SKILL.md        必須：メタデータと指示
├── scripts/        任意：エージェントが実行できるコード
├── references/     任意：必要なときに読む文書
└── assets/         任意：テンプレートなどのファイル
```

読み込みは段階的に行われます。ドキュメントではこれを段階的開示（progressive disclosure）と呼んでいます。

| 段階 | 読み込まれるもの | タイミング |
| --- | --- | --- |
| 発見 | `name`と`description` | 起動時、すべてのスキル |
| 有効化 | `SKILL.md`の本文 | タスクが合致したとき |
| 実行 | 参照されたファイルとスクリプト | 必要な分だけ |

これにより、スキルが関係するまで[コンテキストウィンドウ](@guide:context)は空いたままになります。仕様は、本体ファイルを500行未満に保ち、詳細は別ファイルに移すことを勧めています。

## スキル、プロジェクトファイル、MCPサーバー、プロンプトの使い分け

| 必要なもの | 使うもの |
| --- | --- |
| 1回限りの依頼 | 普通の[よく書けたプロンプト](@guide:prompts) |
| 毎回のセッションに当てはまる事実やルール | [CLAUDE.md](@guide:claude-md-project-setup)のようなプロジェクトファイル |
| ときどき使う複数手順の作業 | スキル |
| 外部のシステムやデータへのアクセス | ツールや[MCPサーバー](@guide:mcp) |
| 毎回必ず起きなければならないこと | 文章ではなく、コードやフック |

[Claude Codeのドキュメント](https://code.claude.com/docs/en/skills)は2行目を具体的にしています。同じ手順を何度もチャットに貼り付けているとき、あるいはCLAUDE.mdのある部分が事実の記述から手順へと育ったときに、スキルを作ります。スキルとMCPサーバーは組み合わせて使えます。サーバーが操作を提供し、スキルがチームでの使い方を説明します。

## 分解して見る：弱い下書き

これは記事のために作った例で、実際のプロジェクトのファイルではありません。

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`**は形式違反です。名前は最大64文字で、小文字、数字、ハイフンを使い、先頭や末尾にハイフンを置かず、ハイフンを連続させず、フォルダ名と一致させる必要があります。Claudeのプラットフォームでは、さらに「claude」と「anthropic」という[語が予約されています](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)。

**`description: Helps with reports.`**は有効ですが役に立ちません。エージェントが依頼と照らし合わせるのはこの行です。スキルが何をするかに加えて、**いつ使うか**を、人が実際に入力しそうな言葉で書くべきです。最大1024文字です。Anthropicの[作成ガイド](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)は、三人称で書くよう述べています。

**本文**は別の場所を指すだけで、参照先のファイルはこの例には存在しません。読んだ側は、手順も制限も出力の形も学べません。

## 直した版

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

何を、なぜ変えたか。

- 説明文に、タスクと起動のきっかけになる言い回しを入れました。
- 手順を順番に並べ、入力がない場合の動きを書きました。
- ルールで、送信しないことを含む制限を示しました。
- 出力に、確認できる形を定めました。

作成ガイドは、モデルはすでに有能だと想定するようにも求めています。報告書とは何かを説明する必要はありません。モデルが知りようのないこと、つまりあなたの見出し、制限、例外を書いてください。

## Pythonでファイルを検査する

次のコードを`check_skill.py`として保存し、`python3 check_skill.py`を実行します。使うのは標準ライブラリだけです。1行の`key: value`形式の項目を読むだけなので、簡易チェックであってYAMLパーサーではありません。また、文字についてはaからzしか受け付けないため、仕様より厳しくなっています。

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

出力は次のとおりです。

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

「Use when」の確認は私たち自身の習慣的なチェックで、形式の規則ではありません。より完全な形式チェックには、仕様が参照ライブラリ`skills-ref`を案内しています。

## 置き場所

Claude Codeのドキュメントに記載された場所は、自分のプロジェクト向けが`~/.claude/skills/<skill-name>/SKILL.md`、リポジトリ内が`.claude/skills/<skill-name>/SKILL.md`です。後者はコミットして共有できます。スキルの選択はエージェントに任せることも、`/skill-name`と入力することもできます。場所は変わる可能性があり、ほかの製品では異なります。Anthropicの概要ページは、カスタムスキルがclaude.ai、API、Claude Codeの間で同期されないことも指摘しています。このツールが初めてなら、[Claude Code入門](@guide:claude-code)から始めてください。

## 起動するかをテストする

以前の会話が助けにならないように新しいセッションを開き、次を試します。

| 入力 | スキルは読み込まれるべきか |
| --- | --- |
| "Write my weekly report from these notes" | はい |
| "Summarize what I finished this week" | はい |
| "Summarize this research paper" | いいえ |
| "What is a status code?" | いいえ |

読み込まれない場合は、実際に使った言葉を説明文に加え、ファイルが読み込み対象の場所にあり、frontmatterが1行目から始まっていることを確認します。読み込まれすぎる場合は、説明文を絞ります。Claude Codeでは、副作用のあるスキルに`disable-model-invocation: true`を設定すると、自分だけが起動できるようになります。

起動の確認はテストの半分にすぎません。同じいくつかの入力で、スキルありとなしの出力を比べてください。[初心者向けLLM評価](@guide:llm-eval)の方法がここでも使えます。

## インストール前の安全確認

スキルは指示であり、場合によってはコードも含みます。インストールはソフトウェアの導入と同じように扱ってください。

- 自分で書いたスキルか、信頼できる提供元のスキルを使います。
- スクリプトを含むすべてのファイルを読み、目的では説明できないネットワーク通信やファイルアクセスがないか確認します。
- 外部からコンテンツを取得するスキルには注意します。[注入された指示](@guide:prompt-injection)が紛れ込むことがあります。
- スキルのファイルにパスワードやキーを書かないでください。
- 事前承認されたツールは慎重に確認します。`allowed-tools`欄は仕様上、実験的とされています。Claude Codeでは、リポジトリ内のスキルがこれを使い、あなたに確認せずにツールを実行できます。他人のリポジトリで作業する前に確認してください。
- `!`のあとにコマンドが続く行や、3つのバッククォートと`!`で始まるコードブロックを探してください。Claude Codeは、モデルがスキルを読む前にこれらを実行することがあります。

[AIが書いたコードをレビューする](@guide:review-ai-code)習慣は、同梱されたスクリプトにも当てはまります。ツール自体を1ページにまとめたものが必要なら、[Claude Codeチートシート](@res:claude-code)をご覧ください。

## 深掘り

**テストケースは早めに書く。** Anthropicは、まずスキルなしでタスクを実行して失敗する点を記録し、いくつかテストシナリオを作り、そのうえで穴を埋めるのに必要な分だけを書くことを勧めています。

**参照は1階層まで。** 補助ファイルへは`SKILL.md`から直接リンクします。ファイルがさらにファイルを指す連鎖は、一部しか読まれないことがあります。

**壊れやすい手順にはスクリプトを使う。** テスト済みのスクリプトは毎回同じように動き、コンテキストに入るのは出力だけで済みます。エージェントがスクリプトを実行するのか、読むだけなのかを明記してください。

**実行環境に注意する。** 手元のノートPCで動くスクリプトが、ほかの場所では失敗することがあります。概要ページによると、Claude API上のスキルはネットワークにアクセスできず、実行時にパッケージをインストールできません。

## よくある質問（FAQ）

### スキルを書くのにコードの知識は必要ですか？

いいえ。スキルはMarkdownファイル1つでも成立します。スクリプトは任意です。

### スキルはエージェントと同じものですか？

違います。[エージェント](@guide:agents)は計画して行動する主体です。スキルは、エージェントが読み込める知識と手順です。

### スキルは必ず守られますか？

いいえ。モデルへの指針なので、エージェントが読み込まない場合や、すべての行に従わない場合があります。厳格な制限は権限やコードで強制してください。

### 作ったスキルはほかのツールでも使えますか？

基本の`SKILL.md`形式は共通ですが、追加の項目、置き場所、使えるツールは異なります。使う予定の製品それぞれでテストしてください。
