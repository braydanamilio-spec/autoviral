---
id: schedule-scripts
title: スクリプトを無料で定期実行する方法｜運用手順書
seo_title: スクリプトを無料で定期実行する運用手順書
description: cron、launchd、タスクスケジューラ、GitHub Actionsでスクリプトを定期実行し、ログと生存確認を加え、ジョブが黙って止まったときは手順書に沿って対処します。
order: 232
category: workflows
tags: cronジョブ|タスクスケジューラ|スクリプト作成
tagkeys: cron|task-scheduling|scripting
flow: 手動で実行>ログとロックで包む>スケジューラを選ぶ>すぐに試す>生存確認を見る
glance: 費用=自分のPCなら無料|主なリスク=気づかれない失敗|最初の確認=PCは起きていたか
anchors: スクリプトを定期実行する|初心者向けcronジョブ|Pythonスクリプトのスケジュール実行|launchdとcronの違い
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: 初心者
value: ロック、ログ、鮮度チェックを備えた実行可能な標準ライブラリのジョブラッパーと、実行されなかったジョブを症状ごとに調べる手順書。
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T23:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

サーバー代を払わずに、毎朝スクリプトを実行するにはどうすればよいでしょうか。システムにすでにあるスケジューラを使います。Linuxなら**cron**、Macなら**launchd**、Windowsなら**タスクスケジューラ**です。コンピューターの電源が切れていることが多い場合、無料の代替として検討できるのはGitHub Actionsのスケジュールワークフローです。いずれの場合も、スクリプトはフルパスで呼び出し、ログを書き、最後に成功した記録を残して、止まったことに気づけるようにします。

下のPythonラッパーは実際に実行しました。cron、launchd、タスクスケジューラ、GitHub Actionsのスニペットは、リンク先のドキュメントとマニュアルページに沿っていますが、定期ジョブとしては実行していません。それぞれご自身の環境で試してください。

このページは運用手順書です。まず、失敗が目に見えるようにジョブを設定します。次に、何か問題が起きたら、症状から原因へとたどります。

## ジョブを実行する場所を選ぶ

| 選択肢 | 向いている用途 | 主な注意点 |
| --- | --- | --- |
| cron | 電源を入れたままのLinuxマシン | スリープ中に逃した実行は飛ばされる |
| launchd | macOS | プロパティリストファイルは記述が長くなる |
| タスクスケジューラ | Windows | アカウントとログオンの設定が重要 |
| GitHub Actions | ローカルファイルが不要なジョブ | 実行が遅れたり、落ちたりすることがある |

ジョブがノートPCのファイルを読むなら、ノートPCに置きます。公開されているWebサービスを呼ぶだけなら、ホスト型ランナーでも動くでしょう。コードなしでアプリをつなぐフローなら、スクリプトを書く前にAI自動化の仕組みを読んでください。最初の自動化プランナーは、きっかけ、手順、失敗時の計画を書き出すのに役立ちます。

## 定期実行の前に：無人で安全に動くようにする

スケジューラは、誰も見ていないところでスクリプトを起動します。先に次の点を確認してください。

- 自分の場所からパスを組み立てるので、どのフォルダーからでも動く。
- キーボード入力を待つことがない。
- 失敗したら0以外の終了コードで終わる。
- 同じ日に2回実行されても害がない。
- シークレットはコマンドラインではなく、保護された場所から読む。[APIキーを安全に保管する方法](@guide:api-key-safety)を参照してください。

下のラッパーは、省かれがちな部分を引き受けます。2つの実行が重ならないようにロックを取ります。ファイルが際限なく大きくならないように、ローテーション付きのログを書きます。最後の成功を記録し、その記録が古すぎる場合は知らせることができます。`job.py`として保存し、`python3 job.py`を実行してください。標準ライブラリだけを使い、ネットワークは不要です。

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

出力は次のとおりです。

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

