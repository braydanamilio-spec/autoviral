---
id: mcp-server-tutorial
title: MCPサーバーの作り方｜初心者向けの最初のツール
description: 初心者向けMCPサーバー入門。小さく安全なツールを1つ作り、AIアプリにつないで呼び出される様子を確認し、セキュリティの基本を学びます。
date: 2026-12-22
publish_at: 2026-12-22T23:00
order: 106
category: agents-tools
tags: MCP|エージェント|初心者
tagkeys: mcp|agents|beginners
flow: 小さなツールを1つ決める>サーバーを作る>ホストにつなぐ>承認ありで試す>権限を絞る
glance: 最初の目標=読み取り専用ツール1つ|通信方式=ローカルはstdio|大事な習慣=承認はオンのまま
anchors: MCPサーバー 作り方|MCPサーバー|MCPサーバー 構築|MCPツール|MCP 初心者
sources: MCPアーキテクチャ概要|https://modelcontextprotocol.io/docs/learn/architecture;;MCPサーバーを構築する|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code概要|https://code.claude.com/docs/en/overview;;MCPドキュメントのトップ|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: 中級者
value: ホスト設定付きで実行できる読み取り専用のPython製MCPサーバーと、害を与えられない最初のツールのための脅威チェックリスト。
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AIに危険なものを触らせずに、1時間以内に動くMCPサーバーを作れるでしょうか。最初のツールが読み取り専用なら可能です。この**初心者向けMCPサーバー作成チュートリアル**では、テキストファイルを読む小さなPythonツール`list_tasks`を1つ作り、AIアプリにつないで、アシスタントがそれを呼び出す様子を確認します。MCP（Model Context Protocol）はAIアプリケーションを外部のツールやデータにつなぐオープンな標準で、公式の[アーキテクチャ概要](https://modelcontextprotocol.io/docs/learn/architecture)ではホスト、クライアント、サーバーの3つに分けて説明されています。先に背景を知りたい方は、[MCPとは何か](@guide:mcp)の解説をお読みください。

## これから作るもの

サーバーは3つの基本要素を提供できます。**ツール**（モデルが呼び出せる関数）、**リソース**（読み取るデータ）、**プロンプト**（再利用できるテンプレート）です。今回作るのはツール1つ、`list_tasks`です。タスクを書いた短いテキストファイルを読むだけで、削除、送信、変更は一切できません。登場する3者は次のとおりです。

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

前提条件は、Python 3.10以上と、公式の[MCPサーバー構築ガイド](https://modelcontextprotocol.io/docs/develop/build-server)で説明されているPython版MCP SDKです。SDKの名称はリリースごとに変わるため、最新のコマンドはそのガイドに従ってください。以下のコードはガイドのPythonクイックスタートを基にしていますが、すべてのSDKバージョンで動作確認したわけではありません。

ここでは**stdio**を使います。ホストが起動するローカルプロセスです。ネットワークに公開されず、ログインの設計も不要です。もう一方の通信方式であるStreamable HTTPはリモートサーバー向けで、適切な認証が必要なため（ドキュメントはトークンにOAuthを推奨しています）、後回しにしましょう。

## マイルストーン1：タスクファイルを作る

フォルダと、3〜4行を書いた`tasks.txt`を作ります。たとえば「Send report - Tue」（火曜に報告書を送る）と「Book dentist - Thu」（木曜に歯医者を予約する）です。

期待される結果：`cat tasks.txt`で書いた行が表示されます。ファイルの絶対パスを控えておきます。

## マイルストーン2：サーバーを書く

次の内容を`tasks_server.py`として保存し、仮のパスを置き換えます。

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

この形にしている理由があります。パスはコードに固定されているので、モデルが別のファイルに向けることはできません。引数には範囲の制限があり、エラーは読みやすく、docstringには使うべき場面が書かれています。モデルは名前と説明でツールを選ぶため、あいまいな書き方は誤った呼び出しにつながります。stdioサーバーは標準入出力で通信するので、`print()`は絶対に使わないでください。ログは標準エラーに出力します。そうしないとプロトコルのメッセージが壊れることがあります。

期待される結果：ターミナルからファイルを実行すると、エラーなく静かに入力を待ちます。Ctrl+Cで停止します。

## マイルストーン3と4：テストしてから接続する

### マイルストーン3：AIモデルなしでテストする

MCPプロジェクトは開発ツールの一つとしてInspectorを挙げています。モデルを介さずにツール一覧を表示し、呼び出しを試せます。最新のコマンドは構築ガイドに従ってください。

期待される結果：説明と`max_lines`引数を持つツール`list_tasks`が1つ表示され、呼び出すとタスクの行が返ります。

### マイルストーン4：ホストに登録する

Claude Desktopのようなホストでは、設定の`mcpServers`にコマンドと引数を指定します（パスは仮のものです。設定ファイルの場所はホストごとに違うので、各ドキュメントを確認してください）。

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

ホストを完全に再起動します。

期待される結果：「tasks」という名前の新しいツールまたはコネクタがホストに表示されます。

## マイルストーン5：ツールが必要な質問をする

「今週が期限のものは何？」と尋ねます。ホストは`list_tasks`の承認確認を表示するはずです。これは設計どおりで、ツールはユーザーの承認を得てモデルが呼び出せる関数です。承認してください。

期待される結果：回答に自分のタスクの行が含まれます。裏側では、クライアントがツール一覧を取得し、ホストがモデルに名前、説明、スキーマを渡し、モデルが呼び出しを生成し、ホストがそれをサーバーに送り、モデルが結果を使いました。ツールの出力は[コンテキストウィンドウ](@guide:context)も消費するので、必要な内容だけを返しましょう。

## 動かないとき：可能性の高い原因順

| 症状 | 最も可能性の高い原因 | 確認方法 |
| --- | --- | --- |
| ツールが表示されない | ホストを完全に再起動していない、起動コマンドが誤り、またはサーバーが異常終了した | コマンドを手動で実行してエラー出力を読む |
| 表示されるが呼び出されない | 説明があいまい | いつ使うかを書き、入力例を加える |
| 不可解なプロトコルエラー | 何かが標準出力に書き込んでいる | `print(`を検索し、ログはstderrへ |
| 結果が役に立たない | 出力が長すぎるか、ラベルがない | 短く、ラベルのはっきりしたテキストを返す |
| 更新後に壊れた | MCPとSDKは進化している | 使用バージョンのドキュメントを読み直す |

## 深掘り：安全対策と、次に進むべきとき

サーバーはAIの代わりに動くコードです。自分のファイルにアクセスできるプログラム全般と同じ注意を払ってください。詳しくは[AIを安全に使う](@guide:safety)ガイドと[AIエージェント](@guide:agents)ガイドをご覧ください。要点は次のとおりです。最小権限（ディスク全体ではなく1つのフォルダ）、まず読み取り専用、信頼できるまで承認はオン、素性の分かる提供元のサーバーだけをコードを読んでから実行、秘密情報は環境変数に保管。

2つ目のツールを追加する前に、次の脅威チェックを行います。

1. 信頼できないテキストを読み、かつ何かを書き込んだり送信したりするツールはありませんか。あれば分離します。ファイルやメールの文章には、モデルに向けた指示が仕込まれていることがあります（プロンプトインジェクション）。
2. すべての引数は検証され、範囲が制限されていますか。
3. 出力に指示文が含まれる可能性はありますか。ツールの出力はデータとして扱います。
4. 状態を変える操作には、承認がオンのままになっていますか。

| 必要なこと | より良い選択 |
| --- | --- |
| 自分用のローカルファイルやスクリプト1つ | このような小さなstdioサーバー |
| 一般的なアプリ連携 | コードを読んだうえで、信頼できる既存サーバー |
| 定時実行やルールに基づく雑務 | n8nチュートリアルのような固定ワークフロー |

次のステップは、2つ目のツールを追加する、ファイルをリソースとして公開する、プロンプトテンプレートを書く、などです。[Claude Code概要](https://code.claude.com/docs/en/overview)では拡張方法の一つとしてMCPが挙げられており、そのほかの情報は[MCPドキュメントのトップ](https://modelcontextprotocol.io)からたどれます。練習に使える無料ツールは、[無料AIツールの選び方](@guide:best-free-ai-tools)をご覧ください。

**このアドバイスが当てはまらない場合：** 既製のサーバーを使いたいだけなら、自分で書く必要はありません。また、ノートPC上のstdioサーバーは学習用の構成です。共有のリモートサーバーには、このチェックリストをはるかに超える認証、ログ記録、レビューが必要です。

アシスタントに新しい権限を与える前に、[AIエージェントのチェックリスト](@res:agents)を読んでください。エージェントに何を許すか、何に承認が必要か、何を禁止のままにすべきかを決めるのに役立ちます。

## まとめ

- MCPサーバーは、クライアントを通じてAIアプリにツール、リソース、プロンプトを提供する小さなプログラムです。
- 読み取り専用のツール1つと、ローカルのstdio接続から始めます。
- 明確なツール名と説明があってこそ、モデルはツールを正しく使えます。
- アシスタントを使う前に開発者向けツールでテストし、最新のコードは公式ガイドに従います。
- 最小権限を守り、承認をオンにし、すべての入力を信頼できないものとして扱います。

## よくある質問（FAQ）

### MCPサーバーとは何ですか

Model Context Protocolを通じて、ツール、データ、プロンプトテンプレートをAIアプリケーションに提供するプログラムです。AIアプリはクライアント経由で接続し、サーバーが提供する内容を把握して、関連する場面で呼び出せます。

### MCPサーバーを作るにはコーディングが必要ですか

はい、自分でサーバーを作るにはプログラミングが必要です。既製のサーバーを使うだけなら、アプリの設定を書くだけで済む場合があります。どちらを選ぶにしても、まずサーバーが何にアクセスできるかを確認してください。

### ローカルとリモートのMCPサーバーの違いは何ですか

ローカルサーバーは自分のマシンで動き、通常はstdioで通信します。リモートサーバーはネットワーク上で動き、一般に認証を伴うStreamable HTTPで接続します。どちらかが自動的に安全というわけではないので、誰が運用し、何に到達できるかで判断してください。

### どのAIアプリがMCPサーバーを使えますか

MCPはオープンな標準で、公式ドキュメントにはClaude DesktopやClaude Codeなど複数のホストが挙げられています。対応状況はアプリやバージョンで異なるため、お使いのアプリのドキュメントを確認してください。

### MCPサーバーをアシスタントにつなぐのは安全ですか

アクセスを制限し、信頼できる提供元のサーバーを使い、承認をオンにしていれば安全に使えます。リスクはプロトコルそのものだけでなく、サーバーにできることと、モデルが読む内容から生じます。
