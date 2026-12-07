---
id: ocr-text
title: 無料OCR：写真やスキャンPDFから文字を取り出す方法
seo_title: 無料OCR：写真やスキャンPDFから文字をコピー
description: 写真やスキャンPDFをテキストにする無料の方法。スマホ、Windows、Google Docs、Tesseract、OCRmyPDFに加え、OCRの誤りを見つけるPythonチェックを紹介します。
order: 214
category: workflows
tags: OCR|スキャンPDF|無料ツール
tagkeys: ocr|pdf|free-tools
flow: きれいな画像を用意>ツールを選ぶ>文字を抽出>数字と名前を確認>原本と一緒に保存
glance: 写真1枚=スマホやWindowsの文字認識|スキャンPDF=OCRmyPDF|必ず確認=数字、名前、表
anchors: 無料OCR|画像から文字をコピー|スキャンPDFを検索可能にする|OCR 誤り 確認
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: 初心者
value: 無料OCRの選び方を一覧にした表と、文字誤り率、文字種が混ざった語、合計の再計算で誤った数字を見つける実行可能なPythonチェック。
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

写真やスキャンの文字を打ち直さずに取り出したいですか。まずは手元にあるものを使いましょう。写真1枚なら、スマホやパソコンの文字認識ツールを使います。アップロードしてよい画像や小さなPDFなら、Google DriveからGoogle Docsで開きます。非公開のまま検索できるようにしたいスキャンPDFは、自分のパソコンで**OCRmyPDF**を実行します。ただしOCRは気づかないうちに間違えるので、すべての数字と名前を原本と照らし合わせてください。

OCRは光学文字認識のことで、ソフトウェアが文字の画像を見て、どの文字かを推測します。「推測」という点が重要です。人の目には完璧に見えるスキャンでも、7が1に読まれることがあります。

## 1つの表で方法を選ぶ

| 手元の素材 | 無料の方法 | 端末内で完結するか | 注意点 |
| --- | --- | --- | --- |
| iPhoneに保存した写真 | Live Text | Appleのプライバシー条件を確認 | すべての言語・地域で使えるわけではない |
| Windows 11の画面上の内容 | Snipping Tool、Text actions | はい（Microsoftによる） | コピーして貼り付け、確認する |
| ノート内の画像 | OneNote、Copy Text from Picture | 同期設定による | 認識に少し時間がかかることがある |
| 画像や小さなPDF | Google DriveからGoogle Docsで開く | いいえ、アップロードされる | 表や段組みは失われがち |
| 多ページのスキャンPDF | OCRmyPDF | はい | インストールと端末操作が必要 |
| スクリプトで画像1枚ずつ | Tesseract | はい | 画像の品質が大きく影響する |

身分証、医療記録、契約書をどこかにアップロードする前に、[プライバシー設定チェックリスト](@guide:ai-privacy-checklist)を読んでください。共有する権限のない文書は、手元に置いたままにします。

## 方法1：すでにあるツール

**iPhone。**[Appleのガイド](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios)の説明では、Language & Regionの設定でLive Textがオンになっていることを確認し、写真を開いて文字検出ボタンをタップし、テキストを選択してコピーします。それをメモに貼り付けます。Live Textはすべての言語・地域で提供されているわけではないので、自分の環境が対象か確認してください。

**Windows 11。**[MicrosoftのSnipping Toolのページ](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b)によると、画面を切り取り、**Text actions**を選んで、テキストの一部または全部をコピーします。Microsoftは、この認識は端末内でローカルに実行されると述べています。

**OneNote。**画像を挿入して右クリックし、**Copy Text from Picture**を選びます。複数ページの印刷イメージでは、1ページ分または全ページ分をコピーできます。[Microsoftの注記](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4)によると、画像の処理中はコマンドがすぐには表示されないことがあります。

## 方法2：Google DriveからGoogle Docs

