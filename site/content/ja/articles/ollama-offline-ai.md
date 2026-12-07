---
id: local-llm
title: OllamaでAIモデルをパソコンでオフライン実行
description: OllamaでAIをオフライン実行。インストール、モデルの取得、クラウド機能の無効化、メモリ使用の確認、PythonからのローカルAPI呼び出しを解説。
order: 210
category: basics
tags: Ollama|初心者|オフラインAI
tagkeys: local-llm|beginners
flow: Ollamaを入れる>モデルを取得>クラウドを切る>接続を切って試す>ローカルAPIを呼ぶ
glance: ローカルアドレス=127.0.0.1:11434|ネットが必要=ダウンロード時|メモリ確認=ollama ps
anchors: AIをオフラインで実行|ローカルLLM|Ollama|パソコンでAIモデルを動かす
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: 初心者
value: リモートモデルを拒否して速度を測る標準ライブラリだけのPythonクライアントと、メモリの見積もり、オフライン実証テスト。
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AIモデルをオフラインで動かすには、**Ollamaをインストールし、オンラインのうちにモデルを1つダウンロードし、クラウド機能を切ってから、そのモデルと自分のパソコン上でチャットします**。ダウンロードにはインターネットが必要です。[FAQ](https://docs.ollama.com/faq)によると、ダウンロード済みのローカルモデルを実行しても、プロンプトはOllamaに送られません。このページの以降では、手順、オフラインで動くことの確かめ方、ローカルモデルが期待外れになる場面を説明します。

モデルという考え方が初めてなら、先に[大規模言語モデルとは](@guide:llm-explained)を読んでください。ディスク上の1つのファイルが質問に答えられる理由を説明しています。

## ローカルモデルが適している場面

ローカルモデルにはトレードオフがあります。テキストの行き先を自分で管理できる代わりに、手軽さと、多くの場合は回答の質を手放します。

| 状況 | ローカルモデル | ホスト型アシスタント |
| --- | --- | --- |
| 安定した接続がない | 準備後は動く | 動かない |
| テキストを端末内に留める必要がある | クラウド機能を切れば適している | 承認済みの契約が必要 |
| 最も強力な回答が必要 | 劣ることが多い | 通常はこちらが有利 |
| 古い、または小さいパソコン | 遅いか読み込めない可能性 | 問題なく動く |
| 最新ニュースが欲しい | 単体では新しいことを知らない | 製品による |

最初に向いている作業は、段落の書き直し、短いメモの要約、コミットメッセージの下書き、コード片の説明です。どれも結果を自分で確認できる作業です。より広い比較は[どのAIモデルを使うか](@guide:choosing-an-ai-model)を参照してください。

## Ollamaをインストールしてモデルを1つ取得する

1. [クイックスタート](https://docs.ollama.com/quickstart)に従い、macOS、Windows、Linux向けのアプリをダウンロードします。[GitHubリポジトリ](https://github.com/ollama/ollama)にはターミナルでのインストールコマンドもあります。インストールスクリプトは、シェルに流し込む前に必ず読んでください。
2. アプリを開くか、ターミナルから起動します。
3. Ollamaのライブラリからモデルを選びます。小さいものから始めてください。
4. ダウンロードして実行します。`MODEL_NAME`はライブラリの正確な名前に置き換えます。

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

チャットを終えるには`/bye`と入力します。次のコマンドで手元のモデルを管理できます。

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls`はインストール済みモデルを一覧表示します。`ps`は今メモリに読み込まれているモデルを表示します。`stop`は1つをメモリから降ろし、`rm`はディスクから削除します。全コマンドは[CLIリファレンス](https://docs.ollama.com/cli)にあります。

モデルにはそれぞれ独自のライセンスがあります。Ollamaがオープンソースであることは、モデルの出力で何をしてよいかを決めません。仕事で使う前にモデルのライセンスを読んでください。

## 自分のパソコンに収まるか

大まかな見積もりには2つの数字が必要です。モデルのパラメータ数と、1つを保存するビット数です。重みはおよそ`パラメータ数 × ビット数 ÷ 8`バイトになります。

例として、70億パラメータを4ビットで保存する場合を考えます。7,000,000,000 × 4 ÷ 8で、約3.5 GBです。8ビットなら同じモデルに約7 GBが必要です。これは計算であり、実測ではありません。実際の使用量はこれより多くなります。実行中のプログラムと会話もメモリを使うためです。

ビット数を下げることを量子化と呼びます。ファイルは小さくなりますが、精度がある程度下がることがあります。選ぶ前に、自分の作業で回答を比べてください。

モデルを読み込んだら`ollama ps`を実行し、プロセッサの列を読みます。FAQの説明では、モデルがグラフィックメモリに完全に載っていれば「すべてGPU」、システムメモリにあれば「すべてCPU」、両方にまたがっていれば「分割」と表示されます。分割やCPUでの実行は、通常は遅くなります。

## クラウド機能を切って、確かめる

Ollamaはクラウドモデルも実行できます。それはオフラインではなく、プロンプトはパソコンの外に出ます。ローカル専用モードにする方法として、FAQは2つを示しています。`OLLAMA_NO_CLOUD=1`を設定するか、`~/.ollama/server.json`に次を書きます。

```json
{
  "disable_ollama_cloud": true
}
```

ファイルにすでに設定がある場合は、ファイルを置き換えずにこのキーを追加します。その後Ollamaを再起動します。クラウドモデルとWeb検索は使えなくなります。

1つのターミナルで変数を設定しても、メニューやサービスから起動したアプリには届かないことがあります。お使いのOS向けのFAQの手順に従ってください。

では、本当にオフラインで動くか自分で試します。

- オンラインのうちにモデルを取得し、一度実行する。
- Ollamaを完全に終了し、Wi-Fiを切り、LANケーブルを抜く。
- Ollamaを再び起動し、`ollama ls`を実行する。モデルが一覧に出るはずです。
- `ollama run`で質問する。回答があれば、この構成はネットワークなしで動きます。
- 使う予定の機能をすべて確認してから、再接続する。

ローカルで動かしても、秘密が守られるとは限りません。パソコン内の他のソフト、バックアップ、シェルの履歴にテキストが残ることがあります。[AIの安全な使い方](@guide:safety)の習慣と[安全なAI利用チェックリスト](@res:safety)は、ここでも有効です。

## Pythonからローカルモデルを呼ぶ

OllamaはHTTP APIを自分の端末上で提供します。既定では`127.0.0.1`のポート`11434`で待ち受けます。次のスクリプトは標準ライブラリだけを使います。ローカルモデルを一覧し、リモートホストを指すエントリを除外し、質問を1つして速度を報告します。

`local_llm.py`として保存してください。

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

まず引数なしで実行します。このモードは作り物の応答を使うので、Ollamaもネットワークもなしで動きます。

```bash
python3 local_llm.py
```

私たちが実行した結果は次のとおりです。

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

25という値はスクリプト内の偽の数値によるもので、自分のハードウェアについては何も示しません。Ollamaが動いている状態で、実際のコマンドを使います。

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

速度は`eval_count`を`eval_duration`で割った値です。[generate API](https://docs.ollama.com/api/generate)は時間をナノ秒で返すため、スクリプトは10億で割っています。APIは既定でストリーミングします。スクリプトは`stream`をfalseにして、JSONの応答を1つ受け取ります。リモートの判定は、[モデル一覧](https://docs.ollama.com/api/tags)の`remote_host`と`remote_model`の項目に依存します。これは安全網であり、ローカル専用モードの代わりではありません。

## 深掘り

**コンテキスト長：** モデルが一度に考慮できるテキストの量で、[トークン](@guide:tokens)で数えます。Ollamaの[コンテキスト長のページ](https://docs.ollama.com/context-length)によると、既定値は利用可能なグラフィックメモリに依存し、ウィンドウを大きくするほどメモリが必要です。長い文書が無視されているように見える場合は、これが原因かもしれません。既定値は変わることがあるので、そのページで現在の値を確認してください。症状については[コンテキストウィンドウの問題](@guide:context)のガイドで説明しています。

サーバー起動時に設定できます。

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**応答後のメモリ。** FAQによると、モデルは既定で数分間読み込まれたままになります。`keep_alive`設定でこれを変えられ、`ollama stop`ですぐに降ろせます。

**誰がAPIに接続できるか。** [認証のページ](https://docs.ollama.com/api/authentication)は、ローカルAPIに認証は不要だと述べています。既定のアドレスは自分のパソコンからの接続だけを受け付けます。`OLLAMA_HOST`を`0.0.0.0`に変えると、ネットワークに公開されます。手前にアクセス制御を置かない限り、行わないでください。

**ディスク容量。** モデルは大きなファイルです。FAQには、OSごとの既定フォルダーと、保存先を移す`OLLAMA_MODELS`変数が載っています。

**自分の事例で品質を判断する。** 実際の入力を10件と、良い回答の条件を書き出し、2つのモデルで実行します。公平に比べる方法は[LLM評価](@guide:llm-eval)のガイドで紹介しています。

## トラブルシューティング

- **ポート11434から応答がない。** Ollamaが動いていません。アプリを開くか`ollama serve`を実行します。
- **モデルが見つからない。** `ollama ls`を実行し、コロンより後の部分も含めて名前を正確にコピーします。
- **応答がとても遅い。** `ollama ps`を確認します。より小さいモデルか短いコンテキストを試してください。
- **社内ネットワークでダウンロードが失敗する。** プロキシが必要な場合があります。FAQを確認し、先に情報システム部門に相談してください。
- **自信ありげだが間違った回答。** 小さいモデルは事実を作り出すことがあります。重要なことは一次情報で確認してください。

## このアドバイスが当てはまらない場合

このページは、1台のパソコンを1人で使う場合を扱います。チーム共有のサーバーには、認証、ログ、更新、責任者が必要です。規制のある職場では、オフラインで動くものでも未承認のソフトを禁じていることがあります。私たちはスクリプトのオフラインモードだけをテストしました。このページのためのモデルやハードウェアのベンチマークは行っていないため、速度についての主張はしません。

## よくある質問（FAQ）

### Ollamaを使うのにインターネットは必要ですか？

Ollamaとモデルのダウンロードには必要です。その後、ローカルモデルは自分の端末で動きます。上で示したように、ネットワークを切って試してください。

### グラフィックカードは必要ですか？

いいえ。FAQは、モデルがCPUだけで動く場合を説明しています。GPUより遅くなると考えてください。

### アカウントやAPIキーは必要ですか？

ローカルAPIには不要です。サインインは、クラウドモデルや一部の公開・ダウンロード機能のためのものです。

### ローカルモデルは自分のファイルを読めますか？

単体では読めません。モデルが見るのは送ったテキストだけです。接続したツールやエージェントはファイルを読む可能性があるので、権限を確認してください。

### 更新や削除はどうしますか？

FAQによると、macOSとWindowsのアプリは更新を自動でダウンロードし、Linuxではインストールスクリプトを再実行します。モデルの削除は`ollama rm`です。
