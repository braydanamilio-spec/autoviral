---
id: mcp-server-tutorial
title: Cách tạo MCP server đơn giản cho người mới bắt đầu
description: MCP server là gì và tạo thế nào? Hướng dẫn người mới dựng một MCP server nhỏ, chỉ đọc, kết nối với trợ lý AI, kèm các lỗi thường gặp và lưu ý bảo mật.
date: 2026-12-11
publish_at: 2026-12-11T01:00
order: 106
category: agents-tools
tags: MCP|Agent|Lập trình
tagkeys: mcp|agents|coding
flow: Chọn một việc nhỏ>Viết tool chỉ đọc>Chạy bằng stdio>Đăng ký với ứng dụng>Thử và giới hạn quyền
glance: Bản chất=Chương trình nhỏ cung cấp tool cho AI|Bắt đầu với=Một tool chỉ đọc|Lỗi thường gặp=In ra stdout làm hỏng kết nối
anchors: MCP server là gì|MCP server|tạo MCP server|server MCP
sources: Model Context Protocol - Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code - Overview (MCP)|https://code.claude.com/docs/en/overview;;Anthropic - Prompt engineering overview|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
related: mcp, agents, safety, n8n-tutorial-beginners
level: Trung cấp
verified: 2026-12-02
value: Khung MCP server chỉ đọc ngắn gọn, an toàn trước path traversal, viết bằng Python và ghi log ra stderr, cùng khung quyết định công cụ nào an toàn để thêm tiếp theo.
format: mini-project
opening: quote-from-docs
---

