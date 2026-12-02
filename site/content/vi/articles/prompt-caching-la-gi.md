---
id: caching
title: Prompt caching là gì? Trả ít hơn cho văn bản lặp lại
description: Prompt caching giúp nhà cung cấp AI tái sử dụng phần đầu vào lặp lại, giảm chi phí và độ trễ. Cách cấu trúc prompt để hưởng lợi.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
---

Nếu bạn xây dựng ứng dụng với API AI, hoặc dùng các công cụ xây trên đó, có thể bạn đã nhận ra phần lớn yêu cầu đều lặp lại cùng một khối văn bản lớn: chỉ dẫn dài, hướng dẫn phong cách, tóm tắt mã nguồn, tài liệu tham khảo. Bạn phải trả tiền để xử lý đi xử lại đúng đoạn văn bản giống hệt đó. **Prompt caching** là tính năng một số nhà cung cấp đưa ra để phần lặp lại được tái sử dụng thay vì tính toán lại, nhờ đó có thể giảm cả chi phí lẫn thời gian chờ.

Bài viết này giải thích ý tưởng mà không đòi hỏi bạn là lập trình viên, rồi chỉ ra điều gì thay đổi nếu bạn là lập trình viên.

## Vấn đề mà caching giải quyết

Mô hình ngôn ngữ đọc toàn bộ đầu vào mỗi lần bạn gửi yêu cầu. Hình dung một bot hỗ trợ khách hàng có phần chỉ dẫn dài 6.000 token, theo sau là một câu hỏi của khách dài 50 token. Nếu không có caching, mỗi trong số một nghìn câu hỏi mỗi ngày khiến mô hình xử lý khoảng 6.050 token, và 99 phần trăm trong đó giống hệt nhau mọi lần.

Sự lặp lại này tốn tiền, vì đầu vào được tính theo [token](/vi/guides/token-la-gi/), và tốn thời gian, vì xử lý đầu vào dài lâu hơn đầu vào ngắn.

## Prompt caching thực sự làm gì

Khi nhà cung cấp xử lý prompt của bạn, họ tạo ra một biểu diễn nội bộ của văn bản đó. Với caching, nhà cung cấp có thể **lưu trạng thái đã xử lý của phần đầu prompt** trong một khoảng thời gian ngắn. Nếu yêu cầu tiếp theo bắt đầu bằng đúng cùng đoạn văn bản, nhà cung cấp nạp trạng thái đã lưu thay vì tính lại, và chỉ xử lý phần mới.

Những điểm chính:

- Phần khớp phải nằm ở **đầu** prompt và phải **giống hệt**, từng ký tự một. Đây gọi là khớp tiền tố (prefix match).
- Trạng thái lưu chỉ là tạm thời. Nhà cung cấp giữ nó trong thời gian giới hạn, thường là vài phút, và gia hạn mỗi khi nó được dùng lại. Thời lượng cụ thể khác nhau và đôi khi có thể cấu hình, nên hãy đọc tài liệu.
- Câu trả lời bạn nhận được cùng loại với khi không dùng caching. Caching là tối ưu cách xử lý đầu vào, không thay đổi hành vi của mô hình.

## Cách tính giá thường thấy

Chi tiết giá thay đổi, nên hãy coi đây là một khuôn mẫu và xác nhận con số trên trang giá của nhà cung cấp.

- Tài liệu của Anthropic mô tả việc tính **phụ phí khi ghi** một tiền tố prompt vào cache và **giá thấp hơn nhiều khi đọc** từ cache. Giá đọc cache chỉ bằng một phần nhỏ giá đầu vào thông thường.
- OpenAI áp dụng caching tự động trên các mô hình được hỗ trợ cho những prompt đủ dài và giảm giá cho phần đầu vào đã được cache.
- Google cung cấp context caching cho Gemini, với quy tắc lưu trữ và giá riêng.

Vì việc ghi có thể tốn thêm một chút, caching chỉ có lợi khi cùng một tiền tố được dùng lại vài lần trong thời gian sống của cache. Với prompt chỉ gửi một lần, nó không giúp gì.

## Khi nào caching đáng dùng

Những ứng viên tốt:

1. **System prompt dài** dùng chung cho mọi người dùng, như chính sách, hướng dẫn giọng điệu và mô tả công cụ.
2. **Tài liệu tham khảo** mà nhiều câu hỏi cùng dựa vào: một cuốn sổ tay, một hợp đồng, một bài nghiên cứu.
3. **Ví dụ few-shot**, tức các cặp đầu vào và đầu ra mẫu bạn đưa vào để dạy một định dạng.
4. **Hội thoại nhiều lượt và agent**, nơi phần đầu cuộc trò chuyện được lặp lại ở mỗi lượt.
5. **Kho mã hoặc cơ sở kiến thức lớn** được đưa làm ngữ cảnh cho trợ lý lập trình.

Ứng viên kém: prompt ngắn, prompt thay đổi hoàn toàn ở mỗi yêu cầu và các công việc làm một lần.

## Cách cấu trúc prompt để dùng caching

Vì chỉ **tiền tố** giống hệt mới tái sử dụng được, thứ tự rất quan trọng.

**Đặt nội dung ổn định lên đầu, nội dung thay đổi xuống cuối.**

```
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại của người dùng
```

Những lỗi thường gặp làm hỏng cache:

