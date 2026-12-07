---
id: ai-crawlers
title: robots.txtでAI学習クローラーを拒否し検索は残す
description: どのAIボットが学習用で、どれが検索用か。コピーして使えるrobots.txtとPythonの確認スクリプトを紹介します。標準ライブラリはバージョンで判定が変わることがあります。
order: 201
category: workflows
tags: robots.txt|AIクローラー|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: 目的を決める>ボット名を調べる>robots.txtを書く>チェックを実行>サーバーログを読む
glance: 学習用=GPTBot、ClaudeBot|検索用=OAI-SearchBot、Claude-SearchBot|ではないもの=セキュリティの壁
anchors: AIクローラー 拒否|AIボット向けrobots.txt|GPTBot ブロック|llms.txtとは
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: 初心者
value: 学習用ボットと検索用ボットを分けるrobots.txt、実行できるRFC 9309準拠の判定コード、Python 3.9.6と3.15.2が同じファイルを違って読むという実測結果。
format: mini-project
opening: question
date: 2026-12-08
publish_at: 2026-12-08T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

自分の文章をAIの学習データに入れず、それでもChatGPTやClaudeへの質問で引用されるには、どうすればよいでしょうか。短く答えると、`robots.txt`で**学習用ボット**（`GPTBot`、`ClaudeBot`、`Google-Extended`トークン）**を拒否**し、**検索用ボット**（`OAI-SearchBot`、`Claude-SearchBot`、`PerplexityBot`）**は拒否しない**ことです。次のファイルをドメインのルートに置きます。

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

`/private/`とサイトマップのアドレスは自分のものに変えてください。フォームで作りたい場合は、[robots.txt・llms.txtジェネレーター](/ja/apps/llms-txt-robots-generator/)をどうぞ。

## 各ボットの役割

この表は、2026-12-05に読んだ各社の公式ドキュメントをまとめたものです。名前や方針は変わるので、本番のファイルを編集する前に出典を開いてください。