パソコンでファイルをDriveにアップロードし、右クリックして**Open with**、続けて**Google Docs**を選びます。認識されたテキストを含む新しい文書ができます。

[Googleのヘルプページ](https://support.google.com/drive/answer/176692?hl=en)には、ツールのせいにする前に知っておきたい条件があります。

- ファイルは2 MB以下であること。
- 文字の高さは10ピクセル以上であること。
- ページが正しい向きであること。必要なら先に回転します。
- 明るさが均一でコントラストがはっきりした鮮明な画像と、一般的なフォントが最も適しています。
- 太字、斜体、改行はおおむね保持されます。リスト、表、段組み、脚注はおそらく保持されません。

PDFがこれより大きい場合は分割するか、次のローカルな方法を使います。

## 方法3：スキャンPDFをローカルで非公開に処理

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html)はオープンソースです。Tesseractエンジンを使い、スキャンPDFにテキストレイヤーを追加するので、見た目はスキャンのまま、検索やコピーができます。インストール後（お使いの環境向けの手順は公式ドキュメントに従ってください）の基本コマンドは次のとおりです。

```bash
ocrmypdf -l eng input.pdf output.pdf
```

[クックブック](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html)にある便利なオプションです。

- 複数言語が混在する場合は`-l eng+fra`。各言語パックのインストールが必要です。`-l`がなければ英語とみなされます。
- `--deskew`は少し傾いたページをまっすぐにします。
- `--rotate-pages`は横向きや逆さまのページを直します。
- `--sidecar output.txt`は認識したテキストをプレーンなファイルにも書き出します。

PDFにすでにテキストが含まれている場合、標準ではエラーで停止します。これはOCRがそもそも不要かもしれないという手がかりです。まずPDFリーダーで文字を選択できるか試してください。

画像1枚なら、[Tesseractのコマンドライン](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html)で出力名に`-`を指定すると、テキストが画面に表示されます。

```bash
tesseract page.png - -l eng
```

[言語一覧](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html)には各言語のコードがあり、たとえばベトナム語は`vie`です。コマンドの末尾に`tsv`を追加すると、認識した単語ごとの信頼度を示す`conf`列を持つ表が得られます。値が低い箇所は最初に確認すべき場所です。値が高くても正しい証拠にはなりません。

## 結果が乱れているとき

ツールを変える前に画像を直します。[Tesseractの品質ガイド](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)にはよくある原因が挙げられています。

| 症状 | 考えられる原因 | 試すこと |
| --- | --- | --- |
| あちこちで文字の誤りが多い | 解像度が低い | 300 DPI以上で再スキャン |
| 行がつながる、乱れる | ページが傾いている | 傾き補正か、正面から撮り直す |
| 端に変な記号が出る | スキャナーの黒い縁 | 切り取る |
| ぎりぎりに切り抜くと結果が空、または低品質 | 余白がない、または大きすぎる | 小さな余白を残す |
| 汚れが句読点と読まれる | ノイズ | 明るい光、きれいなスキャン |
| 表の値がごちゃ混ぜ | レイアウトが理解されていない | 列を切り出すか、表を手入力 |

スマホで撮るときは、ページと平行に持ち、反射を避けるために横から光を当て、画面いっぱいにページを収めます。

手書き文字は別の問題です。OCRmyPDFのドキュメントには、手書きは認識できないと書かれています。また、段組みの読み順が誤ることや、意味不明な文字列を出すことがあるとも警告しています。

## 流し読みではなく誤りを確認する

流し読みでは、お金に関わる誤りこそ見落としてしまいます。手軽な確認を3つ使いましょう。

1. サンプルで**測定する**：数行を手で打って比較する。
2. `B1ue`のように英字と数字が混ざった**怪しい語に印を付ける**。
3. 計算があるもの（行の金額や合計）はすべて**再計算する**。

次を`check_ocr.py`として保存し、`python3 check_ocr.py`を実行します。標準ライブラリのみを使います。レシートは方法を示すために**手で作った架空のもの**で、OCRエンジンの出力ではありません。

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

