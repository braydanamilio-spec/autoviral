---
id: mcp-server-tutorial
title: MCP server là gì? Cách tạo MCP server đơn giản
description: MCP server là gì và tạo thế nào? Hướng dẫn người mới dựng một MCP server nhỏ, chỉ đọc, kết nối với trợ lý AI, kèm các lỗi thường gặp và lưu ý bảo mật.
date: 2026-12-08
publish_at: 2026-12-08T01:00
order: 106
category: agents-tools
tags: MCP|Agent|Lập trình
tagkeys: mcp|agents|coding
flow: Chọn một việc nhỏ>Viết tool chỉ đọc>Chạy bằng stdio>Đăng ký với ứng dụng>Thử và giới hạn quyền
glance: Bản chất=Chương trình nhỏ cung cấp tool cho AI|Bắt đầu với=Một tool chỉ đọc|Lỗi hay gặp=In ra stdout làm hỏng kết nối
anchors: MCP server là gì|MCP server|tạo MCP server|server MCP
sources: Model Context Protocol - Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code - Overview (MCP)|https://code.claude.com/docs/en/overview;;Anthropic - Prompt engineering overview|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
related: mcp, agents, safety, n8n-tutorial-beginners
level: Trung cấp
verified: 2026-12-02
value: A short, path-traversal-safe read-only MCP server skeleton in Python with logging to stderr, plus a decision framework for which tools are safe to add next.
---

Một buổi tối, Khoa muốn trợ lý AI của mình biết xem danh sách ghi chú trong một thư mục, không hơn không kém. Anh không cần nó mở email, không cần nó chạm vào tài khoản ngân hàng, càng không cần nó xóa tệp. Anh viết một chương trình rất nhỏ, chỉ có một chức năng "liệt kê và đọc ghi chú", rồi đăng ký nó với ứng dụng AI. Khi hỏi "tuần này mình ghi gì về dự án A", trợ lý tự gọi công cụ đó, đọc các tệp và trả lời. Một công cụ nhỏ, an toàn, và thấy ngay nó hoạt động.

Chương trình nhỏ của Khoa chính là một **MCP server**. Nếu bạn đang hỏi **MCP server là gì và tạo một cái đơn giản thế nào**, bài này sẽ dẫn bạn đi từ khái niệm đến quy trình dựng từng bước, những lỗi dễ gặp và cách giữ cho nó an toàn. Bài chỉ dán một đoạn mã tối thiểu vì các SDK được cập nhật liên tục và cú pháp có thể đổi. Hãy làm theo hướng dẫn chính thức của Model Context Protocol để có mã mới nhất. Nếu chưa biết MCP là gì, hãy đọc trước bài [MCP là gì](@guide:mcp).

## MCP server là gì?

MCP (Model Context Protocol) là chuẩn mở để ứng dụng AI kết nối với công cụ và dữ liệu. Trong đó, **server** là chương trình nhỏ phơi ra những khả năng mà ứng dụng AI có thể dùng. Tài liệu chính thức nêu ba loại khả năng:

- **Tools**: các hàm mô hình có thể gọi, thường cần sự chấp thuận của người dùng.
- **Resources**: dữ liệu dạng tệp mà ứng dụng có thể đọc, như nội dung tệp hay phản hồi từ API.
- **Prompts**: mẫu prompt viết sẵn để giúp người dùng làm một việc cụ thể.

Với server đầu tiên, hãy tập trung vào **tools**, vì đó là phần dễ hình dung và thấy kết quả ngay. Về mặt vai trò, ứng dụng AI (host) chứa client MCP, nói chuyện với server của bạn, còn mô hình quyết định có gọi tool hay không dựa trên yêu cầu của bạn. Bài [AI agent là gì](@guide:agents) giải thích vì sao khả năng "gọi công cụ" là nền tảng để AI làm được nhiều việc hơn là chỉ trò chuyện.

## Chọn đúng việc đầu tiên

Điều quan trọng nhất khi dựng server đầu tiên là **chọn một việc nhỏ, chỉ đọc, ít rủi ro**. Ví dụ tốt:

