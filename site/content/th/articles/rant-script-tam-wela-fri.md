---
id: schedule-scripts
title: รันสคริปต์ตามเวลาแบบฟรี: คู่มือปฏิบัติ (Runbook)
seo_title: รันสคริปต์ตามเวลาแบบฟรี: คู่มือ Runbook
description: ตั้งเวลาสคริปต์ด้วย cron, launchd, Task Scheduler หรือ GitHub Actions เพิ่ม log และ heartbeat แล้วทำตาม runbook เมื่องานหยุดเงียบ ๆ
order: 232
category: workflows
tags: งาน cron|ตั้งเวลางาน|การเขียนสคริปต์
tagkeys: cron|task-scheduling|scripting
flow: รันด้วยมือ>ครอบด้วย log และ lock>เลือกตัวตั้งเวลา>ทดสอบเดี๋ยวนี้>เฝ้าดู heartbeat
glance: ค่าใช้จ่าย=ฟรีบนคอมของคุณ|ความเสี่ยงหลัก=ล้มเหลวเงียบ ๆ|ตรวจก่อน=เครื่องตื่นอยู่หรือไม่
anchors: รันสคริปต์ตามเวลา|cron job สำหรับมือใหม่|ตั้งเวลาสคริปต์ Python|launchd กับ cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: ผู้เริ่มต้น
value: ตัวครอบงานที่รันได้ด้วยไลบรารีมาตรฐาน มี lock, log และการตรวจว่าข้อมูลเก่าเกินไป พร้อม runbook ไล่ตามอาการสำหรับงานที่ไม่ได้รัน
format: incident-runbook
opening: question
date: 2027-03-01
publish_at: 2027-03-01T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

จะรันสคริปต์ทุกเช้าโดยไม่ต้องจ่ายค่าเซิร์ฟเวอร์ได้อย่างไร ให้ใช้ตัวตั้งเวลาที่ระบบของคุณมีอยู่แล้ว ได้แก่ **cron** บน Linux **launchd** บน Mac และ **Task Scheduler** บน Windows ถ้าคอมพิวเตอร์ของคุณปิดบ่อย เวิร์กโฟลว์ GitHub Actions แบบตั้งเวลาคือทางเลือกฟรีที่น่าดู

ไม่ว่ากรณีใด ให้เรียกสคริปต์ด้วยพาธเต็ม เขียน log และบันทึกเวลาที่สำเร็จครั้งล่าสุดไว้ เพื่อให้คุณสังเกตได้เมื่อมันหยุดทำงาน

เราได้รันตัวครอบ Python ด้านล่างแล้ว ส่วนตัวอย่างของ cron, launchd, Task Scheduler และ GitHub Actions เขียนตามเอกสารและหน้าคู่มือที่ลิงก์ไว้ แต่เราไม่ได้รันเป็นงานตั้งเวลาจริง จึงควรทดสอบแต่ละอย่างบนระบบของคุณเอง

หน้านี้คือ runbook ขั้นแรกคุณตั้งค่างานให้มองเห็นความล้มเหลวได้ จากนั้นเมื่อมีอะไรผิดพลาด ให้ไล่จากอาการไปหาสาเหตุ

## เลือกว่างานจะรันที่ไหน

| ตัวเลือก | เหมาะกับ | ข้อจำกัดหลัก |
| --- | --- | --- |
| cron | เครื่อง Linux ที่เปิดตลอด | รอบที่พลาดตอนเครื่องหลับจะถูกข้าม |
| launchd | macOS | ไฟล์ property list ยาวกว่า |
| Task Scheduler | Windows | การตั้งค่าบัญชีและการ logon มีผล |
| GitHub Actions | งานที่ไม่ต้องใช้ไฟล์ในเครื่อง | การรันอาจช้าหรือถูกทิ้ง |

ถ้างานอ่านไฟล์ในแล็ปท็อปของคุณ ให้รันบนแล็ปท็อป ถ้าแค่เรียกบริการเว็บสาธารณะ ตัวรันแบบโฮสต์ก็ใช้ได้ สำหรับโฟลว์ที่เชื่อมแอปโดยไม่ต้องเขียนโค้ด ให้อ่านว่าระบบอัตโนมัติด้วย AI ทำงานอย่างไรก่อนจะเขียนสคริปต์เลย ตัววางแผนระบบอัตโนมัติชิ้นแรกช่วยให้คุณจดตัวกระตุ้น ขั้นตอน และแผนรับมือความล้มเหลว

## ก่อนตั้งเวลา: ทำให้งานปลอดภัยพอจะรันโดยไม่มีคนดู

