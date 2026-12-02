---
id: tokens
title: Token trong AI là gì? Hướng dẫn dễ hiểu cho người mới
description: Token là đơn vị mà mô hình AI dùng để đọc, viết và tính phí. Tìm hiểu cách hoạt động, cách ước lượng và cách tiêu tốn ít token hơn.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
---

Nếu bạn từng dùng ChatGPT, Claude hay Gemini, chắc chắn bạn đã gặp từ **token**. Nó xuất hiện trên trang bảng giá, trong giới hạn sử dụng và cả trong những thông báo lỗi như "maximum context length exceeded". Tuy vậy, phần lớn các bài giải thích hoặc bỏ qua khái niệm này, hoặc chôn nó trong đống công thức toán. Bài viết này giải thích token bằng ngôn ngữ đời thường, chỉ bạn cách ước lượng mà không cần công cụ nào, và gợi ý những thói quen thực tế giúp tiết kiệm tiền lẫn thời gian.

## Token là gì?

Token là mẩu văn bản nhỏ nhất mà một mô hình ngôn ngữ AI xử lý. Trước khi mô hình đọc tin nhắn của bạn, một chương trình gọi là **tokenizer** sẽ cắt văn bản thành nhiều mảnh. Những mảnh đó chính là token. Mô hình không nhìn thấy từng chữ cái hay cả câu như con người. Nó chỉ thấy một dãy mã token (token ID), tức là những con số trỏ tới các mục trong một bộ từ vựng cố định.

Một token có thể là:

- một từ phổ biến nguyên vẹn, ví dụ `the` hoặc `water`
- một phần của từ dài hoặc hiếm gặp, ví dụ `un` + `believ` + `able`
- một ký tự đơn lẻ hoặc một dấu câu
- một dấu cách gắn liền với từ đứng sau nó
- một đoạn mã nguồn, ví dụ `def` hoặc `();`

Cách cắt cụ thể phụ thuộc vào tokenizer của từng mô hình. Mỗi dòng mô hình dùng một tokenizer riêng, nên cùng một câu có thể cho ra số token khác nhau ở các sản phẩm khác nhau.

## Cách ước lượng token nhanh

Bạn không cần phần mềm để ước lượng sơ bộ. Tài liệu của OpenAI đưa ra một quy tắc kinh nghiệm cho văn bản tiếng Anh thông thường: **một token xấp xỉ bốn ký tự, hay khoảng ba phần tư một từ**. Từ đó ta có bảng sau:

| Văn bản | Số token ước lượng |
| --- | --- |
| Một câu ngắn | 15 đến 25 |
| Một đoạn khoảng 100 từ | 130 đến 140 |
| Một trang khoảng 500 từ | 650 đến 700 |
| Một bài 5.000 từ | 6.500 đến 7.000 |

Hãy coi đây chỉ là con số tham khảo. Số token thực tế thay đổi theo bộ từ vựng, định dạng và ngôn ngữ. Nếu cần con số chính xác, hãy dùng công cụ đếm token mà nhà cung cấp mô hình cung cấp. Anthropic, OpenAI và Google đều có công cụ hoặc API để đếm token.

## Vì sao ngôn ngữ khác và mã nguồn thường tốn token hơn

Tokenizer được xây dựng từ những kho văn bản khổng lồ, và tiếng Anh thường chiếm phần lớn trong đó. Vì vậy, một từ tiếng Anh thường chỉ là một token, trong khi từ tiếng Bồ Đào Nha, Đức, Pháp hay tiếng Việt có thể bị tách thành nhiều mảnh hơn. Cùng một ý diễn đạt bằng hai ngôn ngữ có thể dùng số token chênh lệch rõ rệt. Mức chênh còn tùy tokenizer, nên không có hệ số nhân chung nào đáng tin cậy.

Mã nguồn và dữ liệu có cấu trúc cũng tương tự. Thụt lề, dấu ngoặc, dấu nháy và tên biến dài đều làm tăng số token. Một tệp JSON được định dạng đẹp với nhiều tầng lồng nhau có thể nặng hơn nhiều so với cùng thông tin viết thành một danh sách ngắn.

