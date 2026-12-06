---
id: rate-limit-429
title: API 429レート制限：Pythonでバックオフ再試行
description: Retry-Afterがあれば待ち、なければランダムなジッター付きでバックオフし、クォータエラーでは停止。LLM API向けのテスト済みstdlib再試行関数。
order: 209
category: agents-tools
tags: レート制限|HTTP 429|再試行
tagkeys: rate-limit|http-429|retry
flow: ステータスと本文を読む>再試行できるか>Retry-Afterを使う>なければジッター付きバックオフ>予算で停止
glance: 第一の選択=Retry-Afterに従う|代替=ジッター付き指数バックオフ|再試行しない=支出・クォータのエラー
anchors: 429 レート制限|429 Too Many Requests API|指数バックオフ Python|LLM API 再試行 バックオフ
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: 中級者
value: Retry-Afterの解析、ジッター、時間予算、支出上限の検出を備えたテスト済みの再試行関数と、429の種類を区別する表。
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

APIから`429 Too Many Requests`が返ってきましたか。**待ってから、回数を限って再試行してください。** 応答に`Retry-After`ヘッダーがあれば、少なくともその時間は待ちます。なければ、失敗するたびに基本の待ち時間を倍にし、ランダムさを加え、上限を設けます。ただし、先にエラー本文を読んでください。429の中には支出やクォータの上限を意味するものがあり、何度再試行しても直りません。

## ステータスコードが実際に意味すること

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4)は429を、ユーザーが一定時間内にリクエストを送りすぎた状態と定義しています。応答には`Retry-After`が含まれることがあります。サーバーがリクエストをどう数え、あなたをどう識別するかは規格に定められていないため、APIごとに独自のルールがあります。