- liệt kê và đọc các tệp ghi chú trong một thư mục bạn chỉ định
- tra một bảng dữ liệu nhỏ như danh sách từ vựng
- trả về thời gian hoặc thông tin thời tiết từ một API công khai (đây cũng là ví dụ mà hướng dẫn chính thức dùng: một server thời tiết với hai tool)

Ví dụ nên tránh lúc đầu: gửi email, xóa tệp, thanh toán, ghi vào cơ sở dữ liệu thật. Những việc đó nên đến sau khi bạn đã hiểu cách tool được gọi và đã có bước xác nhận.

## Quy trình dựng từng bước

Dưới đây là quy trình chung, bạn có thể áp dụng bằng Python, TypeScript hoặc ngôn ngữ khác có SDK.

1. **Đọc hướng dẫn chính thức** trên trang Model Context Protocol (mục "Build an MCP server") và chọn ngôn ngữ bạn quen. Hướng dẫn có tab Python và TypeScript.
2. **Chuẩn bị môi trường**: cài ngôn ngữ, trình quản lý gói và SDK MCP theo hướng dẫn. Bạn nên tạo một thư mục dự án riêng.
3. **Tạo đối tượng server** với một cái tên ngắn, rồi **khai báo tool đầu tiên**: tên, mô tả bằng lời rõ ràng, tham số và phần xử lý. Theo tài liệu, SDK có thể dùng chú thích kiểu và mô tả hàm để tự sinh định nghĩa tool.
4. **Viết phần xử lý chỉ đọc**: ví dụ đọc tệp trong một thư mục cố định. Tuyệt đối không cho tham số cho phép thoát ra ngoài thư mục đó.
5. **Chạy server bằng giao thức stdio**, cách phổ biến để ứng dụng desktop khởi động server cục bộ.
6. **Đăng ký server với ứng dụng AI** bằng cách thêm vào cấu hình, rồi khởi động lại ứng dụng.
7. **Thử và quan sát**: hỏi một câu cần dùng tool, xem ứng dụng xin phép gọi ra sao, và kiểm tra kết quả.

### Đăng ký server với ứng dụng

Với Claude Desktop, hướng dẫn chính thức chỉ bạn thêm server vào tệp cấu hình `claude_desktop_config.json`, trong khóa `mcpServers`. Mỗi server có một tên, một lệnh để chạy và danh sách đối số. Dạng cấu hình (đường dẫn chỉ là ví dụ) như sau:

```json
{
  "mcpServers": {
    "ghi-chu": {
      "command": "uv",
      "args": ["--directory", "/DUONG/DAN/TUYET/DOI/ghi-chu", "run", "server.py"]
    }
  }
}
```

Hai lưu ý từ tài liệu: dùng đường dẫn tuyệt đối, và đôi khi bạn cần ghi đường dẫn đầy đủ của lệnh trong trường `command`. Các ứng dụng khác nhau có cách cấu hình riêng, nên hãy xem tài liệu của ứng dụng bạn dùng. Claude Code cũng hỗ trợ MCP để kết nối với công cụ bên ngoài, và tài liệu của nó có phần hướng dẫn riêng.

## Lỗi thường gặp: đừng in ra stdout

Đây là lỗi làm nhiều người mới mất cả buổi. Với server chạy bằng stdio, tài liệu chính thức nói rõ: **không bao giờ ghi ra stdout**, vì việc đó làm hỏng các thông điệp JSON-RPC và khiến server ngừng hoạt động. Trong Python, lệnh `print()` mặc định ghi ra stdout, nên hãy tránh nó hoàn toàn trong server stdio. Thay vào đó, hãy dùng module logging, vốn ghi ra stderr. Với server chạy qua HTTP thì ghi log ra stdout không gây vấn đề.

Một số lỗi khác thường gặp:

- **Ứng dụng không thấy server**: thường do đường dẫn sai, thiếu khởi động lại ứng dụng hoặc lỗi cú pháp JSON trong tệp cấu hình.
- **Tool xuất hiện nhưng mô hình không dùng**: mô tả tool quá mơ hồ. Hãy viết mô tả nói rõ khi nào nên dùng.
- **Tool lỗi khi chạy**: kiểm tra log ở stderr hoặc ở phần nhật ký của ứng dụng.
- **Phiên bản SDK khác hướng dẫn**: các SDK thay đổi, nên hãy đối chiếu với tài liệu phiên bản bạn cài.