Bài học thực tế: **hãy đo, đừng đoán**, nhất là khi bạn làm việc với nhiều ngôn ngữ hoặc dán nhiều mã nguồn.

## Vì sao token quan trọng

### 1. Token quyết định giá

Hầu hết API AI tính phí theo token. Thường bạn trả một mức giá cho **token đầu vào** (input, phần bạn gửi đi) và một mức khác, thường cao hơn, cho **token đầu ra** (output, phần mô hình viết lại). Các gói đăng ký trên ứng dụng chat che giấu điều này sau một mức phí hàng tháng, nhưng vẫn giới hạn lượng bạn dùng, và các giới hạn đó gắn với mức tiêu thụ token.

### 2. Token quyết định giới hạn bộ nhớ

Mỗi mô hình có một **context window** (cửa sổ ngữ cảnh), là số token tối đa nó xử lý được trong một cuộc trò chuyện. Prompt của bạn, các tin nhắn trước đó, tệp đính kèm và cả câu trả lời của mô hình đều được tính vào. Khi chạm giới hạn, ứng dụng sẽ từ chối, cắt bớt tin nhắn cũ hoặc tóm tắt chúng. Hướng dẫn về [cửa sổ ngữ cảnh](/vi/guides/cua-so-ngu-canh-la-gi/) của chúng tôi đi sâu hơn vào chủ đề này.

### 3. Token ảnh hưởng đến tốc độ

Mô hình sinh văn bản từng token một. Câu trả lời càng dài thì càng lâu mới xong, và đầu vào càng dài thì càng mất thời gian xử lý. Nếu muốn phản hồi nhanh hơn, hãy yêu cầu đầu ra ngắn gọn.

### 4. Token ảnh hưởng đến chất lượng

Nhiều token hơn không phải lúc nào cũng tốt hơn. Một prompt khổng lồ và thiếu trọng tâm có thể làm chìm mất chỉ dẫn quan trọng. Đưa cho mô hình đúng thứ nó cần, không thừa, thường vừa giảm chi phí vừa cải thiện câu trả lời.

## Cách tiêu tốn ít token hơn

Dưới đây là những thói quen áp dụng được với hầu hết công cụ.

1. **Mở cuộc trò chuyện mới cho chủ đề mới.** Cuộc trò chuyện dài được gửi lại cho mô hình ở mỗi lượt, nên các tin nhắn cũ không còn liên quan vẫn tiếp tục tốn chi phí của bạn.
2. **Nói rõ đầu ra mong muốn.** "Tóm tắt thành năm gạch đầu dòng" vừa rẻ hơn vừa hữu ích hơn một yêu cầu mở.
3. **Chỉ dán phần cần thiết.** Thay vì cả tài liệu, hãy dán đoạn liên quan, hoặc nhờ mô hình làm việc dựa trên bản tóm tắt ngắn do bạn viết.
4. **Loại bỏ phần thừa.** Chữ ký email, tiêu đề lặp lại và các tuyên bố miễn trừ dài thêm token mà không thêm ý nghĩa.
5. **Dùng cấu trúc hợp lý.** Danh sách gạch đầu dòng gọn thường nhẹ hơn các đoạn văn dài, nhưng JSON lồng nhiều tầng có thể nặng hơn văn bản thường.
6. **Tái sử dụng chỉ dẫn cố định.** Nếu lần nào bạn cũng gửi cùng một đoạn hướng dẫn dài, hãy tìm hiểu [prompt caching](/vi/guides/prompt-caching-la-gi/), tính năng nhiều nhà cung cấp có để giảm chi phí cho phần văn bản lặp lại.
7. **Chọn đúng cỡ mô hình.** Mô hình nhỏ tốn ít hơn trên mỗi token và thường đủ cho việc đơn giản như phân loại hay định dạng.

## Những hiểu lầm phổ biến

**"Một token bằng một từ."** Không đúng. Từ ngắn, thông dụng thường là một token, nhưng từ dài, tên riêng và con số có thể chiếm vài token.

