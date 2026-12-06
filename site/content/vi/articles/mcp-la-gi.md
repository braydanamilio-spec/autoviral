---
id: mcp
title: MCP (Model Context Protocol) là gì? Cho người mới
description: MCP là chuẩn mở kết nối ứng dụng AI với công cụ và dữ liệu. Tìm hiểu client, server, tools, resources, prompts và bảo mật.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
sources: Anthropic - Introducing the Model Context Protocol (2024-11-25)|https://www.anthropic.com/news/model-context-protocol;;MCP Specification 2025-06-18 - Server features|https://modelcontextprotocol.io/specification/2025-06-18/server;;MCP Specification - Tools (Security Considerations)|https://modelcontextprotocol.io/specification/2025-06-18/server/tools;;MCP - Security Best Practices|https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;MCP specification (latest)|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (official quickstart)|https://modelcontextprotocol.io/docs/develop/build-server
verified: 2026-12-02
value: Bảng đối chiếu mối đe dọa và biện pháp giảm thiểu cho MCP server (chạy mã cục bộ, phạm vi quyền quá rộng, prompt injection) lấy từ đặc tả, cùng checklist chép dùng ngay trước khi cài.
format: explainer-deep
opening: mistake
shots: https://modelcontextprotocol.io/docs/getting-started/intro|main img|0||Sơ đồ trong tài liệu MCP: MCP là giao thức chuẩn nối ứng dụng AI với nguồn dữ liệu và công cụ|MCP Docs;;https://modelcontextprotocol.io/docs/learn/architecture|main div.mermaid|0||Sơ đồ kiến trúc MCP: một host (ứng dụng AI) chứa nhiều MCP client, mỗi client nối với một MCP server cục bộ hoặc từ xa|MCP Docs
thumb: 1
shot_cap: Ảnh chụp tài liệu
tldr: MCP là chuẩn mở do Anthropic giới thiệu cuối 2024: bọc công cụ một lần thành server, mọi ứng dụng AI nói MCP đều dùng được.|Server cung cấp ba thứ: tools (hành động), resources (dữ liệu) và prompts (mẫu); thông điệp đi bằng JSON-RPC 2.0.|MCP là đường ống, không phải hệ thống an toàn: cấp quyền tối thiểu, chỉ cài server đáng tin và giữ bước phê duyệt.
tryit: Thử ngay|Mở trang giới thiệu chính thức của MCP và thử kết nối một server cục bộ theo hướng dẫn.|Mở tài liệu MCP|https://modelcontextprotocol.io/docs/develop/connect-local-servers
---

Sai lầm đầu tiên hay gặp với MCP diễn ra thế này: bạn tìm được một server quản lý tệp, trỏ nó vào cả thư mục home, tắt hết các hộp thoại xin phép "cho đỡ phải bấm", rồi bảo trợ lý "dọn dẹp giúp tôi". Không có gì trong giao thức ngăn bạn làm vậy, vì MCP là đường ống chứ không phải hệ thống an toàn. Để tránh sai lầm này, bạn cần một bức tranh rõ về MCP là gì và từng mảnh nằm ở đâu. Bài này vẽ bức tranh đó, đi từ một phép ví von đến chi tiết ở tầng thông điệp.

