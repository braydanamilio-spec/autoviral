---
id: video-agents
title: AI agent thực sự chạy thế nào (và vì sao 10 bước dễ hỏng)
description: AI agent thực sự chạy thế nào (và vì sao 10 bước dễ hỏng). Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-03
order: 900
category: basics
flow: Chatbot và agent khác gì>Mổ một lượt chạy>Bên trong: chi phí và độ tin cậy>Những cái bẫy thường gặp>Khi nào nên dùng agent
glance: Video=4:50, 7 chương|Nguồn=5 tài liệu gốc|Kiểm chứng=2026-12-03
sources: Building effective AI agents \ Anthropic|https://www.anthropic.com/research/building-effective-agents;;Tool use with Claude - Claude Platform Docs|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Function calling / OpenAI API|https://developers.openai.com/api/docs/guides/function-calling;;[2210.03629] ReAct: Synergizing Reasoning and Acting in Language Models|https://arxiv.org/abs/2210.03629;;How we built our multi-agent research system \ Anthropic|https://www.anthropic.com/research/multi-agent-research-system
level: Người mới bắt đầu
verified: 2026-12-03
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: ai-agent-thuc-su-chay-the-nao-va
status: draft_post
---

Giả sử AI làm đúng 95% mỗi bước. Vậy chuỗi 10 bước liên tiếp thì đúng bao nhiêu? Câu trả lời chỉ khoảng 60%. Đó là bài toán cốt lõi của AI agent, và hôm nay mình mổ xẻ nó.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Lộ trình hôm nay. Đầu tiên, agent khác chatbot ở đâu. Sau đó, mổ một lượt chạy từng bước. Rồi phần nâng cao: chi phí token và độ tin cậy. Cuối cùng là các bẫy hay gặp, và khi nào nên dùng agent.

## Phần 1: Chatbot và agent khác gì

*Trong video: 0:20–1:01*

Chatbot trả lời một câu rồi dừng. Bạn hỏi, nó đáp, và bạn tự làm bước tiếp theo. Agent thì nhận một mục tiêu. Nó tự chọn bước kế tiếp, tự gọi công cụ, và tự quyết khi nào xong.

| Chatbot | Agent |
| --- | --- |
| Một câu hỏi, một câu đáp | Nhận một mục tiêu |
| Bạn dẫn từng bước | Tự chọn bước kế tiếp |
| Không tự hành động | Gọi công cụ, tự dừng |

{{still:1}}

Anthropic chia hệ thống thành hai loại. Quy trình cố định là các bước viết sẵn bằng code, mô hình chỉ điền vào từng ô. Agent là khi chính mô hình quyết định đường đi và công cụ cần dùng. Khác biệt nằm ở chỗ ai cầm lái.

> Quy trình cố định: code cầm lái. Agent: mô hình cầm lái.

Cốt lõi của mọi agent là một vòng lặp. Mô hình nghĩ xem cần làm gì. Nó gọi một công cụ. Nó đọc kết quả. Rồi lặp lại cho đến khi đạt mục tiêu. Ý tưởng xen kẽ suy luận và hành động này được mô tả rõ trong một bài báo năm 2022.

1. Mục tiêu
2. Nghĩ
3. Gọi công cụ
4. Quan sát kết quả

*Lặp lại đến khi xong hoặc chạm giới hạn*

Một agent cần bốn thành phần. Một mô hình đủ giỏi suy luận. Một bộ công cụ có mô tả rõ ràng. Một lịch sử lưu kết quả các bước trước. Và một điều kiện dừng, để nó không chạy mãi.

- Mô hình suy luận tốt
- Công cụ có mô tả rõ
- Lịch sử các bước
- Điều kiện dừng

## Phần 2: Mổ một lượt chạy

*Trong video: 1:01–1:57*

Giờ mổ một lượt gọi công cụ thật. Bạn gửi câu hỏi kèm danh sách công cụ. Mô hình không tự chạy gì cả. Nó trả về một yêu cầu gọi công cụ, kèm tham số. App của bạn chạy công cụ, rồi gửi kết quả lại cho mô hình.

