---
id: python-venv
title: AIスクリプトを動かすためのPython仮想環境（venv）
description: システムのPythonに手を加えず、仮想環境でAIスクリプトを実行します。判断の流れ、正確なコマンド、オフラインの確認プログラムを紹介します。
order: 230
category: workflows
tags: コーディング|初心者|Python
tagkeys: coding|beginners
flow: 判断する>venvを作る>有効化する>インストール>一覧を保存
glance: 作成=python3 -m venv .venv|確認=sys.prefix != sys.base_prefix|壊れたら=削除して作り直す
anchors: Python 仮想環境|python venv|externally managed environment|pip install AIスクリプト
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: 初心者
value: venvかpipxか何も使わないかを決める判断の流れと、どのインタープリターが分離されているかを確かめる実行可能なオフラインスクリプト。
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

よくある間違いは、AIスクリプトのための`pip install`を、パソコンがすでに使っているPythonに直接実行することです。解決策は、**プロジェクトごとに専用の仮想環境を用意する**ことです。プロジェクトのフォルダーで`python3 -m venv .venv`で作成し、`source .venv/bin/activate`（Windowsでは`.venv\Scripts\activate`）で有効化してから、`python -m pip install`でインストールします。何かが壊れたら、`.venv`を削除して作り直します。

仮想環境は、インストールしたパッケージ専用の置き場を持つフォルダーです。[Pythonのvenvドキュメント](https://docs.python.org/3/library/venv.html)は、既定で元のインストールのパッケージから分離されると述べています。そのため、あるプロジェクトは、他のプロジェクトから見えるものを変えずに、必要なバージョンのライブラリを持てます。

ただし、セキュリティ用のサンドボックスではありません。中で動くスクリプトは、自分の権限でファイルを読み、ネットワークを使えます。実行する前に[AIが書いたコードをレビュー](@guide:review-ai-code)してください。

## 何が必要かを判断する

上から順に質問をたどり、最初の「はい」で止まります。

```text
1. どこからでも使いたいコマンドラインアプリ（ライブラリではない）を入れますか？
   はい -> pipx を検討する
2. pip が "externally managed" というメッセージで拒否しましたか？
   はい -> venv を作る。無理やり入れない
3. 使い捨ての実験ですか？
   はい -> 一時フォルダーに venv を作り、後で削除する
4. スクリプトは標準ライブラリ以外を import しますか？
   はい -> プロジェクトごとに venv を1つ
5. 標準ライブラリだけですか？
   はい -> venv は任意
```

| 状況 | 選択 | 理由 |
| --- | --- | --- |
| ライブラリ経由でAIサービスを呼ぶスクリプト | プロジェクト内のvenv | バージョンがプロジェクトにとどまる |
| 2つのプロジェクトが同じライブラリの別バージョンを必要とする | venvを2つ | 1つの環境に入るのは1バージョン |
| フォーマッターのような完成したツール | pipx | アプリごとに環境を作ってくれる |
| 標準ライブラリだけの短いスクリプト | 不要、またはvenv | インストールするものがない |

[pipx](https://pipx.pypa.io/stable/)は、コマンドとして実行するアプリケーション向けです。自分のコードがライブラリをimportするプロジェクトの環境の代わりにはなりません。

## 環境を作って有効化する

macOSとLinuxの場合は次のとおりです。

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShellの場合は次のとおりです。

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

従来のコマンドプロンプトでは`.venv\Scripts\activate.bat`を実行します。fishシェルでは`source .venv/bin/activate.fish`を使います。`requests`はあくまで例のパッケージで、インストールにはネットワーク接続が必要です。

PowerShellが有効化スクリプトの実行を拒否する場合、Pythonのドキュメントは、自分のユーザーに対して許可が必要になることがあると述べています。

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

これは、自分のアカウントのWindowsのセキュリティ設定を変更します。職場のパソコンでは、先に管理者に確認するか、後述のように有効化を省略してください。

作業が終わったら`deactivate`と入力します。次回は有効化するだけでよく、作り直しや再インストールは不要です。

単なる`pip`ではなく`python -m pip`と書くのは良い習慣です。`python`が指すインタープリターにインストールされるので、確認するのはその1点だけで済みます。

## 有効化が邪魔なときは省略する

有効化はターミナルでの便利機能にすぎません。ドキュメントによると、代わりに環境のインタープリターをフルパスで呼び出せます。

```bash
.venv/bin/python my_script.py
```

Windowsではパスは`.venv\Scripts\python.exe`です。これは、誰も`activate`を入力しない定期実行ジョブやエディタのタスクで便利です。エディタでは`.venv`内のインタープリターを選び、実行ボタンがターミナルと同じものを使うようにします。

## 実際に使っているPythonを確認する

「モジュールが見つからない」という混乱の多くは、インストールしたインタープリターと実行するインタープリターが違うことが原因です。ドキュメントにある判定方法は、仮想環境内では`sys.prefix`が`sys.base_prefix`と異なる、というものです。

次のプログラムは標準ライブラリだけを使い、オフラインで動きます。現在のインタープリターがvenv内かを報告し、pipなしの一時的な環境を作り、そのインタープリターに同じ質問をして、削除します。`venv_check.py`として保存してください。

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

`python3 venv_check.py`を実行します。有効化していない通常のインタープリターから起動した場合の出力は次のとおりです。

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

環境の中で実行すると、1行目は`True`になります。3行目は、システム全体のパッケージが新しい環境からは見えないことを示しています。

## 依存関係を保存して再構築する

環境は使い捨てです。ドキュメントは、移動やコピーをせず、Gitにも登録しないよう述べています。残すのはパッケージの一覧です。

```bash
python -m pip freeze > requirements.txt
# 後で、または別のパソコンで、新しい venv の中で
python -m pip install -r requirements.txt
```

[pip freezeのリファレンス](https://pip.pypa.io/en/stable/cli/pip_freeze/)によると、出力はインストール済みパッケージをrequirements形式で列挙したものです。また、これはロックファイルでも依存関係の解決結果でもないと述べています。あるシステムで作った一覧は、別のシステムでは変更が必要になることがあります。

Python 3.13以降、`venv`は環境内にGit用の`.gitignore`を書き込みます。それより古いバージョンでは、プロジェクトの除外ファイルに`.venv/`を追加してください。チェックポイントについては[AIコーディングのGit](@guide:git-for-ai-coding)を参照してください。

AIスクリプトはAPIキーを必要とすることがよくあります。コードや`requirements.txt`に書き込まず、`.venv`内にも置かないでください。[APIキーを安全に保管する方法](@guide:api-key-safety)に従ってください。

## pipが「外部で管理されている」と言うとき

一部のOSは、仮想環境の外ではpipがインストールしないように、Pythonに印を付けています。[パッケージングの仕様](https://packaging.python.org/en/latest/specifications/externally-managed-environments/)によると、それらのパッケージは別のツール（通常はシステムのパッケージマネージャー）が管理しています。

`--break-system-packages`には手を出さないでください。仕様はこの上書きを危険なものと扱い、ツールを混在させると最悪の場合OSが壊れると警告しています。代わりにvenvを作りましょう。コマンドラインアプリにはpipxを使います。

権限エラーを回避するための`sudo pip install`も避けてください。システムが自分の管理下にあると想定している場所にファイルを置いてしまいます。

## よくある問題を直す

| 症状 | 考えられる原因 | 対策 |
| --- | --- | --- |
| インストール後に`ModuleNotFoundError` | 別のインタープリターに入れた | 確認プログラムを実行し、`python -m pip`で入れ直す |
| フォルダー名を変えたら環境が壊れた | 環境は移動できない | `.venv`を削除して作り直し、一覧から再インストール |
| Pythonの更新後に動かなくなった | 古い元のPythonを指している | 作り直す |
| macOSやLinuxで`python`が見つからない | コマンドは`python3` | `python3`で作成する。有効化後は`python`が使える |
| パッケージのビルド中にインストール失敗 | Pythonのバージョンやビルドツール | 最初のエラー行とパッケージの要件を読む |

AIツールに助けを求めるときは、エラーの正確な内容と`python --version`の出力を伝えます。キーや個人的なパスは先に取り除いてください。

## もらったスクリプトを実行する前に

同僚、チュートリアル、アシスタントのどれから来たものでも、新しいスクリプトは次の順序で扱います。

まず、冒頭のimport行を読みます。標準ライブラリに含まれないものはインストールが必要なので、そもそも環境が必要かどうかが分かります。インストールする名前とimportする名前は異なることがある点に注意してください。インストール名は推測せず、ライブラリ自身のドキュメントから確認します。

次に、インストール前に各パッケージ名をよく見ます。打ち間違いや架空の名前は存在しないかもしれず、信頼するつもりのない誰かのものかもしれません。仮想環境は、悪質なパッケージからは守ってくれません。

最後に、環境を作り、スクリプトに必要なものだけをインストールして、データのコピーに対して実行します。うまくいったら、使ったPythonのバージョンを短くメモして、パッケージ一覧をコードのそばに保存します。半年後の自分を含め、次の人が推測せずに済みます。

## まとめ

- プロジェクト1つに`.venv`フォルダー1つ。最初のインストールの前に作ります。
- どのインタープリターに入るか分かるよう、`python -m pip`でインストールします。
- `requirements.txt`は残し、`.venv`は使い捨てと考えます。
- 仮想環境が分けるのはパッケージであって、権限ではありません。
- システムが管理するPythonに無理にインストールしないでください。

## 深掘り

**分離の仕組み：** 環境には`pyvenv.cfg`ファイルがあります。`--system-site-packages`を付けて作らない限り、`include-system-site-packages`の項目は`false`です。

**最初から新しいpipを使う：** `python3 -m venv --upgrade-deps .venv`は、環境の作成時にpipを更新します。ネットワーク接続が必要です。

**次に読むもの：** スクリプトがホスト型のモデルを呼ぶなら、[429エラーに備えたバックオフ再試行](@guide:rate-limit-429)を追加しましょう。自分のマシンでモデルを動かしたいなら、[AIモデルのオフライン実行](@guide:local-llm)をご覧ください。データ処理のスクリプトなら、[乱れたCSVの整理](@guide:clean-csv)を試せます。アシスタントと一緒にスクリプトを書くなら、[安全な最初のClaude Codeセッション](@guide:claude-code)から始めましょう。

## よくある質問（FAQ）

### スクリプトごとに新しい仮想環境が必要ですか

いいえ。プロジェクトごとに1つ使います。同じライブラリを使う複数のスクリプトは、1つの環境を共有できます。

### .venvフォルダーは削除してもよいですか

はい、自分のファイルが中になければ問題ありません。コードは`.venv`の外に置き、パッケージ一覧を残しておけば、いつでも作り直せます。

### venvは別のバージョンのPythonをインストールしますか

いいえ。すでにあるPythonを土台に作られます。別のバージョンが必要なら、先にそのインタープリターをインストールし、それを使って環境を作ります。

### 仮想環境があれば、正体不明のスクリプトを安全に実行できますか

いいえ。分けるのはパッケージだけです。スクリプトもインストールしたパッケージも、自分のユーザー権限で動きます。