Bạn có thể dựng một MCP server chạy được trong chưa đầy một giờ mà không để AI chạm vào thứ gì nguy hiểm không? Có, nếu tool đầu tiên chỉ đọc. Bài này hướng dẫn bạn dựng một **MCP server** nhỏ bằng Python với đúng một tool chỉ đọc, `list_tasks`, đọc một tệp văn bản, rồi nối nó vào một ứng dụng AI và xem trợ lý tự gọi nó. MCP (Model Context Protocol) là chuẩn mở để kết nối ứng dụng AI với công cụ và dữ liệu bên ngoài, và [phần tổng quan kiến trúc](https://modelcontextprotocol.io/docs/learn/architecture) chia nó thành ba vai: host, client và server. Nếu muốn nắm khái niệm trước, hãy đọc bài [MCP là gì](@guide:mcp).

## Bạn sẽ dựng gì

Một server có thể cung cấp ba loại khả năng: **tools** (hàm mô hình có thể gọi), **resources** (dữ liệu để đọc) và **prompts** (mẫu prompt dùng lại). Bạn sẽ làm một tool tên `list_tasks`, đọc một tệp văn bản ngắn chứa danh sách việc. Không có gì có thể xóa, gửi hay sửa. Ba bên tham gia:

```text
 [ Host: Claude Desktop / IDE ]
        |  chứa
 [ Client ] ---- một kết nối ---- [ Server: tasks_server.py của bạn ]
                                              |
                                        cong_viec.txt (chỉ đọc)
```

Điều kiện: Python 3.10 trở lên và SDK Python của MCP như hướng dẫn chính thức [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server). Tên trong SDK đổi giữa các bản, nên hãy làm theo hướng dẫn đó để có lệnh mới nhất. Mã dưới đây được chúng tôi chỉnh từ phần quickstart Python của hướng dẫn, chưa thử trên mọi phiên bản SDK.

Bài này dùng **stdio**: một tiến trình cục bộ do host khởi động, không mở cổng mạng và bạn không phải lo phần đăng nhập. Kiểu truyền còn lại là Streamable HTTP. Nó dành cho server từ xa và cần xác thực đàng hoàng (tài liệu khuyên dùng OAuth cho token), nên hãy để sau.

## Cột mốc 1: tạo tệp công việc

Tạo một thư mục và một tệp `cong_viec.txt` với ba bốn dòng, ví dụ "Gửi báo cáo tuần - thứ Ba" và "Đặt lịch khám răng - thứ Năm".

Kết quả mong đợi: lệnh `cat cong_viec.txt` in ra đúng các dòng bạn gõ. Ghi lại đường dẫn tuyệt đối của tệp.

## Cột mốc 2: viết server

Lưu đoạn sau thành `tasks_server.py`, thay đường dẫn giả bằng đường dẫn thật:

```python
# tasks_server.py - một tool chỉ đọc. Thay đường dẫn giả bên dưới.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # chỉ ghi ra stderr: không bao giờ print() trong server stdio
mcp = MCPServer("tasks")
TASKS_FILE = Path("/DUONG/DAN/TUYET/DOI/cong_viec.txt")   # đường dẫn giả

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """Liệt kê các việc trong tệp công việc của người dùng. Chỉ đọc. Dùng khi được hỏi việc gì đến hạn."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines phải nằm trong khoảng 1 đến 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Không đọc được tệp công việc.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "Danh sách công việc đang trống."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Vì sao viết như vậy? Đường dẫn được cố định trong mã, nên mô hình không thể lái nó sang tệp khác. Tham số bị giới hạn trong một khoảng, thông báo lỗi dễ hiểu, và docstring nói rõ khi nào nên dùng tool. Mô hình chọn tool dựa vào tên và mô tả, nên mô tả mơ hồ sẽ dẫn đến gọi sai. Server stdio trao đổi qua đầu vào và đầu ra chuẩn, vì vậy tuyệt đối không dùng `print()`. Hãy ghi log ra stderr, nếu không thông điệp giao thức có thể bị hỏng. Đây chính là lỗi làm nhiều người mới mất cả buổi: tài liệu chính thức nhắc rõ rằng ghi ra stdout làm hỏng thông điệp JSON-RPC.

Kết quả mong đợi: khi chạy tệp từ terminal, chương trình đứng yên chờ đầu vào và không báo lỗi. Dừng bằng Ctrl+C.

## Cột mốc 3 và 4: thử, rồi kết nối

### Cột mốc 3: thử mà không cần mô hình AI

Dự án MCP có công cụ Inspector dành cho nhà phát triển. Nó cho bạn xem danh sách tool và gọi thử mà không cần mô hình nào. Lệnh chạy hiện hành có trong hướng dẫn dựng server.

Kết quả mong đợi: bạn thấy một tool `list_tasks` cùng mô tả và tham số `max_lines`, và một lần gọi trả về các dòng công việc của bạn.

### Cột mốc 4: đăng ký vào host

Với host như Claude Desktop, tệp cấu hình dùng khóa `mcpServers` với lệnh và đối số (đường dẫn chỉ là ví dụ; vị trí tệp cấu hình khác nhau theo host, hãy xem tài liệu của nó):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/DUONG/DAN/TUYET/DOI/DU/AN", "run", "tasks_server.py"]
    }
  }
}
```

Hãy thoát hẳn rồi mở lại ứng dụng. Tài liệu lưu ý dùng đường dẫn tuyệt đối, và đôi khi cần ghi đường dẫn đầy đủ của lệnh trong `command`.

Kết quả mong đợi: host hiện một tool hoặc connector mới tên "tasks".

## Cột mốc 5: hỏi một câu cần đến tool

Hỏi: "Tuần này có việc gì đến hạn?" Host nên hiện hộp xin phép cho `list_tasks`. MCP được thiết kế như vậy: tool là hàm mô hình có thể gọi khi người dùng chấp thuận. Hãy bấm đồng ý.

Kết quả mong đợi: câu trả lời chứa chính các dòng công việc của bạn. Phía sau, mọi việc diễn ra thế này: client lấy danh sách tool, host đưa cho mô hình tên, mô tả và lược đồ, mô hình tạo lời gọi, host chuyển nó đến server của bạn và mô hình dùng kết quả trả về. Đầu ra của tool cũng chiếm [cửa sổ ngữ cảnh](@guide:context), nên chỉ trả về phần cần thiết.

## Nếu không chạy: nguyên nhân thường gặp nhất trước

| Triệu chứng | Nguyên nhân thường gặp nhất | Cách kiểm tra |
| --- | --- | --- |
| Tool không bao giờ xuất hiện | Chưa thoát hẳn ứng dụng, lệnh khởi động sai, hoặc server sập | Tự chạy lệnh trong terminal và đọc lỗi |
| Tool hiện nhưng không bao giờ được gọi | Mô tả mơ hồ | Viết rõ khi nào dùng, thêm ví dụ đầu vào |
| Lỗi giao thức lạ | Có chỗ in ra stdout | Tìm `print(`; chuyển sang ghi log ra stderr |
| Kết quả khó dùng | Đầu ra quá dài hoặc không có nhãn | Trả văn bản ngắn, có nhãn rõ |
| Hỏng sau khi cập nhật | MCP và SDK thay đổi | Đọc lại tài liệu đúng phiên bản bạn cài |
| Báo lỗi cú pháp cấu hình | JSON sai (thừa dấu phẩy, thiếu ngoặc) | Dán cấu hình vào một công cụ kiểm tra JSON |

## Đi sâu hơn: an toàn và khi nào nên đi xa hơn

Server là mã chạy thay mặt AI, nên hãy cẩn trọng như với bất kỳ chương trình nào có quyền vào tệp của bạn. Các bài [dùng AI an toàn](@guide:safety) và [AI agent là gì](@guide:agents) nói sâu hơn. Những điều cốt lõi: quyền tối thiểu (một thư mục, không phải cả ổ đĩa), chỉ đọc trước, giữ bước phê duyệt cho đến khi bạn tin, chỉ chạy server từ nguồn bạn biết rõ và sau khi đã đọc mã, và để bí mật trong biến môi trường.

Trước khi thêm tool thứ hai, hãy rà soát mối đe dọa theo các câu hỏi sau:

1. Có tool nào vừa đọc văn bản không đáng tin vừa ghi hoặc gửi dữ liệu đi không? Hãy tách chúng ra. Văn bản trong tệp hay email có thể chứa chỉ dẫn nhắm vào mô hình (prompt injection).
2. Mọi tham số đã được kiểm tra và giới hạn chưa? Nếu tool nhận tên tệp, hãy dùng `resolve()` rồi kiểm tra tệp nằm trong thư mục cho phép để chặn "../".
3. Đầu ra có thể chứa chỉ dẫn không? Hãy coi đầu ra của tool là dữ liệu.
4. Bước phê duyệt còn bật cho mọi thứ làm thay đổi trạng thái không?

| Nhu cầu | Lựa chọn tốt hơn |
| --- | --- |
| Một tệp hoặc script cục bộ cho riêng bạn | Một server stdio nhỏ như bài này |
| Tích hợp ứng dụng thông dụng | Server có sẵn mà bạn tin, sau khi đọc mã |
| Việc định kỳ theo quy tắc cố định | Một quy trình cố định, như trong bài [n8n cho người mới](@guide:n8n-tutorial-beginners) |

Bước tiếp theo: thêm tool thứ hai, đưa một tệp ra làm resource hoặc viết một mẫu prompt. [Tổng quan Claude Code](https://code.claude.com/docs/en/overview) liệt kê MCP trong các cách mở rộng nó, [trang chủ tài liệu MCP](https://modelcontextprotocol.io) dẫn tới phần còn lại, và [tổng quan prompt engineering của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) giúp viết mô tả tool rõ ràng. Muốn công cụ miễn phí để luyện tập, xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

**Khi nào lời khuyên này không áp dụng:** nếu bạn chỉ cần dùng server dựng sẵn, bạn không phải tự viết. Còn server stdio trên laptop chỉ là môi trường học; server dùng chung chạy qua mạng cần xác thực, ghi log và rà soát bảo mật vượt xa danh sách này, và mã trong bài chưa sẵn sàng cho môi trường thực tế.

Trước khi trao cho trợ lý bất kỳ quyền mới nào, hãy đọc [checklist AI agent](@res:agents) để quyết định agent được làm gì, việc nào cần phê duyệt và việc nào phải cấm.

## Những điều cần nhớ

- MCP server là chương trình nhỏ cung cấp tools, resources hoặc prompts cho ứng dụng AI thông qua một client.
- Bắt đầu bằng một tool chỉ đọc và kết nối stdio cục bộ.
- Tên và mô tả tool rõ ràng giúp mô hình dùng đúng.
- Thử bằng công cụ dành cho nhà phát triển trước khi nối trợ lý, và làm theo hướng dẫn chính thức để có mã hiện hành.
- Dùng quyền tối thiểu, giữ bước phê duyệt và coi mọi đầu vào là không đáng tin.

## Câu hỏi thường gặp

### MCP server là gì?

MCP server là chương trình nhỏ cung cấp các khả năng như tool, resource và prompt cho ứng dụng AI qua giao thức MCP. Ứng dụng AI hỏi server nó cung cấp gì, rồi mô hình có thể gọi các khả năng đó khi cần.

### Tôi có cần biết lập trình để tạo MCP server không?

Có, tự viết server thì cần biết lập trình. Còn dùng server dựng sẵn thì có khi chỉ cần cấu hình trong phần cài đặt của ứng dụng. Dù chọn cách nào, hãy đọc trước xem server được truy cập những gì.

### MCP server cục bộ khác từ xa thế nào?

Server cục bộ chạy trên máy bạn, thường qua stdio. Server từ xa chạy trên mạng và được truy cập qua Streamable HTTP, thường kèm xác thực. Không loại nào tự động an toàn hơn, hãy đánh giá theo người vận hành và thứ nó chạm tới.

### Vì sao MCP server của tôi hỏng khi tôi in ra màn hình?

Nếu server dùng stdio, lệnh in ra stdout, như print trong Python, làm hỏng thông điệp JSON-RPC giữa ứng dụng và server. Hãy dùng logging ghi ra stderr, theo khuyến nghị trong tài liệu chính thức.

### Ứng dụng AI nào dùng được MCP server?

MCP là chuẩn mở, và tài liệu chính thức nêu tên một số host, trong đó có Claude Desktop và Claude Code. Mức hỗ trợ khác nhau theo ứng dụng và phiên bản, nên hãy xem tài liệu của chính ứng dụng bạn dùng.

### Có an toàn khi cho AI dùng MCP server không?

Có thể an toàn, nếu bạn giới hạn quyền truy cập, chỉ dùng server từ nguồn bạn tin và giữ bước phê duyệt. Rủi ro đến từ những gì server làm được và nội dung mô hình đọc, chứ không nằm ở riêng giao thức.
