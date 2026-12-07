---
id: embeddings
title: 埋め込み（エンベディング）とは？自分で動かせる小さな類似検索
seo_title: 埋め込みとは？動かせる類似検索の例
description: 埋め込みはテキストを数値の並びに変え、ソフトウェアが意味を比較できるようにします。素のPythonでコサイン類似度を確かめ、失敗する場面と検証方法を解説します。
order: 215
category: basics
tags: 埋め込み|意味検索|コサイン類似度
tagkeys: embeddings|semantic-search|how-ai-works
flow: テキスト>埋め込みモデル>ベクトル>ベクトルを比較>順位付きの結果
glance: 埋め込み=数値のリスト|比較方法=コサイン類似度|ルール=全ベクトルに同じモデル
anchors: 埋め込みとは|エンベディング 解説|コサイン類似度 例|初心者向け 意味検索
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: 初心者
value: 意味を模したベクトルと綴りだけのベクトルを対比する実行可能な実験で、単語の重なりが意味ではない理由を示し、実際のモデルを検証する方法も紹介します。
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**埋め込み（エンベディング）**とは、テキスト（あるいは画像などの項目）を表す数値のリストで、意味が関連する項目ほど近いリストになるようにモデルが生成するものです。要約でも、単語そのものでもありません。2つのリストを簡単な計算で比べると、モデルがそれらをどの程度関連していると見なすかがスコアで分かります。これが意味で探す検索の原動力です。

普通の検索との対比がポイントです。キーワード検索は「これらの文章に同じ単語があるか」を問います。埋め込み検索は「モデルがこれらの文章を近くに配置したか」を問います。"I cannot log in"（ログインできない）と"Reset your password"（パスワードをリセット）は意味のある単語を1つも共有していませんが、人は一目でつながりが分かります。

## やさしく言うと地図

文を地図にピンで留めていくと想像してください。パスワードに関する文は一方の隅に、返金に関する文は別の隅に集まります。埋め込みはピンの座標です。実際の地図の座標は2つですが、埋め込みはもっと多く、数百から数千になることもよくあります。

[GoogleのMachine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space)は、埋め込みを埋め込み空間内のベクトルと説明し、2つの項目の距離は相対的な類似度として読めるとしています。また、個々の次元が「デザートらしさ」のようなラベルほど理解しやすいことはまれだとも注意しています。そのため、17番目の位置が「お金」を意味するとは期待しないでください。

埋め込みモデルは[大規模言語モデル](@guide:llm-explained)の親戚ですが、出力が違います。チャットモデルは文章を書き、埋め込みモデルは数値を返します。どちらも、まずテキストを[トークン](@guide:tokens)として読みます。

## 何に使われるのか

