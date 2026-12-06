---
id: settings
title: Temperature, top-p và max tokens giải thích dễ hiểu
description: Temperature, top-p, giới hạn token đầu ra và stop sequence làm gì, khi nào dùng giá trị thấp hay cao, và vì sao một số mô hình bỏ qua chúng.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
verified: 2026-12-06
value: Trình bày phép tính softmax đằng sau temperature và top-p bằng một ví dụ ba token tính tay, kèm quy trình thử an toàn và các kiểu lỗi cần tránh.
sources: Holtzman et al., The Curious Case of Neural Text Degeneration|https://arxiv.org/abs/1904.09751;;OpenAI API reference, chat|https://developers.openai.com/api/reference/resources/chat;;Anthropic Messages API reference|https://platform.claude.com/docs/en/api/messages;;Claude Sonnet 5.5 migration guide|https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide
format: experiment
opening: command-or-code
---

```
prompt = "Label this ticket: billing, bug or other.\nTicket: 'I was charged twice.'"
for run in 1..5:
    print(call_model(prompt, temperature=0))     # pseudo-code, not a real SDK
```

Năm câu trả lời in ra có giống nhau không? Giờ đổi `temperature=0` sang một giá trị cao hơn rồi chạy lại. Vòng lặp nhỏ đó chính là toàn bộ thí nghiệm của bài này. Temperature, top-p, giới hạn token đầu ra và stop sequence không phải phép màu. Chúng là bốn nút điều khiển cách mô hình chọn từ tiếp theo và lúc nào thì dừng. Bạn có thể tự tìm ra mỗi nút làm gì trên chính prompt của mình trong khoảng mười phút, không cần tin vào kinh nghiệm truyền miệng của ai, kể cả của chúng tôi.

## Giả thuyết

Hãy ghi dự đoán ra trước khi chạy. Giả thuyết tốt là giả thuyết có thể bị chứng minh là sai:

> "Với prompt gắn nhãn của tôi, temperature thấp cho cùng một đáp án thường xuyên hơn, còn temperature cao cho nhiều đáp án khác nhau hơn mà tỉ lệ đạt không tăng."

Mô hình ngôn ngữ viết từng [token](@guide:tokens) một. Ở mỗi bước, nó chấm điểm nhiều ứng viên. Sau cụm "Bầu trời có màu", "xanh" điểm cao, "trắng" thấp hơn, "chuối" gần như bằng không. Các thiết lập lấy mẫu (sampling) quyết định mô hình chọn thế nào trong danh sách đó. Nếu luôn lấy token đầu bảng, câu trả lời sẽ ổn định. Nếu thỉnh thoảng lấy token xếp thấp hơn, câu trả lời sẽ thay đổi. Toàn bộ phần dưới đây chỉ để kiểm tra đúng sự đánh đổi đó.

## Chuẩn bị

Bạn cần một playground hoặc quyền gọi API, một prompt, và một tiêu chí chấm đạt mà script hoặc chính bạn áp dụng được.

| Hạng mục | Cần chuẩn bị |
| --- | --- |
| Đầu vào | 5 đầu vào thực tế cho cùng một việc (gắn nhãn, trích xuất, bản nháp ngắn) |
| Quy tắc chấm | Viết trước khi bắt đầu, ví dụ "JSON hợp lệ có khóa `label`" hoặc "nhãn nằm trong ba từ cho phép" |
| Phần cố định | Cùng mô hình, cùng prompt, cùng ngày. Ghi lại tên mô hình |
| Một biến số | Mỗi vòng chỉ đổi đúng một nút |
| Bảng kết quả | Bảng trống ở phần tiếp theo |

Hãy sửa prompt trước. Chỉ dẫn mơ hồ gây ra câu trả lời tệ nhiều hơn hẳn việc chọn sai temperature, nên hãy làm prompt rõ ràng theo bài [viết prompt tốt hơn](@guide:prompts) rồi mới thử các nút. Xem tài liệu của nhà cung cấp để biết khoảng giá trị hợp lệ và mặc định của từng thiết lập. Đừng chép con số từ bài hướng dẫn viết cho mô hình khác.

## Các bước

