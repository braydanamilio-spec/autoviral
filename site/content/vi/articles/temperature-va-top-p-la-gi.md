---
id: settings
title: Temperature, top-p, max tokens: tự thử để hiểu
description: Thí nghiệm tự chạy để hiểu temperature, top-p, giới hạn token đầu ra và stop sequence, kèm bảng kết quả trống, ví dụ tính tay và các bẫy cần tránh.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
verified: 2026-12-02
value: Bảng quyết định cài đặt lấy mẫu theo từng tác vụ, danh sách kiểu lỗi (bị cắt cụt, ngân sách token suy luận, bẫy stop-sequence) và kế hoạch thử lặp lại 10 đầu vào x 5 lần chạy kèm mẫu yêu cầu chép-dán.
format: experiment
opening: command-or-code
---

```
prompt = "Gắn nhãn phiếu: thanh_toan, loi_ky_thuat hoặc khac.\nPhiếu: 'Tôi bị trừ tiền hai lần.'"
for lan in 1..5:
    in(goi_mo_hinh(prompt, temperature=0))     # mã giả, không phải SDK thật
```

Năm kết quả in ra có giống nhau không? Giờ đổi `temperature=0` sang một giá trị cao hơn rồi chạy lại. Vòng lặp nhỏ đó chính là thí nghiệm của cả bài này. Temperature, top-p, giới hạn token đầu ra và stop sequence không phải phép màu. Chúng là bốn nút điều khiển cách mô hình chọn từ tiếp theo và lúc nào thì dừng. Bạn có thể tự tìm ra mỗi nút làm gì trên chính prompt của mình trong khoảng 15 phút, không cần tin vào kinh nghiệm truyền miệng của ai, kể cả của chúng tôi.

## Giả thuyết cần kiểm chứng

Hãy ghi dự đoán ra giấy trước khi chạy. Giả thuyết tốt là giả thuyết có thể bị chứng minh là sai:

> "Với prompt gắn nhãn của tôi, temperature thấp cho cùng một đáp án thường xuyên hơn, còn temperature cao cho nhiều đáp án khác nhau hơn mà tỉ lệ đúng không tăng."

Mô hình ngôn ngữ viết từng [token](@guide:tokens) một. Ở mỗi bước, nó chấm điểm nhiều ứng viên. Sau cụm "Bầu trời có màu", "xanh" điểm cao, "trắng" thấp hơn, "chuối" gần như bằng không. Các thiết lập lấy mẫu (sampling) quyết định mô hình chọn thế nào trong danh sách đó. Nếu luôn lấy ứng viên đầu bảng, câu trả lời sẽ ổn định. Nếu thỉnh thoảng lấy ứng viên xếp thấp hơn, câu trả lời sẽ đa dạng hơn. Toàn bộ phần dưới đây chỉ để kiểm tra đúng sự đánh đổi đó.

## Chuẩn bị

Bạn cần một playground hoặc quyền gọi API, một prompt, và một tiêu chí chấm đạt mà script hoặc chính bạn áp dụng được.

| Hạng mục | Cần chuẩn bị |
| --- | --- |
| Đầu vào | 10 đầu vào thực tế cho cùng một việc (gắn nhãn, trích xuất, bản nháp ngắn), gồm vài ca khó |
| Quy tắc chấm | Viết trước khi chạy, ví dụ "JSON hợp lệ có khóa `nhan`" hoặc "nhãn nằm trong ba từ cho phép" |
| Phần cố định | Cùng mô hình, cùng prompt, cùng ngày. Ghi tên mô hình |
| Một biến số | Mỗi vòng chỉ đổi đúng một nút |
| Bảng kết quả | Bảng trống ở phần đọc kết quả |

Hãy chốt prompt trước. Chỉ dẫn mơ hồ gây ra câu trả lời tệ nhiều hơn hẳn việc temperature sai, nên hãy sửa prompt cho rõ theo bài [viết prompt tốt hơn](@guide:prompts) rồi mới thử các nút. Xem tài liệu nhà cung cấp để biết khoảng giá trị và mặc định của từng nút. Đừng chép con số từ bài hướng dẫn viết cho mô hình khác.