ตัวตั้งเวลาจะเริ่มสคริปต์ของคุณโดยไม่มีใครเฝ้า ตรวจข้อเหล่านี้ก่อน

- รันได้จากทุกโฟลเดอร์ เพราะสร้างพาธจากตำแหน่งของตัวเอง
- ไม่เคยรอรับข้อมูลจากคีย์บอร์ด
- ออกด้วยรหัสที่ไม่ใช่ศูนย์เมื่อล้มเหลว
- ไม่สร้างความเสียหายถ้ารันสองครั้งในวันเดียวกัน
- อ่านข้อมูลลับจากที่ที่ป้องกันไว้ ไม่ใช่จากบรรทัดคำสั่ง ดู [วิธีเก็บ API key ให้ปลอดภัย](@guide:api-key-safety)

ตัวครอบด้านล่างจัดการส่วนที่คนมักข้าม มันถือ lock เพื่อไม่ให้สองสำเนาทำงานซ้อนกัน เขียน log แบบหมุนไฟล์ ไฟล์จึงไม่โตไปเรื่อย ๆ บันทึกความสำเร็จครั้งล่าสุด และบอกได้เมื่อบันทึกนั้นเก่าเกินไป บันทึกเป็น `job.py` แล้วรัน `python3 job.py` ใช้แค่ไลบรารีมาตรฐานและไม่ต้องใช้เครือข่าย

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

ผลที่พิมพ์ออกมา:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

เมื่อใช้งานจริง ให้แทนบล็อกสาธิตด้วยงานของคุณเอง ใช้โฟลเดอร์ตายตัว เช่น `Path(__file__).resolve().parent` และจบด้วย `raise SystemExit(run_job(my_task, folder))` งานรายวันตรวจได้ด้วยขีดจำกัด 26 ชั่วโมง ซึ่งเผื่อเวลาไว้เล็กน้อย [เอกสาร RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) อธิบายการตั้งค่าขนาดสองค่านั้น

## ตั้งค่า cron บน Linux

เปิดตารางของคุณด้วย `crontab -e` แต่ละบรรทัดมีช่องเวลาห้าช่องแล้วตามด้วยคำสั่ง คือ นาที ชั่วโมง วันของเดือน เดือน และวันในสัปดาห์ บรรทัดนี้รันเวลา 06:17 ทุกวัน

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[คู่มือ crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) ระบุกับดักที่ควรรู้ เครื่องหมาย `%` ที่ไม่ได้ escape ในคำสั่งจะกลายเป็นการขึ้นบรรทัดใหม่ จึงต้องเขียน `\%` บรรทัดสุดท้ายต้องจบด้วยการขึ้นบรรทัดใหม่ ถ้าคุณจำกัดทั้งวันของเดือนและวันในสัปดาห์ งานจะรันเมื่อตรงอย่างใดอย่างหนึ่ง และ cron ตั้ง `SHELL` เป็น `/bin/sh` ไม่ใช่เชลล์ที่คุณใช้พิมพ์ อย่าพึ่ง `PATH` ของเทอร์มินัล ให้ใช้พาธเต็มซึ่งหาได้ด้วย `which python3`

## ตั้งค่า launchd บน Mac

[คู่มืองานตามเวลาของ Apple (ฉบับเก็บถาวร)](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) แนะนำ launchd และระบุว่า cron เลิกแนะนำแล้ว (deprecated) บันทึกไฟล์นี้เป็น `~/Library/LaunchAgents/local.daily-job.plist` โดยใช้พาธของคุณเอง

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

โหลดด้วย `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist` เริ่มรันทันทีด้วย `launchctl kickstart gui/$(id -u)/local.daily-job` ตรวจสอบด้วย `launchctl print` กับเป้าหมายเดียวกัน และ `launchctl bootout` กับเป้าหมายนั้นจะลบออก

macOS อาจไม่ให้งานเบื้องหลังอ่านโฟลเดอร์ Desktop, Documents หรือ Downloads จึงควรเก็บสคริปต์และไฟล์ไว้ที่อื่น เช่น `~/jobs`

ตามคู่มือ `launchd.plist` บน macOS งานแบบปฏิทินที่พลาดไปตอนเครื่องหลับจะเริ่มเมื่อ Mac ตื่น ส่วนงานแบบ `StartInterval` จะพลาดรอบนั้นไป และทั้งสองแบบไม่รันขณะปิดเครื่อง

## ตั้งค่า Task Scheduler บน Windows

จาก command prompt คำสั่งนี้สร้างงานรายวัน

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

