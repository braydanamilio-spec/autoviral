---
id: clean-csv
title: 乱れたCSVをAIとPythonできれいにする方法
description: クリーニングのルールはAIに提案させ、適用はPythonに任せます。除外した行を見える形で残し、全レコードを数える、実行できる標準ライブラリのスクリプトです。
order: 223
category: workflows
tags: CSV|データクリーニング|Python
tagkeys: csv|data-cleaning|python
flow: 元ファイルをコピー>安全に抜き出す>AIがルールを提案>Pythonが適用>件数を突き合わせる
glance: AIの役割=ルールの提案|Pythonの役割=毎回同じように適用|禁止=黙って削除や推測をすること
anchors: 乱れたCSV クリーニング|Python CSV 整形|AI データクレンジング|CSV クリーニング スクリプト
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: 中級者
value: 日付と小数のルールを明示し、除外行レポート、件数の突き合わせ、表計算の数式対策を備えた、テスト済みの標準ライブラリ製クリーナー。
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

乱れたCSVをAIとPythonできれいにするとき、ファイル全体をチャットボットに貼り付けて「きれいな版をください」と頼んではいけません。列名と匿名化した数行を見せて**ルールを提案させ**、そのルールを自分で確認し、適用はスクリプトに任せます。スクリプトは5,000行目も5行目とまったく同じように扱い、除外したレコードをすべて理由つきで残し、来月も再実行できます。このミニプロジェクトでは、そのスクリプトを標準ライブラリだけで作ります。

## 乱れたファイルと目標

サンプルは、よくある問題を抱えた小さな注文データの書き出しです。

- 先頭にバイトオーダーマーク（BOM）があり、区切りはカンマではなくセミコロン。
- 日付の書式が2種類あり、実在しない日付が1つ。
- 名前に余分な空白。
- 同じカテゴリが2通りの表記で書かれ、未知のカテゴリも1つ。
- 同じ注文の二重入力、項目の足りない行、`=`で始まるセル。

目標は、問題が一つもないファイルではありません。きれいなファイルと、きれいにできなかったものの一覧の**両方**です。正常 + 除外 + 重複の件数が、入力レコード数と一致しなければなりません。空行は無視します。

## ステップ1：原本を守る

元ファイルは読み取り専用にして、結果は新しいファイルに書き出します。データに氏名、メールアドレス、口座情報などが含まれる場合は、オンラインのアシスタントに何かを見せる前に架空の値に置き換え、勤務先のルールに従ってください。[AIを安全に使う](@guide:safety)方法と[安全な利用チェックリスト](@res:safety)も参照してください。

## ステップ2：AIにはデータではなくルールを頼む

```text
CSVの書き出しから取った列名と、架空の8行です。
気づいたデータ品質の問題をすべて挙げてください。
それぞれについてルールを提案してください。何を変えるか、何を除外するか、何が判断できないか。
行を書き直さないでください。日付の順序と小数点の記号が不明なら、私に質問してください。
```

最後の一文が重要です。`05/12/2026`は、ある慣習では12月5日、別の慣習では5月12日で、その値1つだけではどちらかを示すものはありません。`1.250`は千二百五十かもしれず、一と四分の一かもしれません。これはファイルを書き出したシステムに関する事実です。調べて確かめ、誰にも推測させないでください。カテゴリも同じで、アシスタントは2つの表記が同じグループだと提案できますが、決めるのはあなたです。ここでは[よいプロンプト](@guide:prompts)が役立ちます。ルールをデータとして受け取りたい場合は[LLMから確実にJSONを受け取る方法](@guide:structured-output)を参照してください。

| 判断 | 決める人 | 置き場所 |
| --- | --- | --- |
| 日付の順序、小数点の記号 | 元システムをもとにあなた | `RULES` |
| どの表記が同じカテゴリか | AIが提案し、あなたが承認 | `RULES` |
| 何を重複とみなすか | あなた | スクリプト |
| ルールの適用 | Python | スクリプト |

## ステップ3：Pythonでルールを適用する

スクリプトにはPython 3.9以降が必要です。ネットワークもキーも使いません。

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

`clean_csv.py`として保存し、`python3 clean_csv.py`を実行します。2026-12-05の実行結果は次のとおりです。

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

6件のレコードが入り、2件がきれいになって出力され、3件が除外され、1件が重複でした。レコード番号はヘッダーを1として空でないレコードを数えたものです。空行や項目内の改行があると、エディタの行番号とは異なることがあります。

## ステップ4：スクリプトがこう動く理由

