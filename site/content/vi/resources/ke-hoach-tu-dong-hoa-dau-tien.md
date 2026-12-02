---
id: automation
title: Kế hoạch tự động hóa đầu tiên: ví dụ đã điền sẵn để bạn sao chép
description: Lên kế hoạch tự động hóa AI đầu tiên trên một trang. Xem phiếu được điền cho ví dụ thật, gồm thời gian tiết kiệm, prompt, quy tắc an toàn và kế hoạch kiểm thử.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: tự động hóa ai | lập kế hoạch workflow | tự động hóa đầu tiên | n8n | tự động hóa email | mẫu prompt ai
value: Một phiếu kế hoạch được điền trọn vẹn cho một tự động hóa cụ thể, kèm phép tính thời gian tiết kiệm, prompt chạy được và kế hoạch kiểm thử bạn có thể chỉnh lại.
image: /img/resources/ke-hoach-tu-dong-hoa-dau-tien.svg
image_alt: Phiếu kế hoạch tự động hóa đầu tiên được điền cho hộp thư cửa hàng: mục tiêu, trigger, đầu vào, bước AI, đầu ra và người duyệt, chỉ lưu nháp và có người duyệt.
---

Một tự động hóa đầu tiên tốt tiết kiệm khoảng 40 phút mỗi tuần, không đụng đến tiền và không tự gửi gì cả. Trang này cho bạn xem phiếu kế hoạch được điền cho một ví dụ, để bạn thấy thế nào là "tốt" trước khi điền phiếu của mình.

![Phiếu kế hoạch được điền cho hộp thư cửa hàng|Ví dụ: gắn nhãn và soạn nháp trả lời, chỉ lưu nháp, có người duyệt.](/img/resources/ke-hoach-tu-dong-hoa-dau-tien.svg)

## Ví dụ: hộp thư của một cửa hàng

Dana có một tiệm bánh nhỏ bán qua mạng. Hộp thư chung nhận khoảng 25 email mỗi tuần, phần lớn là "Đơn của tôi đang ở đâu?", "Đổi ngày giao được không?" và thỉnh thoảng một lời phàn nàn. Mỗi email cô mất khoảng 2 phút: đọc, xác định loại, viết thư trả lời. Tổng cộng khoảng 50 phút mỗi tuần.

**Giả định, nêu rõ để bạn thay đổi:** 25 email mỗi tuần, 2 phút mỗi email khi làm tay, 10 phút mỗi tuần để duyệt bản nháp. Thời gian tiết kiệm: 50 trừ 10, còn khoảng 40 phút mỗi tuần. Nếu bạn chỉ có 5 email, mức tiết kiệm nhỏ và đây không phải dự án đầu tiên tốt.

Ví dụ này được bịa ra để dạy. Con số của bạn sẽ khác.

## Bước 1: mô tả (đã điền)

| Mục | Câu trả lời của Dana |
| --- | --- |
| Mục tiêu (một câu) | Gắn nhãn mỗi email của cửa hàng và lưu bản nháp trả lời, để tôi bớt khoảng 40 phút mỗi tuần. |
| Trigger (điều gì khởi động, bao lâu một lần) | Có email mới vào hộp thư chung; khoảng 25 email mỗi tuần. |
| Đầu vào (dữ liệu chính xác nhận được) | Tiêu đề và nội dung chữ. Không tệp đính kèm. Không thông tin thanh toán. |
| Bước AI (cần làm gì) | Chọn một nhãn (đơn hàng, khiếu nại, khác) và viết nháp ngắn, giọng thân thiện. |
| Đầu ra (kết quả đi đâu) | Một nhãn trên email và một bản nháp đã lưu trong hộp thư. Không gửi gì. |
| Người phụ trách (ai duyệt) | Dana, mỗi sáng; cô cũng kiểm tra 10 email mẫu mỗi tuần. |

**Vì sao cách này hiệu quả.** Mỗi ô đủ cụ thể để một người lạ dựng được. Nếu một ô mơ hồ, như "xử lý email khách hàng", bản dựng cũng mơ hồ. Cách kiểm: đưa bảng cho một người bạn và nhờ họ giải thích điều gì xảy ra khi có email đến. Nếu họ đoán sai, hãy viết lại ô đó.

## Bước 2: đây có phải việc đầu tiên tốt không? (chấm điểm)

| Phép thử | Kiểm tra của Dana |
| --- | --- |
| Tôi làm việc này ít nhất mỗi tuần. | Có, mỗi ngày. |
| Làm tay chỉ mất vài phút. | Có, 2 phút mỗi email. |
| Lỗi dễ nhận ra và rẻ để sửa. | Có: nhãn sai thấy ngay, và nháp không được gửi. |
| Tôi mô tả được kết quả tốt trông thế nào. | Có: đúng nhãn, lịch sự, đúng điều email hỏi. |
| Chủ yếu là văn bản: tóm tắt, gắn nhãn, soạn nháp hoặc trích xuất. | Có. |
| Không tiêu tiền, xóa dữ liệu hay tự động nhắn cho khách hàng. | Có: chỉ có bản nháp. |

