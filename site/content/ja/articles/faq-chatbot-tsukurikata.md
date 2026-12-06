---
title: 有人対応に引き継ぐ、お店向けのシンプルなFAQチャットボットを作る
seo_title: FAQチャットボットの作り方｜お店向け
description: お店やウェブサイト向けのFAQチャットボットを素のPythonで作ります。承認済みの回答、人への明確な引き継ぎ、テスト、正直な限界を解説。
tags: チャットボット|小規模事業|Python
tagkeys: chatbot|small-business|python
flow: 質問を集める>引き継ぎを決める>コードを動かす>わざと壊す>公開する
glance: 必要なもの=Pythonの標準ライブラリ|回答=承認済みの文章のみ|不明なとき=聞き返すか引き継ぐ
anchors: FAQチャットボット|ホームページ 簡単なチャットボット|個人店 カスタマーサポート チャットボット|チャットボット 有人切り替え
level: 初心者
value: 同点と引き継ぎのケースを含むテスト付きの実行可能なマッチャーと、キーワード照合が失敗する場面の正直な説明。
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T23:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

客が夜に発送できるかを問い合わせても、朝まで誰も返事をしない。小さなお店なら、シンプルな**FAQチャットボット**でこれに対応できます。承認済みの短い回答リストを持ち、質問をそのどれかに対応させ、それ以外はすべて人に引き継ぎます。言語モデルは不要で、あなたが書いた文章を繰り返すだけなので、返品ポリシーをでっち上げることもありません。

以下では、素のPythonで作り、テストし、お客様の前にどう出すかを決めます。

## ボットの種類を選ぶ

| 種類 | 答え方 | 主なリスク |
| --- | --- | --- |
| メニューボタン | 客が選択肢をタップする | 自由な文章に対応できない |
| キーワード照合（今回の題材） | 最も近い承認済みの回答を探す | 変わった言い回しを読み違える |
| 自社文書を使う言語モデル | 新しい文を書く | 事実でないことを述べるおそれ |

よくある質問をカバーできる、いちばん単純なものから始めてください。後でモデルを追加するなら、先に[AIがでっち上げる理由](@guide:hallucination)を読んでください。

## 手順1：実際の質問を集める

利用してよいメッセージを見て、グループに分けます。名前、電話番号、住所は削除します。営業時間、配送、返品、支払いが典型的なグループですが、実際にお客様が尋ねる内容を使ってください。

グループごとに、店主が承認した回答を1つ書きます。短くして、必要な事実を入れます。在庫や注文状況のように頻繁に変わるものは、固定の回答にしないでください。

## 手順2：何を人に回すかを決める

コードを書く前に、次のリストを作ります。

- 金銭のトラブルと返金
- 商品の破損や紛失
- 怒りや苦情
- 健康、安全、法律に関わること
- 人と話したいという客の要望
- ボットがはっきり対応できない質問すべて

引き継ぎは必ず誰かに届くようにします。返信がいつごろになるかを伝え、待ち行列を確認してください。

## 手順3：コードを実行する

次のコードを`faq_bot.py`として保存し、`python3 faq_bot.py`を実行します。使うのは標準ライブラリだけです。お店とそのルールは架空です。

注意：このコードの単語分割は、a〜zと0〜9しか認識しません。日本語の文字は読み飛ばされるため、サンプルデータは英語のままにするか、日本語を扱う場合は単語分割の処理を作り替えてください。

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

