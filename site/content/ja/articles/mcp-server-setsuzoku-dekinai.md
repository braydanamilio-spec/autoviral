---
id: mcp-config-errors
title: MCPサーバーが接続できない：設定JSONの直し方
description: MCPサーバーが接続できないときは、設定ファイルのパス、JSONのフィールド、ログを確認し、標準ライブラリだけのPythonチェッカーで設定を点検します。
order: 206
category: agents-tools
tags: MCP|AIエージェント|トラブルシューティング
tagkeys: mcp|ai-agent
flow: 状態を読む>正しいファイルを探す>JSONを確認>コマンドを実行>ログを読む
glance: 最初の確認=claude mcp list|定番の罠=typeのないurl|編集後=クライアントを再起動
anchors: MCPサーバー 接続できない|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: 中級
value: 値を一切表示しないMCP設定ファイル用の標準ライブラリPythonチェッカーと、実行できる壊れたサンプル、症状の対応表。
format: troubleshooting
opening: mistake
date: 2027-01-22
publish_at: 2027-01-22T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

MCPサーバーが接続できないとき、原因はたいてい次の4か所のどれかです。**設定ファイルの間違い、壊れたJSONや誤ったフィールド、失敗している起動コマンド、再起動していないクライアント**。この順に確認します。Claude Codeでは`claude mcp list`から始めます。Claude Desktopでは、Settings、Developer、Edit Configから設定を開き、そのあとログを読みます。

このページは修復だけを扱います。概念は[MCPとは](@guide:mcp)を読んでください。サーバーをゼロから作るなら[MCPサーバーの作り方](@guide:mcp-server-tutorial)に沿ってください。

## まず症状を照らし合わせる

| 表示される内容 | 考えられる原因 | 最初の対応 |
| --- | --- | --- |
| Claude CodeにMCPサーバーが一つも出ない | フォルダー、スコープ、ファイルの誤り | 下のファイル表を確認 |
| `Failed to connect` | コマンドが失敗、またはURLが応答しない | `claude mcp get <name>`のあと、コマンドを自分で実行 |
| `Pending approval` | プロジェクトサーバーが未承認 | `claude`を実行して承認 |
| `has a "url" but no "type"` | typeのないリモート項目 | `"type": "http"`（または`sse`、`ws`）を追加 |
| 起動時にタイムアウト | 初回が遅い（例: パッケージのダウンロード） | 再試行するか`MCP_TIMEOUT`を引き上げる |
| 接続できるがツールがない | 環境変数の不足が多い | サーバーのドキュメントを読み、`env`を記入 |
| Claude Desktopにサーバーがない | JSONの文法、誤ったパス、完全な再起動なし | 文法を確認し、完全に終了してログを読む |