出力は次のとおりです。

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

3文字の誤りで文字誤り率はわずか3.4%で、一見よさそうに見えます。それでも合計は間違っています。3つ目の誤り（57000が51000と読まれた）は英字と数字が混ざらないため、計算チェックでしか見つかりません。1つの指標だけでは足りないのはこのためです。

`check_sums`のパターンを自分のレイアウトに合わせ、`TRUTH`と`OCR`を自分のテキストに置き換えてください。サンプル結果を固定している`assert`行は、更新するか削除します。

## AIアシスタントで整える

チャットアシスタントは、乱れた改行を直したり、行を表にまとめたりできます。一方で、黙って数字を「訂正」したり、欠けた単語を作り出したりすることもあります。これは[ハルシネーション](@guide:hallucination)の一種です。承認しない限り一文字も変えないこと、読めない部分は`[?]`と記すことを指示し、出力は記憶ではなくOCRのテキストと比較してください。

長い文書については[AIでPDFを要約する方法](@guide:ai-summarize-documents)を参照し、先にOCRをかけてください。表を表計算ソフトに移すなら[ExcelでのAI活用](@guide:ai-for-excel)を読みましょう。引用する数字には[ファクトチェックのチェックリスト](@res:hallucination)を手元に置いてください。

## 深掘り

**文字誤り率と単語誤り率。**このスクリプトは編集距離（挿入、削除、置換）を正解テキストの長さで割ります。単語誤り率は単語単位で同じ計算をするもので、1文字の誤りで単語全体が誤りになるため、より厳しくなります。どちらも人が入力した信頼できる正解が必要です。

**アクセント記号のある言語ではUnicodeが重要です。**同じアクセント付きの文字は、1つのコードポイントとしても、文字と記号の組み合わせとしても保存できます。スクリプトは先に両方のテキストを同じ形式に正規化するので、見た目が同じ文字が誤りに数えられることはありません。

**問題が出やすい所から抜き取って確認する。**大量の保管資料では、最初のページだけでなく、状態の悪いスキャンのページを確認します。法律、医療、金融に関わるものは、誤り率の結果にかかわらずすべての数字を確認してください。

**原本を残す。**OCRの出力は便利な写しにすぎません。証拠はスキャンのほうなので、両方を保存し、同じ名前の付け方にします。

## うまくいかない場面

装飾的なフォント、文字に重なる印鑑、薄くなった感熱紙、手書き、密な段組みは、無料ツールではしばしば太刀打ちできません。そのような場合は、直すより手入力のほうが速いこともあります。計算チェックが役立つのは数字が一致すべき箇所だけで、誤った口座番号や読み違えた名前は検証できません。

## まとめ

- 画像1枚ならスマホやWindowsの標準ツールを使う。
- スキャンPDFをパソコンから出せない場合はOCRmyPDFを使う。
- ツールを変える前に画像を改善する。
- 数字と名前を確認し、合計を再計算する。
- テキストの隣に元のスキャンを保存する。

## よくある質問（FAQ）

### 請求書には無料OCRで十分ですか

下書きとしては十分なことが多いですが、確認なしで使ってはいけません。合計を再計算し、識別番号は1文字ずつ比較してください。

### PDFがスキャンかどうかを見分けるには

リーダーで1文を選択してみてください。ページ全体が画像としてしか選べなければ、おそらくスキャンです。

### OCRで表のレイアウトは保てますか

期待しないでください。Googleは表や段組みはおそらく検出されないとし、Tesseractのガイドも追加のレイアウト処理なしでは表は難しいと述べています。

### OCRのために文書をアップロードしても安全ですか

文書とサービスによります。機密性の高い資料はローカルのツールを優先し、サービスのデータ利用条件を読んでください。

次のステップ：[抽出したテキストをAIで要約する](@guide:ai-summarize-documents)。