แทนพาธของ Python ด้วยพาธที่ `where python` แสดง ในการลองครั้งแรกให้ใช้พาธที่ไม่มีช่องว่าง จะได้ไม่ต้องซ้อนเครื่องหมายคำพูด เอกสารอ้างอิง `schtasks create` บน Microsoft Learn ระบุว่า `schtasks` ไม่ตรวจสอบตำแหน่งไฟล์หรือรหัสผ่าน จึงอาจสร้างงานได้แต่ไม่เคยทำงานเลย

ในผลลัพธ์ของ `/v` ให้ดู **Logon Mode** ค่า `Interactive only` (ซึ่ง `/it` เป็นตัวตั้ง) หมายความว่างานรันเฉพาะตอนที่ผู้ใช้นั้น logon อยู่

บนแล็ปท็อป ให้เปิดแอป Task Scheduler ด้วย แล้วตรวจแท็บ **Conditions** ของงาน (การตั้งค่าไฟ AC) และแท็บ **Settings** (รันงานหลังพลาดเวลาเริ่ม) มิฉะนั้นการรันตอนใช้แบตเตอรี่หรือตอนเครื่องหลับอาจไม่เกิดขึ้นเลย

## ใช้ GitHub Actions เมื่อคอมพิวเตอร์ปิด

ใส่ไฟล์เวิร์กโฟลว์ไว้ใน `.github/workflows/`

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

[เอกสารเหตุการณ์ schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) ระบุว่าเวลาเป็น UTC เว้นแต่คุณจะตั้งเขตเวลา และช่วงสั้นที่สุดคือห้านาที การรันตามเวลาใช้เฉพาะ branch เริ่มต้น อาจล่าช้าเมื่อระบบมีภาระสูง โดยเฉพาะต้นชั่วโมง และบางรอบอาจถูกทิ้ง ใน repository สาธารณะ ตารางเวลาจะถูกปิดหลังไม่มีความเคลื่อนไหว 60 วัน

เรื่องค่าใช้จ่าย [หน้าการเรียกเก็บเงินของ GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) ระบุว่าตัวรันมาตรฐานแบบโฮสต์ใช้ฟรีสำหรับ repository สาธารณะ ส่วน repository ส่วนตัวในแพ็กเกจฟรีได้โควตารายเดือนจำกัด ตรวจหน้านั้นก่อนจะพึ่งพา

อย่าคาดว่าไฟล์ที่การรันรอบหนึ่งเขียนไว้จะยังอยู่ในรอบถัดไป จึงควรบันทึกผลไว้ในที่ที่คงทน ถ้ายังใหม่กับ repository ให้เริ่มจาก [พื้นฐาน Git](@guide:git-for-ai-coding)

## Runbook: งานไม่ได้รัน

ทำตามลำดับนี้และหยุดเมื่อได้คำตอบแรก

1. **รันด้วยมือ** ด้วยคำสั่งเดียวกับที่ตัวตั้งเวลาใช้ ถ้าล้มเหลวตรงนี้ แสดงว่าเป็นปัญหาของสคริปต์
2. **ดู log** ถ้าไม่มีบรรทัดใหม่เลย สคริปต์ไม่เคยเริ่ม บรรทัด "skipped" แปลว่า lock ถูกถืออยู่ บรรทัด "failed" มาพร้อมข้อผิดพลาด ส่วน "start" ที่ไม่มีทั้ง "done" และ "failed" แปลว่ายังรันอยู่ ค้าง หรือถูกฆ่าไปแล้ว
3. **ตรวจเครื่อง** เวลานั้นเครื่องเปิดและตื่นอยู่หรือไม่
4. **ตรวจตารางเวลา** ยืนยันเขตเวลาและช่องทั้งห้า
5. **ตรวจสภาพแวดล้อม** เปรียบเทียบพาธเต็ม โฟลเดอร์ทำงาน บัญชีผู้ใช้ และสิทธิ์
6. **สั่งรันเดี๋ยวนี้** ด้วยคำสั่งรันของตัวตั้งเวลาเอง แล้วอ่าน log อีกครั้ง

## Runbook: รันแล้วแต่ทำผิด

| อาการ | สาเหตุที่น่าจะเป็น | สิ่งแรกที่ทำ |
| --- | --- | --- |
| "command not found" | `PATH` สั้นในตัวตั้งเวลา | ใช้พาธเต็ม |
| "file not found" | โฟลเดอร์ทำงานต่างกัน | สร้างพาธจาก `__file__` |
| "skipped" ตลอด | lock ค้างจากการรันที่ถูกฆ่า | ยืนยันว่าไม่มีอะไรรันอยู่ แล้วลบ lock |
| ใช้ได้เฉพาะรันด้วยมือ | ตัวแปรหรือสิทธิ์ขาด | บันทึกชื่อผู้ใช้และชื่อตัวแปรลง log ห้ามบันทึกค่า |
| เรียกเว็บล้มเหลวเป็นชุด | ติด rate limit | เพิ่ม [การลองใหม่แบบ backoff](@guide:rate-limit-429) |
| ผลลัพธ์ซ้ำ | ตัวตั้งเวลาสองตัวถืองานเดียวกัน | ลบออกหนึ่งตัว |

