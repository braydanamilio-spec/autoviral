---
id: video-mcp
title: MCP là gì? 25 lần nối hay chỉ 10, và rủi ro trước khi cài
description: MCP là gì? 25 lần nối hay chỉ 10, và rủi ro trước khi cài. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-13
order: 900
category: basics
flow: MCP là gì>Ba vai diễn>Bên trong: một lần gọi thật>An toàn trước khi cài>Khi nào nên dùng
glance: Video=4:31, 7 chương|Nguồn=5 tài liệu gốc|Kiểm chứng=2026-12-13
sources: What is the Model Context Protocol (MCP)? - Model Context Protocol|https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro;;Architecture overview - Model Context Protocol|https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture;;Specification - Model Context Protocol|https://modelcontextprotocol.io/specification/2026-07-28;;Security Best Practices - Model Context Protocol|https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices;;Introducing the Model Context Protocol \ Anthropic|https://www.anthropic.com/news/model-context-protocol
level: Người mới bắt đầu
verified: 2026-12-13
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: mcp-la-gi-25-lan-noi-hay-chi
status: draft_post
---

Năm ứng dụng, năm công cụ: hai mươi lăm lần nối riêng? Một chuẩn chung giảm còn mười.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Một ví dụ giả định. Nối thủ công từng ứng dụng với từng công cụ, năm nhân năm là hai mươi lăm việc.

Với một chuẩn chung, mỗi ứng dụng làm phần của mình một lần, mỗi công cụ cũng vậy. Năm cộng năm là mười.

Chuẩn đó có thật. Tên là MCP, Anthropic công bố là chuẩn mở vào tháng Mười Một năm hai nghìn không trăm hai mươi tư.

Hôm nay có năm chặng: MCP là gì, ba vai diễn, một lần gọi thật, an toàn khi cài, và khi nào nên dùng.

## Phần 1: MCP là gì

*Trong video: 0:25–0:53*

MCP là viết tắt của Model Context Protocol. Đây là chuẩn mã nguồn mở để nối ứng dụng AI với hệ thống bên ngoài.

> Chuẩn mở nối ứng dụng AI với hệ thống ngoài.

Trang chính thức ví nó như cổng USB-C cho AI. Một dạng cổng, phía sau là nhiều hệ thống.

1. Ứng dụng AI của bạn
2. Một cổng MCP
3. Nhiều hệ thống

*Một dạng cổng, nhiều kết nối*

{{still:1}}

Sau cổng đó, bạn có thể cắm dữ liệu như tệp và cơ sở dữ liệu, công cụ như máy tính, hoặc quy trình dựng sẵn.

- Dữ liệu: tệp, CSDL
- Công cụ: tìm kiếm, máy tính
- Quy trình: lời nhắc dựng sẵn

Nhiều ứng dụng quen thuộc đã hỗ trợ. Trang chính thức nêu tên Claude và ChatGPT trong số đó.

> **Claude · ChatGPT**: được nêu trên trang MCP chính thức ([nguồn](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro))

VS Code và Cursor cũng được nêu tên. Vậy một server viết một lần có thể chạy trên bốn ứng dụng như thế.

- Claude
- ChatGPT
- VS Code
- Cursor

## Phần 2: Ba vai diễn

*Trong video: 0:53–1:33*

Có ba vai diễn. Host là ứng dụng AI bạn dùng. Server là chương trình cung cấp dữ liệu hoặc công cụ.

1. Host: ứng dụng AI
2. Client: giữ kết nối
3. Server: cung cấp công cụ

*Mỗi server có một client riêng*

Ở giữa là client. Host tạo ra một client cho mỗi server mà nó kết nối tới.

> Mỗi kết nối server có một client.

Tài liệu có ví dụ. VS Code là host, nối với một server tệp cục bộ và một server Sentry từ xa.

| Server cục bộ | Server từ xa |
| --- | --- |
| Đọc tệp của bạn | Ví dụ: Sentry |
| Chạy trên máy bạn | Chạy ở nơi khác |

