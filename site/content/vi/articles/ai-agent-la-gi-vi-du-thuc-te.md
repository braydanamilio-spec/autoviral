---
id: ai-agents-examples
title: AI agent là gì? 4 ví dụ thực tế dễ hiểu cho người mới
description: AI agent là gì và trông ra sao khi làm việc thật? Xem 3 ví dụ agent nhỏ hữu ích, 1 agent không nên tồn tại và cách tự đánh giá trước khi thử.
date: 2026-12-17
publish_at: 2026-12-17T01:00
order: 115
category: agents-tools
tags: AI agent|ví dụ thực tế|người mới
tagkeys: ai-agents|examples|beginners
flow: Mục tiêu nhỏ>Chọn công cụ>Agent thử và kiểm tra>Bạn duyệt>Chạy lại
glance: Agent là gì=Mô hình AI + công cụ + vòng lặp|Hợp với=Việc lặp lại, có bước rõ ràng|Luôn cần=Người duyệt trước hành động không đảo ngược
anchors: AI agent là gì|ví dụ AI agent|ví dụ agent thực tế|agent làm việc thật|agent nhỏ hữu ích
sources: Anthropic - Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;n8n Docs|https://docs.n8n.io/;;Claude Code - How Claude remembers your project|https://code.claude.com/docs/en/memory;;Model Context Protocol|https://modelcontextprotocol.io/
related: agents, mcp, mcp-server-tutorial, n8n-tutorial-beginners
level: Người mới bắt đầu
verified: 2026-12-02
value: A workflow-vs-agent decision table, a copy-paste one-page agent spec template (goal, tools, permissions, stop rules, approval points) and a three-condition rule for when an agent must not hold send or pay permissions.
---

Chị Lan phụ trách một nhóm nhỏ làm nội dung. Sáng thứ Hai nào chị cũng mất gần một tiếng để làm cùng một việc: mở hộp thư chung, đọc từng email, đoán xem cái nào là báo giá, cái nào là phản hồi, cái nào là thư rác, rồi chép tiêu đề vào bảng theo dõi. Một đồng nghiệp bảo: "Sao chị không nhờ một AI agent làm?" Chị gật đầu cho qua, nhưng thật ra chị chưa hiểu **AI agent là gì**, và nó khác gì so với việc dán email vào ChatGPT.

Bài này trả lời câu hỏi đó bằng ví dụ thực tế thay vì định nghĩa trừu tượng. Bạn sẽ thấy ba agent nhỏ làm những việc vặt có thật, một agent "không nên tồn tại" để biết ranh giới ở đâu, và một bộ câu hỏi đơn giản để tự quyết định việc nào của bạn đáng giao cho agent.

## AI agent là gì, nói ngắn gọn

Chatbot trả lời một tin nhắn rồi dừng. **AI agent** thì theo đuổi một mục tiêu qua nhiều bước: nó quyết định làm gì tiếp theo, gọi **công cụ** (đọc tệp, tìm kiếm, gửi yêu cầu tới một dịch vụ), xem kết quả rồi tiếp tục cho đến khi xong hoặc cần hỏi bạn. Nếu muốn đọc kỹ hơn về cơ chế bên trong, hãy xem bài [AI agent là gì và cách hoạt động](@guide:agents).

