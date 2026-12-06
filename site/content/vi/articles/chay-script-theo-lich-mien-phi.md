---
id: schedule-scripts
title: Chạy script theo lịch miễn phí: sổ tay xử lý sự cố
seo_title: Chạy script theo lịch miễn phí: cron, launchd, Windows
description: Đặt lịch chạy script bằng cron, launchd, Task Scheduler hoặc GitHub Actions, thêm nhật ký, và dò lỗi khi tác vụ âm thầm không chạy.
order: 232
category: workflows
tags: cron job|đặt lịch chạy script|tự viết script
tagkeys: cron|task-scheduling|scripting
flow: Chạy tay>Bọc nhật ký và khóa>Chọn trình đặt lịch>Chạy thử ngay>Theo dõi lần thành công
glance: Chi phí=Miễn phí trên máy của bạn|Rủi ro chính=Lỗi âm thầm|Kiểm tra đầu tiên=Máy có đang thức
anchors: chạy script theo lịch|cron job là gì|hẹn giờ chạy file Python|launchd và cron
sources: Trang hướng dẫn crontab(5)|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (bản lưu trữ)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: sự kiện schedule|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: tính phí Actions|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Người mới
value: Một lớp bọc Python chạy được có khóa, nhật ký và kiểm tra quá hạn, kèm sổ tay dò lỗi theo triệu chứng khi tác vụ không chạy.
format: incident-runbook
opening: question
date: 2027-02-25
publish_at: 2027-02-25T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Làm sao để một script tự chạy mỗi sáng mà không phải thuê máy chủ? Hãy dùng trình đặt lịch có sẵn trong máy: **cron** trên Linux, **launchd** trên Mac, **Task Scheduler** trên Windows. Nếu máy bạn hay tắt, lựa chọn miễn phí đáng xem là workflow chạy theo lịch của GitHub Actions. Cách nào cũng cần ba thứ: gọi script bằng đường dẫn đầy đủ, ghi nhật ký, và lưu lại lần chạy thành công gần nhất để biết khi nào nó ngừng.

Chúng tôi đã chạy lớp bọc Python bên dưới. Các đoạn cron, launchd, Task Scheduler và GitHub Actions được viết theo tài liệu và trang hướng dẫn, nhưng chúng tôi chưa chạy thử chúng như tác vụ hẹn giờ, nên hãy tự kiểm tra từng đoạn trên máy bạn.

Bài này viết theo kiểu sổ tay sự cố. Trước hết bạn dựng tác vụ sao cho lỗi phải lộ ra. Sau đó, khi có chuyện, bạn đi từ triệu chứng về nguyên nhân.

## Chọn nơi chạy tác vụ

| Lựa chọn | Hợp với | Điểm cần nhớ |
| --- | --- | --- |
| cron | Máy Linux bật thường xuyên | Lỡ giờ vì máy ngủ là bỏ luôn |
| launchd | macOS | Tệp cấu hình (property list) dài dòng hơn |
| Task Scheduler | Windows | Cài đặt tài khoản và đăng nhập có ảnh hưởng |
| GitHub Actions | Việc không cần tệp trên máy bạn | Có thể chạy trễ hoặc bị bỏ |

Tác vụ đọc tệp trên laptop thì để chạy trên laptop. Tác vụ chỉ gọi dịch vụ web công khai thì máy chạy (runner) do dịch vụ cung cấp cũng làm được. Nếu bạn chỉ cần nối các ứng dụng với nhau mà không viết mã, hãy đọc [tự động hóa AI chạy thế nào](@guide:automation) trước khi viết bất kỳ script nào. Bản [kế hoạch tự động hóa đầu tiên](@res:automation) giúp bạn ghi ra điều kiện kích hoạt, các bước và cách xử lý khi lỗi.

## Trước khi đặt lịch: làm cho script chạy một mình được

Trình đặt lịch chạy script lúc không có ai ngồi trông. Hãy kiểm tra trước các điểm sau:

- Chạy được từ bất kỳ thư mục nào, vì đường dẫn được tính từ vị trí của chính script.
- Không bao giờ dừng lại chờ gõ phím.
- Thoát với mã khác 0 khi thất bại.
- Chạy hai lần trong một ngày cũng không gây hại.
- Đọc bí mật (như API key) từ chỗ được bảo vệ, không đặt trên dòng lệnh. Xem [cách lưu API key an toàn](@guide:api-key-safety).