1. Câu hỏi + công cụ
2. Mô hình xin gọi công cụ
3. App chạy công cụ
4. Gửi kết quả lại

*Mô hình chỉ đề nghị. Code của bạn mới thực thi.*

{{still:2}}

Đây là điểm nhiều người hiểu sai. Agent không có tay chân riêng. Mọi hành động thật đều do code của bạn thực hiện. Nghĩa là bạn luôn có một chỗ để kiểm tra, chặn, hoặc xin xác nhận trước khi chạy.

> Mô hình đề nghị. Code của bạn quyết định chạy hay không.

Ví dụ: bạn giao việc tìm lỗi trong một dự án. Bước đầu, agent đọc danh sách file. Tiếp theo, nó mở file khả nghi. Rồi chạy kiểm thử. Cuối cùng, sửa code và chạy kiểm thử lại. Mỗi bước là một vòng của vòng lặp.

Có một chi tiết quan trọng. Kết quả mỗi bước được gửi lại vào lịch sử. Nên sau vài vòng, cửa sổ ngữ cảnh đầy lên rất nhanh. Agent chạy càng lâu, mỗi lượt gọi càng nặng.

Vậy agent dừng khi nào? Khi mô hình trả lời mà không xin gọi thêm công cụ. Khi chạm số vòng tối đa bạn đặt. Hoặc khi gặp một lỗi mà bạn quy định là phải dừng ngay.

- Không xin gọi thêm công cụ
- Chạm số vòng tối đa
- Gặp lỗi phải dừng

Danh sách công cụ cũng không miễn phí. Tên, mô tả và tham số của từng công cụ được tính là token đầu vào, ở mọi lượt gọi. Gắn 10 công cụ với mô tả dài là thêm một khoản phí cố định cho mỗi vòng.

> **CÔNG CỤ = TOKEN**: Định nghĩa công cụ tính vào token đầu vào ở mỗi lượt ([nguồn](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))

## Phần 3: Bên trong: chi phí và độ tin cậy

*Trong video: 1:57–2:59*

Quay lại câu hỏi đầu video. Giả sử mỗi bước đúng 95%, và các bước độc lập với nhau. Xác suất cả 10 bước đều đúng là 0,95 mũ 10. Kết quả xấp xỉ 60%.

