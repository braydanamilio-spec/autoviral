---
id: claude-code
title: Claude Code最初のセッション：注釈つきウォークスルーとチートシート
description: 実際のコマンドとスラッシュコマンドを使った、注釈つきのClaude Code最初のセッション。安全な習慣、コーディング作業向けのプロンプトの型、印刷用チェックリストもまとめました。
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: Claude Code | スラッシュコマンド | CLI | 初心者 | コーディングの進め方
value: すべてのコマンドをClaude Codeの公式ドキュメントで確認した、1行ずつ注釈つきの最初のセッション。プロンプトの型と安全な習慣もそろっています。
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: claude、概要の質問、計画、差分のレビュー、コミットまでを示す、注釈つきのターミナルセッション
---

Claude Codeの最初のセッションは約10分でできます。価値の大半は、5つの動きから生まれます。きれいなGitリポジトリで始める、読み取り専用の質問をする、編集の前に計画する、小さな変更を1つ行う、差分を読む。このページでは、1つのセッション例を1行ずつ見ていき、そのあとでコマンドと習慣をチートシートにまとめます。コマンドや機能は変わるので、ここにあるコマンドはすべて、2026-12-02に公式ドキュメントで確認しています。

![注釈つきの最初のセッション：claude、概要の質問、/init、計画、小さな変更、/diff、コミット|6つの動きで1回のセッション。それぞれを下で説明します。](/img/resources/claude-code-cheat-sheet.svg)

## セッションの前に

ターミナル、プロジェクト、そしてClaudeのサブスクリプション、Consoleアカウント、または対応するクラウドプロバイダーが必要です。ドキュメントのクイックスタートに、各システム向けのインストールコマンドが載っています。macOS、Linux、WSLでのネイティブインストーラーは次のとおりです。

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

`claude --version` がバージョン番号に続けて `(Claude Code)` と表示すれば、成功です。シェルが「コマンドが見つからない」と言う場合は、インストール先のフォルダがPATHに入っていません。対処法はドキュメントにあります。このページを含め、どんなコピーよりも、現在の公式の手順を優先してください。

次に、プロジェクトがGitリポジトリで、クリーンな状態でコミット済みであることを確認します。これが「元に戻す」ボタンになります。

```bash
cd ~/projects/shop-api
git status
```

## 注釈つきのセッション

これは**例示用**のセッションです。返答は要約した言い換えで、実際の録画ではありません。皆さんの出力は違うものになります。ただし、コマンドは本物です。`>` で始まる行は、Claude Codeの中で入力するものです。`#` で始まる行は、私たちのメモです。

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

それぞれの動きで得られるものは次のとおりです。

1. **`claude`**。現在のフォルダでセッションを始めます。ドキュメントにあるバリエーション：`claude "task"` はプロンプトつきで開始し、`claude -p "query"` は1回だけ実行して終了し、`claude -c` はこのディレクトリの最新の会話を続け、`claude -r` は以前の会話を再開します。
2. **読み取り専用の質問。** ドキュメント自身の最初の例は、「what does this project do?」と「explain the folder structure」です。答えが間違っているなら、本当の問題はCLAUDE.mdかフォルダ構成にあります。
3. **`/init`。** コマンドリファレンスによると、プロジェクトをCLAUDE.mdのガイドで初期化します。CLAUDE.mdは、Claudeのために書く指示で、セッションごとに読み込まれます。短く、正確に保ちます。
4. **`/plan`。** プロンプトからプランモードに入ります。説明は省略できます。大きな作業や危険な作業に使います。
5. **プロンプトの型。** ラベルつきの5行で、当て推量の大半がなくなります。
6. **`/diff` とテスト。** Claudeが「終わりました」と言っても、証拠にはなりません。ドキュメントのベストプラクティスのページは、はっきり書いています。Claudeに実行できる確認手段を与えること。皆さんのテストが、その確認手段です。

## プロンプトの型

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

大きな作業には、「まず計画を提案してください。まだ何も編集しないでください」と加えます。ドキュメントのヒントも、趣旨は同じで、具体的に書くことです。「間違った認証情報を入力するとユーザーに空白の画面が出るログインのバグを直して」は、「バグを直して」よりずっとよい依頼です。

## コマンドのチートシート

| コマンド | 内容（コマンドリファレンスによる） |
| --- | --- |
| `/help` | 使えるコマンドを表示する |
| `/init` | プロジェクトをCLAUDE.mdのガイドで初期化する |
| `/plan [description]` | プランモードに入る。作業を付けることもできる |
| `/diff` | Claudeの編集を含む、作業ツリーの変更をレビューする |
| `/context` | 現在のコンテキスト使用量を色つきのグリッドで表示する |
| `/compact [instructions]` | 会話を要約して、コンテキストの空きを作る |
| `/clear` | コンテキストが空の新しい会話を始める |
| `/resume [session]` | IDまたは名前で会話を再開する。選択画面を開くこともできる |
| `/rewind` | 会話やコード、またはその両方を、以前の時点に巻き戻す |
| `/model [model]` | モデルを切り替え、新しいセッションの既定として保存する |
| `/memory` | CLAUDE.mdファイルと自動メモリの設定を編集する |
| `/permissions` | ツールの許可、確認、拒否のルールを管理する |

`/` を入力すると、使えるものがすべて表示されます。一覧は、バージョン、プラグイン、スキルによって変わります。クイックスタートにあるショートカット：Tabで補完、上矢印で履歴を呼び出し、`Shift+Tab` で許可モードを切り替えます。

## 安全のための習慣