`words`関数はメッセージを小文字にし、Pythonの[`unicodedata`](https://docs.python.org/3/library/unicodedata.html)モジュールでアクセント記号を取り除きます。`reply`はまず引き継ぎの単語を探します。なければ、共通するキーワードを数え、1つの話題だけが上回った場合にのみ回答します。同点や一致ゼロは「unsure」（不明）になります。このスクリプトの「unsure」はメッセージを送るだけなので、実際の版では、その会話も担当者の待ち行列に入れてください。引き継ぎの単語は完全一致です。追加しない限り、「refunds」は「refund」に一致しません。

## 手順4：わざと壊してみる

8つのテストが示すのは、その8つのメッセージが期待どおりに動くことだけです。実際のお客様に対してどれだけ正しいかは何もわかりません。打ち間違い、1通に2つの質問、俗語、そして「I do not want to return it」（返品したくない）のような否定を試してください。最後の例は、単語を数えると意味が無視されるため、やはり返品の回答になります。

失敗を見つけるたびに、そのメッセージを`TESTS`に追加し、すべてのテストが再び通るまでキーワードを調整します。これは[小さな評価セット](@guide:llm-eval)と同じ習慣です。対応できなかったメッセージは定期的に確認してください。足りない回答がわかります。

「the」や「you」のようなありふれた単語をキーワードに加えるのは避けてください。誤った話題の点数が上がります。

## 手順5：お客様の前に出す

このスクリプトにはチャット画面がありません。よくある方法は、お客様がすでに連絡してくるプラットフォームの自動返信機能、チャットウィジェットのサービス、または`reply`を呼び出す自前の小さなウェブサービスです。接続する前に、プラットフォームが何を許可し、規約に何と書いてあるかを確認してください。自分でつなぐなら、次に学ぶのは[APIとは何か](@guide:what-is-api)と[Webhookの検証](@guide:webhook)です。

どの方法を選んでも、次を守ってください。

- 最初に、自動応答のアシスタントであることを伝える。
- 人に連絡する方法を、目に見える形で用意する。
- チャットでパスワード、カード番号、身分証明書を求めない。
- 必要なメッセージだけを保存し、読める人を限定する。

開示について、[EU AI法の第50条](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)は、人と直接やり取りするAIシステムについて、明らかな場合を除き、相手がAIシステムであると人にわかるように提供者が設計しなければならないと定めています。ルールベースの照合がAIシステムに当たるか、販売先でどのルールが適用されるかは、このガイドでは答えません。いずれにしても、自動応答だと客に伝えるのは妥当な基本姿勢です。なお、これは法的助言ではありません。

## 後で言語モデルを追加する場合

モデルは多様な言い回しにうまく対応できますが、新しい失敗の仕方も持ち込みます。Anthropicの[ハルシネーションを減らす](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)ためのガイドは、わからないと言ってよいことをモデルに明示するよう勧めています。OWASPは、入力によってモデルの挙動が意図せず変わる[プロンプトインジェクション](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)を解説し、絶対確実な予防策があるかは不明だとしています。対策として、モデルの権限を絞ることや、リスクの高い操作に人の承認を求めることなどが挙げられています。

慎重な設計では、承認済みの回答を唯一の情報源にし、モデルには自由に書かせず回答の中から選ばせ、返金や注文の変更は決してさせません。詳しくは[プロンプトインジェクションの抑え方](@guide:prompt-injection)をご覧ください。

## 深掘り

単語の一致ではなく意味で照合することは、[埋め込み（エンベディング）](@guide:embeddings)を使えば可能です。長い文書から回答するには、[RAGを段階的に作る](@guide:rag-hands-on-tutorial)方向に進みます。どちらに手を出す前にも、単純な版が本当に力不足かを確認してください。対応できなかったメッセージの記録が教えてくれます。AIがお店を助けるほかの場面は、[小さな会社・個人店のAIツール](@guide:ai-for-small-business)をご覧ください。

## 正しい状態を保つ

回答の責任者を1人決めます。料金のルール、配送業者、休業日の予定が変わったら、その日のうちにボットを更新し、テストを再実行します。間違った自動回答は、遅い回答より高くつくことがあります。ボットを簡単に停止できる手段を残してください。

## よくある質問（FAQ）

### AIモデルの料金を払う必要はありますか？

この版では不要です。照合はモデルもネットワークも使わずに動きます。ホスティングやチャットのプラットフォームには、それぞれの規約があります。

### 注文状況は確認できますか？

このままではできません。注文システムとの接続と、尋ねた人が誰かを確認する方法が必要なので、最初は人に引き継いでください。

### 回答はいくつから始めるべきですか？

よく受けて、毎回同じように答えられる質問だけです。短くて正しいリストのほうが維持しやすくなります。

### 2つの話題に一致した場合はどうなりますか？

コードは、わからないと返して話題の一覧を示します。2つの回答のどちらかを推測するより、聞き直すほうがましです。
