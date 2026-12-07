---
id: git-for-ai-coding
title: AIコーディングのGit｜チェックポイントと安全な取り消し
description: AIコーディングツールのためのGit基礎。エージェントを動かす前にコミットし、編集・新規ファイル・誤ったコミットを適切なコマンドで取り消します。
order: 220
category: workflows
tags: git|コーディング|取り消し
tagkeys: git|coding
flow: チェックポイント>ツールに作業させる>差分を読む>残すか戻す>検証する
glance: ツール実行前=ブランチでコミット|新規ファイル=restoreでは残る|対象外=無視ファイル
anchors: AIコーディングのGit|AIのコード変更を元に戻す|AI実行前のgitチェックポイント|git restoreとrevertの違い
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: 初心者
value: 状況別の取り消し表と、各取り消しコマンドを一時リポジトリで実証し、何が残るかも示す標準ライブラリのPythonデモ。
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AIコーディングツールを安全に使うには、**ツールが触る前に作業状態をコミットし、別のブランチで作業し、差分を読み、それから残すか戻すかを決めます**。追跡ファイルの未コミットの編集には`git restore`を使います。新規ファイルは`git clean -n`でプレビューします。すでに作ったコミットには`git revert`を使います。コミットがあなたのチェックポイントです。Gitが追跡していないものは、その対象外です。

このページはGitだけを扱うので、フォルダ内のファイルを編集するどのツールにも当てはまります。ツール固有の手順は[Claude Codeの最初のセッション](@guide:claude-code)を参照してください。変更の良し悪しを判断するには[AIが書いたコードのレビュー方法](@guide:review-ai-code)を読んでください。

## ツールを動かす前にチェックポイントを作る

プロジェクトフォルダで次を実行します。

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

2回目の`git status`が重要です。`git add -A`は無視されていないすべての変更をステージするので、コミット前に一覧を読んでください。`.env`ファイル、鍵、大きなデータファイルがあれば、`git restore --staged <file>`でステージを解除し、`.gitignore`に追加します。まだコミットが一つもない新しいリポジトリでは、このコマンドには復元元がないので、代わりに`git rm --cached <file>`を使います。鍵をすでにコミットしてしまった場合の対応は、[APIキーを安全に保管する方法](@guide:api-key-safety)で説明しています。

コミットするものがなければ、チェックポイントはすでにあります。最新のコミットです。`git log --oneline -1`で短いハッシュを控えてください。新しいブランチを使えば、ツールが試行錯誤する間も本流はそのままです。

依頼は小さく保ちます。1コミット1作業なら、丸ごと受け入れるか却下するしかない大きな変更の代わりに、戻れる地点がたくさんできます。

## 実際に何が変わったかを見る

```bash
git status --short
git diff HEAD
git diff --staged
```