実際に使うときは、デモの部分をご自身のタスクに置き換えます。`Path(__file__).resolve().parent`のような固定のフォルダーを使い、最後は`raise SystemExit(run_job(my_task, folder))`で締めます。毎日のジョブなら26時間を上限にして確認でき、少し余裕が持てます。2つのサイズ設定は[RotatingFileHandlerのドキュメント](https://docs.python.org/3/library/logging.handlers.html)で説明されています。

## Linuxでcronを設定する

`crontab -e`で自分のテーブルを開きます。各行には5つの時刻フィールドと、その後にコマンドが並びます。分、時、日、月、曜日の順です。次の行は毎日06:17に実行されます。

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[crontabのマニュアル](https://man7.org/linux/man-pages/man5/crontab.5.html)には、知っておくべき落とし穴が載っています。コマンド内のエスケープされていない`%`は改行になるので、`\%`と書いてください。最後の行は改行で終わる必要があります。日と曜日の両方を指定すると、どちらか一方が一致すればジョブが実行されます。またcronは、`SHELL`をあなたが普段使うシェルではなく`/bin/sh`に設定します。ターミナルの`PATH`に頼らず、`which python3`で調べたフルパスを使ってください。

## Macでlaunchdを設定する

Appleの[定期ジョブに関するアーカイブ版ガイド](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html)は、launchdを推奨し、cronは非推奨としています。次の内容を、パスをご自身のものにして`~/Library/LaunchAgents/local.daily-job.plist`として保存します。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

`launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`で読み込みます。`launchctl kickstart gui/$(id -u)/local.daily-job`ですぐに起動できます。`launchctl print`に同じターゲットを指定すると状態を確認できます。そのターゲットで`launchctl bootout`を実行すると削除されます。

macOSは、バックグラウンドジョブがデスクトップ、書類、ダウンロードの各フォルダーを読むのを止めることがあります。スクリプトとそのファイルは、`~/jobs`などの別の場所に置いてください。

macOSの`launchd.plist`マニュアルによると、スリープ中に逃したカレンダー形式のジョブは、Macが起きたときに開始されます。`StartInterval`のジョブはその回を逃します。どちらも、Macの電源が切れている間は実行されません。

## Windowsでタスクスケジューラを設定する

コマンドプロンプトから、次のコマンドで毎日のタスクを作成します。

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Pythonのパスは`where python`で表示されるものに置き換えてください。最初の試行ではパスに空白を含めないようにすると、入れ子の引用符を避けられます。Microsoft Learnの`schtasks create`リファレンスには、`schtasks`はファイルの場所やパスワードを検証しないとあり、タスクは作成できても一度も動かないことがあります。`/v`の出力で**Logon Mode**を確認してください。`Interactive only`（`/it`で設定されます）は、そのユーザーがログオンしている間だけタスクが実行されるという意味です。ノートPCでは、Task Schedulerアプリを開いてタスクの**Conditions**（条件）タブ（AC電源の設定）と**Settings**（設定）タブ（開始を逃した後に実行する設定）も確認してください。そうしないと、バッテリー駆動中やスリープ中の実行が単に行われないことがあります。

## コンピューターの電源が切れているときはGitHub Actionsを使う

ワークフローファイルを`.github/workflows/`に置きます。

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

[scheduleイベントのドキュメント](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)によると、タイムゾーンを設定しない限り時刻はUTCで、最短の間隔は5分です。スケジュール実行はデフォルトブランチだけで行われます。負荷が高いと、特に毎時の開始直後には遅れることがあり、落ちる実行もあります。パブリックリポジトリでは、60日間活動がないとスケジュールが無効になります。

費用については、[GitHubの課金ページ](https://docs.github.com/en/billing/concepts/product-billing/github-actions)に、標準のホスト型ランナーはパブリックリポジトリなら無料とあります。無料プランのプライベートリポジトリには、限られた月ごとの枠があります。頼る前にページを確認してください。ある実行で書いたファイルが次の実行に残っていると期待せず、結果は残る場所に保存します。リポジトリが初めてなら、[Gitの基本](@guide:git-for-ai-coding)から始めてください。

## 手順書：ジョブが実行されなかった

この順に調べ、最初に答えが出たら止めます。

1. スケジューラが使うのとまったく同じコマンドで、**手動で実行する**。ここで失敗するなら、スクリプトの問題です。
2. **ログを見る。** 新しい行がまったくなければ、スクリプトは一度も起動していません。"skipped"の行は、ロックが保持されていたという意味です。"failed"の行にはエラーが付いています。"start"があって"done"も"failed"もなければ、まだ実行中か、固まったか、強制終了されたかです。
3. **マシンを確認する。** その時刻に電源が入り、起きていましたか。
4. **スケジュールを確認する。** タイムゾーンと5つのフィールドを確かめます。
5. **環境を確認する。** フルパス、作業フォルダー、ユーザーアカウント、権限を比べます。
6. スケジューラ自体の実行コマンドで**今すぐ起動し**、ログをもう一度読みます。

## 手順書：実行されたが結果がおかしい

| 症状 | 考えられる原因 | 最初の対処 |
| --- | --- | --- |
| "command not found" | スケジューラの`PATH`が短い | フルパスを使う |
| "file not found" | 作業フォルダーが違う | `__file__`からパスを組み立てる |
| いつも"skipped" | 強制終了した実行のロックが残っている | 何も実行中でないことを確認してロックを削除する |
| 手動でだけ動く | 変数や権限が足りない | ユーザーと変数名をログに出す（値は出さない） |
| Web呼び出しがまとめて失敗する | レート制限 | [バックオフ付きの再試行](@guide:rate-limit-429)を加える |
| 出力が重複する | 2つのスケジューラに同じジョブがある | 片方を削除する |

修正するたびに1回実行して、ログを読みます。何が壊れ、何を変えたかを1行で書き残してください。

## 深掘り

生存確認（ハートビート）ファイルは、何かがそれを読んで初めて役立ちます。2つ目の、より単純な定期ジョブで`is_stale`を呼び、通知させることができます。両方が1台のコンピューターにあると、それが止まれば両方止まります。重要なものは、確認を別のマシンやサービスに置いてください。

ここのロックは意図的に単純にしています。1時間より古いロックは放棄されたとみなすので、ジョブがそれより長くかかる可能性があるなら上限を上げてください。2つのプロセスが古いロックの削除を競う可能性もあります。重複実行でデータが壊れるなら、代わりにデータベースのトランザクションかOSのロックを使ってください。

夏時間の切り替えでは、ある現地時刻が2回現れたり、一度も現れなかったりします。切り替えの時間帯を避けて設定するか、UTCを使えば、この問題は起きません。

## 要点

- まず、スケジューラとまったく同じコマンドで手動実行する。
- 開始、結果、最後の成功をログに残す。
- マシンがスリープしている可能性を前提にし、逃した実行が問題かどうかを決める。
- AIが書いたスクリプトを無人で動かす前に、この[コードレビューの手順](@guide:review-ai-code)で確認する。

→ [APIとは？AIツールを使う人のためのやさしい解説](@guide:what-is-api)

## よくある質問（FAQ）

### コンピューターがスリープ中でもcronジョブは実行されますか

Appleのガイドによると、通常のcronはその回を飛ばし、次の予定時刻を待ちます。macOSでは、launchdのカレンダー形式のジョブは復帰後に実行されます。どちらも電源が切れている間は実行されません。

### Macではcronとlaunchdのどちらがよいですか

Appleはlaunchdを推奨しています。cronは手軽な個人の実験にはまだ使えますが、カレンダー形式のジョブではlaunchdのほうがスリープをうまく扱います。

### サーバーなしでPythonスクリプトを無料で定期実行できますか

できます。自分のコンピューターのスケジューラを使うか、上で説明した制限の範囲内でGitHub Actionsのスケジュールワークフローを使います。

### 定期ジョブが黙って止まったことはどう分かりますか

成功するたびに時刻を記録し、その経過時間を別の場所から確認します。エラー通知のない空の受信箱は、ジョブが実行された証拠にはなりません。
