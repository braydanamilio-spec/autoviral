---
id: automation
title: Kế hoạch tự động hóa đầu tiên: ví dụ đã điền sẵn để bạn sao chép
description: Lên kế hoạch tự động hóa AI đầu tiên trên một trang. Xem phiếu đã điền cho ví dụ, gồm thời gian tiết kiệm, prompt, quy tắc an toàn và kế hoạch kiểm thử.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: tự động hóa ai | lập kế hoạch workflow | tự động hóa đầu tiên | n8n | tự động hóa email | mẫu prompt ai
value: Một phiếu kế hoạch được điền trọn vẹn cho một tự động hóa cụ thể, kèm phép tính thời gian tiết kiệm, prompt chạy được và kế hoạch kiểm thử bạn có thể chỉnh lại.
image: /img/resources/ke-hoach-tu-dong-hoa-dau-tien.svg
image_alt: Phiếu kế hoạch tự động hóa đầu tiên được điền cho hộp thư cửa hàng: mục tiêu, trigger, đầu vào, bước AI, đầu ra và người duyệt, chỉ lưu nháp và có người duyệt.
---

Một quy trình tự động hóa đầu tiên tốt sẽ tiết kiệm khoảng 40 phút mỗi tuần, không đụng đến tiền và không bao giờ tự gửi thứ gì. Trang này cho bạn xem phiếu kế hoạch đã điền cho một ví dụ, để bạn thấy thế nào là "tốt" trước khi điền phiếu của mình.

![Phiếu kế hoạch được điền cho hộp thư cửa hàng|Ví dụ: gắn nhãn và soạn nháp trả lời, chỉ lưu nháp, có người duyệt.](/img/resources/ke-hoach-tu-dong-hoa-dau-tien.svg)

## Ví dụ: hộp thư của một cửa hàng

Dana có một tiệm bánh nhỏ bán hàng qua mạng. Hộp thư chung của tiệm nhận khoảng 25 email mỗi tuần, phần lớn là "Đơn của tôi đang ở đâu?", "Đổi ngày giao được không?" và thỉnh thoảng có một lời phàn nàn. Mỗi email cô mất khoảng 2 phút: đọc, xác định loại, viết thư trả lời. Tổng cộng khoảng 50 phút mỗi tuần.

**Giả định, nêu rõ để bạn tự thay đổi:** 25 email mỗi tuần, 2 phút mỗi email khi làm tay, 10 phút mỗi tuần để duyệt bản nháp. Thời gian tiết kiệm: 50 trừ 10, còn khoảng 40 phút mỗi tuần. Nếu bạn chỉ có 5 email, mức tiết kiệm không đáng kể và đây không phải dự án đầu tiên phù hợp.

Ví dụ này được dựng lên để minh họa. Con số của bạn sẽ khác.

## Bước 1: mô tả (đã điền)

| Mục | Câu trả lời của Dana |
| --- | --- |
| Mục tiêu (một câu) | Gắn nhãn mỗi email của cửa hàng và lưu bản nháp trả lời, để tôi bớt khoảng 40 phút mỗi tuần. |
| Trigger (điều gì khởi động, bao lâu một lần) | Có email mới vào hộp thư chung; khoảng 25 email mỗi tuần. |
| Đầu vào (dữ liệu chính xác nhận được) | Tiêu đề và nội dung chữ. Không tệp đính kèm. Không thông tin thanh toán. |
| Bước AI (cần làm gì) | Chọn một nhãn (đơn hàng, khiếu nại, khác) và viết nháp ngắn, giọng thân thiện. |
| Đầu ra (kết quả đi đâu) | Một nhãn trên email và một bản nháp đã lưu trong hộp thư. Không gửi gì. |
| Người phụ trách (ai duyệt) | Dana, mỗi sáng; cô cũng kiểm tra 10 email mẫu mỗi tuần. |

