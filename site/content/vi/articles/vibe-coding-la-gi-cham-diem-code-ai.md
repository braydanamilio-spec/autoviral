---
id: vibe-coding-checklist
title: Vibe coding là gì? Chấm điểm code AI trước khi chạy
seo_title: Vibe coding là gì? Chấm điểm code AI trước khi chạy
description: Vibe coding giúp làm nhanh, nhưng tin code là bước riêng. Sáu câu hỏi và một script Python chấm điểm đoạn code theo test, khóa bí mật và thư viện.
order: 246
category: workflows
tags: vibe coding|code với AI|kiểm thử
tagkeys: vibe-coding|coding|ai-testing
flow: Dán đoạn code>Chấm điểm offline>Sửa mọi dòng STOP>Tra từng thư viện>Chạy trong hộp cát
glance: Vibe coding=không đọc code|Script soát=test, khóa bí mật, import|STOP=chưa được chạy
anchors: vibe coding là gì|vibe coding có an toàn không|kiểm tra code AI trước khi chạy|checklist vibe coding
sources: Simon Willison: Not all AI-assisted programming is vibe coding|https://simonwillison.net/2025/Mar/19/vibe-coding/;;Spracklen và cộng sự: gói thư viện bị bịa bởi LLM viết code (arXiv 2406.10279)|https://arxiv.org/abs/2406.10279;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub Docs: About secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;Python docs: module ast|https://docs.python.org/3/library/ast.html;;Python docs: sys.stdlib_module_names|https://docs.python.org/3/library/sys.html#sys.stdlib_module_names
related: review-ai-code, git-for-ai-coding, claude-code-best-practices, api-key-safety, python-venv, claude-code
level: Người mới
value: Script Python thư viện chuẩn đọc đoạn code mà không chạy nó (test, khóa bí mật viết cứng, import ngoài thư viện chuẩn, lệnh rủi ro), kết quả thật trên bốn mẫu, và nhận định chỗ điểm số dễ đánh lừa.
format: experiment
opening: quote-from-docs
date: 2027-03-16
publish_at: 2027-03-16T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Tháng 2/2025, Andrej Karpathy đặt tên cho một thói quen mới: viết code mà "forget that the code even exists", tức quên luôn là có code, cứ để AI lái. Simon Willison, người [trích lại bài đó](https://simonwillison.net/2025/Mar/19/vibe-coding/), nói gọn hơn: làm phần mềm với mô hình **mà không review code nó viết**. Đó là **vibe coding**. Nó vui, và với việc nhỏ thì chạy được. Khoảnh khắc nguy hiểm không phải lúc AI viết, mà là lúc bạn dán kết quả vào dự án thật rồi bấm chạy.

Ví dụ quen thuộc: bạn nhờ chatbot viết script tải dữ liệu đơn hàng từ API về Excel. Ba mươi dòng code hiện ra, chạy được ngay lần đầu. Trong đó có thể có khóa API viết cứng, một thư viện lạ, và không có dòng test nào. Bài này cho bạn sáu câu hỏi và một script Python **chấm điểm đoạn code mà không chạy nó**, mất khoảng hai phút mỗi đoạn. Script không làm code an toàn hơn. Nó cho biết bạn đã đủ cơ sở để chạy thử hay chưa.

## Vibe coding khác gì lập trình có AI hỗ trợ?

Khác biệt không nằm ở công cụ, mà ở việc bạn làm sau đó. Willison phân định rõ: nếu bạn review, test và giải thích được code, thì phần việc của mô hình là "immaterial", không còn quan trọng. Đó là lập trình bình thường. Còn nhận code mà không đọc thì là vibe coding.

Vibe coding ổn khi rủi ro thấp; lời khuyên của Willison là giữ nó cho các dự án ít hệ trọng. Ông cũng kể những chỗ dễ bị cắn: lộ khóa API, dữ liệu riêng rời khỏi máy, hóa đơn API không có trần. Quan điểm của chúng tôi: cứ vibe coding, nhưng đặt một cổng chặn giữa "chatbot vừa viết" và "nó chạy trên máy tôi, với khóa của tôi". Bài này là cổng chặn cho **một đoạn code**. Với thay đổi chạm nhiều tệp, hãy dùng [quy trình review code AI viết](@guide:review-ai-code) dựa trên diff.

## Sáu câu hỏi trước khi tin

Hỏi trước khi chạy bất cứ thứ gì chatbot đưa. Script bên dưới tự trả lời năm câu đầu, bạn chỉ cần nghĩ kỹ câu cuối.

| # | Câu hỏi | Vì sao quan trọng | Script soát gì |
| --- | --- | --- | --- |
| 1 | Code có parse được không? | Câu trả lời dài có thể dừng giữa dòng mà trông vẫn như đủ | `ast.parse` lỗi thì điểm 0 |
| 2 | Có test hoặc assert nào không? | Không có test thì "chạy được" chỉ nghĩa là "đã chạy một lần" | Không có hàm `test_` và không có `assert` |
| 3 | Có khóa bí mật viết thẳng vào code? | Khóa trong code có thể lọt vào lịch sử Git, log, màn hình chia sẻ | Biến tên key/token/password gán chuỗi cố định, hoặc chuỗi giống định dạng khóa thật |
| 4 | Import nào không thuộc thư viện chuẩn? | Mỗi cái là một gói bạn phải cài và phải tin | So với `sys.stdlib_module_names` |
| 5 | Có chạy code động, tắt kiểm tra hay nuốt lỗi? | Những dòng này biến lỗi nhỏ thành lỗi lớn | `eval`, `exec`, `os.system`, `pickle.load`, `shell=True`, `verify=False`, `except: pass` |
| 6 | Tôi giải thích được từng dòng không? | Script không hiểu logic hay ý đồ | Câu này bạn tự làm |

## Script chấm điểm

Lưu thành `snippet_score.py`. Script chỉ dùng thư viện chuẩn và không bao giờ chạy đoạn code được chấm. Nó dùng module `ast` của Python để dựng cây cú pháp rồi xem hình dạng của code.

```python
import ast
import re
import sys

SECRET_NAME = re.compile(r"(?i)(api_?key|secret|token|passw(or)?d|private_?key)")
SECRET_VALUE = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
RISKY_CALLS = {"eval", "exec", "os.system", "pickle.load", "pickle.loads", "__import__"}
RISKY_ARGS = {"shell": True, "verify": False}  # subprocess(shell=True), requests(verify=False)


def call_name(node):
    """Return 'os.system' for os.system(...), 'eval' for eval(...)."""
    f = node.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
        return f.value.id + "." + f.attr
    return ""


def score(source):
    """Read a Python snippet without running it. Return (score, findings)."""
    try:
        tree = ast.parse(source)
    except SyntaxError as err:
        return 0, [("STOP", f"does not parse: line {err.lineno}: {err.msg}")]
    found, points = [], 100
    stdlib = getattr(sys, "stdlib_module_names", set())  # Python 3.10+
    has_tests = False
    third_party = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            has_tests = True
        elif isinstance(node, ast.Assert):
            has_tests = True
        elif isinstance(node, ast.Import):
            names = [a.name.split(".")[0] for a in node.names]
            third_party.update(n for n in names if n not in stdlib)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            name = node.module.split(".")[0]
            if name not in stdlib:
                third_party.add(name)
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            value = node.value.value
            for target in node.targets:
                if (isinstance(target, ast.Name) and isinstance(value, str)
                        and SECRET_NAME.search(target.id) and len(value) >= 8):
                    found.append(("STOP", f"line {node.lineno}: hard-coded value in {target.id}"))
                    points -= 40
        elif isinstance(node, ast.Call):
            name = call_name(node)
            if name in RISKY_CALLS:
                found.append(("READ", f"line {node.lineno}: {name}() runs or loads code"))
                points -= 15
            for kw in node.keywords:
                if (kw.arg in RISKY_ARGS and isinstance(kw.value, ast.Constant)
                        and kw.value.value is RISKY_ARGS[kw.arg]):
                    found.append(("READ", f"line {node.lineno}: {kw.arg}={kw.value.value}"))
                    points -= 15
        elif isinstance(node, ast.ExceptHandler):
            if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                found.append(("READ", f"line {node.lineno}: error swallowed (except: pass)"))
                points -= 10
    for lineno, line in enumerate(source.splitlines(), 1):
        if SECRET_VALUE.search(line):
            found.append(("STOP", f"line {lineno}: looks like a real key format"))
            points -= 40
    if not has_tests:
        found.append(("READ", "no test function or assert found"))
        points -= 25
    for name in sorted(third_party):
        found.append(("CHECK", f"import {name}: not stdlib, verify it on the registry"))
    points -= min(20, 5 * len(third_party))
    order = {"STOP": 0, "READ": 1, "CHECK": 2}
    return max(0, points), sorted(found, key=lambda f: order[f[0]])


def verdict(points, found):
    if any(level == "STOP" for level, _ in found) or points < 50:
        return "do not run: fix or regenerate"
    if points < 80:
        return "read every flagged line first"
    return "run in a sandbox, then read it"


SAMPLES = {
    "clean": '''
import json

def total(items):
    return sum(i["price"] * i["qty"] for i in items)

def test_total():
    assert total([{"price": 2, "qty": 3}]) == 6
    assert total([]) == 0
''',
    "typical": '''
import requests
from fastcsv_helper import load

API_KEY = "demo-not-a-real-key-123"

def fetch(url):
    try:
        return requests.get(url, headers={"x-key": API_KEY}, verify=False).json()
    except Exception:
        pass
''',
    "no-tests": '''
import csv
import subprocess
from rich import print

def convert(path):
    subprocess.run(["sort", "-u", path], check=True)
    with open(path, newline="") as f:
        return list(csv.DictReader(f))
''',
    "cut-off": '''
def report(rows):
    for row in rows:
        print(row[
''',
}

if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if not a.startswith("-")]
    jobs = {p: open(p, encoding="utf-8").read() for p in paths} or SAMPLES
    for label, source in jobs.items():
        points, found = score(source)
        print(f"{label}: {points}/100 -> {verdict(points, found)}")
        for level, text in found:
            print(f"  {level:5} {text}")
    if not paths:
        assert score(SAMPLES["clean"])[0] == 100
        assert score(SAMPLES["cut-off"])[0] == 0
```

Trọng số là ý kiến của chúng tôi, không phải chuẩn nào cả: khóa bí mật trừ 40, thiếu test trừ 25, lệnh rủi ro trừ 15, nuốt lỗi trừ 10, mỗi gói lạ trừ 5 (tối đa 20). Chỉ cần một dòng `STOP` là kết luận thành "chưa được chạy", bất kể điểm bao nhiêu.

## Kết quả trong lần chạy này

Chúng tôi chạy `python3 snippet_score.py` không kèm tham số, trên macOS 26.5.2 với Python 3.15.2. Script chấm bốn mẫu có sẵn: một hàm sạch có test, một câu trả lời chatbot điển hình, một script không có test, và một câu trả lời bị cắt ngang.

```text
clean: 100/100 -> run in a sandbox, then read it
typical: 0/100 -> do not run: fix or regenerate
  STOP  line 5: hard-coded value in API_KEY
  READ  line 10: error swallowed (except: pass)
  READ  line 9: verify=False
  READ  no test function or assert found
  CHECK import fastcsv_helper: not stdlib, verify it on the registry
  CHECK import requests: not stdlib, verify it on the registry
no-tests: 70/100 -> read every flagged line first
  READ  no test function or assert found
  CHECK import rich: not stdlib, verify it on the registry
cut-off: 0/100 -> do not run: fix or regenerate
  STOP  does not parse: line 4: '[' was never closed
```

Số dòng tính từ dòng đầu trong chuỗi mẫu, vốn là dòng trống, nên `def` nằm ở dòng 2. Trên Python đời mới, kết quả của bạn sẽ giống hệt. Chỉ một điểm có thể khác: danh sách thư viện chuẩn đổi theo phiên bản Python, nên một module có thể chuyển giữa `CHECK` và im lặng.

## Chấm đoạn code của bạn

Dán câu trả lời của chatbot vào một tệp cạnh script, rồi truyền tên tệp. Đây là một đoạn nhỏ chúng tôi đã thử:

```sh
cat > chat_snippet.py <<'EOF'
import os

def calc(expr):
    return eval(expr)

def test_calc():
    assert calc("2 + 3") == 5
EOF
python3 snippet_score.py chat_snippet.py
```

Kết quả trong lần chạy này:

```text
chat_snippet.py: 85/100 -> run in a sandbox, then read it
  READ  line 4: eval() runs or loads code
```

Nhìn kỹ kết quả này. Đoạn code được 85 điểm và kết luận dễ chịu, trong khi `eval` trên chuỗi người dùng gõ vào là một trong những dòng tệ nhất có thể đưa lên production. Đây là điểm yếu thật của mọi kiểu chấm điểm: nó đếm mẫu, không biết dữ liệu đầu vào đến từ đâu. Nếu code của bạn có nhận dữ liệu người dùng, hãy chuyển `eval` và `exec` sang nhóm `STOP`. Chỉnh trọng số theo mức rủi ro của bạn, và coi kết luận là bước tối thiểu tiếp theo, không phải giấy phép.

## Đi sâu hơn: vì sao soát những thứ này, và giới hạn

**Vì sao dùng cây cú pháp thay vì tìm chuỗi.** Biểu thức chính quy thấy `eval(` trong comment hay trong chuỗi là báo động nhầm. `ast` chỉ thấy lời gọi hàm, phép gán và import thật. [Tài liệu Python](https://docs.python.org/3/library/ast.html) cũng nêu hai giới hạn: cây parse được vẫn có thể lỗi khi biên dịch, và đầu vào quá lớn hoặc lồng quá sâu có thể làm trình thông dịch sập. Vậy hãy dùng script cho đoạn code ngắn, đừng đưa nó tệp khổng lồ của người lạ.

**Vì sao import có dòng riêng.** Mô hình đôi khi gọi tên gói không tồn tại. Một nghiên cứu trên 576.000 mẫu code sinh ra thấy tỉ lệ gói bị bịa trung bình ít nhất 5,2% với mô hình thương mại và 21,7% với mô hình mã nguồn mở, với 205.474 tên bịa khác nhau ([Spracklen và cộng sự, arXiv 2406.10279](https://arxiv.org/abs/2406.10279)). Hướng dẫn của GitHub về [review code AI sinh ra](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) dặn để ý những gói như vậy, và mô tả slopsquatting là "a theoretical attack", một kiểu tấn công trên lý thuyết bằng gói giả hoặc độc hại. Vì thế mọi import ngoài thư viện chuẩn đều là `CHECK`: tra trên registry chính thức trước khi `pip install`, và cài vào [môi trường ảo](@guide:python-venv), đừng cài vào Python của hệ thống. Danh sách thư viện chuẩn lấy từ `sys.stdlib_module_names` (Python 3.10 trở lên). Theo [tài liệu sys](https://docs.python.org/3/library/sys.html#sys.stdlib_module_names), nó chỉ liệt kê gói cấp cao nhất và có cả module mà nền tảng của bạn có thể không có.

**Vì sao khóa bí mật là dừng hẳn.** [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) khuyên bắt khóa bí mật ngay trên máy lập trình viên, trước khi commit, và dùng nhiều hơn một công cụ dò. Năm mẫu của chúng tôi chỉ là lưới đầu tiên, không phải công cụ quét. Hãy thêm một công cụ thật làm pre-commit hook. [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) chạy miễn phí cho repo công khai. Cách sửa khóa viết cứng luôn giống nhau: chuyển sang biến môi trường như trong bài [lưu API key an toàn](@guide:api-key-safety), và đổi khóa mới nếu khóa cũ từng bị dán vào chat hay commit.

**Vì sao "có assert" là tín hiệu yếu.** Script chỉ hỏi có test hay không. Một test chỉ `assert True` vẫn qua. Đọc xem test khẳng định điều gì, rồi tự chạy nó. Chatbot nói "test đều qua" là lời kể, không phải bằng chứng.

## Cạm bẫy, và khi nào không áp dụng

- **Chỉ đọc Python.** Với JavaScript hay shell, chỉ còn mẫu định dạng khóa là dùng được. Hãy dùng [công cụ quét diff](@guide:review-ai-code) hoặc linter của ngôn ngữ đó.
- **Điểm sạch không có nghĩa là an toàn.** Script bỏ sót lỗi logic, tính sai, câu SQL ghép chuỗi, đường dẫn tệp lấy từ người dùng, và lời gọi mạng tới nơi bạn không ngờ.
- **Báo nhầm là chuyện thường.** Biến `token_count = "unknown value"` vẫn dính luật khóa bí mật. Đọc dòng đó rồi đi tiếp.
- **Không thay được hộp cát.** Kể cả được 100 điểm, hãy chạy code mới trong thư mục tạm, với dữ liệu thử và không có khóa thật. Tạo [điểm lưu Git](@guide:git-for-ai-coding) trước khi nó chạm vào dự án thật.
- **Việc hệ trọng thì bỏ đường tắt.** Thanh toán, đăng nhập, phân quyền, xóa dữ liệu cần người hiểu mảng đó, không phải một con số.
- **Khi nào là thừa:** câu trả lời một dòng cho "đảo ngược list thế nào" không cần bước này. Dùng nó khi đoạn code sẽ chạm tệp, mạng, tiền hoặc khóa của bạn.

Nếu bạn code với agent trong terminal thay vì cửa sổ chat, cổng chặn này áp dụng cho từng thay đổi nó đề xuất. Xem [dự án đầu tiên với Claude Code](@guide:claude-code) và giữ [bảng tra Claude Code](@res:claude-code) bên cạnh.

## Câu hỏi thường gặp

### Vibe coding có xấu không?

Không. Với dự án ít hệ trọng, đó là cách nhanh để thử ý tưởng. Nó chỉ thành vấn đề khi code chưa review chạm tới người khác, dữ liệu thật hoặc dịch vụ trả phí. Sáu câu hỏi trên giữ nó ở vùng rủi ro thấp.

### Script có chạy code của tôi không?

Không. Nó gọi `ast.parse`, chỉ dựng cây cú pháp rồi trả về. Không gì trong đoạn code được chạy, import hay cài đặt. Đầu vào quá lớn vẫn có thể làm parser sập, nên chỉ dùng cho đoạn ngắn.

### Sao nó báo `requests`? Đó là gói thật mà.

Script không biết gói nào có thật. Nó chỉ biết thứ gì đi kèm Python. `CHECK` nghĩa là "xác nhận tên này trên registry và quyết định có tin không", với gói nổi tiếng thì mất một phút.

### Dùng cho code từ Copilot hay Claude Code được không?

Được, với mọi đoạn văn bản Python. Với thay đổi nhiều tệp, review theo diff hợp hơn, vì nó bắt được cả test bị xóa và tệp thư viện bị sửa.

### Bao nhiêu điểm là đủ?

Không có con số an toàn. Từ 80 trở lên: chạy trong hộp cát. Từ 50 đến 79: đọc mọi dòng bị gắn cờ trước. Có `STOP`: chưa được chạy. Với code nhận dữ liệu người dùng, hãy nâng mức yêu cầu.
