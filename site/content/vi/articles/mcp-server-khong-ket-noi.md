---
id: mcp-config-errors
title: MCP server không kết nối: sửa lỗi cấu hình JSON
description: MCP server không kết nối? Kiểm tra đúng tệp cấu hình, các trường JSON và log, rồi chạy script Python chuẩn để tìm lỗi trong tệp của bạn.
order: 206
category: agents-tools
tags: MCP|sửa lỗi|Claude Code
tagkeys: mcp|ai-agent
flow: Xem trạng thái>Tìm đúng tệp>Soát JSON>Chạy thử lệnh>Đọc log
glance: Kiểm tra đầu tiên=claude mcp list|Bẫy quen thuộc=có url thiếu type|Sửa xong=khởi động lại ứng dụng
anchors: MCP server không kết nối|MCP failed to connect|cấu hình MCP JSON|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Trung cấp
value: Một script Python chỉ dùng thư viện chuẩn để soát tệp cấu hình MCP, không in giá trị bí mật, kèm mẫu lỗi chạy được và bảng tra triệu chứng.
format: troubleshooting
opening: mistake
date: 2027-01-20
publish_at: 2027-01-20T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Khi MCP server không kết nối, lỗi thường nằm ở một trong bốn chỗ: **sửa nhầm tệp cấu hình, JSON hỏng hoặc sai trường, lệnh khởi chạy bị lỗi, hoặc chưa khởi động lại ứng dụng**. Hãy kiểm tra theo đúng thứ tự đó. Với Claude Code, bắt đầu bằng `claude mcp list`. Với Claude Desktop, mở tệp qua Settings, Developer, Edit Config rồi đọc log.

Bài này chỉ nói về sửa lỗi. Nếu chưa rõ khái niệm, đọc [MCP là gì](@guide:mcp). Nếu muốn tự dựng server từ đầu, xem [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial).

## Tra theo triệu chứng trước

| Bạn thấy gì | Nguyên nhân dễ gặp | Việc làm đầu tiên |
| --- | --- | --- |
| Claude Code báo không có MCP server nào | Sai thư mục, phạm vi hoặc tệp | Đối chiếu bảng tệp bên dưới |
| `Failed to connect` | Lệnh chạy lỗi hoặc URL không trả lời | `claude mcp get <name>`, rồi tự chạy lệnh |
| `Pending approval` | Server của dự án chưa được duyệt | Chạy `claude` và bấm duyệt |
| `has a "url" but no "type"` | Server từ xa thiếu kiểu | Thêm `"type": "http"` (hoặc `sse`, `ws`) |
| Quá thời gian chờ khi khởi động | Lần chạy đầu chậm, ví dụ đang tải gói | Thử lại, hoặc tăng `MCP_TIMEOUT` |
| Đã kết nối nhưng không có công cụ | Thường do thiếu biến môi trường | Đọc tài liệu của server, điền `env` |
| Claude Desktop không hiện server | Sai cú pháp, sai đường dẫn, chưa thoát hẳn | Soát cú pháp, thoát hoàn toàn, đọc log |

