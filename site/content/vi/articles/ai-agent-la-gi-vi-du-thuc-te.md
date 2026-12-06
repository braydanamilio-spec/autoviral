---
id: ai-agents-examples
title: Ví dụ AI agent thực tế: 4 trường hợp dễ hiểu cho người mới
description: AI agent là gì và trông ra sao khi làm việc thật? Xem 3 ví dụ agent nhỏ hữu ích, 1 agent không nên tồn tại và cách tự đánh giá trước khi thử.
date: 2026-12-28
publish_at: 2026-12-28T01:00
order: 115
category: agents-tools
tags: AI agent|ví dụ thực tế|người mới
tagkeys: ai-agents|examples|beginners
flow: Mục tiêu nhỏ>Chọn công cụ>Agent thử và kiểm tra>Bạn duyệt>Chạy lại
glance: Agent là gì=Mô hình AI + công cụ + vòng lặp|Hợp với=Việc lặp lại, có bước rõ ràng|Luôn cần=Người duyệt trước hành động không đảo ngược
anchors: AI agent là gì|ví dụ AI agent|ví dụ agent thực tế|agent làm việc thật|agent nhỏ hữu ích
sources: Anthropic - Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;n8n Docs|https://docs.n8n.io/;;Claude Code - How Claude remembers your project|https://code.claude.com/docs/en/memory;;Model Context Protocol|https://modelcontextprotocol.io/
related: agents, mcp, agent-skills, mcp-server-tutorial, n8n-tutorial-beginners
level: Người mới bắt đầu
verified: 2026-12-02
value: Bảng chọn workflow hay agent, mẫu giao việc chỉ đọc cho agent kèm luật ghi KHÔNG RÕ để chép ngay, và bài thử đếm lỗi sai mà vẫn tự tin làm trong một buổi chiều.
format: story-case
opening: question
---

Trong số việc vặt lặp lại mỗi tuần của bạn, việc nào một AI agent làm thay được ngay hôm nay, và việc nào bạn sẽ hối hận nếu giao đi? Phần lớn bài viết về **AI agent là gì** và ví dụ thực tế chỉ trả lời vế đầu. Bài này trả lời cả hai vế: trước hết là một tình huống minh họa, sau đó là phần giải thích vì sao kết quả lại chia đôi như vậy.