Sáu chữ "có", nên đạt. Một chữ "không" là tín hiệu, không phải lệnh cấm. Nếu trượt phép thử cuối, hãy thiết kế lại (ví dụ soạn nháp thay vì gửi) đến khi đạt.

## Bước 3: prompt (đã điền)

Một prompt tốt nêu vai trò và nhiệm vụ, liệt kê quy tắc gồm việc cần làm khi không chắc, cố định định dạng đầu ra, và chỉ đưa dữ liệu cần thiết.

```
Bạn là trợ lý cho hộp thư chung của một tiệm bánh nhỏ.
Nhiệm vụ: đọc một email của khách và trả về nhãn và bản nháp.

Quy tắc:
- Nhãn phải đúng một trong: order, complaint, other.
- Viết nháp thân thiện, ngắn, tối đa 90 từ.
- Chỉ dùng thông tin có trong email. Không bịa tình trạng đơn,
  giá hay ngày giao.
- Nếu không chắc nhãn hoặc khách muốn gì, đặt nhãn là
  "needs-attention" và để trống phần nháp.

Định dạng đầu ra (đúng hai dòng này):
LABEL: <nhãn>
DRAFT: <nội dung>

Tiêu đề email: {{subject}}
Nội dung email: {{body}}
```

Hãy để ý ba lựa chọn. Nhãn "needs-attention" cho mô hình một lối thoát an toàn thay vì đoán. Định dạng hai dòng cố định giúp bước sau đọc kết quả đáng tin. Và chỉ tiêu đề cùng nội dung được đưa vào: không có danh bạ khách hàng, không có cơ sở dữ liệu đơn hàng.

## Bước 4: an toàn (đã điền)

- **Nháp, không gửi.** Công cụ của Dana lưu nháp vào hộp thư. Một người bấm gửi.
- **Quyền tối thiểu.** Kết nối đọc được hộp thư chung và tạo nháp. Nó không gửi, không xóa, không mở thư mục khác.
- **Bí mật nằm trong cài đặt bảo mật.** API key nằm trong kho thông tin xác thực của công cụ, không nằm trong prompt hay ghi chú workflow.
- **Đã xem quyền riêng tư.** Dana đọc tài liệu dữ liệu và quyền riêng tư của nhà cung cấp AI lẫn công cụ tự động hóa, và chọn cài đặt huấn luyện có chủ đích. Tên và địa chỉ khách là dữ liệu cá nhân thật. Nếu bạn xử lý dữ liệu người khác, xem [Dùng AI an toàn](@res:safety).
- **Giới hạn sử dụng.** Một mức chi tiêu tối đa hàng tháng và giới hạn số lần chạy mỗi ngày giúp một vòng lặp lỗi không tạo hóa đơn lớn.

## Bước 5: kiểm thử (đã điền)

| Đầu vào thử | Dana mong đợi |
| --- | --- |
| 10 email mẫu của tháng trước (đã xóa tên) | Nhãn khớp nhãn của cô ở ít nhất 8 trên 10 |
| Email có nội dung trống | Nhãn "needs-attention", không có nháp |
| Chuỗi thư chuyển tiếp dài 3.000 từ | Không lỗi; có nhãn hoặc "needs-attention" |
| Email bằng ngôn ngữ khác | Nhãn hợp lý hoặc "needs-attention" |
| Email đòi hoàn tiền 500 | Nhãn "complaint" và bản nháp không hứa hẹn gì |

Sau đó cô bật thông báo lỗi, bảo đảm mục lỗi rơi vào nhãn "cần xử lý", và bắt đầu với vài email thật, không phải tất cả. Mốc "8 trên 10" là lựa chọn của cô cho việc soạn nháp rủi ro thấp. Hãy chọn mốc của bạn trước khi thử, để không dời mục tiêu về sau.

## Bước 6: xem lại (đã điền)

Mỗi tuần Dana đọc 10 email ngẫu nhiên cùng nhãn và bản nháp. Nếu sai hơn hai, cô sửa prompt hoặc tạm dừng workflow. Cô cũng giữ một ghi chú ngắn về quy trình thủ công: email nằm ở đâu, cô gắn nhãn thế nào và các mẫu thư trả lời quen dùng. Nếu công cụ hỏng, cô không bị kẹt.

## Lỗi thường gặp

- **Bắt đầu quá lớn.** Dự án đầu tiên mà gửi, trả tiền hay xóa sẽ dạy bạn bằng bài học đắt. Hãy bắt đầu với bản nháp.
- **Đầu vào mơ hồ.** "Tin nhắn của khách" không phải một trường dữ liệu. Hãy gọi tên dữ liệu chính xác.
- **Không cho mô hình lối thoát.** Thiếu "nếu không chắc, hãy nói rõ", nó sẽ đoán.
- **Chỉ thử với dữ liệu hoàn hảo.** Đầu vào thật có thể trống, rất dài, thô lỗ và lạ.

## Đào sâu cho người có kinh nghiệm