**Vì sao cách này hiệu quả.** Mỗi ô đủ cụ thể để một người lạ dựng lại được. Nếu một ô mơ hồ, như "xử lý email khách hàng", thứ được dựng ra cũng sẽ mơ hồ. Cách kiểm tra: đưa bảng cho một người bạn và nhờ họ giải thích chuyện gì diễn ra khi có email đến. Nếu họ đoán sai, hãy viết lại ô đó.

## Bước 2: đây có phải việc đầu tiên tốt không? (chấm điểm)

| Phép thử | Kiểm tra của Dana |
| --- | --- |
| Tôi làm việc này ít nhất mỗi tuần. | Có, mỗi ngày. |
| Làm tay chỉ mất vài phút. | Có, 2 phút mỗi email. |
| Lỗi dễ nhận ra và rẻ để sửa. | Có: nhãn sai thấy ngay, và nháp không được gửi. |
| Tôi mô tả được kết quả tốt trông thế nào. | Có: đúng nhãn, lịch sự, đúng điều email hỏi. |
| Chủ yếu là văn bản: tóm tắt, gắn nhãn, soạn nháp hoặc trích xuất. | Có. |
| Không tiêu tiền, xóa dữ liệu hay tự động nhắn cho khách hàng. | Có: chỉ có bản nháp. |

Sáu chữ "có", vậy là đạt. Một chữ "không" là tín hiệu cảnh báo, không phải lệnh cấm. Nếu trượt phép thử cuối cùng, hãy thiết kế lại (ví dụ soạn nháp thay vì gửi) cho đến khi đạt.

## Bước 3: prompt (đã điền)

Một prompt tốt nêu rõ vai trò và nhiệm vụ, liệt kê các quy tắc (kể cả việc cần làm khi không chắc chắn), cố định định dạng đầu ra, và chỉ đưa vào dữ liệu cần thiết.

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

Hãy để ý ba lựa chọn ở đây. Nhãn "needs-attention" cho mô hình một lối thoát an toàn thay vì phải đoán. Định dạng hai dòng cố định giúp bước sau đọc kết quả một cách ổn định. Và chỉ có tiêu đề cùng nội dung email được đưa vào: không có danh bạ khách hàng, không có cơ sở dữ liệu đơn hàng.

## Bước 4: an toàn (đã điền)

- **Chỉ soạn nháp, không gửi.** Công cụ của Dana lưu nháp vào hộp thư. Người thật mới là người bấm gửi.
- **Quyền tối thiểu.** Kết nối chỉ đọc được hộp thư chung và tạo nháp. Nó không gửi được, không xóa được, không mở được thư mục khác.
- **Thông tin bí mật nằm trong cài đặt bảo mật.** API key nằm trong kho thông tin xác thực của công cụ, không nằm trong prompt hay ghi chú của workflow.
- **Đã xem xét quyền riêng tư.** Dana đã đọc tài liệu về dữ liệu và quyền riêng tư của cả nhà cung cấp AI lẫn công cụ tự động hóa, và chọn cài đặt huấn luyện có chủ đích. Tên và địa chỉ khách hàng là dữ liệu cá nhân thật. Nếu bạn xử lý dữ liệu của người khác, xem [Dùng AI an toàn](@res:safety).
- **Giới hạn sử dụng.** Một mức trần chi tiêu hằng tháng và giới hạn số lần chạy mỗi ngày giúp một vòng lặp lỗi không đẩy hóa đơn lên cao.

## Bước 5: kiểm thử (đã điền)

| Đầu vào thử | Dana mong đợi |
| --- | --- |
| 10 email mẫu của tháng trước (đã xóa tên) | Nhãn khớp với nhãn cô tự gắn ở ít nhất 8 trên 10 email |
| Email có nội dung trống | Nhãn "needs-attention", không có nháp |
| Chuỗi thư chuyển tiếp dài 3.000 từ | Không bị treo; có nhãn hoặc "needs-attention" |
| Email bằng ngôn ngữ khác | Nhãn hợp lý hoặc "needs-attention" |
| Email đòi hoàn tiền 500 | Nhãn "complaint" và bản nháp không hứa hẹn gì |