## Giữ cho server nhỏ của bạn an toàn

Một server là một cánh cửa mà AI đi qua để chạm vào máy hoặc dữ liệu của bạn. Vì vậy hãy áp dụng ngay từ đầu:

- **Quyền tối thiểu**: chỉ đọc, chỉ một thư mục, chỉ những tài khoản và token có phạm vi hẹp.
- **Kiểm tra đầu vào**: coi tham số do mô hình gửi là không đáng tin, chặn các đường dẫn thoát khỏi thư mục cho phép.
- **Giữ bước phê duyệt** cho đến khi bạn hiểu rõ server làm gì.
- **Cẩn thận với nội dung không đáng tin**: nếu tool đọc văn bản từ web hay email, văn bản đó có thể chứa chỉ dẫn cố điều khiển mô hình. Không kết hợp nội dung như vậy với quyền ghi hoặc gửi dữ liệu ra ngoài.
- **Đừng để bí mật trong mã hay log**: khóa API và token cần được lưu đúng cách.
- **Chỉ cài server từ nguồn bạn tin**: server của người khác chạy với quyền của bạn trên máy bạn.

Những nguyên tắc này nằm trong bài [dùng AI an toàn](@guide:safety), và nếu bạn quan tâm cách tự động hóa không cần viết server, bài [n8n là gì](@guide:n8n-tutorial-beginners) trình bày một hướng khác. Còn khi muốn thử công cụ mà chưa tốn tiền, xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

## Từ server nhỏ đến bài toán lớn hơn

Sau khi tool chỉ đọc chạy ổn, bạn có thể mở rộng: thêm tool thứ hai, thêm resource để ứng dụng đọc dữ liệu, hoặc thêm một prompt mẫu. Mỗi lần mở rộng, hãy tự hỏi ba câu: tool này có thể gây hại gì nếu mô hình gọi nhầm, có cần bước xác nhận của con người không, và dữ liệu nào đang được trả ngược về mô hình. Nếu một câu trả lời khiến bạn lo, đừng thêm.

Cũng nhớ rằng bạn không phải lúc nào cũng cần tự viết server. Nhiều dịch vụ đã có server dựng sẵn, nhưng hãy xem nó là phần mềm cần kiểm tra nguồn gốc như mọi phần mềm khác.

