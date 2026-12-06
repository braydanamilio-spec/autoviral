---
id: python-venv
title: Môi trường ảo Python để chạy script AI an toàn cho máy
description: Dùng môi trường ảo Python để chạy script AI mà không đụng Python hệ thống: cây quyết định, lệnh cụ thể và script kiểm tra chạy offline.
order: 230
category: workflows
tags: lập trình|người mới|môi trường ảo
tagkeys: coding|beginners
flow: Chọn cách>Tạo venv>Kích hoạt>Cài gói>Lưu danh sách
glance: Tạo=python3 -m venv .venv|Kiểm tra=sys.prefix != sys.base_prefix|Khi hỏng=xóa và tạo lại
anchors: môi trường ảo Python|python venv|externally managed environment|cài thư viện Python
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Người mới
value: Cây quyết định chọn venv, pipx hay không cần gì, kèm script chạy offline để chứng minh trình thông dịch nào được cách ly.
format: decision-tree
opening: mistake
date: 2027-02-23
publish_at: 2027-02-23T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Lỗi thường gặp là gõ `pip install` cho một script AI thẳng vào bản Python mà máy tính đang dùng. Cách sửa: **mỗi dự án một môi trường ảo riêng**. Trong thư mục dự án, tạo bằng `python3 -m venv .venv`, kích hoạt bằng `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`), rồi cài bằng `python -m pip install`. Nếu hỏng, xóa `.venv` và dựng lại.

