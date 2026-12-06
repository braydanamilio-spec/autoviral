---
id: review-ai-code
title: Cách review code AI viết trước khi tin dùng
description: Review code AI viết theo thứ tự: phạm vi, kiểm thử, thư viện, dòng rủi ro, rồi tự chạy thử hành vi. Kèm script Python soát tệp diff.
order: 221
category: workflows
tags: review code|code với AI|kiểm thử
tagkeys: code-review|coding
flow: Xem phạm vi>Xem kiểm thử>Xem thư viện>Đọc từng dòng>Tự chạy thử
glance: Đọc đầu tiên=danh sách tệp bị đổi|Cờ đỏ=kiểm thử bị xóa|Bằng chứng=chính bạn chạy
anchors: review code AI viết|kiểm tra code do AI tạo|có nên tin code AI|checklist review code AI
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Trung cấp
value: Thứ tự review có điểm dừng rõ ràng và một script Python chuẩn chỉ ra những dòng diff cần đọc trước.
format: checklist
opening: situation
date: 2027-02-10
publish_at: 2027-02-10T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Công cụ AI vừa sửa vài tệp và báo rằng mọi thứ đã chạy. Trước khi tin, **hãy kiểm tra năm thứ theo thứ tự: phạm vi thay đổi, kiểm thử, thư viện mới, các dòng rủi ro, và hành vi khi bạn tự chạy**. Chỉ cần một mục không đạt là dừng lại và trả về. Đừng nhận đoạn code mà bạn không giải thích được.

Bài này nói về cách đánh giá một thay đổi, không phụ thuộc công cụ nào viết ra nó. Nếu cần đường lui trước, hãy tạo [checkpoint bằng Git](@guide:git-for-ai-coding).

## Checklist review

- Các tệp bị đổi khớp với việc được giao, không có phần thừa không rõ lý do.
- Không bài kiểm thử nào bị xóa, bỏ qua hay nới lỏng.
- Mỗi thư viện mới đều có thật, đúng thứ bạn cần và thật sự cần thiết.
- Không có khóa bí mật, không tắt kiểm tra bảo mật, không nuốt lỗi âm thầm.
- Bạn giải thích được từng dòng thay đổi bằng lời của mình.
- Bạn đã tự chạy kiểm thử và dùng thử tính năng, kể cả với dữ liệu sai.

Thứ tự này có chủ ý. Các bước đầu làm nhanh và có thể loại một thay đổi trước khi bạn tốn công đọc kỹ.

## 1. Xem phạm vi thay đổi

```bash
git status --short
git diff HEAD --stat
```

