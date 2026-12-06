---
id: get-api-key
title: Gemini APIキーやClaudeのキーを安全に取得する方法
seo_title: Gemini APIキーの取得方法（Claudeのキーも）
description: Google AI StudioでGemini APIキー、ConsoleでClaudeのキーを取得する方法。公式手順、課金とデータの規約、制限、最初の確認をまとめます。
order: 239
category: workflows
tags: APIキー|AIセキュリティ|Gemini API
tagkeys: api-keys|ai-security
flow: 提供元を選ぶ>規約を読む>キーを作る>制限する>変数を設定する
glance: 作る場所=公式コンソールのみ|Claudeのチャットプラン=APIとは別請求|第一の規則=キーをチャットに貼らない
anchors: Gemini APIキー 取得方法|Gemini APIキー|Claude APIキー|APIキー 作成
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: 初心者
value: 2社の作成手順を並べ、キーを作る前と直後に決めるべきことをまとめました。
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T23:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini APIキーの取得方法は、**Google AI Studioにサインインして[APIキーのページ](https://aistudio.google.com/apikey)を開き、キーを作成して制限をかけ、コードの外に保管する**、です。Claudeの場合は、Claude Consoleにサインインし、APIキーのページを開いてCreate keyを選び、有効期限と範囲を設定し、すぐにコピーします。キーは一度しか表示されないからです。以下では、あとでキーに驚かされないように、途中で決めるべきことを説明します。

ボタン名や画面は変わります。このページと提供元のページが食い違う場合は、提供元に従ってください。

## そもそもキーが必要かを判断する

キーは、プログラムがモデルを呼び出すためのものです。自分のスクリプトを動かすときや、キーを求めるツールをつなぐときに必要です。アプリやウェブサイトでチャットするだけなら不要です。初めて聞く話なら、まず[APIとは何か](@guide:what-is-api)を読んでください。Geminiをチャットで試したいだけなら、[Gemini初心者ガイド](@guide:gemini-beginner-guide)から始めるほうが簡単です。

| 確認点 | Gemini API | Claude API |
| --- | --- | --- |
| キーを作る場所 | Google AI Studio | Claude Console |
| ツールが読む変数 | `GEMINI_API_KEY`または`GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| 課金 | 無料枠あり。有料枠は課金設定が必要 | Claudeのチャットプランとは別 |
| キーの制限 | Gemini APIに限定し、利用元でも制限 | 有効期限とワークスペースの範囲 |

## クリックする前に確認すること

- **年齢と規約。** Googleの[Gemini API規約](https://aistudio.google.com/docs/terms)は、利用者が18歳以上であることを求めています。どの提供元を選ぶ場合も、最新の規約を読んでください。
- **プロンプトの扱い。** 無料のGeminiサービスについてGoogleは、プロンプトと応答を製品の改善に使い、人間の確認担当者が読む可能性があり、機微な情報、機密情報、個人情報を送るべきではないとしています。有料サービスは扱いが異なり、規約にはEEA、スイス、英国の利用者向けの独自ルールがあります。また、アプリやAPIクライアントをそれらの地域の利用者に提供する場合は、有料サービスしか使えないとも定めています。
- **誰が支払うか。** [Claudeのヘルプセンター](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console)によると、APIの利用料は有料チャットプランとは別に請求されます。プランによってはAPIクレジットが含まれる場合があるので、自分のプランの内容を確認してください。
- **どのアカウントか。** 仕事や学校のアカウントでは、キーの作成が禁止されていたり、承認が必要だったりします。仕事のデータに個人のキーを使うのではなく、先に確認してください。

## Gemini APIキーを取得する

1. アドレスを直接入力するかブックマークからGoogle AI Studioを開き、サインインします。
2. APIキーのページを開きます。[公式のキーガイド](https://aistudio.google.com/docs/api-key)によると、キーはここで作成します。すでにGoogle Cloudのプロジェクトがある場合は、先にAI Studioへインポートする必要があるかもしれません。
3. キーを作成し、プロジェクトを選ぶか確認します。画面で指定できるなら、用途がわかる名前を付けます。
4. キーをパスワードマネージャーかシークレット管理ツールにコピーします。メモアプリ、メールの下書き、自分宛てのチャットに置いたままにしないでください。
5. キーの制限を確認します。

Googleのガイドによると、AI Studioで新しく作るキーは「auth key」で、サービスアカウントにひも付き、既定でGemini APIに限定されます。また、制限のない旧式のキーは拒否されるとしています。古いキーを使い回して呼び出しが失敗するなら、まずこれを疑ってください。制限のないキーについては、Gemini APIだけに限定する方法がガイドに示されています。さらに、Google Cloudの認証情報ページから、キーを使えるIPアドレスやアプリを限定することもできます。

費用については、[課金のページ](https://aistudio.google.com/docs/billing)に、新しいアカウントは特定のモデルと上限がある無料枠から始まると書かれています。有料枠に移るには請求先アカウントの紐付けが必要で、確認時点のページには、最低5米ドル（または相当額）の前払いが記載されていました。支出上限の説明もあり、課金データには遅れがあるため、プロジェクトの上限を超えて請求されることがあるとしています。上限は壁ではなく、遅れて効くブレーキです。

## Claude APIキーを取得する

1. [Claude Console](https://platform.claude.com/)にサインインするか、そこでアカウントを作成します。
2. APIキーのページを開きます。
3. **Create key**を選びます。[公式の手順](https://platform.claude.com/docs/en/get-api-key)によると、ダイアログで先にほかの接続方法が提示される場合があります。
4. キーに名前を付け、有効期間、誰として動作するか、どのワークスペースを対象にするかを選びます。
5. すぐにコピーします。Consoleがキー全体を表示するのは一度だけです。なくした場合は新しく作ります。

[キーのリファレンス](https://platform.claude.com/docs/en/manage-claude/api-keys)によると、有効期限は作成後に変更できません。週末の実験なら短い期限を選びます。無人で動かすものなら、無期限を選ぶ前に、誰がキーを更新するかを決めてください。同じリファレンスは、自分だけが使うツールには個人用キー、共有や無人の作業にはサービスアカウントのキーを勧めています。

Create keyボタンがない、またはグレーになっている場合は、あなたの役割に権限がないか、組織の管理者がキー作成を無効にしている可能性があります。管理者に確認してください。同僚のキーを借りてはいけません。

長期間有効なキーがまったく不要な場合もあります。[Anthropicの認証のページ](https://platform.claude.com/docs/en/manage-claude/authentication)によると、自分のコンピューターではキーを作らず、コマンドラインツールでサインインできます。ただし、`ANTHROPIC_API_KEY`が設定されていると、そのサインインより優先される点に注意してください。

## キーをプログラムに渡す

どちらの提供元も環境変数を案内しています。bashやzshでは、次のコマンドで、値を画面に表示せず、コマンド履歴にも残さずに読み込めます。

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

1行目を実行したあとにキーを貼り付けてEnterを押します。Claudeでは2行とも`ANTHROPIC_API_KEY`を使います。変数はそのターミナルセッションの間だけ有効で、実験中はそのほうが好都合です。Windowsでは環境変数の設定画面で登録し、新しいターミナルを開きます。

Gemini側には落とし穴があります。Googleによると、`GOOGLE_API_KEY`と`GEMINI_API_KEY`の両方が設定されていると`GOOGLE_API_KEY`が優先されます。そこに古い値が残っていると、新しいキーが壊れているように見えることがあります。

値を表示せずに変数の存在を確かめるには、次を実行します。

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

これでわかるのは変数が空でないことだけで、キーが有効かどうかはわかりません。有効性を確かめるには、[Claudeの入門ページ](https://platform.claude.com/docs/en/get-started)など提供元のクイックスタートに従って、ごく小さなリクエストを送ります。システムを汚さないように、ライブラリは[Pythonの仮想環境](@guide:python-venv)の中にインストールしてください。

セッションを超えてキーを保管すること、`.env`ファイルを使うこと、Gitに含めないこと、漏えい時の対応は別のテーマです。[APIキーを安全に保管する方法](@guide:api-key-safety)で順を追って説明しています。最初のコミットの前に読んでください。

## 最初の呼び出しが失敗したら

| 表示されるもの | 確認する場所 |
| --- | --- |
| 認証エラー | 変数が空、名前の誤り、余分な空白、期限切れや無効化されたキー |
| 権限エラー | 役割、ワークスペース、キーの制限 |
| ワークスペースのヘッダーに触れるエラー | 範囲が組織全体のClaudeキー |
| リクエストが多すぎる | 利用枠のレート制限や割り当て |
| 課金やクレジットのメッセージ | そのプロジェクトやアカウントの課金設定 |

「リクエストが多すぎる」という応答が繰り返される場合は、[429レート制限とバックオフ](@guide:rate-limit-429)を参照してください。助けを求めるときは、エラーの種類とリクエストIDを伝え、キーは決して送らないでください。

## 深掘り

**用途ごとに1つのキー。** テスト用と本番用でキーを分ければ、片方を止めてももう片方は壊れません。Anthropicの[ベストプラクティスの記事](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure)は、これに加えて利用状況とログのページを見守ることを勧めています。

**サードパーティのツール。** 他人のウェブサイトやアプリにキーを貼り付けると、相手はあなたのアカウントで料金を発生させられるようになります。Anthropicは、開発者を信頼できる場合にのみそうするよう助言しています。見知らぬ人からの無料や格安のキーの申し出は、立ち去る理由になります。

**アプリにキーを入れて配布しない。** Googleのガイドは、ウェブアプリやモバイルアプリにキーを直接書き込まないよう述べています。アプリと提供元の間に自分のサーバーを置いてください。

**ループさせる前に見積もる。** 再試行するスクリプトや定期実行のスクリプトは、1回のテストよりはるかに多く使うことがあります。[トークンの数え方](@guide:tokens)と[エージェントの費用が膨らむ理由](@guide:agent-cost)を学びましょう。何かを無人で動かす前に、アカウントで使える支出上限を設定してください。

**使わないものは削除する。** Claude Consoleでは、キーを無効化（元に戻せる）するか、削除（完全に消える）できます。Googleは、まだ使っている古いキーを無効化する前に、代わりのキーを作って配備するよう助言しています。キーが漏れた場合は、稼働の継続よりも対応の速さを優先してください。

## よくある質問（FAQ）

### Gemini APIキーは無料ですか？

Googleは、使えるモデルとレート制限が限られた無料枠を案内しています。上限や利用条件は変わることがあるので、頼る前に自分のアカウントについて課金のページを読んでください。

### Claudeの有料チャットプランにはAPIキーが含まれますか？

APIは有料チャットプランとは別に請求されます。キーはClaude Consoleで作成します。プランにAPIクレジットが含まれるかを確認してください。

### Claudeのキーをコピーする前に画面を閉じました。もう一度見られますか？

いいえ。キー全体が表示されるのは一度だけです。使わないキーは削除して、作り直してください。

### 同じキーを2台のコンピューターで使えますか？

技術的には動きますが、キーを分けたほうが追跡も停止も簡単です。人ごとに専用のキーを渡してください。

### コードの不具合を調べるために、キーをチャットボットに貼ってもよいですか？

いけません。仮の文字列に置き換えてください。すでに貼ってしまった場合は、新しいキーを作り、古いキーを廃止してください。
