# Japanese glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real Japanese text, not from a wish list.

**Corpus:** `site/content/ja/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang ja` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles add a few Latin hits). Front matter is only checked for English sentences (18 of 85 articles still have an English `value:` line, and `level:` mixes 初心者 56 / 中級者 13 / 中級 4). Counts are raw regex matches ("hits, files") computed with Python on that prose; rerun before relying on an exact number. Japanese UI strings live in `site/strings.ja.json` (no `site/apps/i18n/ja.json` exists).

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names, model names and source titles stay as the vendor writes them. The Japanese text is already clean: loanwords are katakana, punctuation is full width, and the register is consistent. The problems are a handful of long-vowel spelling splits, label drift, and typography at the edges (dates, currency, spacing).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **エージェント**; **AIエージェント** on first mention and in titles; no space after AI | AI エージェント, 代理人, agent in Latin (0 in prose, 8 only inside source titles) | エージェント 141 in 30 files, AIエージェント 30 in 21 | AIエージェントは、目標に向けて複数のステップを自分で進めます。 |
| 2 | token | **トークン**; **入力トークン** / **出力トークン** | token in Latin (8 hits, all inside source titles), トークン数 is fine | トークン 214 in 35 files, 入力 10 / 出力 6 | 1ステップで約3,000の入力トークンを送ります。 |
| 3 | prompt | **プロンプト** (指示 for a plain instruction is fine, 148 hits) | プロンプト文 (1), 指示文 (2), prompt in Latin (9, source titles only) | プロンプト 436 in 69 files | よいプロンプトは、役割、作業、形式を書きます。 |
| 4 | system prompt | **システムプロンプト** | システム指示 (2 in 2 files), システムメッセージ (0), システム プロンプト (0) | 23 in 13 files | 固定のルールはシステムプロンプトに置きます。 |
| 5 | context window | **コンテキストウィンドウ** (no spaces, no middle dots) | コンテキスト ウィンドウ, コンテキストウインドウ, コンテキスト・ウィンドウ, 文脈ウィンドウ (0, high-risk) | 47 in 30 files | コンテキストウィンドウは上限であって、目標ではありません。 |
| 6 | hallucination | **ハルシネーション**; **作り話** as a plain-word gloss (22) | 幻覚 (0, high-risk), ハルシネーション現象 (0), hallucination in Latin (2, source titles) | ハルシネーション 67 in 42 files | ハルシネーションは自信ありげに聞こえます。 |
| 7 | LLM | **LLM**; first mention **LLM（大規模言語モデル）** or **言語モデル** | LLMs (0), 大規模言語モデル（LLM） order flip is tolerated | LLM 45, 言語モデル 25 | LLMは次のトークンを予測します。 |
| 8 | AI / generative AI | **AI** (Latin, half width), **生成AI** | 人工知能 outside a gloss or an official title (4, fine once as "AI（人工知能）"), ＡＩ (0), ジェネレーティブAI (0) | AI in 84 of 85 files, 生成AI 23 | 生成AIは作り話をすることがあります。 |
| 9 | RAG | **RAG**; first mention **RAG（検索拡張生成）** | リトリーバル拡張, 検索強化生成 (0) | RAG 55 in 15 files, 検索拡張生成 8 | RAGは先に資料を探してから答えさせます。 |
| 10 | fine-tuning | **ファインチューニング** (no middle dot) | ファイン・チューニング, 微調整 (0, high-risk); Fine-tuning in Latin only as a gloss | 14 in 4 files | まずプロンプトを試し、そのあとでファインチューニングを検討します。 |
| 11 | embedding | **埋め込み**; first mention **埋め込み（エンベディング）** | エンベディング standing alone (2), エンベッディング, 組み込み表現 (0) | 埋め込み 45 in 6 files | 各チャンクを埋め込みに変換します。 |
| 12 | vector database | **ベクトルデータベース** | ベクターデータベース, ベクトルDB, ベクタDB (0) | 4 in 2 files | 小さな試作では、ベクトルデータベースは不要です。 |
| 13 | chunk | **チャンク** (RAG), **分割** (the action) | 断片 only for plain text (0) | チャンク 34 in 2 files | チャンクの大きさは質問セットで試します。 |
| 14 | workflow | **ワークフロー** | ワーク・フロー, 作業フロー (0); workflow in Latin (0 in prose, 61 only in front matter keys) | 70 in 27 files | n8nではWebhookがワークフローを開始します。 |
| 15 | caching | **キャッシュ**; **プロンプトキャッシュ** for the feature; **キャッシュヒット** | プロンプトキャッシング, プロンプト・キャッシュ, キャッシング (0, high-risk) | キャッシュ 80 in 13 files, プロンプトキャッシュ 16 | プロンプトキャッシュを使うと、繰り返す入力が安くなります。 |
| 16 | prompt injection | **プロンプトインジェクション** | プロンプト・インジェクション, プロンプト注入, 命令注入 (0, high-risk) | 38 in 24 files | 外部の文章は命令ではなくデータとして扱います。 |
| 17 | checklist | **チェックリスト**; resource titles are written as the vendor of the file wants (チェックリスト（印刷用）) | チェック・リスト, チェック リスト, チェックシート, 確認リスト, 点検表 (0, high-risk) | 84 in 61 files | チェックリストは1ページに収まります。 |
| 18 | cheat sheet | **チートシート** (UI strings and prose agree) | 早見表 (12 in 9 files, two resource titles use it too, align them), カンニングペーパー, 虎の巻 (0) | チートシート 10 in 9 files | Claude Codeのチートシートを手元に置きます。 |
| 19 | API key | **APIキー** (no space) | API キー, APIの鍵, API鍵, API key in Latin (0 in prose; 5 only in source titles) | 38 in 15 files | キーは用途ごとに分け、リポジトリには置きません。 |
| 20 | MCP / API | **MCP**, **API** (Latin; plural never takes -s) | MCPs, APIs (0), ＡＰＩ (0) | MCP 65, API in 39 files | MCPはAIアプリをツールにつなぐ標準です。 |
| 21 | tool use / function calling | **ツール利用** (feature), **ツール呼び出し** (each call), **Function Calling** (feature name, Latin) | ツール使用 (1), ツールコール, ツールコーリング (0); 関数呼び出し only as a gloss (2) | ツール利用 7, ツール呼び出し 8 | ツール利用では、実行するのはアプリで、モデルは依頼するだけです。 |
| 22 | rate limit | **レート制限**; **利用制限** for consumer plans | レートリミット, レイトリミット, リクエスト制限 (0, high-risk); rate limit in Latin (3, source titles) | レート制限 10 in 7 files, 利用制限 2 | 429のレート制限では待ってから再試行します。 |
| 23 | retry / backoff | **再試行**, **バックオフ** | リトライ, リトライ処理, バックオフ処理 (0, high-risk) | 再試行 46 in 14 files, バックオフ 8 | 待ち時間を倍にしながら再試行します。 |
| 24 | request | **リクエスト** (API); **依頼** (plain sense) | 要求 (23) is tolerated for plain "demand" only, never for an HTTP request | リクエスト 63 in 15 files | リクエストの本文には入力が含まれます。 |
| 25 | free plan | **無料プラン**; **無料枠** for the free allowance inside a service | フリープラン, フリーティア, フリー枠, 無償プラン, free tier (0, high-risk) | 無料プラン 28, 無料枠 29 | 無料プランの上限は変わります。 |
| 26 | paid plan | **有料プラン** | 有償プラン, 課金プラン, ペイドプラン (0) | 13 in 11 files | 一部の機能は有料プランが必要です。 |
| 27 | privacy | **プライバシー**; **個人情報** (personal data) | プライヴァシー (0) | プライバシー 78, 個人情報 25 | 有料にしてもプライバシーの問題は解決しません。 |
| 28 | crawler | **クローラー** (AIクローラー); **ボット** for bots in general | クローラ without ー (0) | クローラー 1, ボット 50 | robots.txtでAIクローラーを拒否します。 |
| 29 | long vowel ー (-er, -or) | keep ー on **ユーザー, サーバー, プロバイダー, コンピューター, ヘッダー, トークナイザー** | ユーザ, サーバ, プロバイダ, コンピュータ, ヘッダ, トークナイザ (0) | ユーザー 42, サーバー 153, プロバイダー 31 | サーバーが正しい内容を返すか確認します。 |
| 30 | long vowel ー (drop) | **ブラウザ, メモリ, エディタ, パラメータ, ライブラリ, ディレクトリ** (shorter form is the majority) | ブラウザー (6 in 3 files; `site/strings.ja.json` also uses it 6 times, align it), メモリー (3), エディター (5), パラメーター (1) | ブラウザ 62, メモリ 42, エディタ 7, パラメータ 7 | ブラウザだけで動きます。 |
| 31 | folder | **フォルダ** or **フォルダー** (tie 25 / 22, both tolerated) | none flagged | | 動画は専用のフォルダに入れます。 |
| 32 | computer / phone | **パソコン** (a user's PC), **コンピューター** (technical), **スマホ** (casual), **スマートフォン** | ノートPC only for a product name; スマフォ, スマートホン (0) | パソコン 35, スマホ 20, スマートフォン 8 | 自分のパソコン上で動きます。 |
| 33 | video | **動画** | ビデオ (5 only in product names such as "ビデオ会議") | 動画 145 in 22 files | 動画を圧縮して画質を保ちます。 |
| 34 | email | **メール** | Eメール, E-mail, email (0 in prose) | 84 in 27 files | AIでメールを下書きします。 |
| 35 | app | **アプリ** (casual, dominant), **アプリケーション** (formal, 12) | none flagged, both stay | アプリ 196, アプリケーション 12 | 誰が公開したアプリかを確認します。 |
| 36 | settings | **設定** | セッティング (0) | 229 in 61 files | アカウントの設定を開きます。 |
| 37 | file / folder | **ファイル**, **フォルダ** | none | ファイル 523 | 元のファイルは残します。 |
| 38 | upload / download | **アップロード** / **ダウンロード** | 取り込み for upload (0) | 90 / 57 | ファイルをアップロードすると、第三者に送られます。 |
| 39 | screenshot | **スクリーンショット** | スクショ (1), 画面キャプチャ, スクリーンキャプチャ (3) | 11 in 9 files | スクリーンショットにキーを写さないでください。 |
| 40 | backup | **バックアップ** | none | 5 | 削除する前にバックアップを取ります。 |
| 41 | offline / local | **オフライン**; **ローカル** | オフ・ライン, 非接続 (0) | オフライン 16, ローカル 50 | Ollamaでモデルをオフラインで動かします。 |
| 42 | self-hosting | **セルフホスト** | セルフホスティング, 自己ホスト (0) | 11 in 1 file | n8nをセルフホストするか、クラウドで使うか。 |
| 43 | open source | **オープンソース** | オープン・ソース, OSS spelled bare (0) | 8 in 8 files | オープンソースのモデルがすべて自由とは限りません。 |
| 44 | prompt engineering | **プロンプトエンジニアリング** | プロンプト工学 (0) | 25 in 21 files | プロンプトエンジニアリングの基本。 |
| 45 | spreadsheet | **スプレッドシート**; **Excel** by name | 表計算 (0) | 3 | スプレッドシートに質問を1行ずつ並べます。 |
| 46 | node / trigger | **ノード**, **トリガー** | トリガ, ノウド (0) | ノード 19 in 2 files, トリガー 15 | Webhookノードがトリガーになります。 |
| 47 | logs | **ログ** | 記録 for a log is not used (0) | 153 in 46 files | ログは標準エラーに書きます。 |
| 48 | web | **ウェブサイト** (kana, also in UI strings), **Webページ**, **Web検索**, **Webサービス** (Latin before a short noun) | Webサイト (1 hit, linted); ウェブページ (7), ウェブ検索 (1), ウェブサービス (2), ウェブアプリ (1) are tolerated until a content pass | ウェブサイト 7, Webページ 16, Web検索 4 | Webページの内容はデータとして扱います。 |
| 49 | level (front matter) | **初心者** / **中級者** | 中級 (4), 初級 (0; used only in `site/strings.ja.json` level_b / level_i) | 初心者 56, 中級者 13 | level: 初心者 |
| 50 | page names | **プライバシーポリシー**, **利用規約**, **アフィリエイトに関する開示**, **お問い合わせ** (as in `strings.ja.json`) | プライバシー・ポリシー, 個人情報保護方針 (0) | | プライバシーポリシーをご確認ください。 |

## 2. Calques and stiff phrasing found

The Japanese is natural and polite. It does not have the typical machine-translation problems of wrong particles or "ことができる" chains (ことができ 9, できます 549). The problems are label drift, English left over, and a few English-shaped rhythms.

| Found (count) | Where | Better |
|---|---|---|
| Step labels written as one-word sentences with a **full stop inside the bold**, copied from English "Fix.": **対処。** 14, **根拠。** 6, **確認。** 9, **確認方法。** 5, **実際は。** 6, **理由。**, **対策。** next to the colon forms **対策：** 17, **根拠：** 12, **理由：** 7, **確かめ方：** 5 | 20 or so articles | Colon inside the bold: **対策：**, **根拠：**, **理由：**, **確かめ方：**, **実際：** |
| Same idea, several labels: 期待する結果 13 / 期待される結果 12; 何が起こるか 10 / 起きること 7; 実際 6 / 本当のところ 6 / 実際は 6; 対策 17 / 直し方 4 / 対処 14; 理由 7 / なぜ 5; 確かめ方 5 / 確認方法 5 / 確認 9 | about 25 articles | 期待される結果：, 何が起こるか：, 実際：, 対策：, 理由：, 確かめ方： |
| The "when this does not apply" label: **この(アドバイス\|助言)が当てはまらない場合** (bold labels 16 + 6), **当てはまらない場合。** 9, headings これが当てはまらない場合 4, この助言が当てはまらない場合 2, 深掘り：…、当てはまらない場合 1; closing punctuation 。 12, ： 4, no punctuation | 30 places | **このアドバイスが当てはまらない場合：** (bold line), heading text is not used for it |
| Optional deep-dive heading in three names: **深掘り** 34 + 18 with a subtitle, **さらに深く** 9, **一歩踏み込む** 12 | 56 articles | ## 深掘り, subtitle after a full-width colon: ## 深掘り：テーマ |
| Closing heading in five names: **まとめ** 29, **要点** 9, **この記事のまとめ** 6, **この記事のポイント（Key takeaways）** 6, **要点まとめ** 3 | 53 articles | ## まとめ |
| FAQ heading: **よくある質問（FAQ）** 79 against bare **FAQ** 6 | 6 articles | ## よくある質問（FAQ） |
| English leftover inside a Japanese heading: **Key takeaways** in parentheses (6) and bare **FAQ** (6) | 12 articles | remove the English gloss; FAQ only inside （FAQ） |
| Sources line `**参考資料（2026-12-02 確認）**` (12) while UI string says 出典と参考資料 and 最終確認日 | 12 articles | keep this exact bold line (consistent 12 of 12); its space before 確認 is the one allowed space next to digits |
| Over-use of **あなた** as a literal "you" (180 hits in 64 files, up to 7 per article) | many | drop the subject: 次のプロンプトを貼ります, not あなたは次のプロンプトを貼ります; keep あなた only for contrast |
| Teardown headings copied word for word: **患者：弱いプロンプト** (patient), **解剖：** (anatomy), **疑り深い人の反論**, **ビフォーとアフター** | prompt-kakikata, ai-markdown-kakikata, rag-toha | **悪い例：**, **分解：**, **よくある疑問**, **改善前と改善後** (only three files, soften when editing) |
| "という意味です" chains: という意味 19 in 14 files, ことを意味します 5 | 17 articles | write the plain verb: 失敗したことを意味します → 失敗しています |
| Formal register check: 常体 (だ・である) in bullets only: である。7, a checklist of past-tense ticks (- [ ] ... した。) 80 in 3 files | ai-anzen-tsukaikata, ai-code-review, ai-privacy-settei-checklist | tolerated inside checklist items; never in running prose |
| Half-width colon after Japanese: 41 in 10 files (関連記事: …, 深掘り: …, **メソッド:**, **使う場面:**) next to full-width ： 770 | api-towa, ai-privacy-settei-checklist, ai-gazou-miwakekata and 7 more | ： |
| Straight ASCII quotes around Japanese or English phrases: 15 in 5 files next to 「」 572 in 79 files | llm-hyouka-nyuumon, ai-mensetsu-renshu, agent-skills | 「…」; ASCII " only in code, tables of literal samples and JSON |
| Dates in prose: 2026年12月5日確認 13 in 10 files next to ISO 39 in 28 files | ai-agent-hiyou, ai-crawler-robots-txt-kyohi, ai-report-gakkou-rule | 2026-12-05; a historic or legal date keeps 年月日 ("2023年1月26日に公開") |
| Currency: $2, $1.29 (10 in 1 file, ai-agent-hiyou) vs 2ドル, 3.00ドル (8 in 3 files) vs 米ドル 1 | 4 articles | 2ドル, 1.29ドル (amount then ドル) |
| Number and unit shape: 5-digit numbers without a comma (96000 Hz, 57000: 4 in 3 files) next to 75,000; multiplication sign x 17 in 5 files next to × 11 in 8 files; range sign ～ 2 against 〜 63 | 8 articles | 96,000 Hz; ×; 〜 |
| Spaces next to Latin text: none in 2 621 + 4 757 adjacent Japanese/Latin pairs, with 17 stray spaces in 8 files (Googleの Gemini, 3,000 x 10, リクエスト数 x （…）) | ai-pdf-youyaku, ai-model-erabikata, ai-agent-toha and 5 more | no space between Japanese and Latin or digits |
| Long-vowel spelling split: ブラウザ 56 vs ブラウザー 6, メモリ 42 vs メモリー 3, エディタ 7 vs エディター 5, パラメータ 7 vs パラメーター 1 | 12 articles, plus 6 in strings.ja.json | see terms 29-30 |
| Web spelled two ways: Webページ 16 vs ウェブページ 7, ウェブサイト 7 vs Webサイト 1 | 9 articles | see term 48; only Webサイト is linted |

## 3. Conventions

- **Register:** polite **です・ます** (敬体) in articles, resources, pages and UI strings (です。/ます。 4 891 sentence ends in all 85 articles; である。/だ。 only 7). Imperatives are **してください** (601) and **しましょう** (40), plain **〜する** is never an instruction in running text. No **でございます** (0). The site speaks as **私たち** (38) and the reader is addressed with **あなた** only when needed (see section 2). The legal pages keep the same です・ます but with the formal keigo set (ご確認ください, いたします, ご提携) already in `strings.ja.json`: do not casualize them.
- **Script choice:** loanwords in **katakana**, not Latin, except established abbreviations and product names: AI, LLM, RAG, API, MCP, CSV, JSON, SRT, PDF, OCR, robots.txt, Webhook, n8n, Claude Code. Every concept in section 1 has a katakana or Japanese form (エージェント, トークン, プロンプト, ハルシネーション, ワークフロー, キャッシュ, ファインチューニング); Latin words appear only inside source titles, quoted UI labels and sample prompts.
- **Long vowel ー:** keep ー on words ending in -er/-or (ユーザー, サーバー, プロバイダー, コンピューター, ヘッダー), drop it on ブラウザ, メモリ, エディタ, パラメータ, ライブラリ, ディレクトリ (the majority in this corpus). フォルダ / フォルダー are tolerated.
- **Punctuation:** full width **、。（）：？！「」『』** and wave dash **〜** for ranges (**3〜5個**, **10〜40ページ**). No half-width , . ( ) : ? ! after Japanese text (0 , . ; ? ! in prose). Question marks are used (？ 317) and exclamation marks almost never (！ 6, all in sample quotes). The middle dot **・** separates katakana lists (103). No em or en dashes (0).
- **Brackets and quotes:** **「…」** for UI labels, quoted words and sample sentences (572); **『…』** only for a quote inside 「」 (2). ASCII " only in code, literal sample tables and JSON. Full-width （…） for glosses: **LLM（大規模言語モデル）**, **RAG（検索拡張生成）**, **埋め込み（エンベディング）**.
- **Spaces:** no space between Japanese and Latin letters or digits (**AIエージェント**, **100万トークン**, **Claude Codeの設定**, **3,000トークン**). One allowed space: before 確認 in the sources line `（2026-12-02 確認）`. Space around a Latin operator or a unit written with Latin letters follows the Latin rule: **100 MB**, **500 ms**, **1080 × 1920**.
- **Digits:** half-width ASCII only (0 full-width). Thousands separator is the **comma** from 4 digits (**1,000**, **3,000**, **75,000**; 66 uses); 万 and 億 for round amounts (**100万トークン**, **150万トークン**; 19 and 3 uses). Identifiers (RFC 9309, port 11434, 1024 bytes) stay unseparated. Decimal separator is a **point**: **0.75語**, **3.4%**, **1.29ドル** (131 uses). Counters stay attached: **3つ**, **5件**, **10ステップ**.
- **Percent and units:** **24%** with the ASCII % directly after the digit (24 uses; ％ 0, パーセント 1). Units follow the digit: **60秒, 5分, 10 MB, 3.5 GB, -14 LUFS**; MB and GB keep a space as in Latin typography.
- **Money:** amount then **ドル**: **2ドル**, **3.00ドル**, **月およそ4ドル**; yen **円**. Never `$2` in prose (10 in one article). Tables may use the header **USD**.
- **Dates:** ISO **2026-12-05** for verification and "as of" dates (39 uses); 年月日 only for historic or legal dates (2023年1月26日, 施行日). Reading-time and article dates in front matter stay ISO.
- **Approximation and ranges:** **約** before a number (399), **およそ / おおよそ** in prose (18); ranges with **〜**, never a hyphen between numbers in prose.
- **Compounds:** one word **AIエージェント, プロンプトキャッシュ, システムプロンプト, プロンプトインジェクション, コンテキストウィンドウ, ファインチューニング, セルフホスト**. No middle dot inside a katakana term and no space.
- **Kanji / kana:** **分かる** 81 and **わかる** 52 both appear (tolerated, do not mix inside one article), **すべて** 204 (never 全て), **たとえば** 27 (never 例えば), **ください** (never 下さい), **できます** (never 出来ます), **ありません** (never 無い as 否定).
- **Labels:** sources line is **`参考資料（2026-12-02 確認）`**, UI strings say 出典と参考資料 and 最終確認日. Step labels end with a **full-width colon inside the bold**: **対策：**, **根拠：**, **理由：**, **確かめ方：**, **実際：**, **期待される結果：**, **何が起こるか：**, **このアドバイスが当てはまらない場合：**.
- **Section headings:** **## まとめ** (closing, 29), **## よくある質問（FAQ）** (79), **## 深掘り** or **## 深掘り：テーマ** (optional deep dive). Resource and page titles keep their own form (チェックリスト（印刷用）, トークン早見表（印刷用） until aligned with term 18).
- **Q and A style:** FAQ questions are headings (### … ですか？); in Q&A lists the format is **Q：** and **A：** with a full-width colon (46 uses).
- **English inside Japanese prose:** only the loanwords and abbreviations above, product, model and plan names, source titles in link text, quoted UI labels and sample prompts. Front matter `value:` and every other field must be Japanese (18 articles still have an English `value:`).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Rules count one warning per article and rule, not per hit. To keep the total near 55 warnings, six real drifts are documented above but deliberately **not** in the JSON because they would add about 110 warnings and need a content pass first: the 当てはまらない場合 label and headings (38 places), the closing heading (24), the deep-dive heading さらに深く / 一歩踏み込む (19), half-width colon after Japanese (10), Latin/Japanese stray spaces (9), ASCII quotes (5), Web / ウェブ compounds (12), 5-digit numbers without comma (2, includes a port number). Add them to the JSON once the articles are fixed. High-risk rules with 0 hits today: ユーザ/サーバ without ー, ファイン・チューニング, プロンプトキャッシング, プロンプト・インジェクション, コンテキスト ウィンドウ, 幻覚, レートリミット, リトライ, フリープラン, チェック リスト, APIキー variants, Eメール, ＡＩ and full-width digits, half-width , . ? ! after Japanese, 下さい, LLMs/APIs.

```json
[
  {"discouraged": "ブラウザー", "preferred": "ブラウザ"},
  {"discouraged": "メモリー|エディター|パラメーター|ライブラリー|ディレクトリー", "preferred": "メモリ / エディタ / パラメータ / ライブラリ / ディレクトリ"},
  {"discouraged": "ユーザ(?!ー)|サーバ(?!ー)|プロバイダ(?!ー)|コンピュータ(?!ー)|ヘッダ(?!ー)|トークナイザ(?!ー)|クローラ(?!ー)", "preferred": "ユーザー / サーバー / プロバイダー / コンピューター / ヘッダー / トークナイザー / クローラー"},
  {"discouraged": "(?<!埋め込み（)エンベディング|エンベッディング|組み込み表現", "preferred": "埋め込み（初出のみ 埋め込み（エンベディング））"},
  {"discouraged": "システム指示|システムメッセージ|システム プロンプト|システム・プロンプト", "preferred": "システムプロンプト"},
  {"discouraged": "コンテキスト ウィンドウ|コンテキスト・ウィンドウ|コンテキストウインドウ|コンテクストウィンドウ|文脈ウィンドウ", "preferred": "コンテキストウィンドウ"},
  {"discouraged": "幻覚|ハルシネーション現象", "preferred": "ハルシネーション"},
  {"discouraged": "ファイン・チューニング|ファイン チューニング|微調整", "preferred": "ファインチューニング"},
  {"discouraged": "プロンプトキャッシング|プロンプト・キャッシュ|プロンプト キャッシュ|キャッシング", "preferred": "プロンプトキャッシュ / キャッシュ"},
  {"discouraged": "プロンプト・インジェクション|プロンプト注入|命令注入|インジェクション攻撃対策", "preferred": "プロンプトインジェクション"},
  {"discouraged": "チェック・リスト|チェック リスト|チェックシート|(?<!要)確認リスト|点検表", "preferred": "チェックリスト"},
  {"discouraged": "早見表|カンニングペーパー|虎の巻", "preferred": "チートシート"},
  {"discouraged": "API ?キー(?<!APIキー)|APIの鍵|API鍵|[Aa]pi ?キー|ＡＰＩ", "preferred": "APIキー (スペースなし)"},
  {"discouraged": "\\bLLMs\\b|\\bAPIs\\b|\\bMCPs\\b|\\bRAGs\\b", "preferred": "LLM / API / MCP / RAG (複数形の s なし)"},
  {"discouraged": "ツール使用|ツールコール|ツールコーリング", "preferred": "ツール利用 / ツール呼び出し"},
  {"discouraged": "レートリミット|レイトリミット|リクエスト制限|レート・リミット", "preferred": "レート制限"},
  {"discouraged": "リトライ|バックオフ処理", "preferred": "再試行 / バックオフ"},
  {"discouraged": "フリープラン|フリーティア|フリー枠|無償プラン|無料ティア", "preferred": "無料プラン / 無料枠"},
  {"discouraged": "有償プラン|課金プラン|ペイドプラン", "preferred": "有料プラン"},
  {"discouraged": "ベクターデータベース|ベクトルDB|ベクタDB|ベクター(?!ル)", "preferred": "ベクトルデータベース"},
  {"discouraged": "Eメール|Ｅメール|(?<![A-Za-z])[Ee]-?[Mm]ail(?![A-Za-z])", "preferred": "メール"},
  {"discouraged": "スクショ|画面キャプチャ|スクリーンキャプチャ", "preferred": "スクリーンショット"},
  {"discouraged": "セルフホスティング|自己ホスト|セルフ・ホスト", "preferred": "セルフホスト"},
  {"discouraged": "(?<!AI（)人工知能(?!）)", "preferred": "AI (人工知能は初出の注記のみ)"},
  {"discouraged": "\\*\\*(?:対処|根拠|確認|確認方法|理由|対策|実際は|何が起こるか|起きること)。\\*\\*", "preferred": "**対策：** のように全角コロンを太字の中に置く"},
  {"discouraged": "\\*\\*(?:直し方|対処|期待する結果|起きること|本当のところ|なぜ|確認方法)：\\*\\*", "preferred": "**対策：** / **期待される結果：** / **何が起こるか：** / **実際：** / **理由：** / **確かめ方：**"},
  {"discouraged": "(?m:^#+ +FAQ\\s*$)|Key takeaways", "preferred": "## よくある質問（FAQ）、英語の補足は付けない"},
  {"discouraged": "\\d{4}年\\d{1,2}月\\d{1,2}日(?=確認|時点|現在|に確認|に読)|\\d{4}年\\d{1,2}月\\d{1,2}日(?:の|に)?(?=\\[)", "preferred": "2026-12-05 (確認日・時点は ISO 形式)"},
  {"discouraged": "\\$ ?\\d|US\\$|＄", "preferred": "2ドル / 1.29ドル (金額のあとに ドル)"},
  {"discouraged": "(?<=\\d)パーセント|％", "preferred": "24% (半角 % を数字の直後に)"},
  {"discouraged": "(?<=\\d)[～~](?=\\d)", "preferred": "〜 (範囲は波ダッシュ 〜)"},
  {"discouraged": "(?<=\\d) x (?=\\d)", "preferred": "× (例: 1080 × 1920)"},
  {"discouraged": "[０-９Ａ-Ｚａ-ｚ]|(?<=[ぁ-ヿ一-鿿])[,;?!]|[，．]", "preferred": "半角の数字・英字、日本語の句読点 、。？！"},
  {"discouraged": "Webサイト", "preferred": "ウェブサイト"},
  {"discouraged": "下さい|出来ます|(?<!一)致します|頂きます|宜しく", "preferred": "ください / できます / いたします / いただきます / よろしく"}
]
```