Các dòng về Claude Code dựa theo [mục xử lý sự cố chính thức](https://code.claude.com/docs/en/mcp-quickstart). Tên trạng thái và thông báo có thể đổi theo phiên bản. Nếu máy bạn hiện khác, hãy cập nhật trước.

## Bạn có đang sửa đúng tệp không?

| Ứng dụng và phạm vi | Tệp |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (mặc định) | `~/.claude.json`, trong mục của dự án |
| Claude Code, project | `.mcp.json` ở thư mục gốc dự án |
| Claude Code, user | `~/.claude.json`, khóa `mcpServers` ở cấp cao nhất |

Claude Desktop và Claude Code không dùng chung các tệp này. Tài liệu Claude Code còn nêu những đường dẫn nó **không** đọc, như `~/.claude/mcp.json` và `~/.claude/.mcp.json`. Server ở phạm vi local gắn với dự án nơi bạn thêm nó, nên khi mở thư mục khác, bạn sẽ thấy nó như đã biến mất. Hãy thêm lại tại đó, hoặc dùng `--scope user`.

Chưa quen công cụ này? Xem [buổi đầu với Claude Code](@guide:claude-code). Lưu ý là [CLAUDE.md](@guide:claude-md-project-setup) chứa chỉ dẫn cho trợ lý, không phải nơi khai báo server.

## Một tệp đúng trông thế nào

Tệp `.mcp.json` sau lấy từ hướng dẫn nhanh chính thức, gồm một server từ xa và một server chạy trên máy:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Server từ xa cần `type` và `url`. Server cục bộ (stdio) cần `command`, thường kèm `args`, và có thể có `env`. Claude Code coi mục không có `type` là stdio, nên một mục chỉ có `url` sẽ lỗi. Hướng dẫn chính thức cho Claude Desktop minh họa server cục bộ với `command` và `args`. Vì vậy, đừng cho rằng một mục server từ xa chép từ Claude Code sang sẽ chạy được ở đó.

Những lỗi nên soát:

- Thừa dấu phẩy sau phần tử cuối, hoặc viết chú thích. JSON chuẩn không cho phép cả hai.
- Đường dẫn Windows dùng một dấu gạch chéo ngược. Trong JSON phải viết `C:\\Users\\ten\\data`.
- Nhét cả dòng lệnh vào `command`. Chỉ để tên chương trình ở đó, mỗi đối số là một phần tử của `args`.
- Dùng đường dẫn tương đối như `./data`. [Tài liệu gỡ lỗi](https://modelcontextprotocol.io/docs/tools/debugging) lưu ý thư mục làm việc có thể không xác định, nên hãy dùng đường dẫn tuyệt đối.
- Một khóa xuất hiện hai lần. Trình đọc JSON của Python chỉ giữ khóa sau cùng mà không báo gì, và trình đọc khác cũng có thể lặng lẽ làm vậy.

Không muốn gõ tay? [Trình tạo cấu hình MCP](/vi/apps/mcp-config-generator/) sinh sẵn khối cấu hình cho ứng dụng bạn chọn.

## Chạy script chẩn đoán

Lưu đoạn sau thành `mcp_check.py`. Script chỉ dùng thư viện chuẩn, chạy ngay trên máy bạn, không mở kết nối mạng và không khởi động server nào. Nó chỉ báo tên trường, tên server và số dòng, không in giá trị. Thông báo viết bằng tiếng Anh để dễ tìm kiếm.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Trước hết chạy `python3 mcp_check.py` không kèm tham số. Script sẽ tự thử trên một mẫu cố ý viết sai nằm sẵn bên trong, và phải kết thúc bằng `self-test passed`. Kết quả của lần chạy đó:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Tức là hai lỗi và ba cảnh báo, từ ba mục viết sai. Sau đó soát tệp của bạn:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Mã thoát là 1 khi có dòng `ERROR`. Dòng `WARN` chỉ là gợi ý và có thể báo nhầm. Cách đọc các thông báo:

| Thông báo chứa | Cách sửa |
| --- | --- |
| `json: line` | Mở đúng dòng và cột, tìm dấu phẩy thừa hoặc thiếu ngoặc |
| `duplicate key` | Gộp hai khóa trùng tên làm một |
| `has 'url'` | Thêm đúng `type` cho server từ xa |
| `'args' must be` | Đổi `args` thành danh sách chuỗi |
| `not an absolute path` | Viết đường dẫn đầy đủ |
| `is not set` | Đặt biến môi trường trước khi mở Claude Code |

Kết quả sạch nghĩa là cấu trúc có vẻ đúng, **chưa** phải là server chạy được. Script không đọc các mục theo dự án lồng bên trong `~/.claude.json`. Với những mục đó, dùng `claude mcp get <name>`.

Đừng dán cả tệp cấu hình vào khung chat hay trang báo lỗi công khai để nhờ giúp, vì trong đó có thể có token. Chỉ cần gửi các dòng mà script in ra.

## Tự chạy thử lệnh khởi động

Chép `command` và `args` ra terminal rồi chạy. [Hướng dẫn kết nối server cục bộ](https://modelcontextprotocol.io/docs/develop/connect-local-servers) cũng khuyên làm vậy. Chương trình khởi động rồi đứng chờ đầu vào là dấu hiệu tốt. Nếu báo lỗi, thông báo thường chỉ ra thứ còn thiếu, ví dụ Node.js. Chỉ chạy gói bạn tin tưởng, vì nó có quyền như tài khoản của bạn.

Nếu terminal chạy được mà ứng dụng thì không, hãy so sánh môi trường:

- Server stdio chỉ kế thừa một phần biến môi trường. Biến nào server cần thì khai trong `env`.
- Ứng dụng có thể không tìm thấy chương trình. Chạy `which npx` (macOS, Linux) rồi ghi đường dẫn đầy đủ vào `command`.
- Xem lệnh mà `claude mcp get <name>` hiện ra có đúng ý bạn không. Khi thêm bằng dòng lệnh, `--` phải ngăn giữa tùy chọn của Claude và lệnh của server.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` và `YOUR_KEY` chỉ là giá trị mẫu, hãy thay bằng thông tin của bạn. Với server từ xa, `curl -I` kèm URL cho biết nó có trả lời không. Mã `401` hoặc `403` nghĩa là cần xác thực. Mã `404` hoặc `405` vẫn có thể có nghĩa là server đang chạy, vì nhiều điểm cuối chỉ nhận POST. Trong PowerShell, dùng `curl.exe`.

## Áp dụng thay đổi và đọc log

Claude Code đọc `.mcp.json` lúc bắt đầu phiên, nên hãy thoát rồi mở lại. Nếu trước đó bạn đã từ chối server của dự án, chạy `claude mcp reset-project-choices`. Với Claude Desktop, phải thoát hẳn ứng dụng; đóng cửa sổ là chưa đủ.

Nếu lần khởi động đầu trong Claude Code quá chậm, tăng giới hạn chờ (đơn vị mili giây):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop ghi log MCP ở đây:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

Tệp `mcp.log` ghi sự kiện và lỗi kết nối. Tệp `mcp-server-TÊN.log` chứa stderr của server đó, không chỉ có lỗi. Log có thể chứa dữ liệu riêng tư, hãy đọc lại trước khi chia sẻ.

## Đi sâu hơn

**stdout dành riêng cho giao thức.** Server stdio không được ghi log ra stdout. Chỉ một lệnh `print()` lạc vào cũng đủ làm hỏng các thông điệp. Hãy ghi log ra stderr.

**Thử mà không cần ứng dụng.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) kết nối thẳng tới server:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Lúc chúng tôi kiểm tra, công cụ này yêu cầu Node.js 22.23.4+, 24.22.1+ hoặc 26.12.1+. Nếu Inspector kết nối được còn ứng dụng thì không, hãy xem lại cấu hình, môi trường và log của ứng dụng. Nếu cả hai đều hỏng, lỗi nhiều khả năng ở server. Tài liệu cũng cảnh báo Inspector có thể lưu giá trị bí mật trong `env`, nên đọc phần đó trước.

**Biến trong `.mcp.json`.** Claude Code thay `${VAR}` và `${VAR:-default}` trong `command`, `args`, `env`, `url` và `headers`. Nhờ vậy cả nhóm commit được tệp cấu hình mà không commit token. Biến chưa đặt và không có giá trị mặc định sẽ giữ nguyên dạng chữ và kèm cảnh báo. Xem [tài liệu tham khảo MCP](https://code.claude.com/docs/en/mcp).

**Kết nối được chưa chắc đã an toàn.** Kết quả công cụ trả về là văn bản mà mô hình sẽ đọc. Hãy xem rủi ro [prompt injection](@guide:prompt-injection) và thói quen [dùng AI an toàn](@guide:safety) trước khi cho [AI agent](@guide:agents) quyền ghi.

## Câu hỏi thường gặp

### Vì sao server chạy trong Claude Desktop mà không có trong Claude Code?

Hai ứng dụng đọc hai tệp khác nhau. Bạn phải thêm server vào Claude Code nữa. Trên macOS hoặc WSL, lệnh `claude mcp add-from-claude-desktop` có thể nhập các mục sẵn có.

### Vì sao sửa tệp mà không thấy gì đổi?

Kiểm tra lại đường dẫn, rồi khởi động lại ứng dụng. Với Claude Code, chạy `claude mcp list` và tìm cảnh báo phân tích cú pháp. Mục viết sai bị bỏ qua trong khi các mục khác vẫn nạp.

### Script báo sạch thì server chắc chắn kết nối được không?

Không. Script chỉ đọc văn bản. Lỗi thông tin đăng nhập, gói cài, mạng hay giao thức cần thử lệnh, đọc log hoặc dùng Inspector.

### Nên để API key ở đâu?

Với tệp chỉ mình bạn đọc, đặt trong `env`. Với Claude Code, nhất là `.mcp.json` dùng chung, hãy dùng tham chiếu `${VAR}`. Không commit API key thật. Nếu lỡ chia sẻ, hãy thu hồi key đó ngay.