{{still:2}}

Một server có thể đưa ra ba thứ: tools để AI gọi, resources để đọc, và prompts để dùng lại.

- Tools: hàm gọi được
- Resources: dữ liệu để đọc
- Prompts: mẫu dùng lại

Mỗi thứ đều bắt đầu bằng khám phá. Client xin danh sách trước, rồi mới đọc hoặc gọi thứ cần.

1. Xin danh sách
2. Chọn thứ cần
3. Đọc hoặc gọi

*Không phải đoán server có gì*

Nhờ vậy ứng dụng không cần biết trước server có gì. Thêm một tool, các client sẽ tự khám phá.

> Thêm tool vào server, client tự thấy.

Chiều ngược lại cũng có. Server có thể hỏi bạn thêm thông tin, thông qua ứng dụng.

| Chiều thường | Chiều ngược |
| --- | --- |
| Ứng dụng gọi server | Server hỏi thông tin |
| Server trả lời | Bạn trả lời qua ứng dụng |

Tài liệu gọi đây là elicitation. Server hỏi, ứng dụng hiện câu hỏi, và bạn trả lời.

> Server có thể xin thông tin từ người dùng.

## Phần 3: Bên trong: một lần gọi thật

*Trong video: 1:33–2:20*

Bên trong, thông điệp MCP dùng JSON-RPC hai chấm không, một định dạng đơn giản cho yêu cầu và phản hồi.

1. Yêu cầu
2. JSON-RPC 2.0
3. Phản hồi

*Mọi nơi dùng cùng thông điệp*

Có hai kiểu truyền. Stdio nối các tiến trình trên cùng máy. Streamable HTTP tới được server từ xa.

| stdio | Streamable HTTP |
| --- | --- |
| Cùng một máy | Server từ xa |
| Tiến trình cục bộ | Qua mạng |

Đầu tiên client hỏi có những tool nào, bằng cách gửi tools slash list tới server.

Server trả về tên từng tool, một mô tả, và một input schema mô tả các tham số.

- Tên
- Mô tả
- Input schema

Khi cần, client gửi tools slash call, kèm tên tool và các tham số cần dùng.

1. Nêu tên tool
2. Gửi tham số
3. Nhận kết quả

*Tên cộng tham số*

Trong ví dụ của tài liệu, hỏi thời tiết ở San Francisco thì nhận về sáu mươi tám độ Fahrenheit.

> **68°F**: ví dụ trong tài liệu: thời tiết San Francisco ([nguồn](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture))

Lưu ý: mô hình không tự chạm vào hệ thống của bạn. Nó chỉ đề nghị gọi một tool.

> Mô hình đề nghị. Nó không tự làm.

Host thực hiện lệnh gọi, và phải xin bạn đồng ý trước. Mô hình đề nghị, bạn duyệt, host làm.

1. Mô hình đề nghị
2. Bạn duyệt
3. Host thực hiện

*Sự đồng ý của bạn ở giữa*

Tài liệu hiện hành còn gọi MCP là không trạng thái, và đánh dấu hai tính năng cũ, roots và sampling, là lỗi thời.

| Hướng dẫn cũ | 2026-07-28 |
| --- | --- |
| Dạy roots | Không trạng thái |
| Dạy sampling | Cả hai lỗi thời |

{{still:3}}

## Phần 4: An toàn trước khi cài

*Trong video: 2:20–3:11*

Đặc tả nói rõ. Người dùng phải đồng ý và hiểu mọi truy cập dữ liệu cũng như mọi thao tác.

- Đồng ý mọi truy cập dữ liệu
- Hiểu mọi thao tác

Host cũng phải được đồng ý rõ ràng trước khi gọi bất kỳ tool nào. Không lệnh gọi nào được chạy âm thầm.

> Đồng ý rõ ràng trước khi gọi tool.