Nếu bạn cần định nghĩa trước, hãy đọc [AI agent là gì và cách hoạt động](@guide:agents) rồi quay lại. Nói ngắn gọn, theo bài [xây dựng agent hiệu quả](https://www.anthropic.com/engineering/building-effective-agents) của Anthropic: *workflow* chạy theo các bước bạn viết sẵn, còn *agent* tự quyết bước tiếp theo và cách dùng công cụ. Bài đó cũng khuyên bắt đầu từ cách đơn giản nhất mà vẫn chạy được, và chỉ cho thêm quyền tự chủ khi việc đó rõ ràng có lợi.

## Tình huống minh họa

Đây là tình huống tưởng tượng, không phải kết quả chúng tôi đo được. Chị Mai, chủ một studio thiết kế nhỏ, có bốn ý tưởng muốn giao cho agent:

1. Phân loại biên lai trong tuần vào một bảng tính.
2. Biến ghi chú cuộc họp rời rạc thành danh sách việc cần làm.
3. Quét thư mục bản nháp để tìm đường link hỏng.
4. Tự trả lời mọi email của khách hàng.

Ba ý đầu rất hợp để làm agent nhỏ. Ý thứ tư thì không nên dựng theo cách chị đang hình dung. Phần dưới giải thích vì sao, kèm những mẫu bạn có thể chép về dùng.

## Phân tích 1: ba ý tưởng tốt giống nhau ở đâu

Đặt bốn ý tưởng cạnh nhau, quy luật hiện ra khá rõ.

| Ý tưởng | Đầu vào | Nếu sai thì sao | Kết luận |
| --- | --- | --- | --- |
| Phân loại biên lai | Tệp do bạn kiểm soát | Một con số sai trong bảng | Agent đầu tiên tốt |
| Ghi chú thành việc cần làm | Văn bản của chính bạn | Sót hoặc bịa một việc | Tốt, nếu bắt trích câu gốc |
| Quét link hỏng | Bản nháp của bạn | Mất thời gian | Tốt, giữ ở chế độ chỉ đọc |
| Tự trả lời khách | Tin nhắn từ bên ngoài | Mất uy tín, lộ dữ liệu | Bỏ, chỉ soạn nháp |

Agent nào đạt cũng có đủ bốn phần: mục tiêu gói trong một câu, vài công cụ, giới hạn rõ về những gì nó được động vào, và một bước để người duyệt trước mọi hành động không thể hoàn tác. Ba ý tưởng an toàn còn giống nhau ở một điểm: chúng đọc tài liệu của chính bạn và ghi kết quả vào chỗ bạn sẽ xem trước tiên, trước khi người khác thấy.

## Phân tích 2: dựng từng agent an toàn ra sao

**Agent phân loại biên lai.** Nó đọc từng tệp trong một thư mục riêng, trích ngày, nơi bán, số tiền và gợi ý nhóm chi phí, rồi ghi mỗi biên lai một dòng. Chỉ cấp quyền vào đúng thư mục đó, cố định các cột, và thêm cột "cần xem lại" để nó đánh dấu mỗi khi chưa chắc. Nó hay vấp ở ảnh mờ, ngoại tệ lạ và tổng tiền đã cộng tiền boa, vì mô hình có thể đoán bừa thay vì nhận là không biết. Cách chữa là một luật cứng: không đọc được thì ghi KHÔNG RÕ, tuyệt đối không ước chừng. Bài về [AI bịa thông tin](@guide:hallucination) giải thích vì sao luật này quan trọng.

**Agent ghi chú thành việc cần làm.** Nó biến bản chép lời cuộc họp thành các đầu việc, và chỉ ghi người phụ trách, hạn chót khi cuộc họp có nói rõ. Đây là agent đầu tay rất hợp, vì đầu vào là văn bản bạn đã có và kết quả dễ so lại với nguồn. Hãy bắt nó trích câu gốc cho từng việc, ghi "không nói rõ" khi chưa ai nhận việc, và thời gian đầu thì bạn tự gửi việc cho đồng nghiệp. Với bản chép lời dài, hãy xem [cửa sổ ngữ cảnh](@guide:context) để biết khi nào nên chia nhỏ đầu vào.

**Agent quét link và tệp.** Nó mở thư mục bản nháp, tìm mọi đường link, thử từng link xem còn phản hồi không rồi báo lại các link hỏng. Công cụ như [Claude Code](@guide:claude-code) được làm ra đúng cho vòng lặp đọc, chạy, báo cáo này. Về lâu dài bạn sẽ muốn ghi quy ước dự án vào một tệp ghi chú, và [trang bộ nhớ của Claude Code](https://code.claude.com/docs/en/memory) hướng dẫn cách làm. Ví dụ này dạy nguyên tắc an toàn quan trọng nhất: bắt đầu ở chế độ chỉ đọc. Cho nó báo cáo trước, sau đó mới đề xuất sửa, và bạn xem phần thay đổi trước khi chấp nhận.

## Phân tích 3: vì sao ý thứ tư thất bại

Một agent đọc mọi tin nhắn của khách rồi tự trả lời sẽ dính cùng lúc cả ba yếu tố rủi ro nhất:

- **Hành động không thể hoàn tác**: email đã gửi thì không thu lại được.
- **Đầu vào mở**: khách có thể viết bất cứ gì, kể cả những dòng chữ cố ý điều khiển mô hình (prompt injection).
- **Hậu quả lớn**: báo sai giá, hứa sai hoặc giọng điệu lệch có thể làm hỏng một mối quan hệ.

Cách tốt hơn là để agent soạn thư trả lời vào thư mục nháp, gắn cờ tin khẩn và chờ bạn bấm gửi. Tài liệu n8n gọi cách này là [người duyệt trong vòng lặp](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools) (human-in-the-loop): trước khi một lời gọi công cụ chạy, một người duyệt hoặc từ chối nó qua Slack, Gmail hay Telegram. Bài [dùng AI an toàn](@guide:safety) đi sâu hơn về các nguyên tắc này.

## Đi sâu hơn: workflow hay agent, và mẫu giao việc dán được ngay

Đa số việc vặt không cần một agent được tự do hành động. Bạn có thể chọn theo bảng dưới, dựa trên cách phân biệt trong bài của Anthropic.

| Nếu các bước... | Hãy dựng... | Vì sao |
| --- | --- | --- |
| Luôn theo một thứ tự (đọc tệp, trích dữ liệu, ghi dòng) | Quy trình cố định (workflow), bên trong có một lời gọi mô hình | Rẻ hơn, kết quả lặp lại được, dễ gỡ lỗi |
| Cùng mục tiêu, nhưng đường đi tùy vào thứ nó gặp | Agent với ít công cụ và giới hạn số bước | Đáng bỏ thêm chi phí và chấp nhận kết quả dao động để đổi lấy sự linh hoạt |
| Liên quan tiền, khách hàng hoặc xóa dữ liệu | Workflow hoặc agent chỉ soạn nháp, kèm bước duyệt | Hành động sai thì không gỡ lại được |

Dưới đây là mẫu giao việc dùng lại được cho agent phân loại biên lai. Dán nó làm system prompt và thay các chỗ trong ngoặc nhọn.

```text
Mục tiêu: đọc từng biên lai trong <THƯ MỤC> và xuất một dòng CSV.
Cột: ngay (YYYY-MM-DD), noi_ban, tong_tien, don_vi, nhom, can_xem_lai.
Quy tắc:
- Chỉ dùng nội dung tệp. Không ước chừng, không suy đoán.
- Giá trị mờ hoặc thiếu: ghi KHONG_RO và đặt can_xem_lai=co.
- Không di chuyển, đổi tên hay xóa tệp nào.
- Dừng sau <20> tệp và báo đã ghi bao nhiêu dòng.
```

Những lỗi gặp đi gặp lại:

- **Không giới hạn số bước.** Agent kẹt trong vòng lặp với một công cụ bị lỗi có thể đốt cả thời gian lẫn tiền phí sử dụng. Hãy đặt số bước tối đa.
- **Cấp công cụ rộng "phòng khi cần".** Mỗi công cụ thừa là thêm một chỗ cho kẻ xấu tấn công.
- **Tin vào dòng "xong hết rồi".** Đó là lời tuyên bố, không phải bằng chứng. Hãy đối chiếu vài dòng với bản gốc.
- **Nội dung lạ đặt cạnh công cụ mạnh.** Email, trang web, tài liệu được chia sẻ có thể chứa câu lệnh cài sẵn nhắm vào mô hình (prompt injection). Đừng để nội dung bạn không kiểm soát nằm chung một agent với công cụ gửi, xóa hay thanh toán.

**Khi nào lời khuyên này không áp dụng.** Nếu việc hoàn toàn xác định, như đổi tên tệp theo một mẫu cố định, một đoạn script thường an toàn hơn bất kỳ agent nào. Còn trong môi trường có quy định chặt như bảng lương hay hồ sơ y tế, chính sách của tổ chức đứng trước mọi mẹo ở đây.

## Trao công cụ cho agent

Agent hữu ích hơn khi kết nối được với hệ thống thật, và đã có chuẩn chung giúp việc này dễ hơn. [Model Context Protocol](https://modelcontextprotocol.io/) là chuẩn mở để kết nối ứng dụng AI với công cụ và dữ liệu; bài [MCP là gì](@guide:mcp) cho thấy một MCP server cung cấp hành động ra sao, còn [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial) chỉ cách tự dựng một cái. Nếu thích công cụ kéo thả, [n8n cho người mới](@guide:n8n-tutorial-beginners) nối mô hình với ứng dụng gần như không cần mã, và [tài liệu n8n](https://docs.n8n.io/) có đủ chi tiết. Với cả hai hướng:

1. Cấp quyền tối thiểu cần thiết, tốt nhất là chỉ đọc.
2. Dùng tài khoản hoặc token riêng với quyền hẹp.
3. Ghi nhật ký mọi hành động để biết đã xảy ra gì.
4. Giữ bước người duyệt trước mọi việc gửi, xóa hoặc trả tiền.

Danh sách công cụ và tính năng đổi rất nhanh, nên hãy xem tài liệu hiện hành của từng sản phẩm trước khi dựa vào một khả năng nào đó.

## Thử trước khi tin

Cho agent chạy mười lần trên các ví dụ thật mà bạn đã biết đáp án. Đếm số lần nó đúng, số lần nó nói "không chắc" và số lần nó sai mà vẫn tự tin. Con số cuối mới quan trọng: một tổng tiền sai mà ghi rất tự tin gây hại hơn mười ô KHÔNG RÕ trung thực. Ghi lại cả thời gian bạn bỏ ra để giám sát: agent tiết kiệm mười phút mà bắt bạn mất mười phút kiểm tra thì chưa có lợi gì. Muốn biến mục tiêu mơ hồ thành chỉ dẫn rõ ràng, hãy đọc [hướng dẫn viết prompt](@guide:prompts), vì đó là phần lớn công sức để có một agent tốt.

Muốn thiết kế agent của riêng mình? Hãy tải [checklist thiết kế agent](@res:agents) miễn phí và rà lần lượt mục tiêu, công cụ, giới hạn và điểm duyệt trước khi bắt tay dựng.

## Những điều cần nhớ

- Một agent nhỏ tốt có một mục tiêu rõ, vài công cụ và giới hạn chắc chắn.
- Đi theo thứ tự: chỉ đọc, rồi soạn nháp, rồi mới cho hành động.
- Giữ người duyệt trước khi gửi, xóa hay trả tiền.
- Bắt agent ghi "không rõ" thay vì đoán, và đối chiếu với nguồn.
- Bỏ ý tưởng tự trả lời người ngoài; hãy soạn nháp rồi duyệt.
- Đo số lần sai mà vẫn tự tin, không chỉ độ chính xác trung bình.

## Câu hỏi thường gặp

### Có những ví dụ đơn giản nào về AI agent?

Ví dụ: agent phân loại biên lai vào bảng tính, agent biến ghi chú cuộc họp thành việc cần làm có trích câu gốc, và agent tìm link hỏng trong thư mục bản nháp. Mỗi agent có một mục tiêu, quyền hạn hẹp và kết quả dễ kiểm tra.

### Chatbot có phải là AI agent không?

Không hẳn. Chatbot trả lời từng câu hỏi, còn agent có thể làm nhiều bước để đạt mục tiêu, dùng công cụ và xử lý theo kết quả nhận được. Nhiều sản phẩm có cả hai, nên hãy xem hệ thống có tự hành động được không, chứ không chỉ biết trò chuyện.

### Tôi có thể dựng AI agent mà không cần viết mã không?

Thường là được. Công cụ tự động hóa kéo thả như n8n cho phép nối mô hình với ứng dụng và thêm bước duyệt mà gần như không cần viết mã. Với việc cần linh hoạt hơn, sau này bạn có thể học thêm chút script, nhưng công cụ không cần mã đã đủ để bạn học được rất nhiều.

### AI agent có an toàn khi dùng với tài khoản của tôi không?

Có thể, nếu bạn giới hạn những gì nó được truy cập. Dùng quyền hẹp, token riêng, ưu tiên chỉ đọc và để người duyệt các hành động nhạy cảm. Đừng bao giờ đưa cho agent tài khoản quản trị chính của bạn.

### Người mới nên dựng AI agent nào đầu tiên?

Chọn một việc chỉ đọc trên tệp bạn kiểm soát, như biến ghi chú thành việc cần làm hoặc liệt kê link hỏng. Đầu vào là của bạn, kết quả dễ kiểm tra, và nếu sai thì thiệt hại nhỏ. Chỉ cấp thêm quyền khi nó đã chứng tỏ là đáng tin.