Hướng dẫn gốc nằm ở [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) của Model Context Protocol. Nếu dùng Claude Code, xem [tổng quan Claude Code](https://code.claude.com/docs/en/overview) về cách kết nối MCP, và [tổng quan prompt engineering của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) để viết mô tả tool rõ ràng.

## Đi sâu hơn: một server chỉ đọc, an toàn theo thiết kế

Dưới đây là khung tối thiểu cho server liệt kê và đọc ghi chú. Cú pháp theo hướng dẫn chính thức hiện hành của MCP (kiểm tra ngày 2026-12-02); các bản SDK cũ dùng tên lớp khác, nên hãy đối chiếu với phiên bản bạn cài.

```python
# server.py  -- chạy bằng: uv run server.py
import logging
from pathlib import Path
from mcp.server import MCPServer

logger = logging.getLogger(__name__)   # ghi ra stderr, không dùng print()
NOTES_DIR = Path("/DUONG/DAN/TUYET/DOI/ghi-chu").resolve()  # <ĐỔI>

mcp = MCPServer("ghi-chu")

@mcp.tool()
def list_notes() -> list[str]:
    """Liệt kê tên các tệp .md trong thư mục ghi chú."""
    return sorted(p.name for p in NOTES_DIR.glob("*.md"))

@mcp.tool()
def read_note(name: str) -> str:
    """Đọc nội dung một ghi chú theo tên tệp (chỉ trong thư mục ghi chú)."""
    path = (NOTES_DIR / name).resolve()
    if NOTES_DIR not in path.parents:          # chặn "../" thoát thư mục
        raise ValueError("Tên tệp không hợp lệ")
    logger.info("read_note %s", name)
    return path.read_text(encoding="utf-8")

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Điểm đáng chú ý là ba dòng bảo vệ: đường dẫn tuyệt đối cố định, `resolve()` rồi kiểm tra tệp nằm trong thư mục cho phép, và không có tool nào ghi hoặc xóa.

**Khung quyết định khi thêm tool:**

- Chỉ đọc, dữ liệu của bạn: cứ thêm.
- Ghi hoặc xóa: thêm bước xác nhận của con người và giới hạn phạm vi.
- Đọc nội dung từ bên ngoài (web, email): coi nội dung là không đáng tin, đừng ghép với quyền ghi hoặc gửi đi.
- Gọi dịch vụ có tính phí: đặt hạn mức và ghi log.

**Gỡ lỗi nhanh:**

1. Khởi động lại ứng dụng sau mỗi lần sửa cấu hình.
2. Chạy lệnh trong `command` bằng tay ở terminal để thấy lỗi.
3. Xem log ở stderr hoặc nhật ký của ứng dụng.
4. Nếu tool không được gọi, viết lại phần mô tả cho rõ "khi nào dùng".

**Khi nào lời khuyên này không áp dụng:** đoạn mã trên là minh họa học tập, chưa phải bản sản xuất. Nếu server phục vụ nhiều người, chạy qua mạng hoặc chạm vào dữ liệu thật của công ty, bạn cần thêm xác thực, giới hạn tốc độ, kiểm tra bảo mật và đọc mục bảo mật trong tài liệu MCP. Trong nhiều trường hợp, dùng một server dựng sẵn đã được cộng đồng kiểm tra sẽ hợp lý hơn tự viết.

**Việc nên làm tiếp theo:** đọc [tài nguyên về AI agent](@res:agents), chọn một việc chỉ đọc, và viết ra tên tool, mô tả, tham số và giới hạn quyền trước khi viết mã.

## Tóm tắt nhanh

- MCP server là chương trình nhỏ cung cấp tools, resources hoặc prompts cho ứng dụng AI theo chuẩn MCP.
- Bắt đầu bằng một tool chỉ đọc, ít rủi ro, và làm theo hướng dẫn chính thức vì SDK thay đổi.
- Với server stdio, không ghi ra stdout. Hãy dùng logging ghi ra stderr.
- Đăng ký server qua tệp cấu hình của ứng dụng, dùng đường dẫn tuyệt đối và khởi động lại ứng dụng.
- Giữ quyền tối thiểu, kiểm tra đầu vào và giữ bước phê duyệt.

## Câu hỏi thường gặp

### MCP server là gì?

MCP server là chương trình nhỏ cung cấp các khả năng như tool, resource và prompt cho ứng dụng AI qua giao thức MCP. Ứng dụng AI hỏi server nó cung cấp gì, rồi mô hình có thể gọi các khả năng đó khi cần.

### Tôi cần biết lập trình để tạo MCP server không?

Với server tự viết, bạn cần biết lập trình cơ bản, ví dụ Python hoặc TypeScript. Nếu không, bạn có thể dùng server dựng sẵn từ nguồn đáng tin, nhưng vẫn cần cân nhắc quyền truy cập mà nó có.

### MCP server khác gì API?

API là giao diện của một dịch vụ cụ thể. MCP server là lớp chuẩn hóa để ứng dụng AI khám phá và dùng khả năng một cách nhất quán, và nhiều server bọc một API ở bên dưới.

### Vì sao server MCP của tôi không chạy khi in ra màn hình?

Nếu server dùng stdio, lệnh in ra stdout, như print trong Python, làm hỏng thông điệp JSON-RPC giữa ứng dụng và server. Hãy dùng logging ghi ra stderr, theo khuyến nghị trong tài liệu chính thức.

### Có an toàn khi cho AI dùng MCP server không?

An toàn phụ thuộc vào server và quyền bạn cấp. Hãy bắt đầu với tool chỉ đọc, phạm vi hẹp, giữ bước phê duyệt và chỉ dùng server từ nguồn bạn tin cậy.
