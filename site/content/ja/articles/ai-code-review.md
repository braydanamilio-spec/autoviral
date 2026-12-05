---
id: review-ai-code
title: AIが書いたコードを信用する前にレビューする方法
description: AIが書いたコードは順番を決めて確認します。範囲、テスト、依存関係、危険な行、そして自分で動かした挙動。Pythonの差分スキャナー付き。
order: 221
category: workflows
tags: コードレビュー|コーディング
tagkeys: code-review|coding
flow: 範囲を確認>テストを確認>パッケージを確認>行を読む>実行する
glance: 最初に読む=変更ファイル一覧|危険信号=消されたテスト|証拠=自分で実行した
anchors: AI生成コードのレビュー|AIコードのレビュー方法|AIのコードは信用できるか|AIコードレビューのチェックリスト
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: 中級者
value: 中止条件つきのレビュー順序と、先に読むべき差分の行を示す標準ライブラリだけのPythonスキャナー。
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AIツールがいくつかのファイルを変更して、すべて動くと報告してきました。信用する前に、**5つを順番に確認してください。変更の範囲、テスト、新しい依存関係、危険な行、そして自分で実行したときの挙動**です。どれか1つでも不合格なら、そこで止めて差し戻します。説明できないコードは受け入れないでください。

このページは変更を判断する方法を扱います。どのツールが書いたかには左右されません。先に元に戻す手段が必要なら、[Gitのチェックポイント](@guide:git-for-ai-coding)を作ってください。

## レビューのチェックリスト

- 変更されたファイルは作業内容と一致し、説明のつかない追加がない。
- テストが削除、スキップ、弱体化されていない。
- 新しい依存関係はすべて実在し、意図したもので、必要である。
- 秘密情報、無効化されたセキュリティチェック、黙って握りつぶされるエラーがない。
- 変更されたすべての行を自分の言葉で説明できる。
- テストを実行し、不正な入力を含めて機能を試した。

この順番には意図があります。前の方の確認は短時間で済み、細かく読む時間を使う前に変更を却下できます。

## 1. 範囲を確認する

```bash
git status --short
git diff HEAD --stat
```

