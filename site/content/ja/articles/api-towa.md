---
id: what-is-api
title: APIとは？AIツールを使う人のためのやさしい解説
description: APIは、あるプログラムが別のプログラムに何かを依頼する仕組みです。リクエスト、キー、ステータスコード、費用を、実行できるオフラインのPythonデモで確認します。
order: 228
category: basics
tags: API|HTTP|AIツール
tagkeys: api|http|ai-tools
flow: 自分のプログラム>キー付きリクエスト>サーバーが確認>ステータス付きレスポンス>コードが読み取る
glance: API=プログラム同士の契約|リクエスト=メソッド、アドレス、ヘッダー、本文|キー=パスワードと同じ扱い
anchors: APIとは|初心者向けAPI解説|AI APIキー|APIの仕組み
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: 初心者
value: AIツールの利用者が直面する選択（チャットアプリかAPIか、キー、課金）を通じてAPIを解説し、9つの失敗ケースを含むオフラインのリクエストとレスポンスのデモを収録。
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

すでに使えるチャットのアカウントがあるのに、なぜツールは「APIキー」の貼り付けを求めるのでしょうか。それは2つが別々の入口だからです。**API**（アプリケーション・プログラミング・インターフェース）はソフトウェア用の入口で、あるプログラムが別のプログラムに何かを依頼し、予測できる答えを受け取るための一連のルールです。チャット画面は人間用の入口です。キーは、どのアカウントがソフトウェア用の入口をノックしているのかをサービスに伝えます。

実際にAI APIを使うとは、あなたのプログラムがウェブ経由で**リクエスト**を送り、サービスがキーを確認して処理を行い、ステータスコードとデータを含む**レスポンス**を返すということです。このガイドの残りでは、この一文を分解していきます。

## 専門用語なしで考え方を知る