**Thí nghiệm A: temperature (hoặc top-p).**
1. Chạy mỗi đầu vào trong 5 đầu vào 5 lần ở thiết lập mặc định. Đếm số lần đạt và số đáp án khác nhau.
2. Chỉ đổi temperature xuống thấp, lặp lại. Rồi lên cao hơn, lặp lại.
3. Nếu muốn thử cả top-p, hãy làm ở vòng riêng và để temperature mặc định. Nhà cung cấp như OpenAI khuyên chỉnh cái này hoặc cái kia, không chỉnh cả hai (xem [tài liệu API của OpenAI](https://developers.openai.com/api/reference/resources/chat)).

**Thí nghiệm B: max output tokens.** Nhờ một câu trả lời dài, như danh sách mười mục. Đặt giới hạn rất thấp, rồi đặt đủ cao. Ghi lại chỗ câu trả lời bị cắt. Giới hạn là mức trần chứ không phải mục tiêu: đặt 4.000 không làm mô hình viết đủ 4.000, và nó cắt văn bản chứ không làm câu trả lời ngắn lại. Muốn câu trả lời ngắn, hãy yêu cầu ngay trong prompt. Nhớ rằng đầu vào cộng đầu ra phải vừa trong [cửa sổ ngữ cảnh](@guide:context).

**Thí nghiệm C: stop sequence.** Nhờ mô hình bọc đáp án trong một dấu như `<answer>...</answer>` và đặt `</answer>` làm stop sequence. Kiểm tra xem đầu ra có kết thúc gọn không, và dấu đó thường không nằm trong kết quả. Sau đó chọn một dấu hay xuất hiện trong văn bản thường và xem câu trả lời bị cắt mà không có cảnh báo nào.

## Cách đọc kết quả

Điền vào bảng như bảng dưới đây. Bảng để trống có chủ đích: chúng tôi không đưa số liệu mình chưa đo.

| Thiết lập | Mô hình và ngày | Số lần đạt (trên 25) | Số đáp án khác nhau | Ghi chú |
| --- | --- | --- | --- | --- |
| Mặc định | | | | |
| Temperature thấp | | | | |
| Temperature cao hơn | | | | |
| Max tokens thấp | | | | bị cắt ở đâu? |
| Stop sequence | | | | dấu có nằm trong đầu ra? |

Cách diễn giải:

- **Số lần đạt giữ nguyên, số đáp án khác nhau tăng.** Nút này thêm đa dạng chứ không thêm chất lượng. Tốt khi động não, không ảnh hưởng gì khi gắn nhãn.
- **Số lần đạt giảm khi temperature tăng.** Việc này cần sự ổn định. Hãy giữ temperature thấp.
- **Số đáp án khác nhau vẫn là 1 dù đã tăng thiết lập.** Có thể mô hình bỏ qua nút đó. Xem phần tiếp theo.
- **Temperature thấp mà lần nào cũng sai.** Điều này bình thường. Temperature thấp không làm mô hình trung thực hơn. Nó có thể tự tin lặp lại cùng một lỗi, nên hãy giữ khâu [kiểm tra thông tin](@guide:hallucination).

Hãy giữ thiết lập cho nhiều lần đạt nhất, và ghi lại tên mô hình cùng ngày, vì phiên bản mô hình mới có thể hoạt động khác.

## Lỗi thường gặp

- Đánh giá temperature cao chỉ từ một lần chạy. Hãy chạy mỗi prompt 5 đến 10 lần.
- Đặt max tokens thấp đến mức JSON bị cắt và trình phân tích của bạn báo lỗi.
- Dùng stop sequence cũng xuất hiện trong câu trả lời bình thường, khiến câu trả lời bị cắt mà không có cảnh báo.
- Gửi tham số lấy mẫu cho mô hình từ chối chúng. Có mô hình giới hạn khoảng giá trị, có mô hình cố định một số giá trị, có mô hình trả lỗi. Mô hình suy luận thường cho chỉnh mức độ suy luận (reasoning effort) hoặc ngân sách suy nghĩ thay vào đó, và phần suy nghĩ ẩn có thể bị tính vào giới hạn.
- Chỉnh các nút khi prompt vẫn còn mơ hồ.

## Đi sâu hơn: vì sao các nút hoạt động như vậy

**Công thức trong một dòng.** Mô hình cho mỗi token ứng viên một điểm (logit, z). Temperature T chia các điểm trước khi đổi thành xác suất: p = exp(z/T) / tổng(exp(z/T)). Đây là ví dụ tính tay với ba ứng viên có điểm 2, 1 và 0. Các số chỉ để minh họa, không lấy từ mô hình thật.

| T | Token A | Token B | Token C |
| --- | --- | --- | --- |
| 0,5 | 0,867 | 0,117 | 0,016 |
| 1,0 | 0,665 | 0,245 | 0,090 |
| 2,0 | 0,506 | 0,307 | 0,186 |

T thấp làm khoảng cách giãn ra, T cao làm nó phẳng lại. Khi T tiến về 0, lựa chọn thành "luôn lấy token đầu bảng" (giải mã tham lam, greedy decoding). Top-p hoạt động khác: nó giữ nhóm nhỏ nhất các token đầu bảng có tổng xác suất đạt ngưỡng. Ở T = 1 và top-p = 0,9, A cộng B đạt 0,910 nên nhóm còn {A, B}, được chuẩn hóa lại thành khoảng 0,73 và 0,27, và C không bao giờ được chọn. Việc cắt bỏ "cái đuôi" kém tin cậy này là ý tưởng trong bài [Holtzman và cộng sự, "The Curious Case of Neural Text Degeneration"](https://arxiv.org/abs/1904.09751).

**Nhà cung cấp ghi gì trong tài liệu.** Tài liệu API của OpenAI ghi temperature từ 0 đến 2 (mặc định 1) và top_p từ 0 đến 1 (mặc định 1). [Tài liệu Messages API của Anthropic](https://platform.claude.com/docs/en/api/messages) ghi `max_tokens` là mức tối đa tuyệt đối và mô hình có thể dừng sớm hơn, và khi gặp stop sequence khớp thì điều đó được báo qua `stop_reason`. Mức hỗ trợ khác nhau theo mô hình: [hướng dẫn chuyển đổi sang Claude Sonnet 5.5](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide) ghi rằng `temperature`, `top_p` và `top_k` trả lỗi trên mô hình đó và cần được bỏ đi, nên không chạy được Thí nghiệm A ở đó. Hãy xem tài liệu hiện hành cho mô hình của bạn.

**Temperature bằng 0 có đảm bảo câu trả lời giống hệt không?** Không nhất thiết. Nó làm đầu ra nhất quán hơn nhiều, nhưng một số hệ thống vẫn dao động nhẹ. Thí nghiệm A của bạn sẽ cho biết hệ thống của bạn có như vậy không.

**Khi nào lời khuyên này không áp dụng:** ứng dụng chat không có các nút lấy mẫu, mô hình suy luận cố định hoặc bỏ qua các giá trị này, và mọi việc cần đúng tuyệt đối. Thiết lập lấy mẫu không bao giờ thay thế được khâu xác thực hay [kiểm tra thông tin](@guide:hallucination).

Muốn giữ lại kết quả cùng khung prompt đã dùng? Hãy tải [bảng mẫu prompt miễn phí](@res:prompts) và chép một bố cục cho lần thử sau. Đọc thêm: [token là gì](@guide:tokens).

## Những điều cần nhớ

- Temperature và top-p điều khiển độ ngẫu nhiên khi chọn từ. Thấp là ổn định hơn, cao là đa dạng hơn, và cả hai đều không làm câu trả lời đúng hơn.
- Max output tokens là mức trần và nó cắt văn bản. Muốn ngắn gọn, hãy yêu cầu trong prompt.
- Stop sequence kết thúc đầu ra tại một dấu. Hãy chọn dấu không bao giờ xuất hiện tự nhiên.
- Mỗi lần chỉ đổi một thiết lập, trên cùng bộ đầu vào, và chạy mỗi ca nhiều lần.
- Một số mô hình hạn chế hoặc bỏ qua các thiết lập này, nên hãy xem tài liệu của đúng mô hình bạn dùng.

## Nguồn

Kiểm tra lần cuối: 2026-12-06.

- Holtzman et al., The Curious Case of Neural Text Degeneration: [https://arxiv.org/abs/1904.09751](https://arxiv.org/abs/1904.09751)
- OpenAI API reference, chat (temperature, top_p): [https://developers.openai.com/api/reference/resources/chat](https://developers.openai.com/api/reference/resources/chat)
- Anthropic Messages API reference (max_tokens, stop_sequences): [https://platform.claude.com/docs/en/api/messages](https://platform.claude.com/docs/en/api/messages)
- Claude Sonnet 5.5 migration guide (sampling parameters): [https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide)

## Câu hỏi thường gặp

### Nên dùng temperature bao nhiêu?

Không có giá trị tốt nhất duy nhất. Dùng giá trị thấp cho việc cần chính xác, dựa trên dữ kiện hoặc có cấu trúc, và giá trị cao hơn cho việc sáng tạo, trong khoảng mà tài liệu của nhà cung cấp cho phép. Hãy bắt đầu từ mặc định và chỉ chỉnh khi thấy vấn đề rõ ràng.

### Có nên đổi temperature và top-p cùng lúc không?

Thường là không. Cả hai đều ảnh hưởng độ ngẫu nhiên, nên đổi cùng lúc khiến bạn khó biết điều gì gây ra khác biệt. Nhiều nhà cung cấp gợi ý chỉ đổi một và giữ nguyên cái còn lại.

### Temperature bằng 0 có đảm bảo câu trả lời giống hệt mỗi lần không?

Không nhất thiết. Nó làm đầu ra nhất quán hơn nhiều, nhưng một số hệ thống vẫn dao động nhẹ do cách chúng vận hành. Nếu cần kết quả lặp lại chính xác, hãy tự kiểm thử với nhà cung cấp của bạn, đừng mặc định là được.

### Vì sao câu trả lời dừng giữa chừng một câu?

Nhiều khả năng câu trả lời đã chạm giới hạn max output tokens, hoặc gặp một stop sequence. Hãy tăng giới hạn, yêu cầu đầu ra ngắn hơn, hoặc kiểm tra xem stop sequence có xuất hiện trong văn bản bình thường không.

### Vì sao API từ chối thiết lập temperature của tôi?

Một số mô hình không chấp nhận nó hoặc chỉ cho phép vài giá trị, đặc biệt là các mô hình mới hoặc thiên về suy luận. Hãy xem tài liệu hiện hành của đúng mô hình đó, rồi bỏ hoặc điều chỉnh tham số.