Anthropic, trong [bài viết về cách xây dựng agent hiệu quả](https://www.anthropic.com/engineering/building-effective-agents), phân biệt hai kiểu: *workflow* là các bước do lập trình viên định sẵn, còn *agent* là hệ thống để mô hình tự điều khiển quy trình và cách dùng công cụ. Họ cũng khuyên nên bắt đầu bằng thiết kế đơn giản nhất còn chạy được, vì agent thường tốn thêm thời gian, chi phí và có thể nhân lỗi lên qua nhiều bước. Đây là lời khuyên rất đáng nhớ khi bạn xem các ví dụ dưới đây.

### Ba thành phần bạn sẽ thấy trong mọi ví dụ

- **Mô hình**: bộ não suy luận, ví dụ Claude, ChatGPT hay Gemini.
- **Công cụ**: những "bàn tay" như đọc thư mục, tìm web, ghi vào bảng tính. Chuẩn kết nối công cụ phổ biến hiện nay là [MCP](@guide:mcp), có tài liệu mở tại [modelcontextprotocol.io](https://modelcontextprotocol.io/).
- **Vòng lặp và giới hạn**: agent làm, kiểm tra, làm tiếp, nhưng chỉ trong phạm vi quyền bạn cấp.

## Ba agent nhỏ làm việc vặt có thật

### Ví dụ 1: Agent phân loại hộp thư chung

Quay lại chị Lan. Một agent phân loại email đơn giản có thể làm thế này: đọc từng thư mới, gắn nhãn (báo giá, phản hồi, thư rác, cần người xử lý), rồi ghi tiêu đề và nhãn vào một bảng tính. Nó **không gửi gì ra ngoài**. Việc duy nhất nó thay đổi là thêm nhãn và thêm một dòng vào bảng.

Vì sao đây là ví dụ tốt?

1. Mục tiêu hẹp và đo được: thư nào gắn nhãn sai thì chị nhìn thấy ngay.
2. Hành động rủi ro thấp: gắn nhãn sai rất dễ sửa.
3. Có chỗ cho con người: thư gắn "cần người xử lý" vẫn do chị đọc.

Nếu bạn muốn dựng thứ này mà không cần viết mã, các công cụ tự động hóa như n8n (xem [tài liệu n8n](https://docs.n8n.io/)) làm được; bài [hướng dẫn n8n cho người mới](@guide:n8n-tutorial-beginners) giải thích từng khối. Lưu ý trung thực: phiên bản chỉ có nhãn và bảng tính thực ra gần với *workflow có một bước AI* hơn là agent tự chủ hoàn toàn, và với việc này như vậy là đủ, thậm chí tốt hơn.

### Ví dụ 2: Agent trợ lý lập trình đọc và sửa dự án

Ví dụ phổ biến nhất của agent thật sự là công cụ lập trình như Claude Code. Bạn nói: "Hàm tính phí vận chuyển đang trả sai khi đơn trên một kiện, hãy tìm và sửa." Agent sẽ tự mở các tệp liên quan, đọc mã, đề xuất chỉnh sửa, chạy bộ kiểm thử, thấy một bài lỗi, sửa tiếp, chạy lại. Đó chính là vòng lặp: hành động, quan sát, điều chỉnh.

Điều làm nó dùng được là **bạn duyệt từng bước**: công cụ hỏi trước khi sửa tệp hoặc chạy lệnh, và bạn xem được thay đổi trước khi giữ lại. Nếu bạn mới làm quen, bài [Claude Code cho người mới](@guide:claude-code) là điểm xuất phát tốt. Về lâu dài, bạn sẽ muốn ghi các quy ước dự án vào một tệp ghi chú để agent không phải hỏi lại mỗi phiên; tài liệu chính thức về việc này là [trang bộ nhớ dự án của Claude Code](https://code.claude.com/docs/en/memory).

### Ví dụ 3: Agent nghiên cứu tài liệu nội bộ

Một cửa hàng nhỏ có thư mục chứa chính sách đổi trả, bảng giá, hướng dẫn sản phẩm. Nhân viên mới cứ hỏi đi hỏi lại. Một agent nghiên cứu được cấp quyền **chỉ đọc** thư mục này: nhận câu hỏi, tìm đoạn liên quan, trả lời kèm tên tệp nguồn. Cách làm phía sau thường là RAG, bạn có thể thử từng bước trong bài [RAG thực hành](@guide:rag-hands-on-tutorial), và nếu muốn agent mở rộng sang nhiều nguồn dữ liệu thì xem [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial).

Điểm mấu chốt là **trích nguồn**. Một câu trả lời không dẫn nguồn là câu trả lời bạn phải tự kiểm chứng lại từ đầu, và khi đó agent không tiết kiệm được gì.

### Ví dụ 4: Agent không nên tồn tại

Bây giờ là ví dụ ngược. Một chủ shop nghĩ: "Cho agent toàn quyền trên hộp thư và tài khoản ngân hàng, tự đọc yêu cầu của khách, tự trả lời, tự hoàn tiền cho nhanh." Nghe hấp dẫn, nhưng đây là thiết kế nên tránh, vì ba lý do:

- **Hành động không đảo ngược**: tiền đã chuyển đi hoặc email đã gửi thì không thu lại được.
- **Nội dung không đáng tin**: email của người lạ có thể chứa những dòng chữ cố tình "ra lệnh" cho AI, hiện tượng gọi là prompt injection.
- **Không ai chịu trách nhiệm rõ ràng** khi agent trả lời sai hoặc hoàn tiền nhầm.

Cách sửa không phải là bỏ ý tưởng mà là thu hẹp: agent chỉ **soạn nháp** trả lời và **đề xuất** hoàn tiền, còn người thật bấm duyệt. Bài [dùng AI an toàn](@guide:safety) đi sâu vào những nguyên tắc này.

Bảng so sánh nhanh bốn ví dụ:

| Ví dụ | Quyền cần có | Rủi ro | Cần người duyệt? |
| --- | --- | --- | --- |
| Phân loại hộp thư | Đọc thư, ghi nhãn, ghi bảng | Thấp | Với thư "cần người xử lý" |
| Trợ lý lập trình | Đọc và sửa tệp trong dự án | Trung bình | Có, từng thay đổi và lệnh |
| Nghiên cứu tài liệu | Chỉ đọc một thư mục | Thấp | Kiểm tra nguồn dẫn |
| Agent toàn quyền tiền bạc | Gửi thư, chuyển tiền | Cao | Bắt buộc, nên tránh thiết kế này |

## Cách chọn việc đầu tiên cho agent của bạn

Đừng bắt đầu bằng "AI sẽ làm gì cho tôi?". Hãy bắt đầu từ danh sách việc vặt lặp lại, rồi lọc bằng bốn câu hỏi:

1. Việc này có các bước tương đối rõ ràng và lặp lại không?
2. Nếu agent làm sai, hậu quả có sửa được không?
3. Agent có thể làm chỉ với quyền đọc hoặc quyền rất hẹp không?
4. Bạn có kiểm tra nhanh được kết quả không?

Nếu cả bốn câu đều "có", đó là ứng viên tốt. Chỉ cần một câu "không", hãy giữ người ở giữa hoặc đừng tự động hóa việc đó. Khi thử, hãy bắt đầu với dữ liệu không nhạy cảm, bật xác nhận thủ công, và mở rộng quyền từng chút một. Bộ danh sách kiểm tra thiết kế agent có sẵn bên dưới sẽ giúp bạn không bỏ sót bước nào.

## Đi sâu: workflow hay agent, và bản đặc tả một trang

**Khi nào chọn gì?** Dựa trên cách phân biệt của Anthropic trong bài đã dẫn, hãy hỏi: các bước có biết trước không?

| Tình huống | Chọn | Vì sao |
| --- | --- | --- |
| Các bước cố định, chỉ một bước cần AI (phân loại, tóm tắt) | Workflow | Dễ kiểm thử, chi phí ổn định, hành vi dự đoán được |
| Số bước không biết trước (sửa lỗi trong mã, nghiên cứu nhiều nguồn) | Agent | Cần mô hình tự quyết bước kế tiếp |
| Việc gây hậu quả tiền bạc hoặc pháp lý | Workflow có bước người duyệt | Agent càng tự chủ, càng khó đoán và khó gỡ lỗi |

Agent thường gọi mô hình nhiều lần cho một việc, nên tốn thời gian và chi phí hơn một lần gọi duy nhất; lỗi ở bước đầu cũng có thể lan sang các bước sau. Đó là lý do lời khuyên "bắt đầu đơn giản" là lời khuyên về kỹ thuật chứ không chỉ về thận trọng.

**Quy tắc ba điều kiện.** Một agent trở nên nguy hiểm khi hội đủ cả ba: (1) đọc nội dung không đáng tin (email, trang web của người lạ), (2) truy cập dữ liệu riêng tư, và (3) có thể gửi thứ gì đó ra ngoài (thư, yêu cầu mạng, chuyển tiền). Hãy cắt ít nhất một trong ba. Agent phân loại thư ở Ví dụ 1 an toàn vì thiếu điều kiện (3).

**Bản đặc tả một trang, điền trước khi dựng bất kỳ agent nào** (thay phần trong ngoặc vuông):

```
MỤC TIÊU (một câu, đo được): [ví dụ: gắn nhãn 100% thư mới trong hộp thư chung]
ĐẦU VÀO TIN CẬY / KHÔNG TIN CẬY: [tệp nội bộ / thư người lạ]
CÔNG CỤ ĐƯỢC DÙNG: [đọc thư, ghi nhãn, ghi bảng]
CÔNG CỤ CẤM: [gửi thư, xóa, chuyển tiền]
QUYỀN TỐI THIỂU: [chỉ đọc thư mục X]
ĐIỂM DỪNG: [không chắc chắn, hoặc quá N bước, thì dừng và hỏi người]
CẦN NGƯỜI DUYỆT TRƯỚC KHI: [mọi hành động không đảo ngược]
CÁCH KIỂM TRA: [mỗi sáng xem 10 kết quả ngẫu nhiên; đo tỉ lệ sai]
NHẬT KÝ: [nơi lưu mọi hành động của agent]
```

**Lỗi hay gặp:** giao mục tiêu mơ hồ ("quản lý hộp thư"), cấp quyền rộng vì "cho tiện", không đặt giới hạn số bước nên agent chạy lặp, và không xem nhật ký nên không biết nó đã làm gì.

**Khi lời khuyên này không áp dụng:** với việc làm một lần trong vài phút, tự làm hoặc dán vào chatbot nhanh hơn việc đặc tả. Với nhóm đã có quy trình kiểm soát truy cập và kiểm toán chặt, các quy tắc trên chỉ là điểm xuất phát; hãy theo chính sách của tổ chức.

Một điều cần nói thẳng: các công cụ và tính năng agent thay đổi rất nhanh. Tên gọi, giá và giới hạn có thể khác khi bạn đọc bài này, nên hãy luôn kiểm tra trang tài liệu hiện hành của công cụ bạn chọn. Cái bền hơn là cách nghĩ: mục tiêu hẹp, quyền hẹp, kiểm tra dễ, người duyệt ở các điểm quan trọng.

Muốn bắt đầu có hệ thống? Hãy tải [danh sách kiểm tra thiết kế agent](@res:agents) và đi qua từng mục với việc đầu tiên bạn chọn.

## Tóm tắt nhanh

- AI agent theo đuổi một mục tiêu qua nhiều bước, dùng công cụ và tự quyết định bước tiếp theo, khác với chatbot chỉ trả lời một lượt.
- Ví dụ tốt thường hẹp: phân loại email, trợ lý lập trình có duyệt, tra cứu tài liệu chỉ đọc.
- Nhiều thứ gọi là agent thực ra là workflow có một bước AI, và như vậy thường là đủ.
- Tránh agent có toàn quyền với tiền bạc hoặc gửi thư; để AI soạn nháp, người duyệt.
- Chọn việc đầu tiên bằng bốn câu hỏi: lặp lại, sửa được, quyền hẹp, kiểm tra nhanh.

## Câu hỏi thường gặp

### AI agent là gì và khác chatbot ở điểm nào?

Chatbot trả lời một tin nhắn rồi chờ bạn. AI agent nhận một mục tiêu, tự chia thành các bước, dùng công cụ như đọc tệp hay tìm kiếm, xem kết quả rồi quyết định bước kế tiếp. Ranh giới không phải lúc nào cũng rõ, vì nhiều sản phẩm nằm giữa hai loại.

### Có ví dụ AI agent nào tôi dùng được ngay hôm nay không?

Có. Công cụ lập trình như Claude Code là ví dụ phổ biến, và nhiều ứng dụng AI đã cho phép bật tìm kiếm web hoặc kết nối dịch vụ. Với người không viết mã, bạn có thể dựng quy trình đơn giản bằng n8n. Tính năng và gói dùng thay đổi liên tục, nên hãy xem trang chính thức của từng công cụ.

### Tôi có cần biết lập trình để dùng AI agent không?

Không bắt buộc cho các việc đơn giản, vì nhiều công cụ cho phép cấu hình bằng giao diện kéo thả. Tuy nhiên, hiểu logic từng bước và biết đọc thông báo lỗi sẽ giúp bạn rất nhiều khi có sự cố.

### AI agent có thay thế nhân viên không?

Các ví dụ trong bài cho thấy agent hiện hợp nhất với việc vặt có cấu trúc rõ ràng, còn phần phán đoán, quan hệ khách hàng và trách nhiệm vẫn cần người. Cách nhìn thực tế là agent gánh bớt việc lặp lại để bạn dành thời gian cho phần khó hơn.

### Làm sao để agent không làm bậy?

Cấp quyền tối thiểu, ưu tiên chỉ đọc, giữ bước xác nhận cho hành động gửi, xóa hoặc chuyển tiền, và không cho agent vừa đọc nội dung không đáng tin vừa có quyền gửi dữ liệu ra ngoài. Thử trước với dữ liệu không nhạy cảm và xem lại nhật ký những gì agent đã làm.