**読み込み。** Pythonの[csvドキュメント](https://docs.python.org/3/library/csv.html)は、引用符で囲まれた項目内の改行を正しく読むために、ファイルを`newline=''`で開くよう述べています。スクリプトは`io.StringIO`で同じことをしています。[`utf-8-sig`コーデック](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig)は先頭のバイトオーダーマークを取り除きます。残ると最初の列名にくっついてしまいます。別の文字コードのファイルはエラーになります。実際の文字コードを調べて、その行を変更してください。

**区切り文字。** スクリプトは1行目のカンマ、セミコロン、タブを数えます。これは単純な推測で、ヘッダーに他の文字が含まれると失敗します。分かっている場合は`delimiter=`で指定してください。標準ライブラリには`csv.Sniffer`もありますが、これもヒューリスティックです。

**構造。** 標準ではなく情報提供目的の文書である[RFC 4180](https://www.rfc-editor.org/rfc/rfc4180)は、各行の項目数はそろえるべきで、空白は項目の一部だとしています。実際のファイルはさまざまです。欠けている値が途中にあるかもしれないため、スクリプトは項目数の違うレコードを穴埋めせずに除外します。`strict=True`を指定すると、引用符の崩れた入力はエラーになります。

**値。** テキストは[unicodedataのページ](https://docs.python.org/3/library/unicodedata.html)で説明されているNFCに正規化し、項目内の改行を含む連続した空白は1つの空白にまとめます。改行に意味があるメモがあるなら`tidy`を変更してください。金額は`Decimal`と厳格なパターンを使うため、`1,2,3`は123と読まれずに除外され、ドットが桁区切りの場合の`0.500`も除外されます。`1.250`のような値はやはり`decimal_mark`の設定に従うので、その設定は正しくなければなりません。

**重複。** 整形後の全列が一致する場合だけ重複とみなします。値がまったく同じ本物の購入が2件あると、それもまとめられてしまいます。できれば書き出しに注文IDを含めてください。

**数式。** `=SUM(A1:A9)`のようなセルは、表計算ソフトで実行される可能性があります。[OWASPのCSVインジェクションのページ](https://community.owasp.org/attacks/CSV_Injection)には、危険な先頭文字が列挙されています。スクリプトは先頭にアポストロフィを付けますが、Excelは保存して開き直すとこうした保護を外すことがあり、どのプログラムにも通用する単一の方法はないとOWASPは警告しています。知らない相手からのファイルは信頼できないものとして扱ってください。

## ステップ5：自分のファイルで実行する

`RAW`のサンプルを`open("orders.csv", "rb").read()`に置き換え、`RULES`を編集し、サンプルの件数にしか合わない最後の`assert`を削除して、結果を書き出します。

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

その後、突き合わせを行います。レコードを数え、元システムで分かっている合計と比べ、ランダムに選んだきれいな行10件を原本と並べて確認します。除外されたレコードはすべて読んでください。同じ理由のものが多ければルールが足りません。ルールを追加して、ファイル全体を再実行してください。出力を手で直してはいけません。

## 深掘り：大きなファイルと繰り返し実行

この版はファイル全体をメモリに載せます。ほどほどの大きさの書き出しなら問題ありません。大きなファイルでは、レコード単位で読み書きし、重複検出用のキーの集合だけを保持してください。pandasのようなライブラリにはより多くの機能がありますが、依存関係が増え、型の自動推測を管理する必要があります。

ルールと小さなテストファイルは、スクリプトのそばに置いてください。新しい種類の乱れが出てきたら、まずテストファイルに行を追加してから、ルールを変えます。作業が表計算ソフト上で、問題が取り込みではなく数式にある場合は、[ExcelでのAI活用](@guide:ai-for-excel)のガイドを使ってください。AIが提案するルールは、他の[ハルシネーション](@guide:hallucination)と同じく、自信ありげに間違うことがあります。[ファクトチェック・チェックリスト](@res:hallucination)は役立つ習慣です。

## よくある質問（FAQ）

### CSVをAIツールにアップロードして、きれいにしてもらうだけではだめですか？

ごく小さく機密性のないファイルなら試せますが、すべての行を検証する必要があります。スクリプトなら、変更を確認でき、繰り返せます。

### 問題のある行を自動で削除しないのはなぜですか？

除外された行は、打ち間違いのある本物の注文かもしれません。誰かが発生元で直せるように、理由と一緒に残してください。

### 書式が混在する日付はどうきれいにしますか？

元システムが出力すると分かっている書式を、順番に並べます。同じ形に対して日が先と月が先の両方を追加してはいけません。あいまいな値は、先に書いたほうで読まれてしまいます。

### スクリプトは元のファイルを変更しますか？

いいえ。サンプルは文字列からバイトを読み、ファイル版も入力は読むだけです。別のファイル名に書き出してください。
