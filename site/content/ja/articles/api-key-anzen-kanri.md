---
id: api-key-safety
title: APIキーを安全に保管する方法と漏えい時の対応
description: APIキーを安全に保管する方法。環境変数、.envファイル、Gitの確認、ローテーション、漏えい対応を、今すぐ実行できる標準ライブラリのPythonスキャナー付きで解説します。
order: 211
category: workflows
tags: APIキー|セキュリティ|Git
tagkeys: api-keys|ai-security
flow: キーをコードに書かない>.envを無視する>ファイルと履歴を調べる>キーを制限する>ローテーションか失効
glance: 漏えいしたキー=まず失効|.gitignore=未追跡ファイルのみ|共有=名前だけ、値は決して渡さない
anchors: APIキー 安全な保管|APIキー 漏えい|.envファイル git|APIキー ローテーション
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: 初心者
value: 一致した値を決して表示しない標準ライブラリ製スキャナー、追跡済み.envに対する検証済みのGit手順、漏えい対応の手順書。
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

プロジェクトをプッシュしようとして、コードの中にAPIキーがあることに気づいた。そんなときのために覚えておきたいのは、APIキーを安全に保管するには、**ソースコードに書かず、環境変数かシークレットマネージャーから読み込み、キーを含むファイルは決してコミットせず、各キーに与える権限をできるだけ小さくする**ことです。キーがすでにコミット、チャット、スクリーンショットに含まれてしまったなら、最初に失効させてください。後片付けはその次です。

APIキーは、プログラム用のパスワードのように働きます。キーを持つ人は、その権限の範囲内であなたとして操作できます。つまり、あなたのアカウントに料金が発生したり、データにアクセスされたりする可能性があります。

## キーの置き場所を選ぶ

| 置き場所 | 適した用途 | 主な弱点 |
| --- | --- | --- |
| ソースコードに直接記述 | なし | コピーやコミットのたびに一緒に広がる |
| 環境変数 | ローカルのスクリプト、単純なサービス | そのプロセスと子プロセスから見える |
| Gitで無視する`.env`ファイル | 開発者1人のマシン | ディスク上の平文ファイル |
| シークレットマネージャー | チームと本番環境 | 準備の手間と独自のアクセス規則がある |

環境変数はハードコードより一歩進んだ方法ですが、金庫ではありません。[OWASPのチートシート](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)は、プロセス一覧、子プロセス、ログ、クラッシュダンプから露出する可能性があると警告しています。本番環境では、専用のシークレットマネージャーを使う価値があります。

## 環境変数を使う

bashまたはzshでは、次のコマンドでキーを画面に表示せず、値をコマンド履歴に残さずに読み込めます。

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

1行目を実行したあとにキーを貼り付けてEnterを押します。変数はそのシェルセッションの間だけ有効です。PowerShellでは`$env:DEMO_API_KEY = "YOUR_KEY_HERE"`で同じことができますが、履歴にその行が残る場合があります。

Pythonでは変数を読み込み、なければすぐに停止します。

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