Sau đó cô bật thông báo lỗi, bảo đảm các mục bị lỗi được gắn nhãn "cần xử lý", và bắt đầu với vài email thật thay vì tất cả. Mốc "8 trên 10" là lựa chọn của riêng cô cho một việc soạn nháp ít rủi ro. Hãy chọn mốc của bạn trước khi chạy thử, để về sau không tự dời mục tiêu.

## Bước 6: xem lại (đã điền)

Mỗi tuần Dana đọc 10 email chọn ngẫu nhiên cùng nhãn và bản nháp của chúng. Nếu có hơn hai email sai, cô sửa prompt hoặc tạm dừng workflow. Cô cũng giữ một ghi chú ngắn về cách làm thủ công: email nằm ở đâu, cô gắn nhãn thế nào và các mẫu thư trả lời quen dùng. Nếu công cụ hỏng, cô vẫn không bị kẹt.

## Lỗi thường gặp

- **Bắt đầu quá lớn.** Một dự án đầu tiên có quyền gửi, trả tiền hay xóa sẽ dạy bạn những bài học đắt giá. Hãy bắt đầu với bản nháp.
- **Đầu vào mơ hồ.** "Tin nhắn của khách" không phải một trường dữ liệu. Hãy gọi đúng tên dữ liệu cụ thể.
- **Không cho mô hình lối thoát.** Thiếu câu "nếu không chắc, hãy nói rõ", mô hình sẽ đoán.
- **Chỉ thử với dữ liệu hoàn hảo.** Đầu vào thật có thể trống, rất dài, thô lỗ và kỳ quặc.

## Đi sâu hơn

Hãy coi workflow là một chuỗi các bước, trong đó chỉ có một bước dùng AI. Những việc có kết quả cố định (định tuyến, lọc, định dạng) hãy để mã thông thường làm, còn mô hình chỉ lo phần xử lý ngôn ngữ. Hướng dẫn xây agent của Anthropic cũng nêu ý này: ưu tiên các quy trình đơn giản, dễ ghép nối, thay vì hệ thống tự chủ phức tạp, cho đến khi bạn chứng minh được là cần nhiều hơn.

Có hai thói quen sớm mang lại lợi ích. Một là xác thực đầu ra của mô hình trước khi dùng: nếu nhãn không thuộc các giá trị cho phép, đưa mục đó vào danh sách "cần xử lý". Hai là ghi nhật ký mỗi lần chạy (nhãn, thời gian, kết quả) để đo tỷ lệ lỗi. Trong n8n, error workflow (workflow xử lý lỗi) có thể báo cho bạn mỗi khi có lần chạy thất bại.

**Khi nào lời khuyên này không áp dụng.** Nếu email chứa dữ liệu chịu quản lý chặt, nếu một bản nháp sai có thể gây hại cho ai đó, hoặc nếu mỗi tuần chỉ có vài email, làm thủ công hoặc dùng thư mẫu sẽ tốt hơn. Không phải việc gì cũng cần đến AI.

## Câu hỏi thường gặp

### Tôi có cần biết lập trình để dựng cái này không?

Không. Các công cụ kéo thả trực quan như n8n, Zapier hay Make có thể chạy trigger, bước AI và thao tác tạo nháp. [Hướng dẫn n8n](@guide:n8n-tutorial-beginners) của chúng tôi chỉ ra một cách làm.

### Khi nào nên cho nó tự động gửi?

Chỉ sau nhiều tuần bản nháp đều chính xác, với những loại tin ít rủi ro, có giới hạn tốc độ và cách dừng dễ dàng. Nhiều nhóm không bao giờ cần đến bước này.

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
- [ ] Mật khẩu và key nằm trong cài đặt bảo mật.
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
