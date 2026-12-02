---
id: mcp
title: MCP (Model Context Protocol) là gì? Cho người mới
description: MCP là chuẩn mở kết nối ứng dụng AI với công cụ và dữ liệu. Tìm hiểu client, server, tools, resources, prompts và bảo mật.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
sources: Anthropic - Introducing the Model Context Protocol (25/11/2024)|https://www.anthropic.com/news/model-context-protocol;;MCP Specification 2025-06-18 - Server features|https://modelcontextprotocol.io/specification/2025-06-18/server;;MCP Specification - Tools (Security Considerations)|https://modelcontextprotocol.io/specification/2025-06-18/server/tools;;MCP - Security Best Practices|https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
verified: 2026-12-02
value: A threat-to-mitigation table for MCP servers (local code execution, over-broad scopes, prompt injection) taken from the spec, plus a copy-paste pre-install checklist.
---

Nếu bạn theo dõi tin tức AI, chắc bạn đã thấy ba chữ cái **MCP** xuất hiện cạnh những từ như "connector", "tích hợp" và "agent". MCP là viết tắt của **Model Context Protocol**. Đây là một chuẩn mở do Anthropic [giới thiệu ngày 25/11/2024](https://www.anthropic.com/news/model-context-protocol), nhằm cho các ứng dụng AI một cách chung để kết nối với công cụ và dữ liệu. Từ đó, nhiều công ty và dự án mã nguồn mở khác đã xây dựng hỗ trợ cho nó.

Bài viết này giải thích MCP không dùng biệt ngữ: nó giải quyết vấn đề gì, các thành phần khớp với nhau ra sao, ba khái niệm chính, sự khác nhau giữa server cục bộ và từ xa, cùng những thói quen bảo mật bạn cần có trước khi cắm bất cứ thứ gì vào.

## Vấn đề MCP giải quyết

Một mô hình ngôn ngữ đứng riêng lẻ chỉ làm việc được với văn bản bạn đưa cho nó. Để hữu ích trong công việc thật, nó thường cần với ra bên ngoài: đọc tệp, tìm trong cơ sở dữ liệu, xem lịch, tạo ticket. Trước khi có chuẩn chung, mỗi ứng dụng AI cần một tích hợp riêng cho mỗi công cụ. Nếu có năm ứng dụng và mười công cụ, có thể phải xây và duy trì đến năm mươi kết nối riêng biệt.

MCP đưa ra một "hình dạng đầu cắm" chung. Một công cụ được bọc một lần thành **server** MCP, và mọi ứng dụng AI hiểu MCP đều dùng được. Phép ví von phổ biến là cổng kết nối đa năng: thay vì mỗi thiết bị một loại cáp, bạn dùng một đầu nối tiêu chuẩn.

## Kiến trúc cơ bản

MCP có ba vai trò:

- **Ứng dụng host hoặc client**: ứng dụng AI bạn dùng, như trợ lý chat, công cụ lập trình hay framework agent. Nó chứa một **client** MCP để nói chuyện với các server.
- **Server**: một chương trình nhỏ cung cấp các khả năng từ một công cụ hoặc nguồn dữ liệu, như hệ thống tệp, cơ sở dữ liệu, lịch hoặc công cụ quản lý dự án.
- **Mô hình**: dựa trên yêu cầu của bạn, nó quyết định có dùng những gì server cung cấp hay không.

Luồng hoạt động như sau:

1. Bạn kết nối (cấu hình) một server trong ứng dụng AI.
2. Ứng dụng hỏi server nó cung cấp những gì.
3. Khi bạn đưa ra yêu cầu, mô hình có thể chọn gọi một khả năng.
4. Ứng dụng gửi lệnh gọi đó tới server và trả kết quả cho mô hình.
5. Mô hình dùng kết quả để trả lời bạn.

Nhiều ứng dụng yêu cầu bạn phê duyệt trước khi một lệnh gọi chạy. Hãy giữ bước phê duyệt này cho đến khi bạn hiểu rõ server làm gì.

## Ba khái niệm cốt lõi

Server MCP có thể cung cấp ba loại thứ:

| Khái niệm | Là gì | Ví dụ đơn giản |
| --- | --- | --- |
| **Tools** | Hành động mà mô hình có thể yêu cầu chạy | "Tạo sự kiện lịch", "chạy truy vấn cơ sở dữ liệu" |
| **Resources** | Dữ liệu ứng dụng có thể đọc làm ngữ cảnh | Một tệp, một tài liệu, một bản ghi cơ sở dữ liệu |
| **Prompts** | Mẫu prompt tái sử dụng để người dùng chọn | "Tóm tắt báo cáo này theo định dạng chuẩn" |

Quy tắc dễ nhớ: **tools làm việc, resources cung cấp thông tin, prompts cung cấp điểm khởi đầu.** Một server có thể chỉ cung cấp một trong ba, hoặc cả ba. Không phải ứng dụng AI nào cũng hỗ trợ đủ cả ba khái niệm, nên hãy xem tài liệu của ứng dụng bạn dùng.

## Server cục bộ và server từ xa

Server có thể chạy ở hai nơi:

- **Server cục bộ** chạy ngay trên máy tính của bạn, thường do ứng dụng AI khởi động. Chúng tiện cho việc làm việc với tệp hay công cụ trên máy. Chúng có thể truy cập mọi thứ tài khoản người dùng của bạn chạm tới được, nên hãy cẩn thận với những gì chúng được phép đụng vào.
- **Server từ xa** chạy trên internet, thường do nhà cung cấp dịch vụ vận hành. Bạn kết nối qua mạng, thường có màn hình đăng nhập hoặc cấp quyền. Chúng tiện cho các dịch vụ trực tuyến, nhưng bạn đang tin tưởng nhà cung cấp đó với yêu cầu và dữ liệu của mình.

Không loại nào mặc nhiên an toàn hơn. Câu hỏi đúng là: ai viết server này, nó truy cập được những gì và làm gì với dữ liệu của tôi?

## Bạn làm được gì với MCP?

Một vài ví dụ đời thường về việc một trợ lý hỗ trợ MCP có thể làm, tùy các server bạn kết nối:

- đọc và tóm tắt các tệp trong một thư mục được chọn
- tra cứu thông tin trên một trang tài liệu
- truy vấn cơ sở dữ liệu ở chế độ chỉ đọc
- tạo hoặc cập nhật công việc trong công cụ quản lý dự án
- giúp trợ lý lập trình xem xét một kho mã

MCP là một cách để [AI agent](@guide:agents) có "tay và mắt". Các công cụ như [Claude Code](@guide:claude-code) có thể dùng server MCP để mở rộng khả năng. Nó cũng bổ trợ cho [RAG](@guide:rag): một server có thể là cầu nối để trợ lý lấy dữ liệu liên quan.

## Bảo mật: phần không được bỏ qua

Cho AI quyền truy cập công cụ nghĩa là trao cho nó khả năng hành động, nên hãy thận trọng như với mọi phần mềm có quyền vào tài khoản của bạn.

### Dùng quyền tối thiểu

Chỉ cấp cho mỗi server mức truy cập nhỏ nhất nó cần. Ưu tiên quyền chỉ đọc khi có thể. Giới hạn server tệp trong một thư mục, không phải cả ổ đĩa. Dùng tài khoản hoặc token có quyền hẹp, và tránh kết nối tài khoản quản trị chính.

### Chỉ tin server mà bạn tin được

Server là mã có thể chạy trên máy hoặc xử lý dữ liệu của bạn. Chỉ cài server từ nguồn bạn nhận biết, đọc những quyền chúng yêu cầu và xem tài liệu hiện hành của dự án. Hãy cảnh giác với gói lạ có cái tên bắt tai.

### Cảnh giác prompt injection

Văn bản mà mô hình đọc có thể chứa chỉ dẫn ẩn, ví dụ trong trang web, email hay tài liệu. Đây gọi là **prompt injection**. Nếu trợ lý đọc nội dung không đáng tin mà lại có công cụ mạnh, kẻ xấu có thể thử lừa nó dùng sai. Giảm rủi ro bằng cách:

- giữ bước phê duyệt cho các hành động nhạy cảm
- không kết hợp nội dung không đáng tin với quyền truy cập dữ liệu riêng tư và khả năng gửi dữ liệu ra ngoài
- xem trợ lý định làm gì trước khi bạn cho phép

### Bảo vệ bí mật

Giữ khóa và token ngoài prompt và tài liệu chung. Dùng các tùy chọn cấu hình an toàn mà ứng dụng hoặc server cung cấp, và thu hồi quyền truy cập không còn dùng.

### Giữ gọn gàng

Tắt các server bạn không dùng, thỉnh thoảng rà lại danh sách đã kết nối và xem tài liệu hiện hành của nhà cung cấp để biết bản cập nhật và thông báo bảo mật.

## Cách bắt đầu an toàn

1. Chọn một trường hợp rủi ro thấp, như đọc một thư mục ghi chú không nhạy cảm.
2. Chọn server từ nguồn bạn nhận biết và đọc tài liệu của nó.
3. Cấp quyền chỉ đọc, phạm vi hẹp.
4. Giữ phê duyệt thủ công.
5. Thử với dữ liệu vô hại và quan sát trợ lý yêu cầu làm gì.
6. Mở rộng từng bước, chỉ khi bạn cảm thấy thoải mái.

## Đi sâu hơn: mối đe dọa, biện pháp và checklist trước khi cài

**Khung quyết định theo spec.** Đặc tả MCP chia server thành [prompts, resources và tools](https://modelcontextprotocol.io/specification/2025-06-18/server), kèm ai kiểm soát: prompts do người dùng chọn, resources do ứng dụng quản lý, tools do mô hình tự gọi. Tools là phần rủi ro nhất vì chúng hành động. Trang [Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) khuyến nghị luôn có con người có thể từ chối lệnh gọi, và client nên cho bạn xem tham số trước khi gọi.

| Mối đe dọa | Biểu hiện | Biện pháp |
| --- | --- | --- |
| Server cục bộ độc hại | lệnh khởi động chạy mã tùy ý với quyền của bạn | xem đúng lệnh trước khi chấp thuận, chạy trong sandbox, quyền tối thiểu ([Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)) |
| Phạm vi quyền quá rộng | token toàn quyền bị lộ thì lộ mọi thứ | bắt đầu với quyền hẹp, nâng dần khi cần (cùng trang) |
| Prompt injection | chỉ dẫn ẩn trong dữ liệu được đọc | duyệt thủ công; xem mục Prompt Injection và Excessive Agency của [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) |
| Dùng lại token sai đối tượng | server chuyển tiếp token không cấp cho nó | spec nói rõ cấm token passthrough |

**Checklist trước khi thêm server** (chép vào ghi chú, điền chỗ trong ngoặc nhọn):

```
Server: {tên}   Nguồn: {repo/nhà cung cấp}   Ngày: {YYYY-MM-DD}
[ ] Đã đọc lệnh khởi động chính xác (không chạy thứ tôi chưa đọc)
[ ] Quyền cấp: chỉ đọc / thư mục {đường dẫn hẹp}
[ ] Token: tài khoản riêng, quyền hẹp, không dùng tài khoản quản trị
[ ] Tools nào ghi/xóa/gửi? {liệt kê} -> giữ phê duyệt thủ công
[ ] Có đọc nội dung không đáng tin (web, email)? Nếu có: bỏ quyền gửi ra ngoài
```

Tệp cấu hình thường gồm lệnh khởi động, tham số và biến môi trường, nhưng tên tệp và khóa khác nhau theo ứng dụng, nên hãy xem tài liệu hiện hành của ứng dụng bạn dùng. Muốn tự dựng server, xem [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial); về nguyên tắc chung, xem [dùng AI an toàn](@guide:safety) và [ví dụ AI agent thực tế](@guide:ai-agents-examples).

**Khi lời khuyên này KHÔNG áp dụng.** Nếu bạn chỉ dùng connector do chính nhà cung cấp ứng dụng dựng sẵn và quản lý, phần đọc lệnh khởi động ít quan trọng hơn, nhưng quyền tối thiểu và phê duyệt vẫn đúng. Các trang spec trên là bản 2025-06-18; hãy xem phiên bản mới nhất khi triển khai thật.

## Key takeaways

- MCP là chuẩn mở, do Anthropic giới thiệu vào cuối năm 2024, để kết nối ứng dụng AI (client) với công cụ và dữ liệu (server).
- Nó thay nhiều tích hợp riêng lẻ bằng một cách kết nối chung.
- Server có thể cung cấp tools (hành động), resources (dữ liệu) và prompts (mẫu).
- Server cục bộ chạy trên máy bạn; server từ xa chạy trực tuyến. Không loại nào mặc nhiên an toàn.
- Dùng quyền tối thiểu, chỉ tin server đáng tin, cảnh giác prompt injection và giữ bước phê duyệt.

## Nguồn (đã kiểm tra 2026-12-02)

- [Anthropic - Introducing the Model Context Protocol (25/11/2024)](https://www.anthropic.com/news/model-context-protocol)
- [MCP Specification 2025-06-18 - Server features](https://modelcontextprotocol.io/specification/2025-06-18/server)
- [MCP Specification - Tools (Security Considerations)](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [MCP - Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)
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

Là khi văn bản AI đọc, như trang web hay email, chứa chỉ dẫn cố khiến AI làm điều bạn không yêu cầu. Đó là lý do chính đáng để thận trọng với công cụ mạnh và nội dung không đáng tin.