Còn mô tả của tool? Đặc tả bảo hãy coi là không đáng tin, trừ khi chính server đáng tin.

> Mô tả của tool có thể không đúng.

Server cục bộ chạy trên máy bạn. Tài liệu cảnh báo server độc hại có thể thực thi bất kỳ lệnh nào.

> **BẤT KỲ LỆNH NÀO**: server cục bộ độc hại chạy được ([nguồn](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices))

Nó chạy với cùng quyền như ứng dụng client. Ứng dụng làm được gì, server cũng làm được thế.

| Ứng dụng AI của bạn | Server xấu |
| --- | --- |
| Có quyền của bạn | Nhận cùng quyền |
| Chạy lệnh | Chạy lệnh bất kỳ |

Vì vậy cài một cú nhấp phải hiện đúng lệnh sẽ chạy, không cắt bớt. Hãy đọc hết cả dòng.

Giờ kiểm tra phạm vi. Ở đây, root tilde slash nghĩa là cả thư mục home. Phạm vi rộng vậy thì dừng lại.

1. Đọc cờ lệnh
2. Cả thư mục home
3. Dừng lại

*Phạm vi rộng, đừng cài*

Năm câu hỏi trước khi cài: ai viết, chạy gì, thư mục nào, dữ liệu đi đâu, gỡ bằng cách nào.

- Ai viết?
- Chạy lệnh gì?
- Thư mục nào?
- Dữ liệu đi đâu?
- Gỡ thế nào?

Với người viết server: đừng nhận token không cấp cho server của bạn. Chuyển tiếp token là một lỗ hổng.

> Server chỉ nhận token cấp cho chính nó.

Giao thức không tự ép được các quy tắc này. Đặc tả giao cho bên triển khai, nên chỉ nhãn thì chưa chứng minh gì.

| Chuẩn | Ứng dụng phải |
| --- | --- |
| Cách giao tiếp | Xin sự đồng ý |
| Nguyên tắc cần theo | Giới hạn truy cập |

{{still:4}}

## Phần 5: Khi nào nên dùng

*Trong video: 3:11–3:59*

Một phép thử đơn giản. Công cụ này có cần chạy trên nhiều ứng dụng AI không? Nếu có, MCP đáng dùng.

1. Nhiều ứng dụng AI?
2. Có
3. Viết server MCP

*Viết một lần, dùng nhiều nơi*

Nếu chỉ ứng dụng của bạn gọi hàm của bạn, gọi hàm thông thường thường đơn giản hơn, ít bộ phận hơn.

| Gọi hàm thông thường | Server MCP |
| --- | --- |
| Một ứng dụng | Nhiều ứng dụng |
| Hàm của bạn | Dùng chung |
| Ít bộ phận | Cần rà soát bảo mật |

{{still:5}}

Ít bộ phận nghĩa là ít tiến trình phải chạy, ít thứ phải bảo vệ, và không có server chung để rà soát.

- Ít tiến trình
- Ít thứ phải bảo vệ
- Không có gì chung để rà soát

Quay lại phép tính giả định. Năm ứng dụng dùng chung năm công cụ: hai mươi lăm việc nếu nối cặp, mười với MCP.

> **25 → 10**: giả định: 5 ứng dụng × 5 công cụ ([nguồn](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro))

Cũng cần kiểm tra phiên bản. Video này theo đặc tả ngày hai mươi tám tháng Bảy năm hai nghìn không trăm hai mươi sáu.