Hãy coi workflow là một chuỗi bước, trong đó chỉ một bước là bước AI. Việc xác định (định tuyến, bộ lọc, định dạng) để cho mã thông thường, còn mô hình chỉ dành cho việc ngôn ngữ. Hướng dẫn xây agent của Anthropic nêu cùng ý này: ưu tiên workflow đơn giản, ghép được, thay vì hệ thống tự chủ phức tạp, cho đến khi bạn chứng minh được là cần hơn.

Hai thói quen có lợi sớm. Hãy xác thực đầu ra của mô hình trước khi dùng: nếu nhãn không thuộc giá trị cho phép, đưa mục đó vào danh sách "cần xử lý". Và ghi log mỗi lần chạy (nhãn, thời gian, kết quả) để đo tỷ lệ lỗi. Trong n8n, workflow xử lý lỗi có thể báo cho bạn khi có lần chạy thất bại.

**Khi nào không phù hợp.** Nếu email chứa dữ liệu bị quản lý chặt, nếu bản nháp sai có thể gây hại cho ai đó, hoặc nếu khối lượng chỉ vài mục mỗi tuần, quy trình thủ công hoặc thư mẫu sẽ tốt hơn. Không phải việc gì cũng cần AI.

## Câu hỏi thường gặp

### Tôi có cần biết lập trình để dựng cái này không?

Không. Các công cụ trực quan như n8n, Zapier hay Make có thể chạy trigger, bước AI và thao tác tạo nháp. [Hướng dẫn n8n](@guide:n8n-tutorial-beginners) của chúng tôi chỉ một cách làm.

### Khi nào nên cho nó tự động gửi?

Chỉ sau nhiều tuần nháp chính xác, với loại tin rủi ro thấp, có giới hạn tốc độ và cách dừng dễ dàng. Nhiều nhóm không bao giờ cần đến.

### Nên dùng mô hình AI nào?

Với việc gắn nhãn và soạn nháp ngắn, mô hình nhỏ, nhanh thường đủ; hãy thử hai mô hình và so kết quả trên email mẫu của bạn. Xem [chọn mô hình AI](@guide:choosing-an-ai-model).

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (tài liệu Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (tài liệu Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (tài liệu n8n)](https://docs.n8n.io/flow-logic/error-handling/)

## Xem thêm

- [Tự động hóa bằng AI cho người mới](@guide:automation)
- [Hướng dẫn n8n cho người mới](@guide:n8n-tutorial-beginners)
- [Tự động hóa email bằng AI và n8n](@guide:automate-email-with-n8n)
- [Checklist dùng AI an toàn](@res:safety)
- [Viết prompt tốt hơn](@guide:prompts)

## Checklist để in {#print}

### Bước 1: Mô tả

| Mục | Câu trả lời của bạn |
| --- | --- |
| Mục tiêu (một câu) | |
| Trigger (điều gì khởi động, bao lâu một lần) | |
| Đầu vào (dữ liệu chính xác nhận được) | |
| Bước AI (cần làm gì) | |
| Đầu ra (kết quả đi đâu) | |
| Người phụ trách (ai duyệt) | |

### Bước 2: Đây có phải việc đầu tiên tốt không?

- [ ] Tôi làm việc này ít nhất mỗi tuần.
- [ ] Làm tay chỉ mất vài phút.
- [ ] Lỗi dễ nhận ra và rẻ để sửa.
- [ ] Tôi mô tả được kết quả tốt trông thế nào.
- [ ] Chủ yếu là văn bản: tóm tắt, gắn nhãn, soạn nháp hoặc trích xuất.
- [ ] Không tiêu tiền, xóa dữ liệu hay tự động nhắn cho khách hàng.

### Bước 3: Viết prompt cho AI

- [ ] Đã nêu vai trò và nhiệm vụ.
- [ ] Đã liệt kê quy tắc, gồm "nếu không chắc, hãy nói rõ."
- [ ] Định dạng đầu ra cố định (ví dụ các trường có tên).
- [ ] Chỉ gồm dữ liệu cần thiết.

### Bước 4: An toàn

- [ ] Kết quả được lưu thành bản nháp hoặc gửi đi chờ duyệt.
- [ ] Mỗi kết nối chỉ có quyền tối thiểu.
- [ ] Mật khẩu và khóa nằm trong cài đặt bảo mật.
- [ ] Tôi đã xem cài đặt riêng tư của mọi công cụ liên quan.
- [ ] Đã đặt giới hạn sử dụng.

### Bước 5: Kiểm thử

- [ ] Đã chạy với dữ liệu mẫu, không phải dữ liệu thật.
- [ ] Đã thử đầu vào bình thường, trống, rất dài và bất thường.
- [ ] Đã bật thông báo lỗi.
- [ ] Mục lỗi đi vào danh sách "cần xử lý".
- [ ] Đã bắt đầu với vài mục thật.

### Bước 6: Xem lại

- [ ] Mỗi tuần tôi sẽ kiểm tra một mẫu đầu ra.
- [ ] Tôi giữ quy trình thủ công được ghi lại để dự phòng.
