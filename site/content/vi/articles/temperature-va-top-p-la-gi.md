---
id: settings
title: Temperature, top-p và max tokens là gì? Giải thích dễ hiểu
description: Hiểu temperature, top-p, giới hạn token đầu ra và stop sequence bằng lời dễ hiểu, kèm bảng chọn, danh sách lỗi và lý do một số mô hình bỏ qua chúng.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
verified: 2026-12-02
value: A per-task decision table for sampling settings, a failure-mode list (truncation, reasoning-token budgets, stop-sequence traps) and a repeatable 10-input x 5-run test plan with a copy-paste request template.
---

Khi dùng API AI hoặc một khu thử nghiệm (playground), bạn sẽ thấy một bảng các nút chỉnh: temperature, top-p, max tokens, stop sequence. Nghe có vẻ kỹ thuật, và nhiều bài hướng dẫn biến chúng thành phép màu. Thực ra không phải vậy. Đó chỉ là những công cụ điều khiển cách mô hình chọn từ tiếp theo và lúc nào nó dừng. Bài này giải thích từng thiết lập bằng lời đơn giản, cho biết khi nào nên đổi, và lưu ý một điểm quan trọng: không phải mô hình nào cũng cho bạn dùng các thiết lập này như những mô hình cũ.

## Mô hình chọn từ như thế nào

Mô hình ngôn ngữ viết từng [token](@guide:tokens) một. Ở mỗi bước, nó tính xác suất cho nhiều token có thể đứng tiếp theo. Sau cụm "Bầu trời có màu", từ "xanh" có thể rất có khả năng, "trắng" ít hơn, còn "chuối" cực kỳ khó xảy ra. Các thiết lập lấy mẫu (sampling) quyết định **cách mô hình chọn trong danh sách đó**.

Nếu luôn chọn token có khả năng cao nhất, câu trả lời ổn định và dễ lặp lại. Nếu đôi khi chọn token ít khả năng hơn, câu trả lời đa dạng hơn và đôi khi bất ngờ hơn. Sự đánh đổi này chính là cốt lõi của temperature và top-p.

## Temperature

**Temperature** điều khiển mức độ "phiêu lưu" khi chọn từ.

- **Temperature thấp** (gần bằng không): mô hình bám vào các token có khả năng cao nhất. Câu trả lời nhất quán, tập trung và dễ lặp lại hơn, dù không đảm bảo giống hệt mỗi lần.
- **Temperature cao hơn**: mô hình chọn rộng hơn. Câu trả lời đa dạng, sáng tạo và khó đoán hơn, nhưng cũng dễ lạc đề hoặc mắc lỗi hơn.

Khoảng giá trị hợp lệ và giá trị mặc định tùy nhà cung cấp, vì vậy hãy xem tài liệu hiện hành thay vì giả định một thang đo.

| Nhiệm vụ | Lựa chọn thường dùng |
| --- | --- |
| Trích xuất dữ liệu, phân loại, đầu ra có cấu trúc | Thấp |
| Trả lời câu hỏi dựa trên văn bản được cung cấp | Thấp |
| Viết mã bạn sẽ kiểm thử | Thấp đến vừa |
| Soạn thảo và tóm tắt hằng ngày | Mặc định hoặc vừa |
| Động não tên gọi, khẩu hiệu, ý tưởng truyện | Cao hơn |

Temperature thấp **không** làm mô hình trung thực. Nó vẫn có thể tự tin lặp lại cùng một đáp án sai. Về độ tin cậy, xem [AI bịa thông tin là gì](@guide:hallucination).

## Top-p (nucleus sampling)

