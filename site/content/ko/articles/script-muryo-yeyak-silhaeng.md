---
id: schedule-scripts
title: 스크립트를 무료로 예약 실행하기: 운영 절차서
seo_title: 스크립트 무료 예약 실행 운영 절차서
description: cron, launchd, 작업 스케줄러, GitHub Actions로 스크립트를 예약하고, 로그와 하트비트를 더한 뒤, 작업이 조용히 멈추면 절차서를 따라 대처하세요.
order: 232
category: workflows
tags: 크론 작업|작업 스케줄러|스크립트 작성
tagkeys: cron|task-scheduling|scripting
flow: 직접 실행>로그와 잠금으로 감싸기>스케줄러 선택>지금 시험>하트비트 확인
glance: 비용=내 컴퓨터에서는 무료|주요 위험=조용한 실패|먼저 확인=컴퓨터가 깨어 있었는가
anchors: 스크립트 예약 실행|초보자를 위한 cron 작업|파이썬 스크립트 예약|launchd와 cron 차이
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: 초급
value: 잠금, 로그, 최신 상태 확인을 갖춘 실행 가능한 표준 라이브러리 작업 래퍼와, 실행되지 않은 작업을 증상별로 짚어 가는 절차서.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

서버 비용을 내지 않고 매일 아침 스크립트를 실행하려면 어떻게 할까요? 시스템에 이미 있는 스케줄러를 쓰면 돼요. 리눅스에서는 **cron**, 맥에서는 **launchd**, 윈도우에서는 **작업 스케줄러**(Task Scheduler)예요. 컴퓨터가 꺼져 있는 때가 많다면, 살펴볼 만한 무료 대안은 GitHub Actions의 예약 워크플로예요. 어느 경우든 스크립트는 전체 경로로 호출하고, 로그를 남기고, 마지막 성공 기록을 보관해서 멈췄을 때 알아차릴 수 있게 하세요.

아래 파이썬 래퍼는 직접 실행해 봤어요. cron, launchd, 작업 스케줄러, GitHub Actions 예시는 링크한 문서와 매뉴얼 페이지를 따랐지만, 예약 작업으로 실행해 보지는 않았으니 각자 시스템에서 하나씩 시험해 보세요.

이 페이지는 운영 절차서(runbook)예요. 먼저 실패가 눈에 보이도록 작업을 설정해요. 그런 다음 문제가 생기면 증상에서 원인으로 거슬러 올라가요.

## 작업이 실행될 곳 고르기

| 선택지 | 적합한 경우 | 주요 함정 |
| --- | --- | --- |
| cron | 계속 켜 두는 리눅스 컴퓨터 | 절전 중에 놓친 실행은 건너뜀 |
| launchd | macOS | 속성 목록 파일이 더 장황함 |
| 작업 스케줄러 | 윈도우 | 계정과 로그온 설정이 중요함 |
| GitHub Actions | 로컬 파일이 필요 없는 작업 | 실행이 늦어지거나 누락될 수 있음 |

작업이 노트북의 파일을 읽는다면 노트북에 두세요. 공개 웹 서비스만 호출한다면 호스팅 러너로도 될 수 있어요. 코드 없이 앱을 연결하는 흐름이라면, 스크립트를 쓰기 전에 AI 자동화가 어떻게 작동하는지부터 읽으세요. 첫 자동화 플래너는 트리거, 단계, 실패 대응 계획을 적는 데 도움이 돼요.

## 예약하기 전에: 지켜보는 사람 없이도 안전하게 만들기

스케줄러는 아무도 보지 않는 상태에서 스크립트를 시작해요. 먼저 다음을 확인하세요.

- 자기 위치를 기준으로 경로를 만들기 때문에 어느 폴더에서든 실행된다.
- 키보드 입력을 절대 기다리지 않는다.
- 실패하면 0이 아닌 코드로 종료한다.
- 같은 날 두 번 실행해도 해가 없다.
- 비밀 값은 명령줄이 아니라 보호된 곳에서 읽는다. [API 키 안전하게 보관하는 법](@guide:api-key-safety)을 보세요.

아래 래퍼는 흔히 빠뜨리는 부분을 처리해요. 두 실행이 겹치지 않도록 잠금을 걸어요. 파일이 끝없이 커지지 않도록 순환(rotation) 방식으로 로그를 남겨요. 마지막 성공을 기록하고, 그 기록이 너무 오래됐으면 알려 줄 수 있어요. `job.py`로 저장하고 `python3 job.py`를 실행하세요. 표준 라이브러리만 쓰고 네트워크는 필요 없어요.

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

출력은 이래요.

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