[git diffのマニュアル](https://git-scm.com/docs/git-diff)によると、素の`git diff`はファイルとステージングエリアを、`--staged`はステージングエリアと直前のコミットを比較し、`git diff HEAD`は両方をまとめて表示します。どれも未追跡ファイルは表示しません。新しいファイルは`git status`には出ますが差分には出ません。`git add -N <file>`で印を付けると内容が表示されます。**その後、`git restore --staged <file>`で印を外してください。** 印がある間、Gitはそのファイルをステージングエリアの一部と扱います。`git restore --staged --worktree`と`git reset --hard`はディスクから削除し、`git stash`は失敗します。

シェルコマンドを実行するツールは、自分でコミットすることもあります。`git log --oneline`も確認してください。作業がすでにブランチにコミットされていれば、`git diff <checkpoint>..HEAD`でチェックポイントと比較します。

## 被害の内容に合う取り消し方を選ぶ

| 状況 | コマンド | 残るもの |
| --- | --- | --- |
| 追跡ファイル1つが誤り、未コミット | `git restore --staged --worktree -- path` | ほかのすべての変更 |
| 追跡ファイルの編集がすべて誤り | `git restore --staged --worktree -- .` | 未追跡ファイルと無視ファイル |
| 不要な新規ファイル | `git clean -nd`、次に`git clean -fd` | 無視ファイル |
| まだ決められないが、きれいなフォルダにしたい | `git stash push -u` | 無視ファイル |
| 誤ったコミット、履歴は残したい | `git revert <commit>` | 後のコミット |
| 古いコミットから1ファイルだけ必要 | `git restore --source=<commit> -- path` | ステージングエリア |
| ブランチ全体が行き止まり | commitかstash、次に`git switch -` | 後で戻れるブランチ |

### 未コミットの編集

オプションなしの[`git restore`](https://git-scm.com/docs/git-restore)は、ステージングエリアから作業ツリーを復元します。ツールがすでに編集をステージしていた場合、戻るのはチェックポイントではなくステージされた版です。`--staged --worktree`を付けると、両方を直前のコミットから戻します。すでにステージされた新規ファイルは、直前のコミットに含まれないため、このコマンドで削除されます。自分の未コミットの編集も上書きするので、先にチェックポイントが必要なのです。

### 新規ファイル

restoreでは未追跡ファイルは消えません。[`git clean`](https://git-scm.com/docs/git-clean)は消し、しかも元に戻せません。必ず`git clean -nd`で予行し、名前を一つずつ読んでください。安易に`-x`を付けないでください。無視ファイルまで削除します。そこはローカル設定が置かれがちな場所です。

### 削除せずに退避する

[`git stash push -u`](https://git-scm.com/docs/git-stash)は追跡中の変更と未追跡ファイルを保存し、フォルダをきれいにします。`git stash pop`で戻します。popで競合が起きても、Gitはstashの項目を残すので、解決中に何かが失われることはありません。

### コミット

[`git revert`](https://git-scm.com/docs/git-revert)は、以前のコミットを打ち消す新しいコミットを記録します。作業ツリーがきれいである必要があります。履歴は追加されるだけなので、すでにpushした作業にはこれが適切です。

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset)はブランチを戻し、追跡ファイルを上書きします。未コミットの変更は失われます。マニュアルは未追跡ファイルも上書きする可能性があると警告しています。`git status`を確認し、本当にそうしたい場合だけ使ってください。

## 落としたコミットを回復する

resetでコミットを消してしまったら、[reflog](https://git-scm.com/docs/git-reflog)を見ます。

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}`は、HEADが1回前に移動する前の位置です。さらに移動した後は、一覧から正しい行を選んでください。reflogはそのクローンだけのもので、項目には期限があります。マニュアルでは、到達不能な項目はデフォルトで30日、到達可能な項目は90日です。コミットには役立ちますが、一度もコミットしていない作業のバックアップではありません。

## 使い捨てリポジトリで確かめる

これを`undo_demo.py`として保存します。Pythonと`git`が必要で、標準ライブラリだけを使い、オフラインで動き、自分用の一時フォルダを作って最後に削除します。グローバルのGit設定は無視し、自分のプロジェクトには触れません。

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

`python3 undo_demo.py`を実行します。成功すると次のように表示されます。

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

最後の行を見てください。スクリプトは`.env`を変更し、どの手順でも古い値は戻りませんでした。Gitがその値を持っていなかったからです。設定ファイルが重要なら、危険なセッションの前にプロジェクトの外へコピーしてください。

## Gitのチェックポイントが対象にしないもの

- `.gitignore`に書かれた`.env`やローカルデータベースなどの無視ファイル。
- グローバル設定を含む、リポジトリフォルダの外のすべて。
- コマンドの影響：データベースの変更、送信したメール、デプロイしたリリース、インストールしたパッケージ。
- すでにpushされ、他人が取得した可能性のあるコミット。
- 漏れた秘密情報。ファイルを削除しても鍵は安全に戻りません。失効させてください。

これらの防御はもっと前の段階にあります。ツールが実行できることを制限し、本物の認証情報を近づけないでください。ツールが読むテキストがツールを誘導しようとすることもあり、[プロンプトインジェクション](@guide:prompt-injection)のページで説明しています。一般的な習慣は[AIの安全な使い方](@guide:safety)にあります。

## 深掘り：組み込みのチェックポイントとプロジェクトのルール

独自の復元ポイントを持つツールもあります。Claude Codeの[checkpointingのページ](https://code.claude.com/docs/en/checkpointing)は、`/rewind`がファイル編集ツールで編集されたファイルを復元すると述べています。シェルコマンドだけで変更されたファイルは追跡されず、チェックポイントはバージョン管理の代わりではないと同ページにあります。ほかのツールは異なるので、元に戻すボタンに頼る前にドキュメントを読んでください。

ツールが読む場所にGitのルールを書くこともできます。たとえば「確認せずにコミットやpushをしない」です。[CLAUDE.md設定ガイド](@guide:claude-md-project-setup)は、あるツールでの方法を示しています。指示は錠ではないので、後で`git log`を確認してください。[Claude Codeチートシート](@res:claude-code)には、セッションのコマンドとGitの習慣が並んでいます。

## よくある質問（FAQ）

### GitHubは必要ですか？

いいえ。ここのコマンドはすべて`git init`で始めたローカルリポジトリで動きます。リモートは別の場所にコピーを増やし、ディスク故障に役立ちますが、pushしたものしか含みません。

### restore、revert、resetの違いは？

`restore`はファイルの内容を変えます。`revert`は以前のコミットを打ち消す新しいコミットを追加します。`reset`はブランチのポインタを動かし、`--hard`ではファイルも上書きします。

### AIツールにGitコマンドを実行させるべきですか？

`git status`や`git diff`などの読み取りコマンドは低リスクです。`commit`の許可は考えてから、`push`、`reset`、`clean`は厳しくしてください。影響を戻すのが難しいか不可能だからです。

### チェックポイントを忘れた場合、変更を戻せますか？

一部は可能です。追跡ファイルは直前のコミットに戻せますが、その中の自分の未コミットの作業も捨てられます。何も失わないように先に`git stash push -u`を実行し、必要なものを取り出してください。
