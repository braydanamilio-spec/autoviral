---
id: git-for-ai-coding
title: Git khi code với AI: tạo checkpoint và hoàn tác
description: Git cơ bản khi dùng công cụ code AI: commit mốc trước khi để AI sửa, rồi chọn đúng lệnh hoàn tác cho tệp đã sửa, tệp mới hoặc commit hỏng.
order: 220
category: workflows
tags: git|code với AI|hoàn tác
tagkeys: git|coding
flow: Tạo mốc>Để công cụ làm>Đọc diff>Giữ hoặc bỏ>Kiểm tra lại
glance: Trước khi AI chạy=commit, sang nhánh riêng|Tệp mới=restore không xóa|Git không giữ=tệp bị ignore
anchors: git cho người code với AI|hoàn tác thay đổi của AI|git checkpoint|git restore và revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Cơ bản
value: Bảng hoàn tác theo tình huống, kèm script Python chuẩn chạy thử từng lệnh trong kho tạm và chỉ ra cả những gì lệnh bỏ sót.
format: incident-runbook
opening: direct-answer
date: 2027-02-11
publish_at: 2027-02-11T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn dùng công cụ code AI an toàn, hãy **commit trạng thái đang chạy được trước khi AI sửa, làm trên nhánh riêng, đọc diff, rồi mới giữ hoặc hoàn tác**. Tệp đã được Git theo dõi nhưng chưa commit thì dùng `git restore`. Tệp mới thì xem trước bằng `git clean -n`. Commit đã tạo thì dùng `git revert`. Mỗi commit là một checkpoint (mốc để quay lại). Tệp nào Git không theo dõi thì mốc đó không cứu được.

Bài này chỉ nói về Git, nên dùng được với mọi công cụ sửa tệp trong thư mục của bạn. Muốn có hướng dẫn cho một công cụ cụ thể, xem [buổi Claude Code đầu tiên](@guide:claude-code). Còn để đánh giá thay đổi có đúng không, đọc [cách review code AI viết](@guide:review-ai-code).

## Tạo checkpoint trước khi công cụ chạy

Chạy các lệnh sau trong thư mục dự án:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

Lần `git status` thứ hai rất quan trọng. `git add -A` đưa mọi thay đổi không bị ignore vào vùng chờ, nên hãy đọc danh sách trước khi commit. Nếu thấy tệp `.env`, khóa bí mật hay tệp dữ liệu lớn, gỡ ra bằng `git restore --staged <file>` rồi thêm vào `.gitignore`. Kho mới tinh chưa có commit nào thì lệnh gỡ này không có gì để lấy lại, hãy dùng `git rm --cached <file>`. Bài [lưu API key an toàn](@guide:api-key-safety) nói rõ cách xử lý khi khóa đã lỡ bị commit.

Nếu không có gì để commit, bạn đã có checkpoint rồi: chính là commit mới nhất. Ghi lại mã ngắn của nó bằng `git log --oneline -1`. Nhờ có nhánh mới, nhánh chính vẫn y nguyên trong lúc công cụ thử.

Hãy giao từng việc nhỏ. Mỗi việc một commit thì bạn có nhiều chỗ để quay lại, thay vì một thay đổi lớn chỉ có thể nhận cả hoặc bỏ cả.

## Xem chính xác cái gì đã đổi

```bash
git status --short
git diff HEAD
git diff --staged
```

