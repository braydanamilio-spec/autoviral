---
id: api-key-safety
title: Cách lưu API key an toàn và xử lý khi bị lộ
description: Lưu API key an toàn: biến môi trường, tệp .env, kiểm tra Git, xoay vòng key và xử lý khi lộ, kèm script Python chuẩn để quét dự án của bạn.
order: 211
category: workflows
tags: API key|bảo mật|Git
tagkeys: api-keys|ai-security
flow: Bỏ key khỏi mã>Chặn .env>Quét tệp và lịch sử>Giới hạn quyền>Xoay hoặc thu hồi
glance: Key bị lộ=thu hồi trước|.gitignore=chỉ tệp chưa theo dõi|Chia sẻ=tên, không giá trị
anchors: lưu API key an toàn|lộ API key|tệp .env git|xoay API key
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Người mới
value: Script quét chỉ dùng thư viện chuẩn, không in giá trị khớp, chuỗi lệnh Git đã chạy thử cho .env bị theo dõi và quy trình xử lý lộ key.
format: incident-runbook
opening: situation
date: 2027-01-28
publish_at: 2027-01-28T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Bạn sắp đẩy dự án lên thì thấy một API key nằm ngay trong mã. Muốn lưu API key an toàn, bạn **để key ngoài mã nguồn, đọc nó từ biến môi trường hoặc trình quản lý bí mật, không bao giờ commit tệp chứa key, và cấp cho mỗi key ít quyền nhất có thể**. Nếu key đã lọt vào commit, tin nhắn hay ảnh chụp màn hình, hãy thu hồi nó trước. Dọn dẹp là việc sau.

API key giống như mật khẩu dành cho chương trình. Ai có được nó đều có thể nhân danh bạn mà làm mọi việc trong phạm vi quyền của key. Hậu quả có thể là hóa đơn tăng vọt hoặc dữ liệu bị truy cập trái phép.

## Chọn chỗ để key

| Chỗ để | Hợp với | Điểm yếu chính |
| --- | --- | --- |
| Viết thẳng trong mã | Không nên dùng | Đi theo mọi bản sao và commit |
| Biến môi trường | Script trên máy, dịch vụ đơn giản | Tiến trình và tiến trình con đều thấy |
| Tệp `.env` đã được Git bỏ qua | Máy của một lập trình viên | Là tệp chữ thường trên đĩa |
| Trình quản lý bí mật | Nhóm và môi trường thật | Cài đặt phức tạp hơn, cần phân quyền |

Biến môi trường tốt hơn viết cứng trong mã, nhưng không phải két sắt. [Tài liệu của OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) cảnh báo biến có thể lộ qua danh sách tiến trình, tiến trình con, log và tệp kết xuất khi chương trình sập. Với hệ thống thật, nên dùng trình quản lý bí mật chuyên dụng.

## Dùng biến môi trường