Lớp bọc dưới đây lo những phần người ta hay bỏ qua. Nó tạo một tệp khóa để hai bản không chạy chồng lên nhau. Nó ghi nhật ký có xoay vòng, nên tệp không phình to mãi. Nó ghi lại lần thành công gần nhất và báo được khi mốc đó đã quá cũ. Lưu thành `job.py` rồi chạy `python3 job.py`. Mã chỉ dùng thư viện chuẩn và không cần mạng.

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
    """Trả 0 nếu thành công, 1 nếu lỗi, 2 nếu bản khác đang chạy."""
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
    print("chưa chạy lần nào, quá hạn:", is_stale(demo, 26))
    print("mã thoát lần tốt:", run_job(lambda: "3 files checked", demo))
    print("sau khi thành công, quá hạn:", is_stale(demo, 26))
    print("hai ngày sau, quá hạn:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("mã thoát lần lỗi:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("mã thoát khi chạy chồng:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Kết quả in ra:

```text
chưa chạy lần nào, quá hạn: True
mã thoát lần tốt: 0
sau khi thành công, quá hạn: False
hai ngày sau, quá hạn: True
mã thoát lần lỗi: 1
mã thoát khi chạy chồng: 2
```

Khi dùng thật, hãy thay khối chạy thử bằng việc của bạn. Lấy một thư mục cố định, ví dụ `Path(__file__).resolve().parent`, và kết thúc bằng `raise SystemExit(run_job(my_task, folder))`. Với việc chạy hằng ngày, có thể kiểm tra với ngưỡng 26 giờ để chừa chút dư. [Tài liệu RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) giải thích hai tham số về dung lượng.

## Đặt cron trên Linux

Mở bảng lịch của bạn bằng `crontab -e`. Mỗi dòng gồm năm trường thời gian rồi tới lệnh: phút, giờ, ngày trong tháng, tháng, thứ trong tuần. Dòng này chạy lúc 06:17 mỗi ngày:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[Trang hướng dẫn crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) nêu vài cái bẫy. Dấu `%` không được thoát sẽ biến thành xuống dòng, nên hãy viết `\%`. Dòng cuối phải kết thúc bằng ký tự xuống dòng. Nếu bạn giới hạn cả ngày trong tháng lẫn thứ, tác vụ chạy khi một trong hai khớp. Cron cũng đặt `SHELL` là `/bin/sh`, không phải shell bạn đang gõ. Đừng dựa vào `PATH` của cửa sổ terminal: hãy dùng đường dẫn đầy đủ, tìm bằng `which python3`.

## Đặt launchd trên Mac

[Tài liệu lưu trữ của Apple về tác vụ hẹn giờ](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) khuyên dùng launchd và coi cron là đã lỗi thời (deprecated). Lưu nội dung sau thành `~/Library/LaunchAgents/local.daily-job.plist`, đổi đường dẫn theo máy bạn:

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

Nạp bằng `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Chạy ngay bằng `launchctl kickstart gui/$(id -u)/local.daily-job`. Xem trạng thái bằng `launchctl print` với cùng đích đó. Gỡ tác vụ bằng `launchctl bootout` với cùng đích đó.

macOS có thể chặn tác vụ nền đọc thư mục Desktop, Documents hoặc Downloads, nên hãy để script và tệp của nó ở chỗ khác, ví dụ `~/jobs`.

Theo trang hướng dẫn `launchd.plist` trên macOS, tác vụ theo giờ lịch bị lỡ lúc máy ngủ sẽ chạy khi máy thức dậy. Tác vụ kiểu `StartInterval` thì mất luôn lượt đó. Máy tắt hẳn thì không loại nào chạy.

## Đặt Task Scheduler trên Windows

Trong cửa sổ lệnh, các dòng sau tạo, chạy thử và xem một tác vụ hằng ngày:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Thay đường dẫn Python bằng đường dẫn mà `where python` trả về. Lần đầu, nên dùng đường dẫn không có khoảng trắng để khỏi phải lồng dấu nháy. Tài liệu `schtasks create` trên Microsoft Learn lưu ý `schtasks` không kiểm tra vị trí tệp hay mật khẩu, nên tác vụ có thể tạo được mà vẫn không bao giờ chạy đúng.

Trong kết quả `/v`, xem mục **Logon Mode**: `Interactive only` (do `/it` đặt) nghĩa là tác vụ chỉ chạy khi người dùng đó đang đăng nhập. Trên laptop, hãy mở thêm ứng dụng Task Scheduler và xem thẻ **Conditions** (điều kiện cắm điện) và thẻ **Settings** (chạy bù khi lỡ giờ) của tác vụ. Nếu không, lượt chạy lúc dùng pin hoặc lúc máy ngủ có thể đơn giản là không xảy ra.

## Dùng GitHub Actions khi máy bạn tắt

Đặt một tệp workflow vào `.github/workflows/`:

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

[Tài liệu về sự kiện schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) cho biết giờ tính theo UTC nếu bạn không đặt múi giờ, và khoảng cách ngắn nhất là năm phút. Lịch chỉ chạy trên nhánh mặc định. Khi hệ thống tải cao, nhất là lúc đầu giờ, lượt chạy có thể bị trễ và một số có thể bị bỏ. Ở kho công khai, lịch bị tắt sau 60 ngày không có hoạt động.

Về chi phí, [trang tính phí của GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) nói máy chạy tiêu chuẩn miễn phí cho kho công khai. Kho riêng tư ở gói miễn phí có một hạn mức sử dụng giới hạn mỗi tháng. Hãy xem lại trang đó trước khi dựa vào. Đừng mong tệp do lượt này ghi ra vẫn còn ở lượt sau, nên hãy lưu kết quả vào nơi lưu trữ bền vững. Chưa quen với kho mã thì hãy bắt đầu với [Git cơ bản](@guide:git-for-ai-coding).

## Sổ tay: tác vụ không chạy

Làm theo thứ tự và dừng ở câu trả lời đầu tiên.

1. **Chạy tay** đúng câu lệnh mà trình đặt lịch dùng. Lỗi ở đây thì là lỗi của script.
2. **Đọc nhật ký.** Không có dòng mới nào nghĩa là script chưa hề khởi động. Dòng "skipped" nghĩa là khóa đang bị giữ. Dòng "failed" đi kèm thông báo lỗi. Có "start" mà không có "done" hay "failed" nghĩa là script vẫn đang chạy, bị treo hoặc bị tắt ngang.
3. **Kiểm tra máy.** Giờ đó máy có bật và đang thức không?
4. **Kiểm tra lịch.** Xác nhận múi giờ và năm trường thời gian.
5. **Kiểm tra môi trường.** So đường dẫn đầy đủ, thư mục làm việc, tài khoản và quyền.
6. **Kích chạy ngay** bằng lệnh của chính trình đặt lịch, rồi đọc lại nhật ký.

## Sổ tay: chạy rồi nhưng sai

| Triệu chứng | Nguyên nhân hay gặp | Việc làm trước |
| --- | --- | --- |
| "command not found" | `PATH` trong trình đặt lịch rất ngắn | Dùng đường dẫn đầy đủ |
| "file not found" | Thư mục làm việc khác | Tính đường dẫn từ `__file__` |
| Lúc nào cũng "skipped" | Khóa còn lại sau lần bị tắt ngang | Chắc chắn không còn bản nào đang chạy rồi xóa khóa |
| Chạy tay được, theo lịch thì không | Thiếu biến môi trường hoặc quyền | Ghi tên người dùng và tên biến, không ghi giá trị |
| Gọi web lỗi theo đợt | Bị giới hạn tốc độ | Thêm [thử lại với backoff](@guide:rate-limit-429) |
| Kết quả bị lặp | Hai trình đặt lịch cùng chạy một việc | Gỡ bớt một nơi |

Sửa xong lỗi nào thì kích chạy một lượt và đọc nhật ký. Ghi lại một dòng: cái gì hỏng, bạn đã đổi gì.

## Đi sâu hơn

Tệp ghi lần thành công chỉ có ích khi có thứ gì đó đọc nó. Một tác vụ thứ hai, đơn giản hơn, chạy theo lịch có thể gọi `is_stale` rồi báo cho bạn. Nếu cả hai nằm trên một máy, máy tắt thì cả hai cùng im lặng. Với việc quan trọng, hãy đặt phần kiểm tra ở một máy hoặc dịch vụ khác.

Cơ chế khóa ở đây cố ý làm đơn giản. Khóa cũ hơn một giờ bị coi là bị bỏ lại, nên hãy tăng ngưỡng nếu việc của bạn có thể chạy lâu hơn. Hai tiến trình cũng có thể tranh nhau xóa khóa cũ. Nếu chạy chồng làm hỏng dữ liệu, hãy dùng giao dịch cơ sở dữ liệu hoặc khóa của hệ điều hành.

Ở nơi có giờ mùa hè, một mốc giờ địa phương có thể xảy ra hai lần hoặc không xảy ra lần nào. Hãy tránh đặt lịch vào khung giờ chuyển đổi, hoặc dùng UTC.

## Những điều cần nhớ

- Chạy tay đúng câu lệnh của trình đặt lịch trước tiên.
- Ghi lúc bắt đầu, kết quả và lần thành công gần nhất.
- Giả định máy có thể đang ngủ, và quyết định xem lỡ một lượt có sao không.
- Script do AI viết phải được đọc lại trước khi cho tự chạy, theo [cách review code AI viết](@guide:review-ai-code).

## Câu hỏi thường gặp

### Máy đang ngủ thì cron có chạy không?

Theo tài liệu của Apple, cron thông thường bỏ lượt đó và chờ lần chạy kế tiếp. Trên macOS, tác vụ launchd theo giờ lịch sẽ chạy sau khi máy thức. Máy tắt thì cả hai đều không chạy.

### Trên Mac nên dùng cron hay launchd?

Apple khuyên dùng launchd. Cron vẫn tiện để thử nhanh, còn launchd xử lý chuyện máy ngủ tốt hơn với tác vụ theo giờ lịch.

### Có đặt lịch chạy Python miễn phí mà không cần máy chủ được không?

Được. Dùng trình đặt lịch trên máy của bạn, hoặc workflow theo lịch của GitHub Actions trong giới hạn nêu ở trên.

### Làm sao biết tác vụ đã âm thầm ngừng chạy?

Ghi thời điểm mỗi lần thành công và kiểm tra mốc đó đã cũ bao lâu từ một nơi khác. Hộp thư không có báo lỗi nào chưa chứng tỏ tác vụ đã chạy.