- **先にコミットし、実験にはブランチを使う。** そうすれば、悪い編集は `git restore` 1回で元に戻せます。`/rewind` で、会話とコードのチェックポイントを巻き戻すこともできます。
- **許可モードを把握する。** ベストプラクティスのページによると、新しいターミナルセッションは自動モードで始まります。分類器が定型的な操作を承認し、危険なものをブロックします。組織がこれを変えている場合もあります。`Shift+Tab` を押すと、モードを確認したり変更したりできます。「絶対にしない」ルールは、願いではなく拒否ルールに書きます。`/permissions` を使います。
- **承認を求められたときは、実行前にコマンドを読む。** 特に、削除、`sudo`、インストールです。
- **Claudeが読めるファイルに秘密情報を置かない。** 環境変数を使い、本物のキーはリポジトリに入れません。
- **信頼できない文章に注意する。** Issue、Webページ、貼り付けたログには、AIに向けた指示が入っていることがあります。データとして扱います。
- **コミットの前に、テストを実行し、`git diff` を読む。**

## よくある間違い

- 汚れたリポジトリで始めて、どの変更がClaudeのものかわからなくなる。
- 誰も正確に保てない巨大なCLAUDE.mdを編集する。
- 小さな変更を1つ頼まず、「すべて直して」と頼む。
- 関係のない作業の間でコンテキストを消さず、古い詳細が新しい回答に紛れ込む。

## 深掘り

**コンテキストは予算です。** セッションは、毎回新しいコンテキストウィンドウで始まります。`/context` で使用量を見て、長い作業は `/compact` で要約し（重点を指示として渡せます）、関係のない作業の間では `/clear` を使います。ドキュメントによると、ウィンドウが満杯になる前に会話は自動でも圧縮されます。手動の圧縮は、何を残すかを方向づけるためのものです。

**CLAUDE.mdと自動メモリ。** CLAUDE.mdは皆さんのものです。コーディング規約、ワークフロー、アーキテクチャを書きます。自動メモリは、皆さんの訂正をもとにClaude自身が書くメモです。スコープと読み込みの上限は、メモリのドキュメントと、私たちの[CLAUDE.md設定ガイド](@guide:claude-md-project-setup)をご覧ください。

**例外のあってはならないルール**は、プロンプトではなく、拒否ルール、サンドボックス、フックに書きます。モデルの判断は間違うことがあります。ドキュメント自身が、自動モードについてそう述べています。

**このアドバイスが当てはまらない場合：** このページが扱うのは、ターミナルのCLIです。デスクトップ版、Web版、IDE版は、画面の構成が違います。また、プラン、利用可否、既定の設定は、アカウントや組織によって異なります。

## よくある質問（FAQ）

### 先にGitを知っておく必要はありますか？

コミットして差分を見られれば十分です。元に戻せるように、始める前にコミットしておきます。わからないGitコマンドは、Claudeに説明してもらえます。

### `/clear` と `/compact` は何が違いますか？

`/clear` は、コンテキストが空の新しい会話を始めます。`/compact` は同じ会話を保ったまま、要約して空きを作ります。関係のない作業の間では `/clear`、1つの長い作業の中では `/compact` を使います。

### 消した会話を取り戻すには？

`/resume` を使うか、`claude -r` で始めます。`claude -c` は、現在のディレクトリで最も新しい会話を続けます。

### コマンドを実行させても安全ですか？

許可モードと拒否ルール次第です。承認を求められた内容を読み、秘密情報を手の届かないところに置き、コミットの前に差分とテストを確認します。

### 自分のコマンド一覧が、このページと違うのはなぜですか？

コマンドは、バージョン、プラットフォーム、プラン、プラグイン、スキルによって変わります。セッションで `/help` か `/` を入力すると、本当の一覧が見られます。

## 参考資料（2026-12-02 確認）

最終確認日：2026-12-02。

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## 関連記事

- [Claude Codeガイド](@guide:claude-code)
- [CLAUDE.mdのプロジェクト設定](@guide:claude-md-project-setup)
- [コンテキストウィンドウとは](@guide:context)
- [AIモデルの選び方](@guide:choosing-an-ai-model)
- [MCPとは](@guide:mcp)

## 印刷用チェックリスト {#print}

### 最初のセッション

- [ ] プロジェクトはGitリポジトリに入っていて、コミット済みである。
- [ ] 公式の最新の手順に従ってClaude Codeをインストールした。
- [ ] プロジェクトのフォルダで `claude` を実行して起動した。
- [ ] 最初に、読み取り専用でプロジェクトの概要を頼んだ。
- [ ] `/init` を実行し、生成されたCLAUDE.mdを編集した。
- [ ] 小さな変更を1つだけ行い、差分を確認した。

### コマンド（最新の一覧は `/help` で確認）

| コマンド | 用途 |
| --- | --- |
| `/help` | コマンドの一覧を表示する |
| `/init` | CLAUDE.mdの雛形を作る |
| `/clear` | 新しい作業をまっさらな状態で始める |
| `/compact` | 長いセッションを要約する |
| `/model` | モデルを選ぶ |

### コード向けのプロンプトの型

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

大きな作業には、「まず計画を提案してください。まだ何も編集しないでください」と加えます。

### 安全

- [ ] 大きな変更の前にコミットする。実験にはブランチを使う。
- [ ] 承認の前に、すべてのコマンドを読む。特に、削除、sudo、インストール。
- [ ] ツールが読めるファイルに秘密情報を置かない。環境変数を使う。
- [ ] コミットの前に、テストを実行し、`git diff` を読む。
- [ ] IssueやWebページの信頼できない文章に注意する。

### コンテキストを軽く保つ

- [ ] 関係のない作業の間では `/clear` を使う。
- [ ] 長い作業で履歴がかさばったら `/compact` を使う。
- [ ] CLAUDE.mdは短く、正確に保つ。

コマンドや機能は変わります。公式ドキュメントが正確な情報源です。