Tệp chưa theo dõi có trong `git status` nhưng không có trong `git diff`, vì [git diff](https://git-scm.com/docs/git-diff) chỉ so các commit, vùng chờ và tệp đang theo dõi. Chạy `git add -N .` để tệp mới hiện trong diff, đọc xong thì chạy `git reset -q`. Lệnh reset này gỡ mọi thứ khỏi vùng chờ và giữ nguyên tệp của bạn. Đừng bỏ qua: khi tệp mới còn đang được đánh dấu kiểu này, `git restore --staged --worktree` và `git reset --hard` sẽ xóa nó, còn `git stash` báo lỗi. Nếu công cụ đã commit, dùng `git diff <checkpoint>..HEAD --stat`.

Với mỗi tệp, hãy hỏi: vì sao nó phải đổi? Một lần sửa lỗi mà kéo theo viết lại cấu hình, định dạng lại cả thư mục hay sửa script build thì đáng hỏi lại. Thay đổi lớn, trộn nhiều việc rất khó review. Hãy yêu cầu bỏ phần không liên quan, hoặc tách thành các commit riêng.

## 2. Xem kiểm thử trước khi xem code

Mở phần thay đổi trong kiểm thử ra xem trước. [Hướng dẫn của GitHub về review code do AI tạo](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) cảnh báo riêng về kiểm thử bị xóa hoặc bị bỏ qua chỉ để bản build qua được. Hãy để ý cả giá trị mong đợi bị sửa cho khớp với kết quả sai, và mock thay thế luôn chính phần đang cần kiểm tra.

[Hướng dẫn review của Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) đặt câu hỏi: nếu code hỏng thì kiểm thử có thật sự báo lỗi không? Bạn kiểm tra trực tiếp được: bỏ phần sửa, giữ bài kiểm thử mới rồi chạy. Nếu nó vẫn đạt, nó không chứng minh được gì về phần sửa.

Kiểm thử đạt chỉ cho biết các trường hợp đã viết là đạt. Nếu cùng một công cụ viết cả code lẫn kiểm thử, hai bên có thể hiểu sai giống nhau. Hãy tự thêm ít nhất một trường hợp, lấy từ yêu cầu chứ không phải từ code.

## 3. Xem từng thư viện mới

Xem `requirements.txt`, `pyproject.toml`, `package.json` hoặc tệp tương đương, cùng các dòng import mới. Code sinh ra có thể gọi một gói hay một hàm không tồn tại. Hướng dẫn của GitHub còn nhắc tới slopsquatting, mà họ mô tả là một kiểu tấn công còn trên lý thuyết, dùng gói giả hoặc gói độc hại. Điều đáng lo là có kẻ đăng gói đúng dưới cái tên mà mô hình hay bịa ra.

Trước khi cài, hãy tìm gói trên kho phát hành chính thức. Kiểm tra chính tả, đường dẫn mã nguồn, tình trạng bảo trì và giấy phép. Gói có tồn tại thôi thì chưa đủ, vì gói độc hại cũng tồn tại. Hãy hỏi thêm: thư viện chuẩn hoặc gói đang dùng có làm được việc này không?

## 4. Quét trước, rồi đọc các dòng rủi ro

Script dưới đây đọc một tệp diff và chỉ ra những dòng nên xem trước. Nó chỉ dùng thư viện chuẩn, chạy không cần mạng và không thực thi code của bạn.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Lưu thành `diff_scan.py` rồi chạy `python3 diff_scan.py` không kèm tham số để quét mẫu có sẵn:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Sau đó chạy trên thay đổi của bạn, ghi tệp diff ra ngoài dự án:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Với dòng bị xóa, số dòng tính theo tệp cũ; dòng thêm mới thì theo tệp mới. Mục `dependency-file` ghi số 0 vì nó đánh dấu cả tệp.

Đây chỉ là dò theo mẫu chữ, không phải công cụ bảo mật. Nó bỏ sót lỗi logic, phần lớn khóa bí mật và nhiều ngôn ngữ lập trình, đôi khi còn báo nhầm dòng vô hại. Một dòng assert được sửa vẫn hiện là `test-removed` dù bản mới ổn. **Báo cáo trống không có nghĩa là code an toàn.** Xóa tệp diff sau đó nếu nó có thể chứa dữ liệu riêng.

### Đọc phần script không đánh giá được

Giờ hãy đọc toàn bộ diff. Với mỗi đoạn logic mới, hỏi:

- Dữ liệu rỗng, thiếu, rất lớn hoặc cố ý phá thì sao?
- Dữ liệu người dùng đi tới truy vấn cơ sở dữ liệu, lệnh shell, đường dẫn tệp hay trang web ở đâu?
- Ai được phép gọi chức năng này, và kiểm tra quyền ở đâu?
- Lệnh gọi mạng hoặc lệnh ghi tệp hỏng giữa chừng thì sao?
- Trong dự án đã có sẵn phần tương tự chưa?

Code quá phức tạp cũng là một điểm cần nêu. Hướng dẫn của Google coi code mà người đọc không hiểu nhanh được là quá phức tạp, và khuyên đừng xây cho nhu cầu chưa có. Hãy yêu cầu bản đơn giản hơn.

## 5. Tự chạy thử

Chạy kiểm thử trong terminal của chính bạn. Sau đó dùng tính năng như người dùng thật: trường hợp bình thường, dữ liệu rỗng, sai kiểu và thao tác lặp lại. Dùng dữ liệu thử và khóa thử, không bao giờ dùng bản thật.

Câu "mọi kiểm thử đều đạt" chỉ là lời khẳng định. Kết quả trên màn hình của bạn mới là bằng chứng. Nếu dự án chưa có kiểm thử, hãy ghi lại các bước đã thử và kết quả để lặp lại sau lần sửa tới. Với tính năng có gọi mô hình, một bộ ví dụ cố định rất có ích, xem [đánh giá chất lượng prompt](@guide:llm-eval).

Chạy code lạ cũng có rủi ro riêng. Đọc script cài đặt và lệnh shell mới trước khi chạy, và nên dùng môi trường cách ly không có khóa thật.

## Khi nào nên bỏ thay vì sửa

Trả lại hoặc làm lại từ đầu khi bạn không giải thích được thay đổi, khi nó đụng tới nhiều thứ hơn hẳn việc được giao, khi kiểm thử bị nới lỏng không lý do, hoặc khi sửa lâu hơn viết lại. Nêu lý do cụ thể, ví dụ: "bài kiểm thử số tiền âm đã bị xóa, hãy khôi phục nó và sửa hàm".

Công sức nên tương xứng với rủi ro. Script dùng một lần trên bản sao dữ liệu thì xem nhẹ tay hơn được. Đăng nhập, thanh toán, phân quyền, xóa dữ liệu và chuyển đổi cơ sở dữ liệu cần người am hiểu mảng đó. Nếu bạn không phải người ấy, hãy nói rõ và nhờ người khác.

## Đi sâu hơn: người review thứ hai

Một người review "mới tinh" có ích vì chưa đi theo lập luận đã sinh ra đoạn code. Trang [best practices của Claude Code](https://code.claude.com/docs/en/best-practices) mô tả cách review diff bằng một subagent mới. Trang này cũng cảnh báo: được yêu cầu tìm lỗi thì người review thường sẽ tìm ra gì đó. Hãy yêu cầu chỉ nêu thiếu sót ảnh hưởng đến tính đúng đắn, rồi tự xác minh từng điểm.

Mô hình đóng vai người review vẫn có thể sai một cách tự tin, vì những lý do trong bài [AI bịa thông tin](@guide:hallucination). Nó cho bạn thêm một cặp mắt, không gánh trách nhiệm thay. Chú thích hay tài liệu nằm trong code cũng có thể tìm cách lái nó, xem [prompt injection](@guide:prompt-injection).

Muốn chọn trợ lý, hãy chạy [cùng một bài thử lập trình](@guide:chatgpt-vs-claude-coding) trên việc của bạn. Về thói quen lên kế hoạch và đọc thay đổi, giữ [cheat-sheet Claude Code](@res:claude-code) bên cạnh. Nếu chưa quen làm việc trong terminal, xem [dự án buổi đầu tiên](@guide:claude-code).

## Câu hỏi thường gặp

### Người mới có review được code AI không?

Bạn kiểm tra được phạm vi, kiểm thử bị xóa, gói mới và hành vi. Nhờ công cụ giải thích từng dòng, rồi đối chiếu với tài liệu chính thức. Với bảo mật hay tiền bạc, hãy nhờ người có kinh nghiệm.

### Test đạt hết đã đủ chưa?

Chưa. Kiểm thử chỉ bao được các trường hợp đã viết vào đó. Hãy đọc chúng khẳng định điều gì, thêm trường hợp của bạn và dùng thử bằng tay.

### Có nên để AI tự review code của nó?

Nó có thể bắt được một số lỗi, nhất là trong phiên mới. Hãy coi kết quả là gợi ý. Nó không thay được việc bạn tự đọc và tự chạy kiểm thử.

### Mỗi lần nên review bao nhiêu code?

Đủ ít để bạn hiểu trọn vẹn. Nếu thấy mình bắt đầu đọc lướt, hãy yêu cầu thay đổi nhỏ hơn. Vài commit nhỏ dễ kiểm tra và dễ hoàn tác hơn một commit lớn.