> **0,95^10 ≈ 60%**: Giả định: mỗi bước đúng 95%, các bước độc lập ([nguồn](https://www.anthropic.com/research/building-effective-agents))

Kéo dài chuỗi ra 20 bước với cùng giả định, xác suất đúng hết chỉ còn khoảng 36%. Đó là lý do agent tốt luôn tự kiểm tra và sửa sai giữa chừng, thay vì chạy thẳng một mạch.

Giờ tính chi phí. Giả định lượt đầu gửi 5000 token. Mỗi bước thêm 2000 token kết quả công cụ, và cả lịch sử được gửi lại. Đến lượt thứ 10, một lần gửi đã là 23000 token. Cộng cả 10 lượt là 140000 token đầu vào.

1. Lượt 1: 5K token
2. Mỗi lượt +2K
3. Lượt 10: 23K
4. Tổng: 140K token

*5.000 × 10 + 2.000 × (0+1+…+9) = 140.000*

Giờ là số liệu thật. Anthropic công bố rằng trong dữ liệu của họ, agent thường dùng khoảng 4 lần token so với chat. Hệ nhiều agent dùng khoảng 15 lần. Đó là cái giá của sự tự chủ.

> **≈ 15×**: Token của hệ nhiều agent so với chat (agent đơn ≈ 4×) ([nguồn](https://www.anthropic.com/research/multi-agent-research-system))

Vậy khi nào chọn quy trình cố định, khi nào chọn agent? Quy trình cố định rẻ, nhanh, dễ kiểm thử, hợp việc rõ ràng. Agent linh hoạt hơn với việc mở, khó đoán trước số bước. Đổi lại là độ trễ, chi phí và lỗi cộng dồn.

| Quy trình cố định | Agent |
| --- | --- |
| Rẻ và nhanh | Linh hoạt với việc mở |
| Dễ kiểm thử | Tốn token, chậm hơn |
| Hợp việc rõ ràng | Lỗi có thể cộng dồn |

{{still:3}}

Kỹ sư làm gì để agent đáng tin hơn? Giới hạn số vòng lặp tối đa. Kiểm tra kết quả sau mỗi bước. Chạy công cụ trong môi trường cách ly. Và ghi nhật ký mọi lượt gọi, để soi lại khi có sự cố.

- Giới hạn số vòng lặp
- Kiểm tra sau mỗi bước
- Chạy trong môi trường cách ly
- Ghi nhật ký mọi lượt gọi

## Phần 4: Những cái bẫy thường gặp

*Trong video: 2:59–3:49*

Bẫy nguy hiểm nhất là prompt injection. Agent đọc một trang web hay một email có chứa câu lệnh ẩn. Mô hình có thể làm theo câu lệnh đó như thể nó đến từ bạn. OWASP xếp đây là rủi ro số 1 của ứng dụng mô hình ngôn ngữ.

> Dữ liệu agent đọc có thể chứa lệnh giả.

Cách giảm rủi ro. Coi mọi nội dung bên ngoài là dữ liệu, không phải lệnh. Tách quyền đọc khỏi quyền hành động. Và bắt buộc có người duyệt cho thao tác nhạy cảm, như gửi tiền hay xóa dữ liệu.

1. Nội dung ngoài = dữ liệu
2. Tách quyền đọc và làm
3. Người duyệt việc nhạy cảm

*Không có lớp nào chặn được 100%*

Thêm bốn lỗi hay gặp. Vòng lặp không có điểm dừng, đốt token mãi. Mô tả công cụ mơ hồ, nên mô hình gọi sai. Cấp quyền quá rộng, như xóa file hay gửi email. Và tin kết quả cuối mà không kiểm tra.

- Không có điểm dừng
- Mô tả công cụ mơ hồ
- Quyền quá rộng
- Tin kết quả, không kiểm tra

Nói thêm về mô tả công cụ. Mô tả tồi chỉ ghi hai chữ: tìm kiếm. Mô tả tốt nói rõ công cụ làm gì, nhận tham số nào, trả về gì, và khi nào không nên dùng. Anthropic khuyên dành công sức cho mô tả công cụ ngang với viết prompt.

| Mô tả tồi | Mô tả tốt |
| --- | --- |
| Chỉ ghi: tìm kiếm | Làm gì, trả về gì |
| Không nói tham số | Tham số có ví dụ |
| Không nói giới hạn | Khi nào không dùng |

{{still:4}}

Và một quy tắc an toàn đơn giản. Hành động không đảo ngược được, như gửi tiền, xóa dữ liệu hay gửi tin nhắn, phải có người xác nhận. Agent đề xuất, con người bấm nút.

## Phần 5: Khi nào nên dùng agent

*Trong video: 3:49–4:27*

Đây là khung quyết định mình dùng. Việc này có viết được thành các bước cố định không? Nếu có, dùng quy trình cố định. Nếu không, hỏi tiếp: sai một bước có đắt không? Nếu đắt, thêm người duyệt rồi mới cho agent tự chạy.

1. Viết được bước cố định?
2. Có: quy trình cố định
3. Không: sai có tốn kém?
4. Đắt: thêm người duyệt

*Bắt đầu đơn giản, chỉ thêm tự chủ khi cần*

{{still:5}}

Agent hợp với việc mở. Ví dụ sửa lỗi code qua nhiều file, nghiên cứu cần tìm nhiều nguồn, hay hỗ trợ khách hàng có tra cứu dữ liệu. Điểm chung: kết quả kiểm chứng được.

- Sửa lỗi code nhiều file
- Nghiên cứu nhiều nguồn
- Hỗ trợ khách hàng có tra cứu
- Kết quả kiểm chứng được

Còn khi nào không nên? Khi một lệnh gọi mô hình là đủ. Khi sai một lần là mất tiền thật. Hoặc khi bạn không đo được kết quả đúng hay sai. Lúc đó agent chỉ làm mọi thứ đắt hơn và khó đoán hơn.

> 1 lệnh gọi là đủ? Đừng dựng agent.

Muốn thử trong 10 phút? Viết một công cụ nhỏ, ví dụ tra thời tiết. Gửi nó kèm mô tả cho mô hình qua API. Đặt giới hạn 5 vòng. Rồi in ra từng lượt gọi để thấy vòng lặp chạy thế nào.

## Phần 6: Tóm tắt

*Trong video: 4:27–4:50*

Tóm lại. Agent là mô hình chạy trong một vòng lặp: nghĩ, gọi công cụ, quan sát. Code của bạn mới là thứ thực thi. Mỗi vòng thêm token, và thêm rủi ro lỗi cộng dồn.

1. Vòng lặp nghĩ, làm, xem
2. Code của bạn thực thi
3. Token tăng mỗi vòng
4. Lỗi cộng dồn

*Tự chủ có giá: chi phí và độ tin cậy*

{{still:6}}

Hãy nhớ con số đầu video: 95% mỗi bước chỉ còn khoảng 60% sau 10 bước. Bắt đầu đơn giản, đặt giới hạn vòng, kiểm tra từng bước. Việc làm ngay: thử một agent nhỏ với giới hạn 5 vòng. Tập sau, mình nói về prompt caching để agent rẻ hơn.

> **95% → 60%**: Đơn giản trước · Giới hạn vòng · Kiểm tra mỗi bước ([nguồn](https://www.anthropic.com/research/building-effective-agents))

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 0,95^10 ≈ 60% | Giả định: mỗi bước đúng 95%, các bước độc lập | [www.anthropic.com](https://www.anthropic.com/research/building-effective-agents) |
| ≈ 15× | Token của hệ nhiều agent so với chat (agent đơn ≈ 4×) | [www.anthropic.com](https://www.anthropic.com/research/multi-agent-research-system) |
| 95% → 60% | Đơn giản trước · Giới hạn vòng · Kiểm tra mỗi bước | [www.anthropic.com](https://www.anthropic.com/research/building-effective-agents) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-03: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo (VieNeu) và hình ảnh dựng bằng mã; nội dung do đội ngũ AutoViral biên soạn và kiểm chứng với tài liệu gốc.

## Điểm chính

- Quy trình cố định: code cầm lái. Agent: mô hình cầm lái.
- Mô hình chỉ đề nghị. Code của bạn mới thực thi.
- 0,95^20 ≈ 36%: cần kiểm tra giữa chừng
- Dữ liệu agent đọc có thể chứa lệnh giả.
- Bắt đầu đơn giản, chỉ thêm tự chủ khi cần
- Tự chủ có giá: chi phí và độ tin cậy

## Câu hỏi thường gặp

### Chatbot và Agent khác nhau thế nào?

Chatbot trả lời một câu rồi dừng. Bạn hỏi, nó đáp, và bạn tự làm bước tiếp theo. Agent thì nhận một mục tiêu. Nó tự chọn bước kế tiếp, tự gọi công cụ, và tự quyết khi nào xong.

### Quy trình cố định và Agent khác nhau thế nào?

Vậy khi nào chọn quy trình cố định, khi nào chọn agent? Quy trình cố định rẻ, nhanh, dễ kiểm thử, hợp việc rõ ràng. Agent linh hoạt hơn với việc mở, khó đoán trước số bước. Đổi lại là độ trễ, chi phí và lỗi cộng dồn.

### Mô tả tồi và Mô tả tốt khác nhau thế nào?

Nói thêm về mô tả công cụ. Mô tả tồi chỉ ghi hai chữ: tìm kiếm. Mô tả tốt nói rõ công cụ làm gì, nhận tham số nào, trả về gì, và khi nào không nên dùng. Anthropic khuyên dành công sức cho mô tả công cụ ngang với viết prompt.