**Top-p** (còn gọi là nucleus sampling, do [Holtzman và cộng sự đề xuất năm 2019](https://arxiv.org/abs/1904.09751)) là một cách khác để giới hạn lựa chọn. Thay vì điều chỉnh hình dạng xác suất, nó chỉ giữ lại nhóm nhỏ nhất gồm các token có khả năng cao nhất sao cho tổng xác suất đạt một ngưỡng, và bỏ qua phần còn lại. Top-p thấp nghĩa là nhóm ứng viên nhỏ và an toàn hơn. Top-p cao cho phép nhiều lựa chọn hiếm hơn.

Cả temperature và top-p đều thay đổi độ ngẫu nhiên, nên chỉnh cả hai cùng lúc làm kết quả khó lý giải. Lời khuyên phổ biến từ các nhà cung cấp là **chỉnh cái này hoặc cái kia, không chỉnh cả hai**. Chẳng hạn, [tài liệu API của OpenAI](https://developers.openai.com/api/reference/resources/chat) nói chung khuyên chỉnh temperature hoặc top_p chứ không chỉnh cả hai. Hãy xem nhà cung cấp của bạn khuyến nghị gì.

## Max output tokens (giới hạn token đầu ra)

**Max output tokens** đặt độ dài tối đa của câu trả lời. Đây là giới hạn trên, không phải mục tiêu: [tài liệu Anthropic](https://platform.claude.com/docs/en/api/messages) ghi rõ mô hình có thể dừng trước khi chạm mức này. Đặt 4.000 không có nghĩa mô hình sẽ viết đủ 4.000.

- Đặt **đủ cao** để câu trả lời trọn vẹn. Nếu quá thấp, câu trả lời bị cắt giữa chừng.
- Đặt **hợp lý** để kiểm soát chi phí và độ trễ, vì bạn trả tiền cho token đầu ra và câu trả lời dài mất nhiều thời gian hơn.
- Muốn câu trả lời *ngắn*, hãy nói trong prompt ("trả lời trong ba câu"). Đừng chỉ dựa vào giới hạn, vì giới hạn chỉ cắt văn bản chứ không làm nó súc tích.
- Nhớ [cửa sổ ngữ cảnh](@guide:context): đầu vào cộng đầu ra phải vừa trong đó.

## Stop sequence

**Stop sequence** là một đoạn văn bản báo cho mô hình dừng ngay khi nó sắp tạo ra đoạn đó. Ví dụ:

- Dừng ở `END` để mô hình không nói tiếp sau một khối có cấu trúc.
- Dừng ở `\n\nNgười dùng:` trong định dạng nhập vai để mô hình không tự viết lượt của người dùng.
- Dừng ở dấu đóng như `</answer>` khi bạn xử lý đầu ra bằng mã.

Chúng hữu ích để có đầu ra gọn gàng, dễ phân tích. Bản thân stop sequence thường không nằm trong kết quả (API của Anthropic trả về `stop_reason` là `stop_sequence` kèm đoạn đã khớp; [OpenAI cho tối đa 4 chuỗi](https://developers.openai.com/api/reference/resources/chat) và không hỗ trợ tham số này ở một số mô hình suy luận). Hãy chọn dấu hiệu không xuất hiện tự nhiên trong câu trả lời.

## Cảnh báo: không phải mô hình nào cũng dùng các nút này

Đây là chỗ nhiều hướng dẫn đã lỗi thời. Nhà cung cấp và mô hình khác nhau:

- Một số mô hình **giới hạn khoảng giá trị** của thiết lập lấy mẫu hoặc cố định một số giá trị.
- Một số mô hình **bỏ qua hoặc từ chối** temperature hay top-p, đặc biệt là các mô hình mới, và API có thể trả về lỗi nếu bạn gửi chúng.
- **Mô hình suy luận (reasoning)**, vốn suy nghĩ qua vấn đề rồi mới trả lời, thường hoạt động khác. Chúng có thể có điều khiển về mức độ suy luận hoặc ngân sách suy nghĩ thay thế, và cả phần trả lời hiển thị lẫn phần suy nghĩ ẩn đều có thể tính vào giới hạn (xem [hướng dẫn reasoning của OpenAI](https://developers.openai.com/api/docs/guides/reasoning) và [tài liệu thinking của Anthropic](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)).
- Tên gọi, giá trị mặc định và khoảng giá trị khác nhau giữa các nhà cung cấp.

**Luôn xem tài liệu hiện hành cho đúng mô hình bạn dùng.** Đừng sao chép thiết lập từ bài hướng dẫn viết cho mô hình khác.

## Cách thử nghiệm mà không bị rối

1. **Bắt đầu với giá trị mặc định.** Chúng được chọn để hoạt động tốt cho dùng chung.
2. **Sửa prompt trước.** Chỉ dẫn mơ hồ gây ra câu trả lời tệ nhiều hơn hẳn việc temperature sai. Xem [viết prompt tốt hơn](@guide:prompts).
3. **Mỗi lần chỉ đổi một thiết lập.** Nếu đổi cùng lúc temperature, top-p và max tokens, bạn sẽ không biết cái nào có tác dụng.
4. **Dùng cùng bộ đầu vào kiểm thử** mỗi lần, tốt nhất từ mười ca trở lên, và so sánh kết quả cạnh nhau.
5. **Chạy mỗi ca nhiều lần** khi thử temperature cao hơn, vì một mẫu đơn lẻ có thể đánh lừa bạn.
6. **Ghi lại điều hiệu quả** cho từng loại việc để dùng lại.

## Hướng dẫn chọn nhanh

- Cần đầu ra nhất quán và chính xác? Giảm độ ngẫu nhiên.
- Cần ý tưởng mới hoặc đa dạng? Tăng nhẹ và tạo nhiều phương án.
- Câu trả lời bị cắt? Tăng max output tokens hoặc yêu cầu định dạng ngắn hơn.
- Mô hình nói lan man vượt khỏi định dạng mong muốn? Dùng chỉ dẫn rõ ràng và, nếu được hỗ trợ, một stop sequence.
- Thiết lập dường như không có tác dụng hoặc báo lỗi? Có thể mô hình đó không hỗ trợ. Hãy đọc tài liệu.

## Đi sâu hơn

**Bảng chọn theo mục tiêu** (điểm khởi đầu, không phải quy tắc):

| Mục tiêu | Chỉnh gì | Đánh đổi |
| --- | --- | --- |
| Đầu ra lặp lại được (trích xuất, phân loại) | Hạ temperature, giữ top-p mặc định | Mất đa dạng; vẫn không đảm bảo giống hệt từng ký tự |
| Nhiều phương án khác nhau (tên, ý tưởng) | Tăng nhẹ temperature, tạo nhiều lượt | Dễ lạc đề hơn, cần lọc |
| Chặn "đuôi" từ lạ nhưng giữ tự nhiên | Hạ top-p, giữ temperature | Khó đoán hơn nếu đổi cả hai |
| Đầu ra bị cắt | Tăng giới hạn đầu ra, rút ngắn yêu cầu | Tốn tiền và chậm hơn |

**Mẫu yêu cầu để thử.** Tên trường khác nhau giữa các nhà cung cấp, nên đây chỉ là khung; hãy kiểm tra tài liệu hiện hành.

```
{
  "model": "<TÊN_MÔ_HÌNH>",
  "temperature": <GIÁ_TRỊ_THẤP>,   // chỉ đổi temperature HOẶC top_p
  "max_tokens": <TRẦN_ĐẦU_RA>,     // tên trường có thể là max_completion_tokens
  "stop": ["</answer>"],           // chọn dấu không xuất hiện trong văn bản thường
  "messages": [{"role": "user", "content": "<CÂU_HỎI_THỬ>"}]
}
```

**Kế hoạch kiểm thử lặp lại được (khoảng 10 phút):**
1. Chọn 10 đầu vào, gồm vài ca khó.
2. Chạy mỗi ca 5 lần ở một mức thiết lập.
3. Đếm số câu trả lời khác nhau và số lần sai. Ghi lại thành bảng.
4. Đổi đúng một thiết lập, lặp lại. Giữ mức nào ít sai mà vẫn đủ đa dạng.

**Các lỗi hay gặp:**
- **Cắt cụt do mô hình suy luận:** phần suy nghĩ ẩn tính vào giới hạn đầu ra. OpenAI ghi rằng khi chạm trần, phản hồi có thể ở trạng thái chưa hoàn tất, thậm chí trước khi có chữ nào hiển thị, và gợi ý chừa dư chỗ khi mới thử.
- **Stop sequence quá phổ biến:** chọn "." hay "\n" sẽ dừng sớm. Hãy dùng dấu riêng như `</answer>`.
- **Đổi tên tham số:** trong tài liệu OpenAI, `max_tokens` đã được thay bằng `max_completion_tokens` và không dùng được với dòng o-series.
- **Kết luận từ một mẫu:** một lần chạy tốt không chứng minh gì.
- **Nghĩ temperature thấp là đúng sự thật:** nó chỉ làm câu trả lời ổn định hơn, kể cả khi sai.

**Khi lời khuyên này KHÔNG áp dụng.** Nếu mô hình bạn dùng cố định hoặc từ chối các tham số lấy mẫu, hoặc bạn chỉ dùng ứng dụng chat không có các nút này, hãy bỏ qua phần chỉnh số và tập trung vào [prompt](@guide:prompts) và cách [chọn giữa prompt, RAG và fine-tuning](@guide:choose-approach). Với đầu ra phải hoàn toàn xác định (kế toán, pháp lý), đừng dựa vào cài đặt lấy mẫu; hãy kiểm tra bằng mã và con người. Xem thêm [giới hạn token](@guide:tokens) khi tính chi phí.

## Những điều cần nhớ

- Temperature và top-p điều khiển độ ngẫu nhiên khi chọn từ. Thấp là ổn định hơn, cao là đa dạng hơn.
- Max output tokens là mức trần và nó cắt văn bản chứ không làm ngắn gọn. Hãy yêu cầu sự ngắn gọn ngay trong prompt.
- Stop sequence kết thúc đầu ra tại một dấu hiệu, hữu ích cho định dạng sạch.
- Một số mô hình hạn chế hoặc bỏ qua thiết lập lấy mẫu, và mô hình suy luận hoạt động khác, nên hãy xem tài liệu của nhà cung cấp.
- Sửa prompt trước, rồi mỗi lần đổi một thứ và kiểm thử trên cùng bộ đầu vào.

**Nguồn (đã kiểm tra 2026-12-02)**

- [Holtzman et al., The Curious Case of Neural Text Degeneration (nucleus sampling)](https://arxiv.org/abs/1904.09751)
- [OpenAI API reference: Chat (temperature, top_p, max_completion_tokens, stop)](https://developers.openai.com/api/reference/resources/chat)
- [OpenAI: Reasoning models (max_output_tokens, reasoning tokens)](https://developers.openai.com/api/docs/guides/reasoning)
- [Anthropic API: Messages (max_tokens, stop_sequences)](https://platform.claude.com/docs/en/api/messages)
- [Anthropic: Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

## Câu hỏi thường gặp

### Nên dùng temperature bao nhiêu?

Không có giá trị tốt nhất duy nhất. Dùng giá trị thấp cho việc chính xác, dựa trên sự kiện hoặc có cấu trúc, và giá trị cao hơn cho việc sáng tạo, trong khoảng mà nhà cung cấp tài liệu hóa. Hãy bắt đầu từ mặc định và chỉ chỉnh khi thấy vấn đề rõ ràng.

### Có nên đổi temperature và top-p cùng lúc không?

Thường là không. Cả hai đều ảnh hưởng độ ngẫu nhiên, nên đổi cùng lúc khiến bạn khó biết điều gì gây ra khác biệt. Nhiều nhà cung cấp gợi ý chỉ đổi một và giữ nguyên cái còn lại.

### Temperature bằng 0 có đảm bảo câu trả lời giống hệt mỗi lần không?

Không nhất thiết. Nó làm đầu ra nhất quán hơn nhiều, nhưng một số hệ thống vẫn có biến thiên nhỏ do cách chúng chạy. Nếu cần lặp lại chính xác, hãy tự kiểm thử trên nhà cung cấp của bạn và đừng giả định.

### Vì sao câu trả lời dừng giữa chừng một câu?

Nhiều khả năng đã chạm giới hạn max output tokens, hoặc gặp một stop sequence. Hãy tăng giới hạn, yêu cầu đầu ra ngắn hơn, hoặc kiểm tra xem stop sequence có xuất hiện trong văn bản bình thường không.

### Vì sao API từ chối thiết lập temperature của tôi?

Một số mô hình không chấp nhận nó hoặc chỉ cho phép vài giá trị, đặc biệt là các mô hình mới hoặc thiên về suy luận. Hãy xem tài liệu hiện hành cho đúng mô hình và bỏ hoặc điều chỉnh tham số đó.