[OpenAIの埋め込みガイド](https://developers.openai.com/api/docs/guides/embeddings)は、次のような用途を挙げています。

| 用途 | 答える問い |
| --- | --- |
| 検索 | 自分のクエリに最も関連する文章はどれか |
| クラスタリング | どのメッセージがまとまりになるか |
| おすすめ | この項目に似たものはほかに何か |
| 異常検知 | ほかと違う項目はどれか |
| 分類 | この文章はどのラベルに最も近いか |

5つとも同じ操作です。対象をベクトルに変え、距離を比べます。

## コサイン類似度を一度だけ

よく使われるスコアが**コサイン類似度**で、2本の矢印がどれだけ同じ方向を向いているかを表します。対応する位置同士を掛けて合計し、2つの長さで割ります。同じ方向なら1、直角なら0です。長さは無視されるので、`[1, 2]`と`[10, 20]`のスコアは1です。

2次元の計算例です。`a = [3, 4]`と`b = [4, 3]`をとります。対応する積は12と12で、合計24です。どちらの矢印も長さは5です。したがってスコアは24を25で割って0.96になります。

OpenAIは自社の埋め込みにはコサイン類似度を推奨し、長さが1に正規化されているため単純な内積でも同じ値になると述べています。[Claudeのドキュメント](https://platform.claude.com/docs/en/build-with-claude/embeddings)はVoyage AIの埋め込みについて同じことを述べ、Anthropicは独自の埋め込みモデルを提供していないと明記しています。

## 実験：意味と綴り

Pythonだけで動く小さな検索です。2つの部分があります。

- **意味を模したベクトル**：ラベル付きの3つの位置を持つように、私が手で設定しました。どのモデルが作ったものでもありません。良い埋め込みモデルが目指す姿を示します。
- テキストから計算した**綴りだけのベクトル**：3文字の断片の出現回数です。これは本物の計算ですが、意味は何も知りません。

`embed_demo.py`として保存し、`python3 embed_demo.py`を実行してください。

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

出力は次のとおりです。

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## 結果が示すこと

最初のブロックが成功するのは、私が答えを数値に書き込んだからです。これはどのモデルについての証拠でもありません。示しているのは仕組みだけです。関連する文章のベクトルが近ければ、検索はスコアで並べ替えるだけになります。

本当の教訓は2つ目のブロックです。綴りだけでは、3つのクエリすべてがゼロに近いスコアで誤った文を選びます。対になるべき文は、3文字の断片をほとんど共有していません。この隔たりを埋めるのが、学習済みの埋め込みモデルの仕事です。大量の文章から、どの表現が一緒に使われるかを学ぶので、自分で位置にラベルを付ける必要はありません。

また、どの検索も必ず何かを返すことに注意してください。スコア0.07でも「最良の一致」が出ます。「関連するものはない」と言わないシステムは、自信たっぷりに無意味な結果を表示します。最低スコアを設定し、その値は自分のテスト質問から決めてください。スコアの範囲はモデルごとに違います。

## 本物のモデルに差し替える

手作りのベクトルをモデル呼び出しに置き換えます。ほかの部分（`cosine`と`search`）はそのままです。大きく2つの選択肢があります。

- **ホスト型API。**テキストを送るとベクトルが返ります。非公開の内容を送る前に、提供元のデータ利用条件と現在の料金を確認してください。
- Sentence Transformersのような**ローカルライブラリ**。[意味検索のページ](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)は、文書集合とクエリを同じ空間に埋め込む方法を説明しています。モデルファイルは一度ダウンロードする必要があり、品質には差があります。

英語以外の言語には多言語モデルを探してください。[事前学習済みモデルのページ](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html)には、多くの言語のうちベトナム語にも対応するモデルがいくつか載っています。ランキングを信じるのではなく、自分のタスクで候補を試すよう勧めています。

決して曲げてはいけないルールが1つあります。文書とクエリは**同じモデル**で埋め込むことです。違うモデルのベクトルは違う地図に存在します。モデルを変えるなら、すべて埋め込み直してください。

テキストがクエリか文書かを知る必要があるモデルもあります。[Sentence Transformersのページ](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)は、短い質問から長い文章を探す検索を「非対称」と呼び、クエリ用と文書用の別々のメソッドを用意しています。Voyageの`input_type`パラメータも似た目的のものです。

## 信用する前にテストする

実際のクエリを20個書き、それぞれ最初に出るべき文章に印を付けます。検索を実行し、正しい文章が1位になった回数と、上位3件に入った回数を数えます。何にも一致しないはずのクエリもいくつか加えます。そして同じリストで2つのモデルを比べます。これは[小規模な評価](@guide:llm-eval)と同じ習慣です。

外れた例を読んでください。よくある原因は、非常に短いテキスト、複数の話題が混ざった長いテキスト、社内用語、正確なコードです。`ERR-4012`のようなコードには、通常のキーワード検索を併用します。

## RAGとの関係

検索拡張生成（RAG）は、埋め込み検索で文章の該当箇所を見つけ、チャットモデルに渡します。このページは検索の段階までです。全体の流れは[初心者向けのRAG解説](@guide:rag)を読み、[RAGの実践チュートリアル](@guide:rag-hands-on-tutorial)に進んでください。そもそも検索が必要か分からない場合は、[プロンプト、RAG、ファインチューニングの選び方](@guide:choose-approach)で、ほかの選択肢と比較してください。[RAGスターターチェックリスト](@res:rag)は最初のプロジェクトの計画に役立ちます。

有用な埋め込みのプロジェクトには、チャットモデルが不要なものも多くあります。サポート問い合わせの分類、ほぼ重複した質問の発見、関連記事の提案などです。いずれも、中身を確認できるリストが出力されます。

## 深掘り

**正規化は一度だけ。**保存するときに各ベクトルを長さで割っておきます。以後、コサイン類似度は内積だけで済み、計算が軽くなります。

**次元はメモリを使います。**単純計算では、100,000ベクトル×1,024個の数値×4バイトは、インデックスを除いて約410メガバイトです。短いベクトルは容量を節約しますが、精度がどれだけ落ちるか測ってください。OpenAIのベクトルを自分で短くした場合は、もう一度正規化するようガイドに書かれています。

**大規模な検索。**クエリをすべてのベクトルと比較する方法は単純で正確です。Sentence Transformersのページは、およそ100万件までの集合にはこの方法を勧めています。それを超える場合は、少しの精度と引き換えに高速化する近似最近傍インデックスを検討します。

**似ていることは正しいことではありません。**「店は日曜日に開いています」と「店は日曜日に閉まっています」は同じ話題で、近いスコアになることがあります。類似度は賛否の判定でも事実確認でもありません。

**保存したベクトルもデータです。**元の文章と同じ注意とアクセス規則で扱ってください。

## このページの限界

手で設定したベクトルは、幾何学的な考え方を示すだけです。ここでは実際の埋め込みモデルを実行していないため、どのモデルがあなたの文をどう採点するかについては何も主張しません。信頼する前に、自分のテストリストを実行してください。

## まとめ

- 埋め込みは、関連する項目が近くなるように配置された数値のリストです。
- コサイン類似度は長さではなく方向を比べます。
- 文書とクエリには同じモデルを使います。
- どの検索も最上位の結果を返すので、しきい値を決めてテストします。
- 似ていることは正しいことを意味しません。

## よくある質問（FAQ）

### 埋め込みとトークンは同じものですか？

いいえ。トークンはモデルが読むテキストの断片です。埋め込みは項目を表すベクトルで、その項目は文全体や文書全体でもかまいません。

### ベクトルデータベースは必要ですか？

小さな集合なら不要です。学習やテストには、メモリ上のリストと上の`search`関数で十分です。

### 埋め込みから元の文章を復元できますか？

埋め込みは復号するための設計ではありませんが、匿名データだと考えないでください。元の文章と同じように保護します。

### 最良の一致が間違うのはなぜですか？

多くの場合、テキストの分割単位に複数の話題が含まれている、モデルがその言語に弱い、クエリが正確なコードを使っている、のいずれかです。外れた例を調べ、語句の完全一致が必要な箇所にはキーワード検索を加えます。

次のステップ：[RAGはこの検索をどう使うのか](@guide:rag)。