**"Token chỉ tính phần tôi gõ."** Cũng không đúng. Chỉ dẫn hệ thống, tin nhắn trước đó, tệp tải lên, kết quả từ công cụ và câu trả lời của mô hình đều được tính.

**"Câu trả lời ngắn thì hóa đơn nhỏ."** Một số mô hình tiêu tốn thêm token cho quá trình suy luận nội bộ trước khi trả lời, và các token suy luận này có thể bị tính như token đầu ra. Hãy xem tài liệu của nhà cung cấp để biết cách áp dụng với mô hình bạn dùng.

**"Mọi nhà cung cấp đếm token giống nhau."** Không phải vậy. Hãy luôn dùng công cụ đếm dành cho đúng mô hình bạn đang dùng.

## Một ví dụ minh họa nhỏ

Giả sử bạn dán một báo cáo 3.000 từ và nhờ tóm tắt. Theo quy tắc kinh nghiệm, báo cáo này khoảng 4.000 token. Bạn thêm một chỉ dẫn 50 từ, khoảng 70 token, và nhận về bản tóm tắt 200 từ, khoảng 270 token. Trong lượt đó, bạn đã gửi khoảng 4.070 token đầu vào và nhận khoảng 270 token đầu ra. Nếu bạn hỏi tiếp một câu trong cùng cuộc trò chuyện, nhiều ứng dụng sẽ gửi lại toàn bộ phần trao đổi trước đó, nên lượt tiếp theo đã bắt đầu với hơn 4.300 token trước cả khi bạn gõ chữ nào. Đó là lý do mở cuộc trò chuyện mới, hoặc nhờ mô hình làm việc từ một bản tóm tắt ngắn, tiết kiệm được nhiều đến vậy.

## Điểm cần nhớ

- Token là một mẩu văn bản nhỏ, xấp xỉ bốn ký tự tiếng Anh.
- Cả đầu vào lẫn đầu ra đều được đếm, và thường đều bị tính phí.
- Cửa sổ ngữ cảnh được đo bằng token, nên token giới hạn lượng thông tin mô hình "nhớ" được cùng lúc.
- Ngôn ngữ, mã nguồn và định dạng làm thay đổi số token, vì vậy hãy dùng công cụ đếm thật khi cần chính xác.
- Prompt ngắn gọn có trọng tâm, cuộc trò chuyện mới và caching là những cách tiết kiệm dễ nhất.

Bạn muốn một bản nhắc nhở một trang? Hãy tải cheat-sheet về token miễn phí bên dưới và để cạnh bàn phím.

## Câu hỏi thường gặp

### 1.000 từ tương đương bao nhiêu token?

Với tiếng Anh thông thường, khoảng 1.300 đến 1.400 token, theo quy tắc ba phần tư từ cho mỗi token. Các ngôn ngữ khác và mã nguồn có thể cho số token cao hơn, vì vậy hãy dùng công cụ đếm của nhà cung cấp để có con số chính xác.

### Dấu cách và dấu câu có được tính là token không?

Có, chúng là một phần của văn bản mà tokenizer xử lý. Dấu cách thường được gắn vào từ đứng sau, còn dấu câu thường là token riêng.

### Hình ảnh và tệp đính kèm có tốn token không?

Hầu hết mô hình hiện đại nhận được hình ảnh, PDF và các tệp khác, và chúng cũng được chuyển thành token. Lượng token phụ thuộc loại tệp, kích thước và quy định của nhà cung cấp, nên hãy xem tài liệu của mô hình bạn dùng.

### Vì sao cùng một văn bản lại cho số token khác nhau ở các công cụ khác nhau?

Mỗi dòng mô hình có tokenizer và bộ từ vựng riêng. Bộ từ vựng khác nhau sẽ cắt cùng một văn bản theo cách khác nhau, nên số đếm khác nhau.

### Tôi có xem được lượng token đã dùng trong ứng dụng chat không?

Một số ứng dụng hiển thị mức sử dụng hoặc cảnh báo khi cuộc trò chuyện quá dài. Nếu ứng dụng của bạn không có, hãy ước lượng bằng quy tắc bốn ký tự hoặc dán văn bản vào công cụ đếm token của nhà cung cấp.