| robots.txtでの名前 | 会社 | 公式に示された目的 | 補足 |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | 学習に使われる可能性があるコンテンツ | 検索用ボットとは独立して設定する |
| `OAI-SearchBot` | OpenAI | ChatGPT検索でページを表示 | 拒否すると検索の回答に出なくなる。ナビゲーション用リンクは残ることがある |
| `ChatGPT-User` | OpenAI | ユーザーが依頼した取得 | robots.txtは「適用されない場合がある」 |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | 学習に寄与する可能性があるコンテンツ | `Crawl-delay`に対応 |
| `Claude-SearchBot` | Anthropic | 検索結果の改善 | 拒否すると可視性が下がる可能性がある |
| `Claude-User` | Anthropic | ユーザーに答えるためのページ取得 | 拒否するとその取得が止まる |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | 将来のGeminiモデルの学習と[Gemini製品でのグラウンディング](https://developers.google.com/crawling/docs/google-extended)。Google検索には影響しない | 専用のHTTPユーザーエージェントはない。拒否すると、そこでの情報源から外れる可能性がある |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Perplexityの検索結果 | 基盤モデルの学習には使わないと明記 |
| `Perplexity-User` | Perplexity | ユーザーが依頼した取得 | 一般にrobots.txtを無視すると明記 |

ユーザー起点の取得の行が、限界を示しています。robots.txtは、どの機械もページを読まないことを保証しません。

## robots.txtにできない3つのこと

- **セキュリティではありません。**[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309)は、これらのルールはアクセス認可の一種ではないと述べています。非公開の資料はログインの内側に置きます。
- **Googleからページを削除しません。**[Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro)によると、ブロックしたURLも、他からリンクされていればインデックスされることがあります。その目的には`noindex`かパスワードを使います。
- **収集済みのデータは取り戻せません。**Anthropicは、`ClaudeBot`の拒否を、**今後の**コンテンツを学習データセットから除外する合図と説明しています。

## ルール順の落とし穴

RFC 9309では**一致が最も長いルール**が優先され、`Allow`と`Disallow`が同等なら`Allow`を使うべきとされています。「最初の行が勝つ」と思っている人は少なくありません。

同じファイルを[Python標準ライブラリ](https://docs.python.org/3/library/urllib.robotparser.html)の`urllib.robotparser`に通しました。このファイルは`Allow: /private/press/`より前に`Disallow: /private/`を書いています。

| Python | 検索ボットは`/private/press/a`を読めるか |
| --- | --- |
| 3.9.6 | 読めない（先のルールが勝つ） |
| 3.15.2 | 読める（最長一致） |

試したのはこの2バージョンだけで、環境はmacOSです。実務上の要点は、ルールの照合方法を知らないうちはチェッカーを信用しないことです。どちらの読み方でも安全にするには、範囲の狭い`Allow`行を、広い`Disallow`より**前に**置きます。

## 5分で自分のファイルを確認する

下のスクリプトは標準ライブラリだけを使います。`ROBOTS`を自分のファイルに置き換え、`python3 check_robots.py`を実行します。`rfc`列は、RFC 9309をもとに書いた短い判定器の結果です（`*`と`$`には十分です）。`stdlib`列は、手元のPythonの答えです。

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

サンプルファイルで見るべき点は次のとおりです（値は自分のルールによって変わります）。`GPTBot`はすべてのパスで`False`、`OAI-SearchBot`は`/guide/`で`True`になるはずです。2つの列が食い違うなら、そのファイルは読み手しだいで結果が変わるので、行の順序を直してください。

間違えやすい点がひとつあります。ボット専用のグループがあると、そのボットは**そのグループだけ**を使い、`*`のルールは追加されません。上のサンプルでは`GPTBot`はすべて拒否なので、失うものはありません。`Crawl-delay`を足すためだけにグループを作る場合は、`Disallow`行もそこへコピーしてください。

## llms.txtは必要か

[llms.txt](https://llmstxt.org/)は2024年9月に公開された**提案**です。通常はサイトのルートに置くMarkdownファイルで、必須のH1タイトルの後に、任意の要約とリンク一覧が続きます。何かをブロックする機能はありません。

Google検索については、[公式ドキュメント](https://developers.google.com/search/docs/appearance/ai-features)が、このようなファイルは使われず、順位を助けも損ないもしないとしています。SEOの裏技ではなく、読むことを選んだツール向けのおまけと考えてください。

## 深掘り

公開後は`https://example.com/robots.txt`（自分のドメインに置き換え）を開き、サーバーが正しい内容を返すか確認します。RFC 9309では、ファイルに到達できない場合を除き、クローラーはキャッシュを24時間を超えて使うべきではありません。OpenAIは、検索への反映に約24時間かかると述べています。

次にサーバーログを読みます。ユーザーエージェント文字列は偽装できるので、ファイアウォールで絞る場合は、各社が公開するIPリスト（OpenAIとPerplexityは公開しています）と照合してください。Anthropicは、IPブロックではオプトアウトが確実に維持されない可能性があるとしています。

関連記事：[AIを安全に使う](@guide:safety)、[トークンとは](@guide:tokens)、[MCPとは](@guide:mcp)、AIのプライバシー設定、[AIのハルシネーション](@guide:hallucination)。

→ [AIエージェントは要る？分岐図で判断する](@guide:agents)

## よくある質問（FAQ）

### GPTBotを拒否するとChatGPTからの流入を失いますか

OpenAIは`GPTBot`と`OAI-SearchBot`を独立した設定として説明しています。前者を拒否して後者を許可するのは、有効な構成です。

### Google-Extendedを拒否するとGoogleの順位に影響しますか

Googleは`Google-Extended`を制御用トークンと説明しており、検索を担う`Googlebot`とは別です。Googleに載り続けたいなら`Googlebot`は拒否しないでください。

### すべてのAIボットを拒否したい場合は

表が扱うのはOpenAI、Anthropic、Google、Perplexityだけです。これらの名前と、ログで見つけた他の名前を`Disallow: /`のグループに加えます。robots.txtで全AIボットの拒否は保証できません。AI検索での引用は手放すことになり、ユーザー起点の取得は起こりえます。

### どのくらいの頻度で見直すべきですか

数か月ごとです。各社がボット名を追加することがあり、書いていない名前は`*`のグループに入ります。