**MCP** là viết tắt của **Model Context Protocol**. Đây là chuẩn mở do Anthropic [giới thiệu ngày 2024-11-25](https://www.anthropic.com/news/model-context-protocol), cho ứng dụng AI một cách chung để kết nối với công cụ và dữ liệu. Từ đó, nhiều công ty và dự án mã nguồn mở khác đã hỗ trợ chuẩn này.

## Một phép ví von: cổng kết nối đa năng

Trước khi có chuẩn chung, mỗi ứng dụng AI cần một tích hợp riêng cho mỗi công cụ. Với năm ứng dụng và mười công cụ, có thể phải xây và duy trì đến năm mươi kết nối. Hãy hình dung một chiếc laptop mà mỗi thiết bị cần một loại cổng cắm riêng. MCP là cổng tiêu chuẩn duy nhất: bọc một công cụ một lần thành **server** MCP, và mọi ứng dụng nói được MCP đều cắm vào được. [Đặc tả](https://modelcontextprotocol.io/specification/latest) cho biết thông điệp dùng JSON-RPC 2.0 và thiết kế lấy cảm hứng từ Language Server Protocol.

Phép ví von này có một giới hạn đáng nhớ: cổng chỉ chuyển dữ liệu, không quyết định thiết bị ở đầu kia có đáng tin hay không.

{{shot1}}

## Bức tranh bằng chữ

```
  BẠN
   |  hỏi, đồng ý hoặc từ chối
   v
+--------------------------+        +-------------------+
| HOST (ứng dụng AI)       |        | MÔ HÌNH           |
|  +--------------------+  | <----> | quyết định có     |
|  | MCP CLIENT         |  |        | gọi công cụ không |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  thông điệp JSON-RPC 2.0
             |  (cục bộ: stdio  |  từ xa: qua mạng)
             v
+--------------------------+
| MCP SERVER               |   cung cấp: tools / resources / prompts
|  bọc một hệ thống tệp,   |
|  cơ sở dữ liệu, lịch...  |
+--------------------------+
```

Luồng chạy có năm bước. Bạn cấu hình một server trong ứng dụng AI. Ứng dụng hỏi server nó cung cấp gì. Khi bạn đưa yêu cầu, mô hình có thể chọn gọi một khả năng. Ứng dụng gửi lệnh gọi tới server và trả kết quả cho mô hình. Mô hình dùng kết quả để trả lời bạn. Nhiều ứng dụng yêu cầu bạn phê duyệt trước khi lệnh gọi chạy: hãy giữ bước này cho đến khi hiểu rõ server.

{{shot2}}

## Bên trong hộp: ba thứ một server cung cấp

| Khái niệm | Là gì | Ai kiểm soát | Ví dụ đơn giản |
| --- | --- | --- | --- |
| **Tools** | Hành động mô hình có thể yêu cầu chạy | Mô hình đề xuất, bạn duyệt | "Tạo sự kiện lịch", "chạy truy vấn cơ sở dữ liệu" |
| **Resources** | Dữ liệu ứng dụng đọc làm ngữ cảnh | Ứng dụng hoặc người dùng chọn | Một tệp, một tài liệu, một bản ghi |
| **Prompts** | Mẫu prompt tái sử dụng | Người dùng chọn | "Tóm tắt báo cáo này theo định dạng chuẩn" |

Quy tắc dễ nhớ: **tools làm việc, resources cung cấp thông tin, prompts cung cấp điểm khởi đầu.** Một server có thể cung cấp một hoặc cả ba, và không phải ứng dụng nào cũng hỗ trợ đủ, nên hãy xem tài liệu của ứng dụng bạn dùng.

Server có thể chạy ở hai nơi. **Server cục bộ** chạy trên máy bạn, thường do ứng dụng khởi động, và có thể chạm tới mọi thứ tài khoản người dùng của bạn chạm tới. **Server từ xa** chạy trên internet, thường do nhà cung cấp vận hành, nên bạn đang tin họ với yêu cầu và dữ liệu của mình. Không loại nào mặc nhiên an toàn hơn; câu hỏi đúng là ai viết server này, nó truy cập được gì và làm gì với dữ liệu của tôi. Trong thực tế, MCP là một cách để [AI agent](@guide:agents) có "tay và mắt", các công cụ như [Claude Code](@guide:claude-code) có thể dùng server để mở rộng khả năng, và một server có thể là cầu nối để trợ lý lấy dữ liệu, bổ trợ cho [RAG](@guide:rag).

## Một server tối giản (Python, stdio)

[Quickstart chính thức](https://modelcontextprotocol.io/docs/develop/build-server) cài `mcp[cli]` bằng `uv`, cần Python 3.10 trở lên và nói nên dùng Python SDK 2.0.0 trở lên. Tên lớp trong SDK đã đổi giữa các phiên bản, nên **hãy kiểm tra tài liệu hiện hành** trước khi chép.

```python
# Phác thảo theo quickstart chính thức. Tên trong ngoặc kép chỉ là ví dụ.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # tên server hiển thị cho client

@mcp.tool()
async def word_count(text: str) -> str:
    """Đếm số từ của một đoạn văn bản."""   # mô hình đọc mô tả này
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # server cục bộ do ứng dụng AI khởi động
```

Hai chi tiết cho thấy các mảnh ghép nối với nhau thế nào. Docstring trở thành mô tả công cụ mà mô hình đọc, vì vậy đặc tả yêu cầu coi mô tả đến từ một server chưa đáng tin là đầu vào không đáng tin. Và quickstart cảnh báo server stdio tuyệt đối không được ghi ra stdout (nghĩa là không dùng `print()`), vì làm vậy phá hỏng thông điệp JSON-RPC; hãy ghi log ra stderr. Muốn dựng đầy đủ, xem [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial).

## Chỗ phép ví von gãy: bảo mật bên trong

[Nguyên tắc bảo mật](https://modelcontextprotocol.io/specification/latest) của đặc tả nói người dùng phải đồng ý trước khi dữ liệu được chia sẻ hoặc công cụ được gọi, công cụ tương đương việc thực thi mã tùy ý, và mô tả công cụ nên bị coi là không đáng tin trừ khi server đáng tin. Giao thức không tự bắt buộc được những điều đó, nên host và chính bạn phải làm. Các thói quen chung nằm ở bài [dùng AI an toàn](@guide:safety). Bản đặc tả 2025-06-18 còn có trang riêng về [rủi ro khi gọi tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) và [Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices); hãy xem phiên bản mới nhất khi triển khai thật.

| Rủi ro | Ví dụ | Biện pháp |
| --- | --- | --- |
| Phạm vi quyền quá rộng | Server tệp trỏ vào cả ổ đĩa | Một thư mục, chỉ đọc |
| Server cục bộ độc hại | Lệnh khởi động chạy mã tùy ý với quyền của bạn | Đọc đúng lệnh trước khi chấp thuận, sandbox, quyền tối thiểu |
| Văn bản công cụ không đáng tin | Mô tả hoặc kết quả chứa chỉ dẫn ẩn | Chỉ dùng nguồn tin được, giữ phê duyệt |
| Prompt injection qua nội dung | Trang web mà trợ lý đọc | Không gộp đầu vào không đáng tin, dữ liệu riêng tư và công cụ gửi ra ngoài |
| Quá nhiều quyền tự hành động | Công cụ có thể xóa hoặc thanh toán | Tách công cụ đọc và ghi, bắt xác nhận |
| Lộ bí mật | Token nằm trong cấu hình bạn chia sẻ | Biến môi trường, token hẹp và ngắn hạn |
| Dùng lại token sai đối tượng | Server chuyển tiếp token không cấp cho nó | Đặc tả cấm chuyển tiếp token (token passthrough) |

**Prompt injection** là văn bản mô hình đọc, trong trang web, email hay tài liệu, chứa chỉ dẫn tìm cách khiến nó làm điều bạn không yêu cầu. Các rủi ro này tương ứng các mục Prompt Injection và Excessive Agency trong [OWASP Top 10 cho ứng dụng LLM](https://genai.owasp.org/llm-top-10/).

Trước khi cài một server bên thứ ba, hãy trả lời năm câu hỏi (chép vào ghi chú):

```
Server: {tên}   Nguồn: {repo/nhà cung cấp}   Ngày: {YYYY-MM-DD}
[ ] Ai bảo trì, tôi có đọc được mã nguồn không?
[ ] Nó xin quyền hoặc phạm vi cụ thể nào? (chỉ đọc / thư mục {đường dẫn hẹp})
[ ] Chạy cục bộ với quyền của tôi, hay từ xa với dữ liệu rời khỏi máy?
[ ] Có thể bắt đầu bằng tài khoản thử và quyền chỉ đọc không?
[ ] Tôi biết cách gỡ nó và thu hồi token chưa?
```

Rồi bắt đầu nhỏ: một trường hợp rủi ro thấp như thư mục ghi chú không nhạy cảm, quyền chỉ đọc, phê duyệt thủ công, dữ liệu thử vô hại, và mở rộng từng bước. Tệp cấu hình thường gồm lệnh khởi động, tham số và biến môi trường, nhưng tên tệp và khóa khác nhau theo ứng dụng. Muốn xem thêm tình huống thực tế, đọc [ví dụ AI agent thực tế](@guide:ai-agents-examples).

**Khi nào lời khuyên này không áp dụng.** Nếu bạn chỉ dùng connector dựng sẵn trong một ứng dụng có chính sách do quản trị viên quản lý, phần lớn việc trên đã được lo giúp, dù ý tưởng quyền tối thiểu vẫn đúng. Và với việc làm một lần, một đoạn script hoặc một lệnh gọi API thường đơn giản hơn MCP.

Định cho trợ lý dùng công cụ? Hãy tải [checklist thiết kế agent](@res:agents) miễn phí và đi qua mục tiêu, công cụ, giới hạn và điểm duyệt trước khi kết nối bất cứ thứ gì.

## Những điều cần nhớ

- MCP là chuẩn mở, do Anthropic giới thiệu vào cuối năm 2024, để kết nối ứng dụng AI (client) với công cụ và dữ liệu (server).
- Nó thay nhiều tích hợp riêng lẻ bằng một cách kết nối chung.
- Server có thể cung cấp tools (hành động), resources (dữ liệu) và prompts (mẫu).
- Server cục bộ chạy trên máy bạn; server từ xa chạy trực tuyến. Không loại nào mặc nhiên an toàn.
- Dùng quyền tối thiểu, chỉ tin server đáng tin, cảnh giác prompt injection và giữ bước phê duyệt.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic - Introducing the Model Context Protocol (2024-11-25)](https://www.anthropic.com/news/model-context-protocol)
- [MCP specification (latest)](https://modelcontextprotocol.io/specification/latest)
- [MCP Specification 2025-06-18 - Server features](https://modelcontextprotocol.io/specification/2025-06-18/server)
- [MCP Specification - Tools (Security Considerations)](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [MCP - Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)
- [Build an MCP server (official quickstart)](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Câu hỏi thường gặp

### MCP chỉ dành cho Claude phải không?

Không. Anthropic giới thiệu nó, nhưng đây là chuẩn mở và các ứng dụng, công cụ AI khác cũng có thể hỗ trợ. Hãy xem tài liệu của từng ứng dụng để biết nó hỗ trợ gì.

### Tôi có cần biết code để dùng MCP không?

Không phải lúc nào cũng cần. Nhiều ứng dụng cho phép bạn thêm server dựng sẵn qua phần cài đặt. Tự xây server thì cần kỹ năng lập trình.

### MCP khác gì API?

API là giao diện cụ thể của một dịch vụ. MCP là giao thức chung giúp ứng dụng AI khám phá và dùng khả năng từ nhiều server theo cách nhất quán, và một server thường bọc một API bên dưới.

### MCP có an toàn không?

Giao thức chỉ là cách kết nối, nên độ an toàn phụ thuộc vào server bạn chọn, quyền bạn cấp và cài đặt của bạn. Hãy áp dụng quyền tối thiểu và giữ bước phê duyệt.

### Prompt injection là gì?

Đó là khi văn bản mà AI đọc, như trang web hay email, chứa chỉ dẫn tìm cách khiến AI làm điều bạn không yêu cầu. Đây là lý do chính đáng để thận trọng với công cụ mạnh và nội dung không đáng tin.