Claude Codeに関する行は、公式の[トラブルシューティングガイド](https://code.claude.com/docs/en/mcp-quickstart)に沿っています。状態名やメッセージはバージョンで変わるので、表示が違う場合はまず更新してください。

## 正しいファイルを編集していますか

| クライアントとスコープ | ファイル |
| --- | --- |
| Claude Desktop、macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop、Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop、Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code、local（既定） | `~/.claude.json`のプロジェクト項目の下 |
| Claude Code、project | プロジェクトルートの`.mcp.json` |
| Claude Code、user | `~/.claude.json`の最上位`mcpServers` |

Claude DesktopとClaude Codeはこれらのファイルを共有しません。Claude Codeのドキュメントには、`~/.claude/mcp.json`や`~/.claude/.mcp.json`など、**読み込まない**パスも記載されています。localスコープのサーバーは追加したプロジェクトに属するため、別のフォルダーでは消えたように見えます。そこで追加し直すか、`--scope user`を使います。

このツールが初めてなら、[Claude Codeの最初のセッション](@guide:claude-code)を参照してください。[CLAUDE.md](@guide:claude-md-project-setup)に書くのは指示であり、サーバー定義ではありません。

## 正しいファイルの形

公式クイックスタートから取ったこの`.mcp.json`には、リモートとローカルのサーバーが1つずつあります。

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

リモート項目には`type`と`url`が必要です。ローカル（stdio）項目には`command`が必要で、通常は`args`、任意で`env`を付けます。Claude Codeは`type`のない項目をstdioとして読むため、`url`だけだと失敗します。公式のClaude Desktopガイドはローカル項目を`command`と`args`で示しているので、Claude Codeからコピーしたリモート項目がそこで動くと決めつけないでください。

よくある誤り：

- 最後の項目の後のカンマや、コメント。標準のJSONはどちらも許しません。
- Windowsパスの単一バックスラッシュ。JSON内では`C:\\Users\\name\\data`と書きます。
- コマンドライン全体を`command`に入れる。プログラムを`command`に、各引数を`args`に入れます。
- `./data`のような相対パス。[デバッグガイド](https://modelcontextprotocol.io/docs/tools/debugging)は作業ディレクトリが未定義の場合があると警告しているので、絶対パスを使います。
- 同じキーの重複。Pythonのパーサーは最後の一つだけを残し、他のパーサーも黙って同じことをする場合があります。

JSONを手書きしたくない場合は、[MCP設定ジェネレーター](/ja/apps/mcp-config-generator/)がクライアント向けのブロックを作ります。

## 診断スクリプトを実行する

これを`mcp_check.py`として保存します。標準ライブラリだけを使い、手元のマシンで動き、ネットワーク接続もサーバー起動もしません。報告するのはフィールド名、サーバー名、行番号で、値は表示しません。

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

まず引数なしで`python3 mcp_check.py`を実行します。スクリプトに組み込んだわざと壊したサンプルをテストし、`self-test passed`で終わるはずです。その実行結果は次のとおりです。

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

壊れた3項目から、エラー2件と警告3件が出ます。次に自分のファイルを確認します。

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

`ERROR`があると終了コードは1です。`WARN`行はヒントで、誤検知の場合もあります。結果がクリーンなら形式が正しそうだという意味で、サーバーが動くという意味**ではありません**。スクリプトは`~/.claude.json`内にネストしたプロジェクトごとの項目を読みません。それらには`claude mcp get <name>`を使います。

助けを求めるときに、設定をチャットや公開issueに貼らないでください。トークンが含まれるかもしれません。代わりにチェッカーの出力行を共有します。

## 起動コマンドそのものを試す

`command`と`args`をターミナルにコピーします。[ローカルサーバーのガイド](https://modelcontextprotocol.io/docs/develop/connect-local-servers)もまさにこれを勧めています。起動して入力を待つなら良い兆候です。エラーはたいてい、Node.jsのように何が足りないかを教えてくれます。パッケージはあなたの権限で動くので、信頼できるものだけを実行してください。

ターミナルでは動くのにクライアントでは動かない場合は、環境を比べます。

- stdioサーバーは限られた環境変数しか引き継ぎません。必要なものは`env`で渡します。
- クライアントがプログラムを見つけられないことがあります。`which npx`（macOS、Linux）を実行し、`command`にフルパスを使います。
- `claude mcp get <name>`が表示するコマンドが意図どおりか確認します。CLIから追加するときは、`--`でClaudeのオプションとサーバーコマンドを区切る必要があります。

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package`と`YOUR_KEY`はプレースホルダーです。リモートサーバーは、そのURLに`curl -I`すると応答の有無がわかります。`401`や`403`は認証が必要という意味で、`404`や`405`でもサーバーは動いている場合があります。多くのエンドポイントはPOSTしか受け付けないためです。PowerShellでは`curl.exe`を使います。

## 変更を反映してログを読む

Claude Codeはセッション開始時に`.mcp.json`を読むので、終了して開始し直します。以前プロジェクトサーバーを拒否した場合は`claude mcp reset-project-choices`を実行します。Claude Desktopではアプリを完全に終了してください。ウィンドウを閉じるだけでは不十分です。

Claude Codeで初回起動が遅い場合は、起動の上限（ミリ秒）を引き上げます。

```bash
MCP_TIMEOUT=60000 claude
```

Claude DesktopのMCPログは次の場所に書かれます。

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log`には接続のイベントと失敗が記録されます。`mcp-server-NAME.log`にはそのサーバーのstderrが入り、これはエラーだけではありません。ログには個人情報が含まれることがあるので、共有前に読んでください。

## 深掘り

**stdoutはプロトコルのものです。** stdioサーバーはstdoutにログを出してはいけません。紛れ込んだ`print()`一つでメッセージが乱れることがあります。ログはstderrへ出します。

**クライアントなしでテストする。** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)はサーバーに直接接続します。

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

確認した時点では、Node.js 22.23.4+、24.22.1+、26.12.1+のいずれかが必要でした。Inspectorは接続できてクライアントができないなら、設定、環境、クライアントのログを調べます。両方失敗するならサーバーを調べます。また、Inspectorのドキュメントは、Inspectorが`env`の秘密情報を保存する場合があると警告しているので、先にその注意を読んでください。

**`.mcp.json`の変数。** Claude Codeは`command`、`args`、`env`、`url`、`headers`内の`${VAR}`と`${VAR:-default}`を展開します。これでチームはトークンをコミットせずにファイルをコミットできます。既定値のない未設定の変数は文字列のまま残り、警告が出ます。[MCPリファレンス](https://code.claude.com/docs/en/mcp)を参照してください。

**接続できても安全とは限りません。** ツールの結果はモデルが読むテキストです。[エージェント](@guide:agents)に書き込み権限を与える前に、[プロンプトインジェクション](@guide:prompt-injection)のリスクと[AIを安全に使う](@guide:safety)習慣を確認してください。

## よくある質問（FAQ）

### Claude Desktopでは動くのにClaude Codeで動かないのはなぜですか？

読むファイルが違います。Claude Codeにもサーバーを追加してください。macOSやWSLでは、`claude mcp add-from-claude-desktop`で項目を取り込めます。

### 編集しても何も変わらないのはなぜですか？

パスを確認してからクライアントを再起動します。Claude Codeでは`claude mcp list`を実行し、解析の警告を探します。不正な項目は飛ばされ、他は読み込まれます。

### チェックに通ればサーバーは接続できますか？

いいえ。このスクリプトはテキストを読むだけです。認証情報、パッケージ、ネットワーク、プロトコルの問題には、コマンドの試行、ログ、Inspectorが必要です。

### APIキーはどこに置くべきですか？

自分だけが読めるファイルなら`env`、Claude Codeなら`${VAR}`参照の後ろに置きます。共有する`.mcp.json`にはこちらを選びます。本物のキーは決してコミットせず、誤って共有したキーは失効させてください。
