---
id: ai-translation
title: AIで文書を翻訳し、用語をそろえる方法
description: まず用語集を固め、章ごとに用語集を添えて翻訳し、用語と数字をコードで確認します。オフラインで動く検査スクリプト付き。
order: 222
category: workflows
tags: AI翻訳|AI用語|文書
tagkeys: ai-translation|glossary|documents
flow: テキストを抽出>用語集に合意>章ごとに翻訳>コードで検査>人が確認
glance: 中核の道具=承認済みの用語集|検査=用語・数字・プレースホルダー|それでも必要=訳文の言語を読める人
anchors: AIで文書を翻訳|AI翻訳の用語集|用語の統一 翻訳|AI文書翻訳
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: 初心者
value: 用語集を先に作る手順と、重なり合う用語を処理し、欠けた用語・変わった数字・消えたプレースホルダーを報告する、テスト済みの標準ライブラリ検査スクリプト。
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

最もよくある失敗は、単語リストなしで長い文書をチャット画面に貼り、翻訳を頼むことです。**AIで文書を翻訳**して用語を統一するには、4つのことをします。始める前に用語集に合意する、関係する用語集を章ごとに必ず送る、出力の用語と数字をコードで確認する、訳文の言語を読める人にレビューしてもらうことです。省かれがちなのは用語集ですが、1つの製品機能が3つの名前で登場するのを防ぐのがまさにそれです。

## 失敗1：用語集なしで始める

モデルは毎回、妥当な言葉を選びます。妥当であることと同一であることは違い、文書を何回かに分けて翻訳する場合は特にそうです。変わってはいけない用語を書き出してください。

- 原語のままにするものを含む、製品、機能、メニューの名前。
- 「owner」と「administrator」のような役職や役割。
- 組織内で訳語が合意されている法律、医療、技術の用語。
- 曖昧な語と、意図する意味。

2列で足ります。原文の用語と訳語です。人もプログラムも読めるようにCSVで保管します。原文から候補をモデルに提案させてもかまいませんが、分野を知る人が一行ずつ承認すべきです。誤った用語集の項目は、どこでも忠実に繰り返されます。

| 原文の用語 | 承認済みフランス語 | メモ |
| --- | --- | --- |
| workspace | espace de travail | 机ではなく共有の領域 |
| billing account | compte de facturation | 「compte」に省略しない |
| workspace owner | propriétaire de l'espace de travail | 追加の権限を持つ役割 |

## 失敗2：巨大な一括依頼、またはばらばらの文を送る

巨大な依頼は確認が難しく、出力の上限に達することもあります。[トークンとは何か](@guide:tokens)と[コンテキストウィンドウの仕組み](@guide:context)を参照してください。一文ずつでは、「it」や「charge」の意味を決める文脈が失われます。見出しや章で分割し、段落の区切りを保ち、ファイルに番号を付けます。