追跡されていないファイルは`git status`には表示されますが、`git diff`には出ません。[git diffのマニュアル](https://git-scm.com/docs/git-diff)がコミット、ステージングエリア、追跡ファイルだけを比較すると示していることからも分かります。`git add -N .`で新しいファイルを差分に表示させ、読み終えたら`git reset -q`を実行します。resetはすべてのステージを解除し、ファイルはそのまま残します。省略しないでください。新しいファイルがこの方法で印を付けられただけの状態では、`git restore --staged --worktree`と`git reset --hard`がそのファイルを削除し、`git stash`は失敗します。ツールがすでにコミットしていた場合は、`git diff <checkpoint>..HEAD --stat`を使います。

各ファイルについて、なぜ変更が必要だったのかを問います。バグ修正が設定の書き換えやフォルダ全体の整形、ビルドスクリプトの編集まで含んでいれば、質問する価値があります。大きく混在した変更はレビューが困難です。無関係な部分を取り除くか、別々のコミットに分けるよう依頼してください。

## 2. コードより先にテストを確認する

まずテストの変更を開きます。[GitHubのAI生成コードレビューのガイド](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)は、ビルドを通すために削除やスキップされたテストを特に警告しています。誤った出力に合わせて期待値が変えられていないか、テスト対象そのものがモックに置き換わっていないかにも注意します。

[Googleのレビュアー向けガイド](https://google.github.io/eng-practices/review/reviewer/looking-for.html)は、コードが壊れたらテストが本当に失敗するかを問います。直接確かめられます。修正を元に戻し、新しいテストは残して実行します。それでも通るテストは、修正について何も証明しません。

テストが通っても、テストしたケースが通ると分かるだけです。コードとテストを同じツールが書いた場合、同じ誤解を共有している可能性があります。コードではなく要件から取ったケースを、少なくとも1つ自分で追加してください。

## 3. 新しい依存関係をすべて確認する

`requirements.txt`、`pyproject.toml`、`package.json`などと、新しいimport行を確認します。生成されたコードは、存在しないパッケージや関数の名前を挙げることがあります。GitHubのガイドはスロップスクワッティング（slopsquatting）にも触れ、偽物や悪意あるパッケージを使う理論上の攻撃だとしています。懸念は、モデルがよく作り出す名前で誰かがパッケージを公開することです。

インストール前に、公式レジストリでそのパッケージを探します。つづり、プロジェクトのソースへのリンク、保守状況、ライセンスを確認してください。実在するだけでは不十分です。悪意あるパッケージも実在するからです。標準ライブラリや、すでに使っているパッケージで足りないかを問いましょう。

## 4. スキャンしてから危険な行を読む

下のスクリプトは差分を読み、先に注意すべき行を示します。標準ライブラリだけを使い、オフラインで動き、あなたのコードは実行しません。

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

`diff_scan.py`として保存し、引数なしで`python3 diff_scan.py`を実行すると、組み込みサンプルをスキャンします。

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

次に、差分をプロジェクトの外に書き出して、自分の変更で実行します。

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

削除行の番号は古いファイル、追加行の番号は新しいファイルを指します。`dependency-file`の項目はファイル全体を指摘するので0になります。

これはパターンマッチであり、セキュリティツールではありません。ロジックの誤り、多くの秘密情報、多くの言語を見落とし、無害な行を指摘することもあります。書き換えられたアサーションは、新しいものに問題がなくても`test-removed`と表示されます。**報告が空でも、コードが安全という意味ではありません。** 差分ファイルに個人情報などが含まれうる場合は、後で削除してください。

### スキャナーが判断できない部分を読む

次に差分全体を読みます。新しいロジックごとに問います。

- 空、欠落、非常に大きい、悪意のある入力ではどうなるか。
- ユーザー入力はどこでデータベースクエリ、シェルコマンド、ファイルパス、ウェブページに届くか。
- 誰がこれを呼び出せるのか。その確認はどこにあるか。
- ネットワーク呼び出しやファイル書き込みが途中で失敗したらどうなるか。
- プロジェクトのどこかにすでに同じものがないか。

複雑さも指摘事項です。Googleのガイドは、読み手がすぐに理解できないコードを複雑すぎると見なし、まだ必要のないもののために作ることを戒めています。よりシンプルな版を求めてください。

## 5. 自分で実行する

自分のターミナルでテストを実行します。それから利用者と同じように機能を使います。通常のケース、空の入力、型の誤り、同じ操作の繰り返しです。本番のデータや認証情報ではなく、テスト用のものを使ってください。

「すべてのテストが通りました」というメッセージは主張にすぎません。画面に出る出力が証拠です。テストがないプロジェクトでは、試した手順と結果を書き留め、次の変更後に繰り返せるようにします。モデルを呼び出す機能には、[初心者向けLLM評価](@guide:llm-eval)のように固定の例をいくつか用意すると役立ちます。

未知のコードを実行すること自体にリスクがあります。何かを実行する前にインストールスクリプトや新しいシェルコマンドを読み、本物の秘密情報がない隔離環境を優先してください。

## 修正ではなく却下すべき場合

説明できない、作業範囲をはるかに超えている、理由なくテストが弱められている、直すより書き直した方が早い、という場合は差し戻すか、最初からやり直します。理由は具体的に伝えます。「負の金額のテストが削除されているので、復元して関数を修正してください」のように。

労力はリスクに合わせます。コピーしたデータで動かす使い捨てスクリプトは軽い確認で足ります。ログイン、支払い、権限、データ削除、マイグレーションには、その分野を知る人が必要です。自分がその人でなければ、そう伝えて依頼してください。

## 深掘り：2人目のレビュアー

新しいレビュアーが役立つのは、コードを生んだ推論をたどっていないからです。[Claude Codeのベストプラクティス](https://code.claude.com/docs/en/best-practices)は、新しいサブエージェントで差分をレビューする方法を説明し、問題を探すよう頼まれたレビュアーは何かを見つけがちだとも警告しています。正しさに影響する不備を報告するよう依頼し、指摘は一つずつ自分で確認してください。

モデルのレビュアーも、[AIのハルシネーション](@guide:hallucination)で述べる理由で、自信たっぷりに間違うことがあります。目が一組増えるだけで、責任を負ってはくれません。コード内のコメントや文書がレビュアーを誘導しようとすることもあります。[プロンプトインジェクション](@guide:prompt-injection)で説明しています。

アシスタントを選ぶには、自分の課題で[同じコーディングテスト](@guide:chatgpt-vs-claude-coding)を実行してください。計画と変更の読み方の習慣には、[Claude Codeチートシート](@res:claude-code)を手元に置き、ターミナルでの作業が初めてなら[最初のセッションの実習](@guide:claude-code)を参照してください。

## よくある質問（FAQ）

### 初心者でもAIのコードをレビューできますか？

範囲、削除されたテスト、新しいパッケージ、挙動は確認できます。ツールに行の説明を求め、その説明を公式ドキュメントで確認してください。セキュリティやお金が関わる場合は、経験のあるレビュアーに頼みます。

### テストが通れば十分ですか？

いいえ。テストは書かれたケースしかカバーしません。何を検証しているかを読み、自分のケースを加え、手で機能を試してください。

### AIに自分のコードをレビューさせるべきですか？

特に新しいセッションなら、いくつかのミスを見つけることがあります。結果は提案として扱います。あなた自身の読解とテスト実行の代わりにはなりません。

### 一度にどれくらいのコードをレビューすべきですか？

完全に理解できる程度の少なさです。集中が切れるなら、より小さな変更を依頼してください。大きな1つより小さな複数のコミットの方が、確認も取り消しも簡単です。