Theo [tài liệu git diff](https://git-scm.com/docs/git-diff), `git diff` so tệp của bạn với vùng chờ. `--staged` so vùng chờ với commit cuối. `git diff HEAD` cho thấy cả hai. Không lệnh nào hiện tệp chưa được theo dõi. Một tệp mới tinh có trong `git status` nhưng không có trong diff. Chạy `git add -N <file>` để đánh dấu, khi đó nội dung của nó mới hiện ra. **Xem xong hãy chạy `git restore --staged <file>` để bỏ đánh dấu.** Khi dấu còn đó, Git coi tệp thuộc vùng chờ: `git restore --staged --worktree` và `git reset --hard` sẽ xóa nó khỏi ổ đĩa, còn `git stash` báo lỗi.

Công cụ chạy được lệnh shell cũng có thể tự commit. Hãy xem thêm `git log --oneline`. Nếu phần việc đã được commit trên nhánh, so với mốc bằng `git diff <checkpoint>..HEAD`.

## Chọn lệnh hoàn tác đúng với thiệt hại

| Tình huống | Lệnh | Thứ không bị đụng tới |
| --- | --- | --- |
| Một tệp đang theo dõi bị sai, chưa commit | `git restore --staged --worktree -- path` | Mọi thay đổi khác |
| Mọi sửa đổi trên tệp đang theo dõi đều sai | `git restore --staged --worktree -- .` | Tệp chưa theo dõi và tệp ignore |
| Có tệp mới không muốn giữ | `git clean -nd`, rồi `git clean -fd` | Tệp ignore |
| Chưa chắc, muốn thư mục sạch | `git stash push -u` | Tệp ignore |
| Commit hỏng, muốn giữ lịch sử | `git revert <commit>` | Các commit sau |
| Cần lại một tệp từ commit cũ | `git restore --source=<commit> -- path` | Vùng chờ |
| Cả nhánh đi vào ngõ cụt | commit hoặc stash, rồi `git switch -` | Nhánh đó, có thể quay lại xem |

### Sửa đổi chưa commit

[`git restore`](https://git-scm.com/docs/git-restore) không kèm tùy chọn sẽ lấy lại tệp từ vùng chờ. Nếu công cụ đã đưa sửa đổi vào vùng chờ, bạn nhận lại đúng bản đó chứ không phải mốc. Thêm `--staged --worktree` để đưa cả hai về commit cuối. Tệp mới đã nằm trong vùng chờ sẽ bị lệnh này xóa, vì commit cuối không có nó. Lệnh này cũng ghi đè phần bạn tự sửa mà chưa commit, vì vậy phải tạo mốc trước.

### Tệp mới

Restore không xóa tệp chưa được theo dõi. [`git clean`](https://git-scm.com/docs/git-clean) thì xóa, và xóa hẳn. Luôn chạy thử `git clean -nd` và đọc từng tên. Đừng tiện tay thêm `-x`: cờ này xóa cả tệp ignore, nơi thường chứa cấu hình riêng trên máy.

### Cất tạm thay vì xóa

[`git stash push -u`](https://git-scm.com/docs/git-stash) lưu thay đổi và cả tệp chưa theo dõi, rồi làm sạch thư mục. Lấy lại bằng `git stash pop`. Nếu pop bị xung đột, Git vẫn giữ mục stash, nên không mất gì trong lúc bạn gỡ.

### Commit

[`git revert`](https://git-scm.com/docs/git-revert) tạo commit mới đảo ngược một commit cũ. Lệnh này cần thư mục làm việc sạch. Vì lịch sử chỉ được thêm vào chứ không bị xóa, đây là cách đúng cho phần đã push.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) kéo nhánh lùi lại và ghi đè tệp đang theo dõi. Thay đổi chưa commit sẽ mất. Tài liệu còn cảnh báo lệnh có thể ghi đè cả tệp chưa theo dõi. Chỉ dùng khi đã xem `git status` và thật sự muốn vậy.

## Cứu lại commit đã bỏ

Nếu lỡ reset mất một commit, hãy xem [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` là vị trí của HEAD trước đó một bước. Nếu bạn đã di chuyển thêm nhiều lần, hãy chọn đúng dòng trong danh sách. Reflog chỉ nằm trong bản sao trên máy bạn, và các mục trong đó sẽ hết hạn. Theo tài liệu, mặc định là 30 ngày cho mục không còn với tới được và 90 ngày cho mục còn lại. Reflog giúp tìm commit, không phải bản sao lưu cho việc chưa từng commit.

## Tự chạy thử trong một kho tạm

Lưu đoạn sau thành `undo_demo.py`. Script cần Python và chương trình `git`, chỉ dùng thư viện chuẩn, chạy không cần mạng. Nó tự tạo thư mục tạm rồi xóa khi xong, bỏ qua cấu hình Git toàn cục và không đụng vào dự án của bạn.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Chạy `python3 undo_demo.py`. Khi thành công, màn hình in ra:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Hãy nhìn dòng cuối. Script đã sửa `.env` và không bước nào lấy lại được giá trị cũ, vì Git chưa từng giữ nó. Nếu một tệp cấu hình quan trọng, hãy chép nó ra ngoài dự án trước một phiên làm việc rủi ro.

## Checkpoint Git không che được gì

- Tệp bị ignore, như `.env` hay cơ sở dữ liệu cục bộ ghi trong `.gitignore`.
- Mọi thứ ngoài thư mục kho, kể cả cấu hình toàn hệ thống.
- Hệ quả của lệnh: sửa cơ sở dữ liệu, gửi email, phát hành bản mới, cài gói.
- Commit đã push, người khác có thể đã tải về.
- Khóa bí mật đã lộ. Xóa tệp không làm khóa an toàn trở lại; phải thu hồi.

Với những thứ này, bạn phải phòng từ trước. Giới hạn lệnh công cụ được chạy và đừng để nó chạm vào thông tin đăng nhập thật. Nội dung công cụ đọc cũng có thể tìm cách điều khiển nó, xem bài [prompt injection](@guide:prompt-injection). Thói quen chung có trong bài [dùng AI an toàn](@guide:safety).

## Đi sâu hơn: checkpoint có sẵn và quy tắc dự án

Một số công cụ có điểm khôi phục riêng. Trang [checkpointing của Claude Code](https://code.claude.com/docs/en/checkpointing) cho biết `/rewind` khôi phục tệp được sửa qua công cụ sửa tệp của nó. Tệp chỉ bị lệnh shell thay đổi thì không được theo dõi. Trang này cũng nói checkpoint không thay thế được quản lý phiên bản. Công cụ khác sẽ khác, nên đọc tài liệu trước khi trông cậy vào nút hoàn tác.

Bạn cũng có thể viết quy tắc Git vào nơi công cụ đọc, ví dụ "không commit hay push khi chưa hỏi". Bài [thiết lập CLAUDE.md](@guide:claude-md-project-setup) hướng dẫn cho một công cụ. Lời dặn không phải ổ khóa, nên vẫn kiểm tra `git log` sau đó. [Cheat-sheet Claude Code](@res:claude-code) đặt các lệnh trong phiên cạnh thói quen Git.

## Câu hỏi thường gặp

### Có cần GitHub không?

Không. Mọi lệnh ở đây chạy được trong kho cục bộ tạo bằng `git init`. Kho từ xa là thêm một bản sao ở nơi khác, có ích khi hỏng ổ đĩa, nhưng chỉ chứa những gì bạn đã push.

### Restore, revert và reset khác nhau thế nào?

`restore` thay đổi nội dung tệp. `revert` thêm một commit mới để hủy commit cũ. `reset` dời con trỏ nhánh, và khi kèm `--hard` thì ghi đè luôn tệp của bạn.

### Có nên cho công cụ AI tự chạy lệnh Git?

Lệnh chỉ đọc như `git status` và `git diff` ít rủi ro. Hãy cân nhắc trước khi cho `commit`, và nghiêm ngặt với `push`, `reset`, `clean`, vì hậu quả khó hoặc không thể đảo ngược.

### Quên tạo checkpoint thì còn hoàn tác được không?

Được một phần. Tệp đang theo dõi có thể về commit cuối, nhưng phần bạn tự sửa chưa commit trong đó cũng mất. Hãy chạy `git stash push -u` trước để không mất gì, rồi nhặt lại phần cần giữ.