Môi trường ảo là một thư mục có chỗ chứa gói thư viện của riêng nó. [Tài liệu venv của Python](https://docs.python.org/3/library/venv.html) nói rằng mặc định nó được cách ly khỏi các gói của bản Python gốc. Nhờ vậy, một dự án có thể dùng đúng phiên bản thư viện nó cần mà không đổi những gì dự án khác nhìn thấy.

Nó không phải hộp cát bảo mật. Script chạy bên trong vẫn đọc được tệp và dùng được mạng với quyền của bạn. Hãy [kiểm tra code AI viết](@guide:review-ai-code) trước khi chạy.

## Cây quyết định: bạn cần gì

Đi từ trên xuống và dừng ở câu trả lời "có" đầu tiên.

```text
1. Bạn đang cài một ứng dụng dòng lệnh để dùng ở mọi nơi (không phải thư viện)?
   có -> cân nhắc pipx
2. pip từ chối với thông báo "externally managed"?
   có -> tạo venv, đừng ép cài
3. Đây chỉ là thử nghiệm dùng một lần?
   có -> venv trong thư mục tạm, xong thì xóa
4. Script có import thứ gì ngoài thư viện chuẩn không?
   có -> mỗi dự án một venv
5. Chỉ dùng thư viện chuẩn?
   có -> venv là tùy chọn
```

| Tình huống của bạn | Nên chọn | Lý do |
| --- | --- | --- |
| Script gọi dịch vụ AI qua một thư viện | venv trong dự án | Phiên bản đi theo dự án |
| Hai dự án cần hai phiên bản của cùng thư viện | Hai venv | Một môi trường giữ một phiên bản |
| Công cụ hoàn chỉnh, ví dụ trình định dạng code | pipx | Nó tạo môi trường riêng cho từng ứng dụng |
| Script ngắn chỉ dùng thư viện chuẩn | Không cần, hoặc venv | Không có gì phải cài |

[pipx](https://pipx.pypa.io/stable/) dành cho ứng dụng bạn chạy như một lệnh. Nó không thay thế môi trường của dự án, nơi code của bạn import thư viện.

## Tạo và kích hoạt môi trường

macOS và Linux:

```bash
cd du-an-ai
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd du-an-ai
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

Với Command Prompt cũ, chạy `.venv\Scripts\activate.bat`. Với shell fish, dùng `source .venv/bin/activate.fish`. `requests` chỉ là gói ví dụ, và việc cài cần có mạng.

Nếu PowerShell không cho chạy script kích hoạt, tài liệu Python lưu ý rằng bạn có thể cần cho phép nó cho tài khoản của mình:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Lệnh này thay đổi một thiết lập bảo mật của Windows cho tài khoản bạn. Trên máy công ty, hãy hỏi người quản trị trước, hoặc bỏ qua bước kích hoạt như phần dưới.

Làm xong thì gõ `deactivate`. Lần sau bạn chỉ cần kích hoạt lại, không phải tạo lại hay cài lại.

Nên tập viết `python -m pip` thay vì `pip` trơn. Gói sẽ được cài vào đúng trình thông dịch mà `python` đang trỏ tới, nên bạn chỉ phải kiểm tra một thứ.

## Không kích hoạt vẫn chạy được

Kích hoạt chỉ là tiện lợi cho cửa sổ dòng lệnh. Theo tài liệu, bạn có thể gọi trình thông dịch của môi trường bằng đường dẫn:

```bash
.venv/bin/python script_cua_toi.py
```

Trên Windows, đường dẫn là `.venv\Scripts\python.exe`. Cách này hợp với tác vụ hẹn giờ và tác vụ trong trình soạn thảo, nơi không ai gõ `activate`. Trong trình soạn thảo, hãy chọn trình thông dịch nằm trong `.venv` để nút Run dùng cùng một Python với cửa sổ lệnh.

## Kiểm tra bạn đang dùng Python nào

Phần lớn lỗi "không tìm thấy module" xảy ra vì bạn cài gói bằng một trình thông dịch nhưng lại chạy script bằng trình khác. Tài liệu đưa ra một cách kiểm tra: bên trong môi trường ảo, `sys.prefix` khác `sys.base_prefix`.

Chương trình dưới đây chỉ dùng thư viện chuẩn và chạy không cần mạng. Nó cho biết trình thông dịch hiện tại có nằm trong venv không, dựng một venv tạm không kèm pip, hỏi trình thông dịch trong đó cùng câu hỏi, rồi xóa đi. Lưu thành `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Chạy `python3 venv_check.py`. Nếu chạy bằng Python thường, chưa kích hoạt môi trường nào, bạn sẽ thấy:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

Dòng đầu sẽ là `True` nếu bạn chạy nó bên trong một môi trường ảo. Dòng thứ ba cho thấy môi trường mới không nhìn thấy các gói cài toàn hệ thống.

## Lưu danh sách gói và dựng lại

Môi trường ảo là thứ dùng xong có thể bỏ. Tài liệu khuyên không di chuyển, không sao chép, và không đưa nó vào Git. Thứ cần giữ là danh sách gói.

```bash
python -m pip freeze > requirements.txt
# sau này, hoặc trên máy khác, bên trong một venv mới
python -m pip install -r requirements.txt
```

[Tài liệu pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) cho biết kết quả là danh sách gói đã cài theo định dạng requirements. Tài liệu cũng nói đây không phải lockfile hay kết quả của bộ giải phụ thuộc. Danh sách tạo trên hệ điều hành này có thể phải chỉnh khi mang sang hệ khác.

Từ Python 3.13, `venv` tự ghi một tệp `.gitignore` cho Git bên trong môi trường. Với bản cũ hơn, hãy thêm `.venv/` vào tệp bỏ qua của dự án. Xem thêm [Git khi code với AI](@guide:git-for-ai-coding) để tạo điểm lưu.

Script AI thường cần API key. Đừng ghi key vào code hay `requirements.txt`, cũng đừng cất trong `.venv`. Hãy làm theo bài [lưu API key an toàn](@guide:api-key-safety).

## Khi pip báo hệ thống được quản lý từ bên ngoài

Một số hệ điều hành đánh dấu bản Python của họ để pip không cài vào đó nếu bạn không ở trong môi trường ảo. [Đặc tả đóng gói](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) giải thích rằng một công cụ khác, thường là trình quản lý gói của hệ thống, đang quản lý các gói ấy.

Đừng vội dùng `--break-system-packages`. Đặc tả coi đây là tùy chọn ghi đè có rủi ro, và cảnh báo rằng trộn nhiều công cụ trong trường hợp xấu nhất có thể làm hỏng hệ điều hành. Hãy tạo venv. Với ứng dụng dòng lệnh, dùng pipx.

Cũng đừng dùng `sudo pip install` để vượt qua lỗi quyền. Lệnh đó đặt tệp vào chỗ hệ thống đang tự quản lý.

## Sửa các lỗi thường gặp

| Triệu chứng | Nguyên nhân có thể | Cách làm |
| --- | --- | --- |
| Cài rồi vẫn `ModuleNotFoundError` | Cài vào trình thông dịch khác | Chạy script kiểm tra, cài lại bằng `python -m pip` |
| Đổi tên thư mục xong môi trường hỏng | Môi trường ảo không di chuyển được | Xóa `.venv`, tạo lại, cài từ danh sách |
| Nâng cấp Python xong không chạy | Môi trường vẫn trỏ tới bản Python gốc cũ | Tạo lại |
| Không có lệnh `python` trên macOS, Linux | Lệnh là `python3` | Tạo bằng `python3`; kích hoạt xong thì có `python` |
| Cài lỗi khi đang build gói | Phiên bản Python hoặc thiếu công cụ build | Đọc dòng lỗi đầu tiên và yêu cầu của gói |

Khi nhờ công cụ AI hỗ trợ, hãy gửi đúng thông báo lỗi và kết quả `python --version`. Nhớ xóa key và đường dẫn cá nhân trước.

## Trước khi chạy script người khác đưa

Dù script đến từ đồng nghiệp, bài hướng dẫn hay trợ lý AI, hãy xử lý theo thứ tự sau.

Thứ nhất, đọc các dòng import ở đầu tệp. Thứ gì không thuộc thư viện chuẩn thì phải cài, nên bước này cho biết bạn có cần môi trường ảo không. Tên gói để cài có thể khác tên dùng khi import. Hãy lấy tên cài từ tài liệu của chính thư viện, đừng đoán.

Thứ hai, xem kỹ từng tên gói trước khi cài. Một tên gõ sai hoặc bịa ra có thể không tồn tại, hoặc thuộc về người bạn không định tin. Môi trường ảo không bảo vệ bạn khỏi một gói xấu.

Thứ ba, tạo môi trường, chỉ cài những gì script cần, và chạy trên bản sao dữ liệu. Nếu chạy được, lưu danh sách gói cạnh code, kèm ghi chú ngắn về phiên bản Python đã dùng. Người sau, kể cả bạn sáu tháng nữa, sẽ không phải đoán.

## Những điều cần nhớ

- Mỗi dự án một thư mục `.venv`, tạo trước lần cài đầu tiên.
- Cài bằng `python -m pip` để biết gói vào trình thông dịch nào.
- Giữ `requirements.txt`; coi `.venv` là thứ bỏ được.
- Môi trường ảo tách gói thư viện, không tách quyền truy cập.
- Đừng ép cài vào Python do hệ thống quản lý.

## Đi sâu hơn

**Việc cách ly dựa vào đâu.** Môi trường có tệp `pyvenv.cfg`. Mục `include-system-site-packages` là `false`, trừ khi bạn tạo với `--system-site-packages`.

**Có pip mới ngay từ đầu.** `python3 -m venv --upgrade-deps .venv` nâng cấp pip ngay khi tạo môi trường. Lệnh này cần mạng.

**Bước tiếp theo.** Nếu script gọi mô hình trên máy chủ, hãy thêm [thử lại có giãn cách khi gặp lỗi 429](@guide:rate-limit-429). Nếu muốn chạy mô hình ngay trên máy, xem [chạy AI offline](@guide:local-llm). Với script xử lý dữ liệu, thử [làm sạch tệp CSV](@guide:clean-csv). Nếu có trợ lý viết code cùng, hãy bắt đầu với [Claude Code cho người mới](@guide:claude-code).

## Câu hỏi thường gặp

### Có cần tạo môi trường ảo mới cho từng script không?

Không. Mỗi dự án một cái là đủ. Nhiều script dùng chung thư viện có thể dùng chung một môi trường.

### Xóa thư mục .venv được không?

Được, nếu bạn không để tệp của mình trong đó. Hãy đặt code ngoài `.venv`, giữ danh sách gói, rồi tạo lại lúc nào cũng được.

### venv có cài một phiên bản Python khác không?

Không. Nó dựng trên một bản Python bạn đã có. Muốn phiên bản khác, hãy cài trình thông dịch đó trước rồi dùng nó để tạo môi trường.

### Môi trường ảo có làm script lạ trở nên an toàn không?

Không. Nó chỉ tách gói thư viện. Script và mọi gói bạn cài vẫn chạy với quyền của tài khoản bạn.