応用できるプロンプトの例です。

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[原文の1つの章]
</document>
この文書を法人顧客向けのフランス語に翻訳してください。
原文の各用語には用語集の訳語を使い、性数一致などの文法上の調整だけを行ってください。
段落の区切り、数字、日付、{波かっこ}内のテキストは意味を変えずに保ってください。
文が曖昧な場合や用語が用語集にない場合は、翻訳の後に一覧にしてください。
```

[Anthropicのプロンプトガイド](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)は、指示と入力を分けるXML風のタグ、長い文書を上の方に置くこと、指示の理由を説明することを勧めています。詳しくは[分かりやすいプロンプトの書き方](@guide:prompts)を参照してください。APIでモデルを呼び出すなら、常設のルールはシステムプロンプトに置きます。

## 失敗3：ツールの用語集が思いどおりに動くと決めつける

専用の翻訳サービスには用語集機能があり、先に読む価値のある規則があります。以下は2026-12-05時点で公式ページにあった内容です。

| サービス | 公式ページの記載 |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | 用語集は言語ペアごとのdictionaryを持ち、`glossary_id`で指定します。用語集を使う文書翻訳には`source_lang`が必要です。最大サイズは10 MiBで、タイ語は用語集に非対応です。 |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | 照合は初期設定で大文字小文字を区別し、無効にできます。一方向のCSVまたはTSV用語集は2列で、見出し行はありません。1024バイトを超える用語は無視され、一部のストップワードも無視されます。 |

これらは開発者向けAPIです。同じ会社の一般向けアプリやウェブサイトは機能が異なる場合があるので、実際に使う製品のヘルプページを確認してください。プラン、価格、対応言語は変わります。

## 失敗4：通読だけで確認する

流暢な訳でも、文が抜けたり、30日が60日になったり、役割名が入れ替わったりします。スクリプトは文体を判断できませんが、数えられるものは比較できます。下のスクリプトはPython 3.9以降だけで動き、ネットワークもAPIキーも不要です。次のことをします。

1. 2列の用語集を読み込み、重複や空欄を拒否する。
2. 長い用語を先に数え、「workspace owner」の中の「workspace」を二重に数えない。
3. 数字と`{placeholders}`を比較する。
4. 段落数が一致することを確認してから、段落ごとに検査する。

アクセント付き文字は1文字としても、文字と記号の組み合わせとしても保存できるため、テキストは先に正規化します。ここで使うNFC形式は[Pythonのunicodedataのページ](https://docs.python.org/3/library/unicodedata.html)で説明されています。

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

`check_terms.py`として保存し、`python3 check_terms.py`を実行します。2026-12-05の実行結果です。

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

自分のファイルで使うには、3つのサンプル文字列を用語集、原文の章、訳文の章の内容に置き換え、サンプルを確認するためだけの2行の`assert`を削除します。

### このスクリプトが検出できないもの

語形は完全一致で照合します。複数形、格変化などの活用形は正しくても欠落と報告されるので、想定する形を列挙するか、報告を要確認リストとして扱ってください。日本語、中国語、タイ語のように単語間に空白を入れない言語では機能しません。数字の比較は、1,000.5と1.000,5が一致するようにピリオドとカンマを無視するため、1.5と15も同じに見えます。言葉で書かれた数、換算された単位、書式を変えた日付は人の確認が必要です。

## 失敗5：人の確認とプライバシーの問いを省く

レビュアーには、誤りの代償が大きい箇所を見てもらいます。否定、金額、期限、義務（「may」と「must」）、名前、見出しです。訳文をモデルに逆翻訳させると、抜けた「not」が見つかることがありますが、逆翻訳が自然に読めても翻訳が正しい証明にはなりません。モデルは内容を足したり、角を丸めたりすることもあります。[AIのハルシネーション](@guide:hallucination)で説明している問題です。この確認には[ファクトチェックのチェックリスト](@res:hallucination)が使えます。

何かをアップロードする前に、その文書を組織の外に出してよいかを確認します。契約書、人事ファイル、患者情報は多くの場合不可です。[AIの安全な使い方](@guide:safety)を読み、[安全利用チェックリスト](@res:safety)を手元に置いてください。

原文がスキャンなら、[画像をテキストにする](@guide:ocr-text)作業をして、先にそのテキストを校正します。翻訳ではなく要点だけが必要なら、[文書の要約](@guide:ai-summarize-documents)は別の、より小さな作業です。

## 深掘り：版をまたいで一貫性を保つ

用語集はソースコードのように扱います。版を付け、変更を誰が承認したかを記録し、訳文ファイルごとに使った版を保存します。原文が改訂されたら変更箇所だけを翻訳しますが、古い章も新しい用語集と照合されるように、検査は文書全体に実行します。

ファイルが多い場合は、現在の章に原文の用語が現れる用語集の行だけを送ります。依頼が短くなり、どの規則が適用されたかをレビュアーが把握しやすくなります。難しい段落の承認済み対訳をいくつか保管し、モデルやプロンプトを変えたら[AIの回答をテストする方法](@guide:llm-eval)のように再実行してください。

この方法が足りない場合もあります。認証翻訳、宣誓翻訳、規制対象の翻訳には独自の要件があり、AIの下訳だけでは満たせません。提出先に何を受け付けるかを確認してください。

## よくある質問（FAQ）

### AIはPDF全体をレイアウトを保ったまま翻訳できますか？

文書ファイルを直接翻訳するサービスもありますが、結果は形式と製品によります。頼る前に、表、脚注、ヘッダーのあるページをいくつか確認し、数字を原本と比べてください。

### 用語集はどれくらいの大きさがよいですか？

ぶれると本当に混乱する用語から始めます。誰も確認していない長いリストより、人が維持する短い承認済みリストの方が役立ちます。

### モデルが用語集の語を無視するのはなぜですか？

用語集が長いプロンプトに埋もれている、用語が別の文法形で現れる、2つの項目が矛盾している、などが考えられます。関係する項目だけを少なく送り、必須だと明記し、出力をコードで確認してください。

### 汎用チャットボットと翻訳サービスはどちらがよいですか？

言語ペアと文章によります。同じ代表的な1ページを両方で翻訳し、訳文の言語を読める人に、どちらがどちらか知らせずに比べてもらってください。
