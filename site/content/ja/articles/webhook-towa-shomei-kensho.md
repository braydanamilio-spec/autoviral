---
id: webhook
title: Webhookとは？署名を安全に検証する方法
description: Webhookは、何かが起きたときにサービスがあなたのURLを呼び出す仕組みです。HMAC署名、生の本文、リプレイと重複の確認を備えた安全な受信処理をPythonで作ります。
order: 229
category: workflows
tags: Webhook|HMAC|情報セキュリティ
tagkeys: webhook|hmac|security
flow: イベントが起きる>送信側が本文に署名>生のバイト列を検証>経過時間とイベントIDを確認>キューに入れて2xxを返す
glance: 最初に検証=解析や処理の前に|比較に使う=hmac.compare_digest|あわせて対処=リプレイと重複
anchors: Webhookとは|Webhook署名の検証|Python Webhook HMAC|Webhookのリプレイ攻撃
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: 中級者
value: GitHubが公開するテストベクトルを確認し、改ざん、リプレイ、重複、不正なヘッダー、鍵の切り替えをオフラインで試す、テスト済みの標準ライブラリ製受信処理。
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

お店の注文システムは、支払いが完了した瞬間を知る必要があります。そこで決済サービスに、あなたのサーバーのURLを渡します。それ以降、そのURLを知った人なら誰でも、「支払い済み」というメッセージを送れてしまいます。Webhookの問題は、すべてこの一場面に詰まっています。

**Webhook**とは、何かが起きたときにサービスがあなたのURLへ送るHTTPリクエストで、通常は`POST`です。安全に受け付けるには、送信側と共有するシークレットで**生のリクエスト本文**のHMACを計算し、署名ヘッダーと定数時間で比較し、古い配信や繰り返しの配信を拒否してから、はじめて処理します。このミニプロジェクトでは、これらの確認を作り、自分で攻撃してみます。

## Webhookとポーリングの違い

通常の[API](@guide:what-is-api)呼び出しでは、プログラムが尋ね、サービスが答えます。この方法で新しいイベントを知るには尋ね続ける必要があり、これをポーリングと呼びます。Webhookはその向きを逆にします。

| | APIのポーリング | Webhookの受信 |
| --- | --- | --- |
| 開始する側 | あなた | 送信側 |
| 必要なもの | スケジューラ | 公開されたHTTPSアドレス |
| 主なリスク | 無駄な呼び出し、[レート制限](@guide:rate-limit-429) | 偽造、繰り返し、取りこぼし |
| 追いつく方法 | 次のポーリング | 送信側の再試行や再配信ツール（提供されていれば） |

ノーコードツールでは、Webhookはワークフローを開始するトリガーであることがよくあります。その場合は、AI自動化の基礎と最初の自動化プランナーから始め、お使いのツールがどの署名確認を行うかを調べてください。

## 署名の仕組み

あなたと送信側はシークレットを共有します。送信側は、そのシークレットを鍵にして本文をSHA-256のHMACにかけ、結果をヘッダーに入れます。あなたは同じ計算を繰り返します。一致すれば、送信者がシークレットを知っていて、署名されたバイト列が変更されていないことが分かります。内容を隠すわけではありません。それはHTTPSの役割です。

提供元ごとに方式が異なるので、正確な手順は提供元のページから写してください。

| 提供元 | ヘッダー | 署名の対象 |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`、値は`sha256=`で始まる | ペイロード |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`、`t=`と`v1=`の項目を含む | タイムスタンプ、ドット、生の本文の順 |

提供元が公式ライブラリを用意しているなら、それを優先してください。Stripeは、手作業の確認よりも自社のライブラリを推奨しています。それでも、確認処理を一度自分で書くのが、何が起こりうるかを理解する一番の近道です。

## プロジェクト：作るもの

このデモは独自のヘッダー`t=<seconds>,v1=<hex>`を使います。Stripeの考え方に似た形ですが、どの提供元にもそのまま使える検証器では**ありません**。手順は順に次のとおりです。

1. シークレットがない場合と、本文が大きすぎる場合は拒否する。
2. ヘッダーを厳密に解析する。タイムスタンプは1つ、署名は1つ以上。
3. 受け取ったバイト列そのものに対してHMACを計算する。
4. `hmac.compare_digest`で比較する。
5. タイムスタンプが5分以内かを確認する。
6. ここで初めてJSONを解析し、イベントIDを読む。
7. 新しいイベントは一度だけキューに入れ、すばやく応答する。

## コード（実行可能）

Python 3.9以降、標準ライブラリのみ、ネットワーク不要です。時刻は数値として渡すので、毎回同じように動きます。最初の確認は、GitHubが公開しているテスト用のシークレット、ペイロード、署名を再現します。

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

`hook.py`として保存し、`python3 hook.py`を実行します。2026-12-05に私たちが実行した出力は次のとおりです。

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## 結果を読む

**本文が変わった。** 金額を変えると署名が合わなくなります。

**再シリアライズしたJSON。** データは同じでも空白の入り方が違うため、バイト列が異なります。これはWebフレームワークで特に注意すべき間違いです。フレームワークが本文を解析してくれると、あなたは自分で書き直した版に署名を計算してしまいます。Stripeのページは、生の本文が必要だと明言しています。まずバイト列を読み、検証し、それから解析してください。