## Các bước thực hiện

**Thí nghiệm A: temperature (hoặc top-p).**
1. Chạy mỗi đầu vào 5 lần ở thiết lập mặc định. Đếm số lần đạt và số đáp án khác nhau.
2. Chỉ đổi temperature xuống thấp, lặp lại. Rồi lên cao hơn, lặp lại.
3. Muốn thử top-p thì làm ở vòng riêng và để temperature mặc định. Nhà cung cấp như OpenAI khuyên chỉnh cái này hoặc cái kia, không chỉnh cả hai (xem [tài liệu API của OpenAI](https://developers.openai.com/api/reference/resources/chat)).

**Thí nghiệm B: max output tokens.** Nhờ một câu trả lời dài, như danh sách mười mục. Đặt giới hạn rất thấp, rồi đặt đủ cao, và ghi lại chỗ văn bản bị cắt. Đây là mức trần chứ không phải mục tiêu: [tài liệu Anthropic](https://platform.claude.com/docs/en/api/messages) ghi rõ mô hình có thể dừng trước mức đó, nên đặt 4.000 không có nghĩa nó viết đủ 4.000. Giới hạn chỉ cắt chứ không làm câu trả lời gọn hơn. Muốn ngắn, hãy yêu cầu ngay trong prompt ("trả lời trong ba câu"). Nhớ rằng đầu vào cộng đầu ra phải vừa trong [cửa sổ ngữ cảnh](@guide:context).

**Thí nghiệm C: stop sequence.** Nhờ mô hình bọc đáp án trong dấu như `<answer>...</answer>` và đặt `</answer>` làm stop sequence. Kiểm tra xem đầu ra có kết thúc gọn không, và dấu đó thường không xuất hiện trong kết quả (API của Anthropic trả `stop_reason` là `stop_sequence` kèm đoạn khớp; OpenAI cho tối đa 4 chuỗi và không hỗ trợ tham số này ở một số mô hình suy luận). Sau đó thử một dấu hay xuất hiện trong văn bản thường, như dấu chấm, rồi xem câu trả lời bị cắt mà không có cảnh báo nào.

## Cách đọc kết quả

Điền vào bảng dưới đây. Bảng để trống có chủ đích: chúng tôi không đưa số liệu mình chưa đo.

| Thiết lập | Mô hình và ngày | Số lần đạt (trên 50) | Số đáp án khác nhau | Ghi chú |
| --- | --- | --- | --- | --- |
| Mặc định | | | | |
| Temperature thấp | | | | |
| Temperature cao hơn | | | | |
| Max tokens thấp | | | | bị cắt ở đâu? |
| Stop sequence | | | | dấu có nằm trong đầu ra? |

Cách diễn giải:

- **Số lần đạt giữ nguyên, số đáp án khác nhau tăng:** nút này làm câu trả lời đa dạng hơn chứ không tốt hơn. Hợp để động não, gần như không ảnh hưởng tới việc gắn nhãn.
- **Số lần đạt giảm khi temperature tăng:** việc này cần sự ổn định, hãy giữ temperature thấp.
- **Số đáp án khác nhau vẫn là 1 dù đã tăng:** có thể mô hình bỏ qua nút đó, xem phần "Đi sâu".
- **Temperature thấp mà lần nào cũng sai:** bình thường. Temperature thấp không làm mô hình trung thực hơn. Nó vẫn có thể tự tin lặp lại cùng một lỗi. Hãy giữ khâu kiểm tra thông tin, xem [AI bịa thông tin là gì](@guide:hallucination).

Hãy giữ thiết lập cho nhiều lần đạt nhất, ghi lại tên mô hình và ngày, vì phiên bản mô hình mới có thể hoạt động khác.

## Lỗi thường gặp

- Kết luận về temperature cao chỉ từ một lần chạy. Hãy chạy mỗi ca 5 đến 10 lần.
- Đặt max tokens thấp đến mức JSON bị cắt và trình phân tích của bạn báo lỗi. Với mô hình suy luận, phần suy nghĩ ẩn tính vào giới hạn đầu ra: OpenAI ghi rằng khi chạm trần, phản hồi có thể chưa hoàn tất, thậm chí trước khi có chữ nào hiển thị, nên hãy chừa dư chỗ khi mới thử ([hướng dẫn reasoning](https://developers.openai.com/api/docs/guides/reasoning)).
- Chọn stop sequence quá phổ biến, như "." hay ký tự xuống dòng, khiến câu trả lời dừng sớm. Hãy dùng một dấu riêng.
- Gửi tham số lấy mẫu cho mô hình từ chối chúng. Có mô hình giới hạn khoảng giá trị, có mô hình cố định giá trị, có mô hình trả lỗi. Mô hình suy luận thường cho chỉnh mức độ suy luận hoặc ngân sách suy nghĩ thay vào đó ([Anthropic: extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)).
- Dùng tên tham số cũ: trong tài liệu OpenAI, `max_tokens` đã được thay bằng `max_completion_tokens` và không dùng được với dòng o-series.
- Chỉnh các nút khi prompt vẫn còn mơ hồ.

## Đi sâu: vì sao các nút hoạt động như vậy

**Công thức trong một dòng.** Mô hình cho mỗi token ứng viên một điểm (logit, z). Temperature T chia các điểm trước khi đổi thành xác suất: p = exp(z/T) / tổng(exp(z/T)). Ví dụ tính tay với ba ứng viên điểm 2, 1 và 0. Các số chỉ để minh họa, không lấy từ mô hình thật.

| T | Token A | Token B | Token C |
| --- | --- | --- | --- |
| 0,5 | 0,867 | 0,117 | 0,016 |
| 1,0 | 0,665 | 0,245 | 0,090 |
| 2,0 | 0,506 | 0,307 | 0,186 |

T thấp làm khoảng cách giữa các xác suất giãn ra, T cao làm chúng phẳng lại. Khi T tiến về 0, lựa chọn thành "luôn lấy token đầu bảng" (giải mã tham lam). Top-p hoạt động khác: nó giữ nhóm nhỏ nhất các token đầu bảng sao cho tổng xác suất đạt ngưỡng. Ở T = 1 và top-p = 0,9, A cộng B đạt 0,910 nên nhóm còn {A, B}, được chuẩn hóa lại thành khoảng 0,73 và 0,27, còn C không bao giờ được chọn. Ý tưởng cắt "cái đuôi" kém tin cậy này đến từ [Holtzman và cộng sự, 2019](https://arxiv.org/abs/1904.09751).

**Chọn theo mục tiêu (điểm khởi đầu, không phải quy tắc).**

| Mục tiêu | Chỉnh gì | Đánh đổi |
| --- | --- | --- |
| Lặp lại được (trích xuất, phân loại) | Hạ temperature, giữ top-p mặc định | Mất đa dạng, vẫn không đảm bảo giống từng ký tự |
| Nhiều phương án (tên, ý tưởng) | Tăng nhẹ temperature, tạo nhiều lượt | Dễ lạc đề hơn, cần lọc |
| Chặn "đuôi" từ lạ nhưng giữ tự nhiên | Hạ top-p, giữ temperature | Khó đoán hơn nếu đổi cả hai |
| Đầu ra bị cắt | Tăng giới hạn, rút ngắn yêu cầu | Tốn tiền và chậm hơn |

**Mẫu yêu cầu để thử.** Tên trường khác nhau giữa các nhà cung cấp, nên đây chỉ là khung.

```
{
  "model": "<TÊN_MÔ_HÌNH>",
  "temperature": <GIÁ_TRỊ_THẤP>,   // chỉ đổi temperature HOẶC top_p
  "max_tokens": <TRẦN_ĐẦU_RA>,     // có thể là max_completion_tokens
  "stop": ["</answer>"],           // dấu không xuất hiện trong văn bản thường
  "messages": [{"role": "user", "content": "<CÂU_HỎI_THỬ>"}]
}
```

**Temperature bằng 0 có đảm bảo giống hệt không?** Không nhất thiết. Nó làm đầu ra nhất quán hơn nhiều, nhưng một số hệ thống vẫn dao động nhẹ. Thí nghiệm A của bạn sẽ cho biết hệ thống của bạn thế nào.

**Khi nào lời khuyên này không áp dụng:** Ứng dụng chat không có các nút này, mô hình cố định hoặc từ chối tham số lấy mẫu, hay việc cần đúng tuyệt đối (kế toán, pháp lý): hãy bỏ qua việc chỉnh số, tập trung vào [prompt](@guide:prompts) và [cách chọn giữa prompt, RAG và fine-tuning](@guide:choose-approach), rồi kiểm tra bằng mã và con người.

Muốn giữ lại kết quả cùng khung prompt đã dùng? Hãy tải [bảng mẫu prompt miễn phí](@res:prompts) và chép một bố cục cho lần thử sau.

## Những điều cần nhớ

- Temperature và top-p điều khiển độ ngẫu nhiên khi chọn từ. Thấp là ổn định hơn, cao là đa dạng hơn, cả hai đều không làm câu trả lời đúng hơn.
- Max output tokens là mức trần và nó cắt văn bản. Muốn ngắn gọn, hãy yêu cầu trong prompt.
- Stop sequence kết thúc đầu ra tại một dấu hiệu, nên chọn dấu không bao giờ xuất hiện tự nhiên.
- Mỗi lần chỉ đổi một nút, trên cùng bộ đầu vào, và chạy mỗi ca nhiều lần.
- Một số mô hình hạn chế hoặc bỏ qua các nút này, hãy xem tài liệu đúng mô hình bạn dùng.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Holtzman et al., The Curious Case of Neural Text Degeneration (nucleus sampling)](https://arxiv.org/abs/1904.09751)
- [OpenAI API reference: Chat (temperature, top_p, max_completion_tokens, stop)](https://developers.openai.com/api/reference/resources/chat)
- [OpenAI: Reasoning models (max_output_tokens, reasoning tokens)](https://developers.openai.com/api/docs/guides/reasoning)
- [Anthropic API: Messages (max_tokens, stop_sequences)](https://platform.claude.com/docs/en/api/messages)
- [Anthropic: Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

## Câu hỏi thường gặp

### Nên dùng temperature bao nhiêu?

Không có giá trị tốt nhất duy nhất. Dùng giá trị thấp cho việc cần chính xác, dựa trên dữ kiện hoặc có cấu trúc, và giá trị cao hơn cho việc sáng tạo, trong khoảng giá trị mà tài liệu của nhà cung cấp cho phép. Hãy bắt đầu từ mặc định và chỉ chỉnh khi thấy vấn đề rõ ràng.

### Có nên đổi temperature và top-p cùng lúc không?

Thường là không. Cả hai đều ảnh hưởng độ ngẫu nhiên, nên đổi cùng lúc khiến bạn khó biết điều gì gây ra khác biệt. Nhiều nhà cung cấp gợi ý chỉ đổi một và giữ nguyên cái còn lại.

### Temperature bằng 0 có đảm bảo câu trả lời giống hệt mỗi lần không?

Không nhất thiết. Nó làm đầu ra nhất quán hơn nhiều, nhưng một số hệ thống vẫn dao động nhẹ do cách chúng vận hành. Nếu cần kết quả lặp lại chính xác, hãy tự kiểm thử với nhà cung cấp của bạn, đừng mặc định là được.

### Vì sao câu trả lời dừng giữa chừng một câu?

Nhiều khả năng câu trả lời đã chạm giới hạn max output tokens, hoặc gặp một stop sequence. Hãy tăng giới hạn, yêu cầu đầu ra ngắn hơn, hoặc kiểm tra xem stop sequence có xuất hiện trong văn bản bình thường không.

### Vì sao API từ chối thiết lập temperature của tôi?

Một số mô hình không chấp nhận nó hoặc chỉ cho phép vài giá trị, đặc biệt là các mô hình mới hoặc thiên về suy luận. Hãy xem tài liệu hiện hành của đúng mô hình đó, rồi bỏ hoặc điều chỉnh tham số.