[osのドキュメント](https://docs.python.org/3/library/os.html)が説明するとおり、Pythonはインタープリターの起動時に`os.environ`を取り込みます。あとから別のウィンドウで設定した変数は、すでに実行中のプログラムには現れません。

確認のためにキーを表示しないでください。存在するかどうかを表示します。

## コミットせずに.envファイルを使う

`.env`ファイルは`NAME=value`形式の行を並べたものです。Pythonの標準ライブラリは自動では読み込みません。POSIXシェルでは、単純なファイルを次のように読み込めます。

```bash
set -a
. ./.env
set +a
```

シェルはこのファイルをコードとして実行するため、自分で書いたか、中身をすべて確認したファイルだけを読み込んでください。空白やシェルの記号を含む値は引用符で囲みます。

次に、最初のコミットの前にファイルを保護します。

```text
# .gitignore
.env
.env.*
!.env.example
```

コミットするのは、`DEMO_API_KEY=YOUR_KEY_HERE`のように名前と偽の値だけを書いた`.env.example`です。チームのメンバーは必要な変数がわかり、秘密は一切持ち出されません。

### 落とし穴：Gitがすでに追跡しているファイル

[gitignoreのドキュメント](https://git-scm.com/docs/gitignore)には、すでに追跡されているファイルは影響を受けないと書かれています。あとから`.env`を`.gitignore`に追加しても何も変わりません。次のように確認して直します。

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

偽のキーを入れた使い捨てのリポジトリでこれを実行しました。ファイルが追跡されていたため、最初の確認では何も表示されませんでした。`git rm --cached`のあと、2回目の確認では一致したルールが表示されました。ログには古いコミットが残っていました。**ファイルを追跡対象から外しても、履歴からは消えません。**削除をコミットし、そのリポジトリが一度でも共有されたことがあれば、履歴にあるキーはすべて漏えいしたものとして扱ってください。チームには事前に知らせます。そのコミットをプルすると、Gitがメンバー自身の`.env`を削除することがあるので、バックアップしておく必要があります。

## プッシュ前にファイルをスキャンする

このスクリプトは標準ライブラリだけを使います。よくあるキーの形式を探し、ファイル名、行番号、種類を報告します。一致した文字列は決して表示しません。プロジェクトの外に`keyscan.py`として保存してください。

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

引数なしで実行すると、明らかに偽のキーを入れた一時ファイルで自己テストします。

```bash
python3 keyscan.py
```

実行したときの出力は次のとおりです。

```text
app.py:2: prefixed key
self-test passed
```

次に、プロジェクトを指定して実行します。

```bash
python3 keyscan.py path/to/project
```

終了コード1は、確認すべき行があるという意味です。誤検知も見落としもあると考えてください。このスクリプトが知っている形式はわずかで、大きなファイルは飛ばし、本物の`.env`ファイルは意図的に読み飛ばします。読むのは作業フォルダーであり、Gitの履歴ではありません。スキャン対象のフォルダー内にスクリプトを保存すると、スクリプト自身の偽テストキーが検出されます。

履歴から特定の文字列を探すには、Gitの`-S`オプションが使えます。その文字列の出現回数が変化したコミットを見つけます。

```bash
git log --all --oneline -S"sk-FAKE"
```

検索するのは、秘密ではない短い接頭辞にします。本物のキー全体をコマンドに入力すると、シェルの履歴に保存されてしまいます。

## キーが漏えいしたら、この順番で

- プロバイダーの管理画面で**失効またはローテーションする**。[GitHubのガイド](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)は、これを履歴の掃除より先に置いています。
- 必要な権限だけを持つ**新しいキーを作り**、使っている場所を更新する。
- 身に覚えのないリクエストがないか、**利用状況とログを確認する**。見つかったらプロバイダーに連絡する。
- 現在のファイル、ログ、チケット、チャットのメッセージから**秘密を削除する**。
- **履歴の扱いを決める。**履歴の書き換えは影響が大きく、古いキーが無効になれば必須ではありません。
- 同じ経路から再び漏れないように**防止策を追加する**。

履歴の書き換えについて、GitHubは別ツールの`git-filter-repo`を案内しています。実行する前にページ全体を読んでください。コミットハッシュが変わり、古いクローンがデータを押し戻すこともあります。フォーク、クローン、キャッシュされた表示にコピーが残る場合もあります。そのため、ファイルやコミットの削除は、キーの失効の代わりには決してなりません。

## 必要になる前にローテーションを計画する

ローテーションとは、意図的にキーを差し替えることです。落ち着いて行う手順は、新しいキーを作る、配備する、リクエストが成功することを確認する、古いキーを失効させる、です。漏えいが疑われる場合は、併用期間を省き、何かが止まるとしてもすぐに失効させます。

各キーについて、名前、使っているサービス、管理者、保管場所を書き残します。値は決して書きません。そしてリスクに見合う見直し日を決めます。OWASPは、キーの権限と露出の度合いに合わせてローテーションの頻度を決めるよう勧めています。

## 深掘り

**被害範囲を小さくする。**プロジェクトごと、人ごとに1つのキーを使います。プロバイダーに利用上限の機能があれば設定し、その上限がリクエストを止めるのか、通知するだけなのかを確認します。[OpenAIの助言](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety)は、有効期限とIP許可リストにも触れています。

**キーをクライアントに置かない。**ブラウザやモバイルアプリに配布したものは、すべて取り出せます。アプリとプロバイダーの間に自分のサーバーを置いてください。

**プラットフォームにも監視させる。**GitHubによると、[シークレットスキャン](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)は公開リポジトリの全履歴を無料で対象にします。[プッシュ保護](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)は、対応している種類の秘密を含むプッシュをブロックできます。すべての秘密を認識するわけではなく、ブロックは回避も可能です。

**AIツールに注意する。**コーディングアシスタントはプロジェクト内のファイルを読むことがあります。[Claude Code](@guide:claude-code)ではdenyルールで`.env`の読み取りをブロックできます。[CLAUDE.mdのプロジェクト設定](@guide:claude-md-project-setup)と[Claude Codeのチートシート](@res:claude-code)も参照してください。ルールが制限するのはそのツールの読み取りであり、実行を許可したすべてのプログラムではありません。ツールサーバーについては、[MCPの設定エラー](@guide:mcp-config-errors)の記事で、値を共有せずに設定を共有する方法を紹介しています。エージェントが読むコンテンツには悪意ある指示が含まれることがあるので、[プロンプトインジェクション](@guide:prompt-injection)についても読んでおきましょう。

## このアドバイスが当てはまらない場合

このページは個人と小規模チーム向けです。規制対象の組織や大きな組織には通常、秘密の保管、ローテーション、事故報告の必須ルールがあります。それに従い、漏えいは速やかにセキュリティ担当に伝えてください。このスキャナーは学習用のツールで、保守されているスキャナーの代わりにはなりません。より広い習慣については、[AIを安全に使う](@guide:safety)と[安全なAI利用チェックリスト](@res:safety)をご覧ください。

## よくある質問（FAQ）

### 非公開リポジトリならキーを置いても安全ですか

いいえ。共同作業者、連携サービス、ローカルのクローンのすべてがコピーを持ちます。後で公開リポジトリになる可能性もあります。

### コミットをすぐ削除しました。それでもローテーションが必要ですか

はい。その間に誰がコピーしたかはわかりません。失効させて初めて、そのコピーは使えなくなります。

### .envファイルを暗号化すれば十分ですか

ディスクの紛失や共有フォルダーには役立ちます。ただしプログラムには平文の値が必要で、復号キーにも安全な置き場所が要ります。

### 同僚にチャットでキーを送ってもよいですか

避けてください。各自に専用のキーを発行するか、アクセスを記録するシークレットマネージャーで共有します。

### ログには何を残すべきですか

変数の名前と、存在したかどうかです。値は決して残さず、リクエストヘッダー全体の扱いにも注意してください。