실제로 쓸 때는 데모 부분을 자신의 작업으로 바꾸세요. `Path(__file__).resolve().parent` 같은 고정 폴더를 쓰고, 마지막은 `raise SystemExit(run_job(my_task, folder))`로 끝내세요. 매일 하는 작업은 26시간을 한도로 확인하면 약간의 여유가 생겨요. 두 가지 크기 설정은 [RotatingFileHandler 문서](https://docs.python.org/3/library/logging.handlers.html)에 설명돼 있어요.

## 리눅스에서 cron 설정하기

`crontab -e`로 자신의 테이블을 여세요. 각 줄에는 시간 필드 다섯 개와 그 뒤의 명령이 와요. 분, 시, 일, 월, 요일 순서예요. 다음 줄은 매일 06:17에 실행돼요.

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[crontab 매뉴얼](https://man7.org/linux/man-pages/man5/crontab.5.html)에는 알아 둘 만한 함정이 나와 있어요. 명령 안의 이스케이프하지 않은 `%`는 줄바꿈이 되므로 `\%`라고 쓰세요. 마지막 줄은 줄바꿈으로 끝나야 해요. 일과 요일을 둘 다 제한하면 둘 중 하나만 맞아도 작업이 실행돼요. 또 cron은 `SHELL`을 평소 입력하는 셸이 아니라 `/bin/sh`로 설정해요. 터미널의 `PATH`에 기대지 말고, `which python3`로 찾은 전체 경로를 쓰세요.

## 맥에서 launchd 설정하기

Apple의 [예약 작업 관련 보관 문서](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html)는 launchd를 권장하고 cron은 사용 중단(deprecated)이라고 해요. 다음 내용을 자신의 경로로 바꿔 `~/Library/LaunchAgents/local.daily-job.plist`로 저장하세요.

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

`launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`로 불러오세요. `launchctl kickstart gui/$(id -u)/local.daily-job`으로 바로 시작할 수 있어요. `launchctl print`에 같은 대상을 지정하면 상태를 볼 수 있어요. 그 대상에 `launchctl bootout`을 쓰면 제거돼요.

macOS는 백그라운드 작업이 데스크탑, 문서, 다운로드 폴더를 읽지 못하게 막을 수 있어요. 그러니 스크립트와 파일은 `~/jobs` 같은 다른 곳에 두세요.

macOS의 `launchd.plist` 매뉴얼에 따르면, 절전 중에 놓친 캘린더 방식 작업은 맥이 깨어날 때 시작돼요. `StartInterval` 작업은 그 회차를 놓쳐요. 맥이 꺼져 있는 동안에는 둘 다 실행되지 않아요.

## 윈도우에서 작업 스케줄러 설정하기

명령 프롬프트에서 다음을 실행하면 매일 작업이 만들어져요.

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

파이썬 경로는 `where python`이 보여 주는 경로로 바꾸세요. 첫 시도에서는 경로에 공백이 없게 하면 중첩 따옴표를 피할 수 있어요. Microsoft Learn의 `schtasks create` 참조 문서는 `schtasks`가 파일 위치나 암호를 검증하지 않는다고 해요. 그래서 작업은 만들어졌는데 한 번도 작동하지 않을 수 있어요. `/v` 출력에서 **Logon Mode**를 확인하세요. `Interactive only`(`/it`가 설정하는 값)는 해당 사용자가 로그온해 있을 때만 작업이 실행된다는 뜻이에요. 노트북에서는 Task Scheduler 앱을 열어 작업의 **Conditions**(조건) 탭(AC 전원 설정)과 **Settings**(설정) 탭(시작을 놓친 뒤 실행)도 확인하세요. 그렇지 않으면 배터리 사용 중이거나 절전 중일 때 실행이 아예 안 될 수 있어요.

## 컴퓨터가 꺼져 있을 때는 GitHub Actions 쓰기

`.github/workflows/`에 워크플로 파일을 넣으세요.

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

[schedule 이벤트 문서](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)에 따르면 시간대를 따로 지정하지 않으면 시각은 UTC이고, 가장 짧은 간격은 5분이에요. 예약 실행은 기본 브랜치만 사용해요. 부하가 있으면, 특히 매시 정각 무렵에는 지연될 수 있고 일부는 누락될 수 있어요. 공개 저장소는 60일 동안 활동이 없으면 예약이 비활성화돼요.

비용은 [GitHub 요금 페이지](https://docs.github.com/en/billing/concepts/product-billing/github-actions)에 따르면 표준 호스팅 러너가 공개 저장소에서는 무료예요. 무료 요금제의 비공개 저장소는 제한된 월간 제공량을 받아요. 믿고 쓰기 전에 페이지를 확인하세요. 한 실행에서 쓴 파일이 다음 실행에 남아 있으리라 기대하지 말고, 결과는 오래 남는 곳에 저장하세요. 저장소가 처음이라면 [Git 기초](@guide:git-for-ai-coding)부터 시작하세요.

## 절차서: 작업이 실행되지 않았을 때

이 순서로 확인하고, 첫 번째로 답이 나오면 멈추세요.

1. 스케줄러가 쓰는 것과 똑같은 명령으로 **직접 실행**하세요. 여기서 실패하면 스크립트 문제예요.
2. **로그를 보세요.** 새 줄이 전혀 없으면 스크립트가 시작된 적이 없어요. "skipped" 줄은 잠금이 걸려 있었다는 뜻이에요. "failed" 줄에는 오류가 함께 나와요. "start"만 있고 "done"도 "failed"도 없으면 아직 실행 중이거나, 멈춰 있거나, 강제 종료된 거예요.
3. **컴퓨터를 확인하세요.** 그 시각에 켜져 있고 깨어 있었나요?
4. **예약을 확인하세요.** 시간대와 다섯 필드를 확인해요.
5. **환경을 확인하세요.** 전체 경로, 작업 폴더, 사용자 계정, 권한을 비교해요.
6. 스케줄러 자체의 실행 명령으로 **지금 실행**한 뒤 로그를 다시 읽으세요.

## 절차서: 실행은 됐는데 엉뚱한 일을 했을 때

| 증상 | 가능한 원인 | 첫 조치 |
| --- | --- | --- |
| "command not found" | 스케줄러의 `PATH`가 짧음 | 전체 경로 사용 |
| "file not found" | 작업 폴더가 다름 | `__file__`로 경로 구성 |
| 항상 "skipped" | 강제 종료된 실행이 남긴 잠금 | 실행 중인 게 없는지 확인하고 잠금 삭제 |
| 직접 실행할 때만 작동 | 변수나 권한 누락 | 사용자와 변수 이름을 기록(값은 절대 기록 금지) |
| 웹 호출이 몰아서 실패 | 속도 제한 | [백오프 재시도](@guide:rate-limit-429) 추가 |
| 결과가 중복됨 | 두 스케줄러에 같은 작업이 있음 | 하나 제거 |

고칠 때마다 한 번 실행하고 로그를 읽으세요. 무엇이 고장 났고 무엇을 바꿨는지 한 줄로 적어 두세요.

## 더 깊이 알아보기

하트비트 파일은 누군가 읽어야만 쓸모가 있어요. 더 단순한 두 번째 예약 작업이 `is_stale`을 호출해 알려 줄 수 있어요. 둘이 같은 컴퓨터에 있으면 컴퓨터가 멈출 때 둘 다 멈춰요. 중요한 일이라면 점검을 다른 컴퓨터나 서비스에 두세요.

여기서 쓴 잠금은 일부러 단순하게 만들었어요. 한 시간보다 오래된 잠금은 버려진 것으로 보니, 작업이 더 오래 걸릴 수 있으면 한도를 늘리세요. 두 프로세스가 오래된 잠금을 지우려고 경쟁할 수도 있어요. 겹쳐 실행되면 데이터가 망가지는 경우라면 대신 데이터베이스 트랜잭션이나 운영체제 잠금을 쓰세요.

서머타임 전환 때는 어떤 현지 시각이 두 번 오거나 아예 오지 않을 수 있어요. 전환 시간대를 피해 예약하거나 UTC를 쓰면 이 문제를 피할 수 있어요.

## 핵심 정리

- 먼저 스케줄러와 똑같은 명령으로 직접 실행하세요.
- 시작, 결과, 마지막 성공을 기록하세요.
- 컴퓨터가 절전 중일 수 있다고 가정하고, 놓친 실행이 문제가 되는지 정하세요.
- AI가 쓴 스크립트는 무인으로 실행하기 전에 이 [코드 리뷰 절차](@guide:review-ai-code)로 검토하세요.

→ [API란? AI 도구 사용자를 위한 쉬운 설명](@guide:what-is-api)

## 자주 묻는 질문 (FAQ)

### 컴퓨터가 절전 중이면 cron 작업이 실행되나요?

Apple의 안내에 따르면 일반 cron은 그 회차를 건너뛰고 다음 예약 시각을 기다려요. macOS에서 launchd 캘린더 작업은 깨어난 뒤에 실행돼요. 컴퓨터가 꺼져 있으면 둘 다 실행되지 않아요.

### 맥에서는 cron과 launchd 중 무엇이 낫나요?

Apple은 launchd를 권장해요. cron은 간단한 개인 실험에는 여전히 괜찮지만, 캘린더 작업은 launchd가 절전을 더 잘 처리해요.

### 서버 없이 파이썬 스크립트를 무료로 예약할 수 있나요?

네. 자신의 컴퓨터 스케줄러를 쓰거나, 위에서 설명한 한도 안에서 GitHub Actions 예약 워크플로를 쓰면 돼요.

### 예약 작업이 조용히 멈춘 것을 어떻게 알 수 있나요?

성공할 때마다 시각을 기록하고, 얼마나 지났는지를 다른 곳에서 확인하세요. 오류 메일함이 비어 있다고 작업이 실행됐다는 증거는 아니에요.