**ASCII以外の署名。** [hmacのドキュメント](https://docs.python.org/3/library/hmac.html)によると、`compare_digest`が文字列を受け付けるのはASCIIの場合だけです。両方をバイト列にエンコードすれば、奇妙なヘッダーはエラーを起こさずに拒否されます。タイミング情報が漏れる可能性があるので、`==`は使わないでください。

**古い鍵と新しい鍵。** ヘッダーには複数の署名が入ることがあり、1つ一致すれば十分です。Stripeはこれをシークレットのローテーション中の挙動として説明しています。

**同じ配信がもう一度。** 200を返しますが、キューには何も入れません。重複それ自体は攻撃ではありません。エラーで応じると、再試行が増えるだけかもしれません。

## リプレイと重複

有効な署名が付いたメッセージが盗み取られた場合、制限を設けない限り有効なままです。役立つ手段が2つあります。**署名されたタイムスタンプ**があれば古いメッセージを拒否できます。Stripeのライブラリは既定で5分の許容幅を持ち、再試行には新しいタイムスタンプが付きます。**処理済みIDの記録**は、同じイベントが2回作用するのを防ぎます。

GitHubの方式は、タイムスタンプなしでペイロードに署名します。同社の[ベストプラクティス](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks)は`X-GitHub-Delivery`ヘッダーを挙げており、これは再配信でも変わりません。ここからは私たちの推論です。署名が対象にするのはペイロードで、そのヘッダーではないので、ヘッダーは重複対策の補助とみなし、処理そのものも繰り返して安全なものにしてください。たとえば、注文がすでに支払い済みになっていないかを確認します。

## 実際のサーバーに置く

`receive`が理解できるのは、上のデモ用ヘッダーだけです。GitHub、Stripe、その他の実際の送信元には、`verify`をその提供元の手順か公式ライブラリに置き換えてください。そうしないと、正規の配信がすべて拒否されます。ヘッダー文字列、手を加えていない本文のバイト列、そして`int(time.time())`で得た現在時刻を渡します。そのうえで次を行います。

- HTTPSだけで提供し、送信側の証明書検証は有効のままにする。
- シークレットはコードではなく、環境変数かシークレット保管庫から読み込む。[キーの安全な保管](@guide:api-key-safety)を参照。
- 本文のサイズは、すべてをメモリに読み込んでからではなく、読み込みながら制限する。
- メモリ上のセットとリストは、データベースと本物のキューに置き換える。IDに一意制約を付け、「IDを記録する」と「キューに入れる」が一緒に成功するか一緒に失敗するようにする。
- すばやく応答する。GitHubは10秒以内の2xx応答を求め、Stripeは時間のかかる処理の前に返すよう求めている。
- 公開する受信サーバーを`http.server`で作らない。その[ドキュメント](https://docs.python.org/3/library/http.server.html)は、本番環境には推奨しないとしている。
- 拒否は理由とともにログに残すが、シークレットやペイロード全体は残さない。

フレームワークによっては、クロスサイトリクエストフォージェリ対策で外部からの`POST`を遮断します。Stripeは、Webhookのルートを対象外にする必要があるかもしれないと述べています。そうするのはそのルートだけにし、署名確認が入っている場合に限ってください。

## 有効な署名が証明しないこと

内容が無害になるわけではありません。本物のイベントに含まれる顧客のメモは、それでも見知らぬ人が書いた文章です。それをモデルに渡すなら、[プロンプトインジェクション](@guide:prompt-injection)について読み、危険な操作は人の確認の後ろに置いてください。[安全なAI利用チェックリスト](@res:safety)は、見直しの2周目に役立ちます。データが個人情報なら、保存期間を決め、プライバシー通知に明記してください。

このガイドに誤りを見つけた場合は、[お知らせください](@page:contact)。

## 深掘り

**順序は保証されません。** Stripeは、イベントが生成された順に届くとは限らないとしています。遅れて届いた「作成」イベントで、より新しい「支払い済み」の状態を上書きしないでください。迷ったら、APIから現在のオブジェクトを取得します。

**取りこぼしは起こります。** 再試行の挙動はさまざまです。Stripeは、本番モードでは指数バックオフによる自動再試行を最大3日間行うと記載しています。GitHubのページは、障害の後には取りこぼしたWebhookを再配信するよう案内しています。提供元のページを読むまでは、そもそも再試行があると思い込まないでください。自分の記録と提供元の記録を定期的に突き合わせるジョブは、妥当な保険になります。

**なぜ単なるハッシュではなくHMACなのか。** 本文のハッシュは誰でも計算できます。一致するHMACを作れるのは、シークレットを持つ人だけです。これは、あなた自身も作れるということでもあるので、2者の間で出所を示せても、外部の第三者への証明にはなりません。

→ [AIが書いたコードを信用する前にレビューする方法](@guide:review-ai-code)

## よくある質問（FAQ）

### URLに秘密のトークンを入れれば十分ですか

より弱い方法です。URLはログやスクリーンショットに残りがちで、トークンは本文が変更されたかどうかを何も示しません。送信側が署名を提供しているなら使ってください。

### 提供元がWebhookに署名しない場合はどうすればよいですか

呼び出しはあくまでヒントとして扱います。処理する前に、自分の認証情報で提供元のAPIから本物のオブジェクトを取得し、提供元が文書化しているほかの方法でアクセスを制限してください。

### シークレットは正しいのに検証が失敗するのはなぜですか

生のバイト列に署名を計算しているか、このエンドポイントとモード専用のシークレットを使っているか、タイムスタンプや接頭辞を提供元の説明どおりに含めているか、16進同士を比較しているかを確認してください。

### 公開URLなしでテストできますか

できます。上のスクリプトには不要です。実際のイベントについては、Stripe CLIのような転送ツールを提供する提供元があり、トンネリングサービスでローカルのポートを一時的なテスト用に公開することもできます。