- Đặt dấu thời gian, tên người dùng hoặc ID ngẫu nhiên ở đầu prompt.
- Đổi thứ tự ví dụ hoặc công cụ giữa các yêu cầu.
- Sửa nhỏ phần chỉ dẫn, làm tiền tố thay đổi và tạo ra một mục cache mới.
- Chèn một thành phần thay đổi vào giữa rồi mong phần văn bản sau nó được tái sử dụng. Mọi thứ sau chỗ khác biệt đầu tiên đều bị tính lại.

## Độ dài tối thiểu và các giới hạn khác

Nhà cung cấp thường yêu cầu prompt đạt một độ dài tối thiểu thì caching mới áp dụng, và mức này khác nhau theo nhà cung cấp và mô hình. Prompt quá ngắn đơn giản là không được cache. Họ cũng giới hạn số điểm cache bạn có thể đánh dấu và thời gian sống của mỗi mục. Hãy luôn xem tài liệu hiện hành của mô hình bạn dùng, vì các chi tiết này được cập nhật thường xuyên.

## Caching trong những công cụ bạn đã dùng

Bạn không nhất thiết phải gọi API mới hưởng lợi. Nhiều trợ lý lập trình và công cụ dựa trên chat dùng caching ngầm để những cuộc trò chuyện dài và ngữ cảnh dự án lớn vẫn có chi phí hợp lý và phản hồi nhanh. Dù vậy, thói quen của bạn vẫn quan trọng: giữ phần mô tả dự án ổn định ở đầu ngữ cảnh và tránh sửa nó không cần thiết sẽ giúp các hệ thống đó tái sử dụng những gì đã xử lý. Nếu bạn dùng một trợ lý như Claude Code, [hướng dẫn cho người mới](/vi/guides/claude-code-cho-nguoi-moi/) của chúng tôi giải thích cách tệp dự án và phiên làm việc gắn với điều này.

## Caching so với các cách tiết kiệm khác

| Kỹ thuật | Tiết kiệm gì | Đánh đổi |
| --- | --- | --- |
| Prompt caching | Chi phí và thời gian cho đầu vào lặp lại | Cần tiền tố ổn định, lưu trữ tạm thời |
| Prompt ngắn hơn | Mọi loại token | Mô hình có ít chi tiết hơn |
| Mô hình nhỏ hơn | Giá trên mỗi token | Có thể giảm chất lượng ở tác vụ khó |
| [RAG](/vi/guides/rag-cho-nguoi-moi/) | Không phải gửi cả tài liệu | Cần thiết lập truy xuất |
| Tóm tắt lịch sử | Token trong chat dài | Mất một ít chi tiết |

Các cách này kết hợp tốt với nhau. Một thiết kế phổ biến là system prompt được cache, truy xuất cho các tài liệu liên quan và một bản tóm tắt ngắn của các lượt trước.

## Cách kiểm tra caching có hoạt động

Nếu dùng API, hãy đọc thông tin sử dụng trả về cùng mỗi phản hồi. Nhà cung cấp báo cáo số token đầu vào đã được ghi vào cache, đọc từ cache và xử lý bình thường. Nếu số "đọc" cứ bằng không trong khi bạn mong có lượt trúng cache, nhiều khả năng tiền tố đang thay đổi giữa các yêu cầu, hoặc prompt ngắn hơn mức tối thiểu.

## Điểm cần nhớ

- Prompt caching tái sử dụng dạng đã xử lý của một tiền tố prompt giống hệt.
- Nó giảm chi phí và độ trễ cho nội dung lặp lại, không phải cho prompt dùng một lần.
- Đặt nội dung ổn định lên đầu và nội dung biến đổi xuống cuối.
- Đừng dựa vào giá hay giới hạn thời gian chính xác trong một bài viết. Hãy xem tài liệu hiện hành của nhà cung cấp.
- Dùng báo cáo sử dụng để xác nhận cache thực sự được trúng.

Hãy tải checklist miễn phí bên dưới để rà soát prompt của bạn trước khi đưa vào sử dụng.

## Câu hỏi thường gặp

### Prompt caching có làm thay đổi câu trả lời tôi nhận được không?

Không. Nó thay đổi cách đầu vào được xử lý và tính phí, không thay đổi điều mô hình được hỏi. Chất lượng đầu ra không được cho là bị ảnh hưởng.

### Prompt được cache tồn tại bao lâu?

Tùy nhà cung cấp và cấu hình. Nhiều cache tồn tại vài phút và được gia hạn mỗi khi dùng, và một số nhà cung cấp có tùy chọn lâu hơn. Hãy xem tài liệu để biết con số chính xác.

### Tôi có cần là lập trình viên mới dùng được không?

Muốn kiểm soát trực tiếp thì cần quyền truy cập API. Người không phải lập trình viên vẫn hưởng lợi gián tiếp vì nhiều sản phẩm AI dùng caching ở bên trong.

### Caching có phải là việc mô hình nhớ tôi không?

Không. Caching là một tối ưu hiệu năng tạm thời trên văn bản giống hệt. Nó không phải trí nhớ về bạn hay các cuộc chat trước của bạn.

### Điều gì làm mất cache?

Bất kỳ thay đổi nào ở tiền tố: lời văn khác đi, nội dung bị đổi thứ tự, dấu thời gian mới, hoặc mô hình và danh sách công cụ khác. Hãy giữ phần đầu prompt ổn định.