[MDNの用語集](https://developer.mozilla.org/en-US/docs/Glossary/API)は、APIを、人が画面を操作するのとは対照的に、他のソフトウェアがやり取りできるようにするプログラム内の機能とルールだと説明しています。また、単純な契約とも呼んでいます。

役立つのは「契約」という言葉です。提供者は、何をどんな形式で依頼できるか、何が返ってくるかを示します。内部でどう処理されるかを知る必要はありません。双方が契約を守る限り、提供者は内部を変更でき、あなたのプログラムは動き続けます。

この用語はウェブサービスより広い意味を持ちます。ブラウザーはカメラや位置情報のためのAPIを提供しています。AIツールが「API」と言う場合は、たいてい**Web API**のことです。契約は、ブラウザーがページを読み込むのと同じプロトコルであるHTTPでメッセージを送ることで利用されます。

## チャットアプリかAPIか

| 問い | チャットアプリ | API |
| --- | --- | --- |
| 誰が操作するか | あなた（入力して） | あなたのプログラム、または代わりに動くツール |
| 何を送るか | メッセージ | 構造化データ（通常はJSON） |
| 何が返るか | 画面上の文章 | コードで読めるデータ |
| 何で本人を識別するか | ログイン | キーまたはアクセストークン |
| 向いている用途 | 考える、下書き、単発の質問 | 同じ作業の繰り返し、システム連携 |

チャットの契約でAPI利用もまかなえると思い込まないでください。Claudeについては、[Anthropicのヘルプ記事](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console)が、有料プランとConsoleは別の製品でAPIは別途課金されると述べています。一部のプランには月ごとのAPIクレジットが含まれるとも書かれています。他の提供者はそれぞれの条件を定めているので、何かを接続する前に料金ページを読んでください。

## リクエストの中身

[MDNのHTTP概要](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)が構成要素を挙げています。日常の言葉で言うと次のとおりです。

- **メソッド:** 操作の種類です。`GET`はたいてい何かを読み取り、`POST`は処理してもらうデータを送ります。
- **アドレス（URL）:** どのサービスのどの機能かを示します。各機能のアドレスはよくエンドポイントと呼ばれます。
- **ヘッダー:** 封筒の表書きのようなもので、自分が誰か、内容がどんな形式かなどを示します。
- **本文:** 内容そのものです。たとえばあなたの文章と設定をJSONで書いたものです。

契約の実例を見てみましょう。[Claude APIの概要](https://platform.claude.com/docs/en/api/overview)は、基本アドレス`api.anthropic.com`を示し、メッセージ送信用に`POST /v1/messages`を挙げ、直接のHTTPリクエストに必要なヘッダーとして認証情報、`anthropic-version`、`content-type`などを挙げています。公式クライアントライブラリ（SDK）は、これらの大半を代わりに付けてくれます。

JSONは、`{"text": "hello"}`のように名前付きの項目を持つ、ただのテキストです。モデルの回答そのものを決まった形にしたい場合は別の話題です。[LLMから確実にJSONを受け取る方法](@guide:structured-output)を参照してください。

## 返ってくるもの

レスポンスには**ステータスコード**、ヘッダー、たいていは本文が含まれます。まずコードを読みます。以下の意味は[MDNのステータスコード一覧](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)に基づきます。

| コード | 意味 | 最初の対応 |
| --- | --- | --- |
| 200 | リクエストが成功した | 本文を読む |
| 400 | 形式が不正なリクエストは処理されない | 本文と項目を確認する |
| 401 | 認証されていない | キーが付いていて正しいか確認する |
| 403 | 誰かは分かるが許可されていない | アカウントの権限を確認する |
| 404 | 対象が見つからない | アドレスを確認する |
| 429 | 一定時間内のリクエストが多すぎる | 速度を落とす。[429エラーへの対処](@guide:rate-limit-429)を参照 |
| 500 | サーバーで予期しない問題が起きた | 待ってから、回数を限って再試行する |

200はやり取りが成功したという意味です。AIの回答が正しいという意味ではありません。モデルは[事実でないことを作り出す](@guide:hallucination)ことがあるので、重要な主張は確認してください。

## オフラインで試す（実行可能）

このスクリプトに必要なのはPython 3.9以降だけで、ネットワークも本物のキーも不要です。本物のリクエストオブジェクトを組み立てますが、送信はしません。`fake_server`という関数が相手側を演じ、最初の一文を返すことで「要約」します。AIは使っていません。契約を目で見ることが目的です。

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

`try_api.py`という名前で保存し、`python3 try_api.py`を実行します。2026-12-05に実行したときの出力は次のとおりです。

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

一度に1か所だけ変え、実行する前にコードを予想してください。説明どおりに動かないケースがあれば、assertがスクリプトを止めます。確認の順序にも注目してください。アドレス、メソッド、キー、サイズ、そして内容の順です。実際のサービスは独自の順序とコードを採用するので、それぞれのドキュメントに従ってください。

## キー、費用、制限

APIキーは、お金を使えるパスワードのようなものです。スクリーンショット、共有文書、フロントエンドのコード、Gitに含めないでください。[APIキーを安全に保管する方法](@guide:api-key-safety)のガイドでは、置き場所と漏えい後の対応を説明しています。

AI APIは一般に、処理した文章の量を[トークン](@guide:tokens)で数えて課金されます。見積もりには[トークンのチートシート](@res:tokens)が役立ちます。提供者は呼び出しの速さや、場合によっては利用金額にも上限を設けています。上でリンクしたClaudeの概要には、両方の種類の制限が書かれています。

リクエストに入れたものは、あなたのパソコンの外に出ます。顧客データや個人データを送る前に、提供者のデータに関する条件を読み、[AIの安全な使い方チェックリスト](@res:safety)を確認してください。

## コードを書かなくてもAPIに出会う場面

自動化ツールは、APIを通じてアプリ同士をつなぎ、リクエストをフォームの裏に隠しています。そうしたツールがキーを求めてきた場合、ツールはあなたのアカウントでサービスを呼び出します。初心者向けのAI自動化ガイドでは、手順のつながり方を解説します。

AIモデルがあなたのプログラムに関数の実行を求めることもあり、その関数がさらにAPIを呼ぶ場合もあります。これが[Function Calling](@guide:function-calling)です。また[MCP](@guide:mcp)は、AIアプリケーションをツールやデータにつなぐための共通プロトコルで、接続のたびに一から考案せずに済みます。

逆向きの流れもあります。APIではあなたのプログラムが依頼します。Webhookでは、何かが起きたときに相手のサービスがあなたを呼び出します。

## APIが不要な場合

月に数回の作業で、回答をすべて自分で読むなら、たいていはチャットアプリで十分です。APIを使うと、守るべきキー、見張るべき請求、処理すべきエラーが増えます。同じ形の入力が何度も来る場合や、結果を別のシステムに直接渡す必要がある場合に、効果が出始めます。

## 深掘り

Anthropicが自社のAPIをそう説明しているように、多くのWeb APIはRESTまたはRESTfulと呼ばれます。ざっくり言えば、リソースにはアドレスがあり、HTTPメソッドで操作するという意味です。これは設計の流儀であって、2つのAPIが似ていることを保証するものではありません。

コードを無人で動かすようになると、3つの点が重要になります。**タイムアウト:** どれだけ待つかを決めます。**再試行:** 読み取りの繰り返しはたいてい無害ですが、`POST`を繰り返すと処理が2回行われ、2回課金される可能性があります。繰り返しであることを示す方法が提供者のドキュメントにあるか確認してください。**バージョン:** `anthropic-version`ヘッダーのように、バージョンの指定を求めるAPIがあります。知らないうちに動作が変わらないようにするためです。

大きな結果はよくページに分割されます。Claudeの概要では、1ページ分と次のページ用のカーソルを返す一覧エンドポイントが説明されています。レポートに行が足りないようなら、データを疑う前にページ分割を確認してください。

## よくある質問（FAQ）

### APIはウェブサイトと同じものですか

いいえ。ウェブサイトは人が読むためのページを返します。Web APIはプログラム向けのデータを返します。1つの会社が両方を、別々のルールで提供していることがよくあります。

### APIを使うにはプログラミングの知識が必要ですか

必ずしも必要ではありません。多くのツールはキーを貼り付けるだけで使えます。それでも、ステータスコードを読めて、どんなデータを送っているかを知っていれば、失敗したときに役立ちます。

### APIキーを同僚と共有しても安全ですか

避けるのが賢明です。提供者が対応しているなら、人やツールごとに別のキーを発行しましょう。そうすれば、他に影響を与えずに1つだけ無効化できます。

### 昨日は動いたリクエストが今日失敗するのはなぜですか

まずステータスコードとエラーメッセージを読んでください。よくある確認先は、キーの期限切れや無効化、レート制限や利用額の上限、アドレスやモデル名の変更、提供者側の問題です。