หลังแก้แต่ละครั้ง ให้สั่งรันหนึ่งรอบแล้วอ่าน log เขียนหนึ่งบรรทัดว่าอะไรเสียและคุณเปลี่ยนอะไร

## เจาะลึก

ไฟล์ heartbeat ช่วยได้ก็ต่อเมื่อมีอะไรมาอ่าน งานตั้งเวลาตัวที่สองที่ง่ายกว่าสามารถเรียก `is_stale` แล้วแจ้งเตือนคุณ ถ้าทั้งสองอยู่บนคอมเครื่องเดียว ก็จะหยุดพร้อมกันเมื่อเครื่องหยุด สำหรับเรื่องสำคัญ ให้วางการตรวจไว้บนเครื่องหรือบริการอื่น

lock ในที่นี้ตั้งใจทำให้เรียบง่าย มันถือว่า lock ที่เก่ากว่าหนึ่งชั่วโมงถูกทิ้งร้างแล้ว จึงควรเพิ่มขีดจำกัดถ้างานของคุณรันนานกว่านั้น โปรเซสสองตัวอาจแย่งกันลบ lock เก่าได้ด้วย ถ้าการทำงานซ้อนกันจะทำให้ข้อมูลเสียหาย ให้ใช้ธุรกรรมของฐานข้อมูลหรือ lock ของระบบปฏิบัติการแทน

การปรับเวลาออมแสงอาจทำให้เวลาท้องถิ่นหนึ่งเกิดสองครั้งหรือไม่เกิดเลย การตั้งเวลาให้ห่างจากชั่วโมงที่ปรับ หรือใช้ UTC จะเลี่ยงปัญหานี้ได้

## สรุปประเด็นสำคัญ

- รันสคริปต์ด้วยมือด้วยคำสั่งเดียวกับของตัวตั้งเวลาก่อน
- บันทึกการเริ่ม ผลลัพธ์ และความสำเร็จครั้งล่าสุด
- ให้ถือว่าเครื่องอาจหลับอยู่ และตัดสินใจว่ารอบที่พลาดสำคัญหรือไม่
- ตรวจสคริปต์ที่ AI เขียนก่อนปล่อยให้รันโดยไม่มีคนดู ด้วย [ขั้นตอนตรวจโค้ด](@guide:review-ai-code) นี้

## คำถามที่พบบ่อย

### cron job รันไหมถ้าคอมพิวเตอร์หลับอยู่

ตามคู่มือของ Apple cron ธรรมดาจะข้ามไปและรอรอบถัดไป บน macOS งานแบบปฏิทินของ launchd จะรันหลังเครื่องตื่น และไม่มีตัวไหนรันขณะปิดเครื่อง

### บน Mac ใช้ cron หรือ launchd ดีกว่า

Apple แนะนำ launchd ส่วน cron ยังเหมาะกับการทดลองส่วนตัวแบบเร็ว ๆ แต่ launchd จัดการเรื่องการหลับของเครื่องได้ดีกว่าสำหรับงานแบบปฏิทิน

### ตั้งเวลาสคริปต์ Python ฟรีโดยไม่มีเซิร์ฟเวอร์ได้ไหม

ได้ ใช้ตัวตั้งเวลาของคอมคุณเอง หรือเวิร์กโฟลว์ GitHub Actions แบบตั้งเวลาภายในขีดจำกัดที่อธิบายไว้ข้างต้น

### จะรู้ได้อย่างไรว่างานตั้งเวลาหยุดไปเงียบ ๆ

บันทึกเวลาของความสำเร็จแต่ละครั้ง แล้วตรวจอายุของมันจากที่อื่น การที่ไม่มีข้อความแจ้งข้อผิดพลาดเลยไม่ได้พิสูจน์ว่างานรันแล้ว

→ [เก็บ API key ให้ปลอดภัย และรับมือเมื่อรั่วไหล](@guide:api-key-safety) · [Git สำหรับเขียนโค้ดกับ AI: เช็กพอยต์และย้อนกลับ](@guide:git-for-ai-coding) · [เช็กลิสต์ใช้ AI อย่างปลอดภัย (พิมพ์ได้)](@res:safety)