言語モデルのAPIでは、「多すぎる」がリクエスト数の話でないことがよくあります。[Claude API](https://platform.claude.com/docs/en/api/rate-limits)は、1分あたりのリクエスト数、入力トークン数、出力トークン数を測ります。[OpenAI](https://developers.openai.com/api/docs/guides/rate-limits)は、1分あたりと1日あたりのリクエスト数とトークン数などを挙げています。[Gemini](https://aistudio.google.com/docs/rate-limits)は通常、1分あたりのリクエスト数、1分あたりの入力トークン数、1日あたりのリクエスト数を測り、APIキー単位ではなくプロジェクト単位で適用します。どれか最初に到達した上限で止まります。

そのため、非常に長いリクエスト10件が制限される一方で、短いリクエスト100件が通ることもあります。単位については[トークンとは](@guide:tokens)で説明しています。プロンプトの大きさの見積もりには[AIトークンカウンター](/ja/apps/ai-token-counter/)が役立ちます。

## 再試行の前に判断する

次の一覧を順に確認し、最初に当てはまった項目で止めます。

1. **本文に支出、クォータ、請求の上限が示されている？** 停止して人に知らせます。
2. **応答に`Retry-After`がある？** 少なくともその時間は待ちます。
3. **一時的なエラー（429、500、502、503、504、またはClaudeの529）？** ジッター付きでバックオフします。
4. **400、401、403などそれ以外？** リクエストかキーを直します。再試行は同じ失敗を繰り返すだけです。
5. **試行回数か時間を使い切った？** きれいに諦め、ジョブを後のために保存します。

| 表示されるもの | 意味 | 対応 |
| --- | --- | --- |
| `Retry-After`付きの429 | 一時的なレート制限 | 待ってから再試行 |
| Claudeの`enforced_spend_limit_reached` | 月次のティア支出上限 | 停止。`retry-after`は送られない |
| OpenAIの`insufficient_quota`または`billing_hard_limit_reached` | クォータや請求 | 人の対応が必要 |
| Claudeの`ramp_limit_exceeded` | 利用量が急に増えすぎた | 待ってから徐々に増やす |
| OpenAIの`slow_down` | リクエスト頻度の増加が速すぎた | 流量を減らし、ゆっくり増やす |
| Claudeの529 `overloaded_error` | サービスの過負荷 | バックオフする。あなたのクォータではない |

これらの名前は、2026-12-05に公式ページで読んだものです。Claudeの支出上限と通常のレート制限は、エラータイプ`rate_limit_error`が共通である点に注意してください。Messages APIでは`error.details.error_code`で区別できます。

## 実行できる再試行関数

標準ライブラリだけです。テスト用の代役は本物の`urllib.error.HTTPError`オブジェクトを送出し、時間は偽装しているので、オフラインで一瞬で実行できます。

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

`retry429.py`として保存し、`python3 retry429.py`を実行します。2026-12-05の実行では次のように出力されました。

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

テストではランダム関数が常に上限値を返すため、数値が毎回同じになります。実際の利用では待ち時間は毎回変わります。

本物のAPIを呼ぶには、`send`を、`timeout`を指定して`urllib.request.urlopen`を1回呼び、解析した本文を返す関数にします。Pythonは`code`と`headers`を持つ[`HTTPError`](https://docs.python.org/3/library/urllib.error.html)を送出し、関数はそれを読み取ります。ネットワーク障害やタイムアウトは別の例外を送出し、このサンプルは捕捉しません。繰り返して安全かどうかは自分で判断してください。

## 各行がある理由

- **`Retry-After`には2つの形式がある。** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)は秒数かHTTP日付を認めています。パーサーは両方を扱い、無意味な値は無視します。
- **サーバーのヒントは自分の計算式に勝る。** サンプルは指定された時間に少しのジッターを加えて待ち、それより短くはしません。
- **ジッターはクライアントを分散させる。** 多数のワーカーが同時に失敗して全員がちょうど2秒眠ると、また同時に衝突します。
- **上限は1つではなく2つ。** 最大試行回数と合計の時間予算です。サーバーが1時間を求めても、Webリクエストを1時間待たせてはいけません。
- **最後のエラーは再送出する。** 呼び出し側は、曖昧な「失敗」ではなく実際のステータスを確認できます。本文はその時点で読み取り済みなので、ログに残したいなら`error_codes`の中で保存します。

## ループを足す前にSDKを確認する

多くのSDKはすでに再試行します。Anthropicは、同社のSDKが既定で2回再試行し、接続エラー、タイムアウト、408、409、429、500以上を対象とし、`retry-after`と`x-should-retry`に従うと明記しています。これを自前の5回のループで包むと、1つの論理的なリクエストが15回になりえます。OpenAIのガイドも一般論として同じことを述べています。SDKの再試行を無効にするか、上限に含めて数えてください。

再試行は層をまたいでも積み重なります。SDKを再試行するワーカーを、ジョブキューがさらに再試行すると、3つが掛け算になります。再試行を担当する層を1つ決めてください。

## 上限に当たらないようにする

バックオフは回復手段であり、容量計画ではありません。

- **リクエストの間隔を調整する。** Claudeのページによると、1分あたりの上限はより短い間隔で適用されることがあり、集中して送ると失敗します。作業を分散させてください。
- **同時実行数を制限する。** 少数の固定したワーカーを使い、クールダウンの状態を共有します。
- **残り容量のヘッダーを読む。** Claudeは`anthropic-ratelimit-*`、OpenAIは`x-ratelimit-*`のヘッダーを送ります。ゼロになる前に減速します。
- **送るトークンを減らす。** 履歴や使わない文書を削ります。Claude APIでは、既定の上限の場合、キャッシュから読んだトークンは入力トークン上限に数えられません。[プロンプトキャッシュ](@guide:caching)と[キャッシュのチェックリスト](@res:caching)を参照してください。
- **大量の処理はリアルタイム経路から外す。** Batch APIには独自の上限があります。
- トラフィックが実際に安定して流れるようになったら、**上限の引き上げを依頼**します。

失敗したリクエストは無料の容量ではないことを忘れないでください。OpenAIは、失敗したリクエストも1分あたりの上限に数えると述べています。エンドポイントを連打すると状況は悪化します。

## 再試行と副作用

読み取りの繰り返しは無害です。操作の繰り返しはそうとは限りません。RFC 9110はPUT、DELETE、安全なメソッドを冪等としていますが、POSTは含まれません。429は通常、リクエストが拒否されたことを意味しますが、タイムアウトでは処理が実行されたかどうかがわからなくなります。

これはエージェントのループで重要です。[ツールを使うエージェント](@guide:function-calling)がすでにメールを送り、次のモデルリクエストが429を返した場合は、モデルリクエストだけを再試行します。ループ全体をやり直してメールを再送してはいけません。対象サービスが対応していれば冪等キーを使い、完了した内容を記録します。

## この助言が合わない場合

人が画面の前で待っているなら、長いスリープは悪いサービスです。サービスが混雑していることを表示し、再試行を案内します。たとえば最初の自動化ワークフローのように無人でジョブを実行する場合は、失敗した項目をキューに入れ、失敗が続くときは誰かに通知してください。

## 深掘り

Claudeのドキュメントによると、そのAPIは**トークンバケット**方式です。容量は決まった時刻にリセットされるのではなく、最大値まで継続的に補充されます。補充モデルは安定した流量を優遇し、集中送信には不利です。

Claudeはまた、利用が急増したために、1分あたりの上限内でも429を返すことがある**ランプ制限**を説明しています。成功する水準を保ってから、段階的に引き上げることが推奨されています。

出力トークンについて、同じページは、`max_tokens`はClaudeの出力上限に数えられず、実際に生成されたトークンだけが数えられると述べています。他の提供元も同じ計算をするとは考えないでください。

最後に、すべての429を、時刻、モデル、エラーコード、選んだ待ち時間、あればリクエストIDとともに記録します。1時間ごとに件数を数えてください。まれな1件は正常ですが、途切れず発生するなら、必要なのは再試行の追加ではなくペース調整の設計です。[AIエージェントの費用](@guide:agent-cost)で示すように、長いエージェント実行は履歴が増えるため、これが起こりやすくなります。

## よくある質問（FAQ）

### 429の後はどれくらい待つべきですか？

`Retry-After`があればそれを使います。なければ約1秒から始め、毎回倍にし、ランダムなジッターを加え、1回の待ち時間と合計の両方に上限を設けます。サンプルの数値は例であり、提供元の規則ではありません。

### 少ししかリクエストしていないのに429になるのはなぜですか？

トークンや1日あたりの上限、短時間の集中上限、ランプ制限、支出やクォータの上限に達した可能性があります。どれかは、通常エラー本文とヘッダーに示されます。

### APIキーを増やせば解決しますか？

上限が組織やプロジェクトに適用される場合は解決しません。Claudeは組織単位、Geminiはプロジェクト単位、OpenAIは組織とプロジェクト単位で設定します。

### 永遠に再試行すべきですか？

いいえ。試行回数と合計時間に上限を設け、作業を保存して失敗を報告してください。

### 429は503や529と同じですか？

いいえ。429はあなたの利用量に関するものです。503とClaudeの529は、サービスが一時的に対応できないか過負荷であることを示します。どちらもバックオフで再試行できます。