Trong bash hoặc zsh, đoạn sau đọc key mà không hiện lên màn hình và không ghi giá trị vào lịch sử lệnh:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Dán key vào sau khi chạy dòng đầu rồi nhấn Enter. Biến này tồn tại trong suốt phiên shell đó. Trong PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` làm việc tương tự, nhưng lịch sử lệnh có thể giữ lại dòng này.

Trong Python, đọc biến và dừng sớm nếu thiếu:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python chụp lại `os.environ` lúc trình thông dịch khởi động, theo [tài liệu module os](https://docs.python.org/3/library/os.html). Biến bạn đặt sau đó ở cửa sổ khác sẽ không xuất hiện trong chương trình đang chạy.

Đừng in key ra để kiểm tra. Chỉ in ra là nó có tồn tại hay không.

## Dùng tệp .env mà không commit nó

Tệp `.env` là danh sách các dòng `TÊN=giá trị`. Thư viện chuẩn của Python không tự nạp tệp này. Trong shell kiểu POSIX, bạn nạp một tệp đơn giản như sau:

```bash
set -a
. ./.env
set +a
```

Shell chạy tệp đó như mã lệnh, nên chỉ nạp tệp do bạn viết hoặc đã đọc kỹ. Giá trị có dấu cách hay ký tự đặc biệt phải đặt trong dấu nháy.

Sau đó hãy bảo vệ tệp trước commit đầu tiên:

```text
# .gitignore
.env
.env.*
!.env.example
```

Hãy commit một tệp `.env.example` chỉ có tên biến và giá trị giả, ví dụ `DEMO_API_KEY=YOUR_KEY_HERE`. Nhờ đó đồng đội biết cần khai báo những biến nào, mà không có bí mật nào bị lộ theo.

### Cái bẫy: tệp Git đã theo dõi

[Tài liệu gitignore](https://git-scm.com/docs/gitignore) nêu rõ tệp đã được theo dõi thì không bị ảnh hưởng. Thêm `.env` vào `.gitignore` sau đó không thay đổi gì. Kiểm tra và sửa như sau:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Chúng tôi đã chạy chuỗi này trong một kho thử với key giả. Lần kiểm tra đầu không in gì vì tệp đang được theo dõi. Sau `git rm --cached`, lần thứ hai in ra luật khớp. Lệnh log vẫn hiện commit cũ. **Ngừng theo dõi tệp không xóa nó khỏi lịch sử.** Hãy commit thay đổi này, và coi mọi key trong lịch sử là đã lộ nếu kho từng được chia sẻ. Báo trước cho đồng đội: khi họ kéo commit đó về, Git có thể xóa luôn tệp `.env` trên máy họ, nên họ cần sao lưu.

## Quét tệp trước khi đẩy

Script dưới đây chỉ dùng thư viện chuẩn. Nó tìm các dạng key phổ biến và báo tệp, dòng, loại. Nó không bao giờ in đoạn chữ khớp được. Chú thích trong mã viết bằng tiếng Anh. Lưu thành `keyscan.py` ở ngoài thư mục dự án.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Chạy không kèm tham số để tự kiểm tra trên tệp tạm với một key giả rõ ràng:

```bash
python3 keyscan.py
```

Đây là kết quả chúng tôi chạy:

```text
app.py:2: prefixed key
self-test passed
```

Sau đó quét một dự án:

```bash
python3 keyscan.py duong/dan/du-an
```

Mã thoát 1 nghĩa là có dòng cần xem lại. Hãy chuẩn bị cho cả báo nhầm lẫn bỏ sót. Script chỉ biết vài dạng key, bỏ qua tệp lớn và cố ý không đọc các tệp `.env` thật. Nó đọc thư mục đang làm việc, không đọc lịch sử Git. Nếu đặt script trong thư mục được quét, nó sẽ báo chính key giả dùng để thử.

Muốn tìm một chuỗi trong lịch sử, Git có tùy chọn `-S`. Nó tìm các commit làm thay đổi số lần chuỗi đó xuất hiện:

```bash
git log --all --oneline -S"sk-FAKE"
```

Chỉ tìm bằng một đoạn đầu ngắn, không có gì bí mật. Gõ nguyên key thật vào lệnh sẽ lưu nó vào lịch sử shell.

## Nếu key đã lộ, làm đúng thứ tự này

- **Thu hồi hoặc xoay vòng key** trong trang quản trị của nhà cung cấp. [Hướng dẫn của GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) đặt bước này trước việc dọn lịch sử.
- **Tạo key mới** chỉ với quyền cần thiết, rồi cập nhật những nơi đang dùng.
- **Kiểm tra mức sử dụng và log** xem có yêu cầu nào bạn không gửi. Nếu có, liên hệ nhà cung cấp.
- **Xóa bí mật** khỏi tệp hiện tại, log, phiếu công việc và tin nhắn.
- **Cân nhắc việc sửa lịch sử.** Việc này gây xáo trộn và không bắt buộc khi key cũ đã bị vô hiệu.
- **Thêm rào chắn** để không lộ lại theo cùng một đường.

Để viết lại lịch sử, GitHub hướng dẫn dùng công cụ riêng `git-filter-repo`. Hãy đọc hết trang trước khi chạy. Mã commit sẽ đổi, và một bản clone cũ có thể đẩy dữ liệu trở lại. Bản sao còn có thể nằm lại trong fork, clone và các bản lưu cache. Vì vậy xóa tệp hay commit không bao giờ thay được việc thu hồi key.

## Lên kế hoạch thay key trước khi cần

Xoay key là chủ động thay key mới. Khi không có gì gấp, quy trình gồm: tạo key mới, triển khai, xác nhận các yêu cầu chạy tốt, rồi thu hồi key cũ. Nếu nghi đã lộ, hãy bỏ giai đoạn dùng song song và thu hồi ngay, kể cả khi có thứ ngừng chạy.

Với mỗi key, hãy ghi lại tên, dịch vụ đang dùng, người chịu trách nhiệm và nơi lưu. Không bao giờ ghi giá trị. Sau đó chọn ngày rà soát theo mức rủi ro. OWASP khuyên chọn tần suất xoay vòng theo quyền hạn và mức độ phơi nhiễm của key.

## Đi sâu hơn

**Thu hẹp thiệt hại.** Mỗi dự án và mỗi người dùng một key riêng. Đặt hạn mức chi tiêu nếu nhà cung cấp có, và xem hạn mức đó chặn yêu cầu hay chỉ gửi cảnh báo. [Khuyến nghị của OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) còn nêu ngày hết hạn và danh sách IP được phép.

**Không để key nằm phía người dùng.** Mọi thứ gửi tới trình duyệt hay ứng dụng di động đều có thể bị trích ra. Hãy đặt máy chủ của bạn ở giữa ứng dụng và nhà cung cấp.

**Để nền tảng canh giúp.** GitHub cho biết [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) quét toàn bộ lịch sử của kho công khai miễn phí. [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) có thể chặn lần đẩy chứa loại bí mật được hỗ trợ. Nó không nhận ra mọi bí mật, và lệnh chặn có thể bị bỏ qua.

**Cẩn thận với công cụ AI.** Trợ lý lập trình có thể đọc tệp trong dự án. Với [Claude Code](@guide:claude-code), một luật deny có thể chặn việc đọc `.env`; xem thêm [cấu hình CLAUDE.md](@guide:claude-md-project-setup) và [cheat sheet Claude Code](@res:claude-code). Luật đó giới hạn việc đọc của công cụ, không giới hạn mọi chương trình bạn cho nó chạy. Với MCP server, bài [lỗi cấu hình MCP](@guide:mcp-config-errors) chỉ cách chia sẻ cấu hình mà không lộ giá trị. Nội dung agent đọc vào có thể chứa chỉ dẫn độc hại, nên hãy đọc cả về [prompt injection](@guide:prompt-injection).

## Khi nào lời khuyên này không áp dụng

Bài này phù hợp với cá nhân và nhóm nhỏ. Tổ chức lớn hoặc chịu quy định chặt thường bắt buộc cách lưu bí mật, xoay vòng key và báo cáo sự cố. Hãy theo quy định đó và báo sớm cho bộ phận bảo mật khi lộ key. Script ở đây để học, không thay thế công cụ quét được bảo trì. Thói quen rộng hơn nằm ở bài [dùng AI an toàn](@guide:safety) và [checklist dùng AI an toàn](@res:safety).

## Câu hỏi thường gặp

### Để key trong kho riêng tư có an toàn không?

Không. Cộng tác viên, dịch vụ tích hợp và bản clone đều có một bản. Kho cũng có thể chuyển thành công khai về sau.

### Đã xóa commit ngay lập tức thì có cần thay key không?

Có. Bạn không thể biết ai đã kịp chép nó trong khoảng thời gian đó. Chỉ có thu hồi mới làm bản chép trở nên vô dụng.

### Mã hóa tệp .env là đủ chưa?

Nó giúp ích khi mất ổ đĩa hoặc khi chia sẻ thư mục. Chương trình vẫn cần giá trị gốc, và khóa giải mã cũng phải có chỗ cất an toàn.

### Gửi key cho đồng nghiệp qua chat được không?

Nên tránh. Cấp cho mỗi người một key riêng, hoặc chia sẻ qua trình quản lý bí mật có ghi lại lượt truy cập.

### Log nên ghi gì?

Tên biến và việc nó có mặt hay không. Không ghi giá trị, và cẩn thận khi ghi toàn bộ header của yêu cầu.