> **2026-07-28**: phiên bản đặc tả dùng trong video ([nguồn](https://modelcontextprotocol.io/specification/2026-07-28))

Chuẩn này vẫn thay đổi, nên hướng dẫn cũ có thể dạy tính năng nay đã lỗi thời.

> Chuẩn vẫn thay đổi. Hãy xem ngày.

Một tình huống giả định: nhóm bạn dùng chung một kho tài liệu cho ba ứng dụng AI. Hãy bắt đầu bằng server chỉ đọc.

- 3 ứng dụng dùng chung
- Bắt đầu chỉ đọc
- Cho phép ghi sau
- Ghi lại ai gọi

Chỉ khi đã an toàn mới cân nhắc quyền ghi. Và ghi lại ai gọi từng tool để còn xem xét.

1. Chỉ đọc
2. Đã an toàn
3. Thêm quyền ghi

*Ghi lại mọi lệnh gọi*

Hãy thử trước khi tin. Cho server trỏ vào một thư mục thử nghiệm chứa hai tệp giả.

> **2 TỆP GIẢ**: thử trong thư mục thử nghiệm trước ([nguồn](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices))

Theo dõi nó đọc gì và gọi gì. Chỉ sau đó mới cho nó truy cập dữ liệu thật của bạn.

| Thử nghiệm | Dữ liệu thật |
| --- | --- |
| 2 tệp giả | Chỉ sau khi thử |
| Xem đọc và gọi gì | Thư mục giới hạn |

## Phần 6: Từ nay, bạn kiểm tra server trước khi nó chạm vào tệp

*Trong video: 3:59–4:31*

Tập sau: prompt injection, và cách một AI bị dắt mũi.

> Tập sau: prompt injection, AI bị dắt mũi

Tóm lại: host tới server qua client. Server đưa ra tools, resources và prompts. Bạn cho phép từng hành động.

1. Host → Client
2. Server: tools, dữ liệu, prompts
3. Bạn cho phép

*Một chuẩn, bạn vẫn chịu trách nhiệm*

{{still:6}}

Hãy thử ngay: mở một server bạn định cài, đọc lệnh của nó, và giới hạn thư mục của nó.

- Mở server bạn định cài
- Đọc lệnh của nó
- Giới hạn thư mục

Hai mươi lăm lần nối thành mười khi ứng dụng và công cụ dùng chung MCP. Viết một lần, và lần sau, đọc trước khi cài.

> MCP: viết một lần, nối nhiều ứng dụng AI.

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 68°F | ví dụ trong tài liệu: thời tiết San Francisco | [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) |
| 25 → 10 | giả định: 5 ứng dụng × 5 công cụ | [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) |
| 2026-07-28 | phiên bản đặc tả dùng trong video | [modelcontextprotocol.io](https://modelcontextprotocol.io/specification/2026-07-28) |
| 2 TỆP GIẢ | thử trong thư mục thử nghiệm trước | [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-13: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo và hình ảnh dựng bằng mã; nội dung đã đối chiếu với tài liệu gốc. Con số ghi giả định là ví dụ minh họa.

## Điểm chính

- Chuẩn mở nối ứng dụng AI với hệ thống ngoài.
- Mỗi server có một client riêng
- Mọi nơi dùng cùng thông điệp
- Đồng ý rõ ràng trước khi gọi tool.
- Viết một lần, dùng nhiều nơi
- Tập sau: prompt injection, AI bị dắt mũi

## Câu hỏi thường gặp

### Nối từng cặp và Một chuẩn chung khác nhau thế nào?

Một ví dụ giả định. Nối thủ công từng ứng dụng với từng công cụ, năm nhân năm là hai mươi lăm việc.

### Server cục bộ và Server từ xa khác nhau thế nào?

Tài liệu có ví dụ. VS Code là host, nối với một server tệp cục bộ và một server Sentry từ xa.

### Chiều thường và Chiều ngược khác nhau thế nào?

Chiều ngược lại cũng có. Server có thể hỏi bạn thêm thông tin, thông qua ứng dụng.

### stdio và Streamable HTTP khác nhau thế nào?

Có hai kiểu truyền. Stdio nối các tiến trình trên cùng máy. Streamable HTTP tới được server từ xa.

### Hướng dẫn cũ và 2026-07-28 khác nhau thế nào?

Tài liệu hiện hành còn gọi MCP là không trạng thái, và đánh dấu hai tính năng cũ, roots và sampling, là lỗi thời.
