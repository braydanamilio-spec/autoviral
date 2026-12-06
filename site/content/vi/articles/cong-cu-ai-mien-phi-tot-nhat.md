---
id: best-free-ai-tools
title: Công cụ AI miễn phí: so sánh ba bộ công cụ
description: Tổng hợp công cụ AI miễn phí tốt nhất theo từng loại việc: chat, nghiên cứu, ghi chép, tự động hóa. Biết cái giá thật của gói miễn phí trước khi gắn bó.
date: 2026-12-03
publish_at: 2026-12-03T01:00
order: 101
category: workflows
tags: Công cụ miễn phí|Freelancer|Năng suất
tagkeys: free-tools|freelancer|productivity
flow: Liệt kê việc>Chọn nhóm công cụ>Thử gói miễn phí>Kiểm tra giới hạn>Ghép quy trình
glance: Chi phí=Có thể bắt đầu với 0 đồng|Nguyên tắc=Chọn theo việc, không theo tên|Rủi ro=Hạn mức và dữ liệu riêng tư
anchors: công cụ AI miễn phí|công cụ AI miễn phí tốt nhất|AI miễn phí|gói miễn phí của công cụ AI
sources: ChatGPT - Plans and pricing|https://chatgpt.com/pricing/;;Claude - Pricing|https://claude.com/pricing;;Google AI plans (Gemini API)|https://aistudio.google.com/docs/google-ai-plans;;n8n - Sustainable Use License|https://github.com/n8n-io/n8n/blob/master/LICENSE.md;;Google - NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
related: compare, safety, ai-learning-roadmap, prompt-engineering-guide, n8n-tutorial-beginners
level: Người mới
verified: 2026-12-02
value: Mẫu thẻ công cụ dùng lại được và bảng quyết định để dựng bộ công cụ AI miễn phí chịu được việc nhà cung cấp đổi gói, kèm những giới hạn thật của gói miễn phí.
format: head-to-head
opening: mistake
---

Sai lầm phổ biến nhất khi dùng AI miễn phí là đăng ký sáu công cụ trong một buổi chiều, hỏi mỗi nơi một câu dễ rồi giữ lại cái nào "nghe thông minh nhất". Hai tuần sau, một giới hạn tin nhắn hoặc một tính năng bị dời sang gói trả phí làm đứt cả nếp làm việc, trong khi bạn chưa ghi lại gì để chuyển sang công cụ khác. Câu hỏi đúng không phải "công cụ nào tốt nhất?" mà là "bộ công cụ miễn phí gọn nhẹ nào vẫn trụ được khi nhà cung cấp đổi gói?".

Bài này so sánh ba bộ công cụ miễn phí chứ không so từng thương hiệu, vì thương hiệu và hạn mức đổi liên tục. Chúng tôi không chạy benchmark cho bài này, nên mọi nhận định bên dưới là lập luận dựa trên tài liệu của nhà cung cấp và cách mỗi bộ được ghép lại, kèm nguồn để bạn tự kiểm tra.

## "Miễn phí" có bốn dạng, và mỗi dạng hỏng một kiểu

Trước khi so sánh, hãy phân biệt các dạng miễn phí. Chúng không giống nhau.

| Dạng | Ví dụ | Hỏng theo cách nào |
| --- | --- | --- |
| Gói miễn phí của sản phẩm trả phí | Trợ lý chat có giới hạn tin nhắn, tệp tải lên | Hạn mức siết lại hoặc tính năng chuyển sang gói trả tiền |
| Miễn phí nhưng tự lưu trữ | n8n bản cộng đồng | Bạn tự bảo trì, và giấy phép hạn chế một số cách dùng thương mại |
| Dùng thử có thời hạn | Đủ tính năng trong ít ngày | Hết hạn là phải trả tiền, rủi ro nếu đã thành thói quen hằng ngày |
| Miễn phí đổi lấy dữ liệu | Công cụ có điều khoản dữ liệu lỏng | Nội dung bạn nhập có thể được dùng theo cách bạn không ngờ |

Trang giá của Claude (kiểm tra ngày 2026-12-02) ghi gói Free có giới hạn sử dụng theo chu kỳ và theo tuần, và không bao gồm Claude Code. Hãy coi mọi gói miễn phí là thứ có thể thay đổi ngay tháng sau. Phần dữ liệu riêng tư được bàn kỹ hơn trong bài [dùng AI an toàn](@guide:safety).

## Ba bộ công cụ được so sánh

- **Bộ A, một trợ lý chat đa dụng**: nghiên cứu, soạn thảo, viết lại, giải thích, tất cả ở một chỗ.
- **Bộ B, trợ lý chat cộng một "sổ tay" chỉ trả lời từ nguồn của bạn**: công cụ thứ hai chỉ trả lời dựa trên tệp bạn tải lên, có trích dẫn. Google đã đổi tên NotebookLM thành Gemini Notebook từ tháng 7 năm 2026, nên tài liệu cũ có thể dùng một trong hai tên. Xem thêm [hướng dẫn NotebookLM](@guide:notebooklm-guide).
- **Bộ C, bộ A và B cộng một công cụ tự động hóa tự lưu trữ**: dành cho việc lặp lại theo lịch. Bài [n8n cho người mới](@guide:n8n-tutorial-beginners) cho thấy cách dựng một workflow gồm trigger và hành động.

## Bảng tiêu chí

Các mức dưới đây là đánh giá định tính của chúng tôi dựa trên cách mỗi bộ vận hành, không phải điểm đo đạc. "Thấp, trung bình, cao" chỉ có nghĩa so sánh giữa ba bộ này.

| Tiêu chí | Bộ A | Bộ B | Bộ C |
| --- | --- | --- | --- |
| Thời gian thiết lập | Thấp | Trung bình | Cao |
| Làm việc với tài liệu của chính bạn | Yếu (chỉ dán vào) | Mạnh | Mạnh |
| Nguy cơ hết hạn mức giữa chừng | Cao | Trung bình | Trung bình |
| Dễ thay thế khi nhà cung cấp đổi gói | Dễ nhất | Dễ | Khó nhất |
| Dữ liệu bị lộ ra | Những gì bạn dán | Những gì bạn tải lên | Mọi thứ chạy qua, cộng cả thông tin đăng nhập |
| Gánh nặng giấy phép và bảo trì | Không | Không | Máy chủ, cập nhật, điều khoản giấy phép |

## Kết luận theo từng tiêu chí

**Thời gian thiết lập: bộ A thắng.** Chỉ cần một tài khoản là làm việc được ngay. Bộ B thêm tài khoản thứ hai và thói quen tải nguồn lên. Bộ C thêm một công cụ phải học, và với người mới đó là cái giá không nhỏ.

**Tài liệu của riêng bạn: bộ B thắng.** Trợ lý chat chỉ biết những gì bạn dán vào, mà dán dài thì chạm giới hạn rất nhanh. Công cụ trả lời theo nguồn được thiết kế xoay quanh các tệp tải lên và chỉ ra từng ý lấy từ đâu, nên việc kiểm tra nhanh hơn. Dù vậy vẫn phải kiểm tra: câu trả lời có thể sai ngay cả khi có trích dẫn.

**Rủi ro hết hạn mức: không bộ nào thắng rõ.** Theo trang giá của [ChatGPT](https://chatgpt.com/pricing/) tại ngày 2026-12-02, người dùng gói miễn phí được chat văn bản không giới hạn nhưng vẫn chịu cơ chế chống lạm dụng, còn tải tệp, tạo ảnh, giọng nói và nghiên cứu sâu có giới hạn. Trang giá của [Claude](https://claude.com/pricing) không nêu con số cụ thể. Hãy coi cả hai chỉ đúng tại một thời điểm. Chia việc ra hai công cụ (bộ B) giúp giảm rủi ro nhưng không loại bỏ được.

**Khả năng thay thế: bộ A thắng, bộ C thua.** Một quy trình nằm gọn trong tệp prompt thì chuyển sang trợ lý khác chỉ mất vài phút. Một workflow có thông tin đăng nhập, lịch chạy và xử lý lỗi thì dựng lại mất một buổi chiều hoặc hơn.

**Dữ liệu bị lộ ra: tùy vào bạn.** Hãy bỏ tên người, số liệu nội bộ và mọi thứ nằm dưới thỏa thuận bảo mật trước khi dán hay tải lên bất kỳ công cụ nào. Workflow tự động còn thêm một rủi ro: thông tin đăng nhập được lưu trong công cụ.

**Giấy phép: chỉ bộ C có phần pháp lý đáng đọc.** Tự lưu trữ không có nghĩa là không bị hạn chế. [Giấy phép Sustainable Use License của n8n](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) cho phép dùng cho công việc nội bộ hoặc mục đích cá nhân phi thương mại, nên hãy đọc kỹ trước khi dựng thứ gì để bán cho khách.

## Chọn A, B hay C

**Chọn A nếu** bạn dùng AI một hai lần mỗi tuần, chủ yếu để soạn thảo và hỏi đáp, và muốn tốn ít công nhất. Trợ lý thứ hai chỉ để dự phòng.

**Chọn B nếu** hầu như ngày nào bạn cũng làm việc từ báo cáo, ghi chép hay giáo trình của mình và việc sao chép rồi dán đã thành khâu chậm nhất. Với đa số người, đây là bước nâng cấp hợp lý nhất từ bộ A.

**Chọn C nếu** có một việc lặp lại theo lịch với quy tắc rõ ràng, và bạn sẵn sàng bảo trì một công cụ. Nếu một giới hạn bắt đầu làm bạn mất những giờ làm việc có thu nhập, đó là trường hợp duy nhất mà trả tiền cho một gói và giữ phần còn lại miễn phí rõ ràng là hợp lý.

Còn chọn trợ lý nào trong bộ A? Đừng tin vào độ ồn ào lúc ra mắt, hãy chạy bài thử 20 phút bên dưới. Nếu cần nhìn rộng hơn, xem [so sánh ChatGPT, Claude và Gemini](@guide:compare), và xem [quy trình công cụ AI miễn phí](@guide:free-workflow) để có bản in sẵn.

## Đi sâu hơn: bộ công cụ miễn phí chịu được thay đổi

### Bài thử 20 phút

Chọn một việc bạn thật sự làm, ví dụ "tóm tắt báo cáo này thành năm gạch đầu dòng và ba câu hỏi". Chạy với đúng cùng một câu chữ trên hai hoặc ba công cụ. Chấm độ chính xác, độ hữu ích và lượng việc phải sửa, ghi lại giới hạn bạn chạm phải, rồi giữ công cụ giúp bạn tiết kiệm nhiều thời gian sửa nhất. Hãy lưu lại prompt cho kết quả tốt nhất. Bài [cách viết prompt](@guide:prompt-engineering-guide) và các mẫu trong mục [bài về prompt](@guide:prompts) giúp bạn viết nó bằng ngôn ngữ trung tính, không phụ thuộc công cụ.

### Mỗi việc một thẻ công cụ

Giữ thẻ này trong một tệp ghi chú và xem lại mỗi tháng. Nhờ nó, đổi công cụ chỉ còn là việc mười phút.

```yaml
# the-cong-cu.yaml - mỗi việc một thẻ (thay phần trong < >)
viec: tóm tắt báo cáo khách hàng
cong_cu: <công cụ chính>
goi: free
gioi_han_da_gap: "<giới hạn bạn chạm phải, kèm ngày>"
quy_tac_du_lieu: không dán tên khách, không dán tài liệu dưới NDA
tep_prompt: prompts/tom-tat-bao-cao.md
du_phong: <công cụ thứ hai>
ngay_kiem_tra: 2026-12-02
```

### Bốn kiểu sự cố cần biết

- **Âm thầm hạ cấp**: gói miễn phí có thể chuyển sang mô hình yếu hơn khi bạn chạm giới hạn. Nếu chất lượng tụt đột ngột, hãy chạy lại bài thử.
- **Bị khóa vào một prompt**: prompt dựa vào đặc điểm riêng của một công cụ sẽ hỏng khi sang chỗ khác.
- **Dữ liệu không lấy lại được**: ghi chú chỉ nằm trong một công cụ miễn phí có thể mất khi gói thay đổi. Hãy xuất kết quả đã kiểm tra mỗi tháng.
- **Đầu ra chưa kiểm chứng**: trợ lý chat có thể nói sai rất tự tin, xem [AI bịa thông tin](@guide:hallucination). Số liệu, tên và trích dẫn quan trọng phải được kiểm tra.

**Khi nào lời khuyên này không áp dụng:** nếu công ty hoặc trường học cấp cho bạn một công cụ có giấy phép, hãy dùng nó, vì điều khoản dữ liệu thường chặt hơn mọi gói miễn phí. Còn nếu bạn xử lý dữ liệu chịu quản lý theo quy định hoặc dữ liệu mật, gói miễn phí dành cho cá nhân là lựa chọn sai, kể cả khi đầu ra trông rất tốt. Ghi âm cuộc họp cũng cần sự đồng ý của mọi người, xem [ghi chú cuộc họp bằng AI](@guide:ai-meeting-notes). Về mặt kinh tế, nếu mỗi tuần bạn mất thêm nhiều giờ chỉ để xoay vòng giữa các công cụ hoặc đã nhiều lần trễ việc vì hết hạn mức, hãy so thời gian bị mất với giá một gói trả phí và quyết định bằng con số của riêng bạn.

Muốn dựng bộ công cụ của mình? Tải [mẫu quy trình công cụ AI miễn phí](@res:free-workflow) và điền một thẻ cho mỗi việc. Trước khi đăng ký bất kỳ gói nào, hãy đọc trực tiếp [các gói Google AI](https://aistudio.google.com/docs/google-ai-plans) và [thông báo của Google về Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), vì thông tin ở đó luôn mới hơn bất kỳ bài tổng hợp nào, kể cả bài này.

## Những điều cần nhớ

- So sánh theo bộ công cụ miễn phí, không theo từng thương hiệu: một trợ lý, trợ lý cộng sổ tay theo nguồn, hoặc cả hai cộng tự động hóa.
- Chọn bộ phù hợp với việc hằng tuần, chỉ thêm công cụ khi việc dán thủ công hoặc việc lặp lại thành điểm nghẽn.
- Hạn mức miễn phí thay đổi, nên hãy xem trang giá của từng nhà cung cấp và luôn có công cụ dự phòng.
- Giữ prompt và thẻ công cụ trong một tệp ghi chú để đổi công cụ chỉ mất vài phút.
- Không dán dữ liệu mật vào công cụ bạn chưa xem điều khoản.

## Câu hỏi thường gặp

### Công cụ AI miễn phí nào tốt nhất cho người mới bắt đầu?

Không có một đáp án chung, vì "tốt nhất" phụ thuộc vào việc bạn làm. Hãy bắt đầu với một trợ lý chat đa dụng, rồi thêm công cụ trả lời từ tệp của bạn khi việc dán thủ công trở nên chậm chạp. Thương hiệu nào "tốt nhất" thay đổi theo thời gian, nên hãy thử hai hoặc ba công cụ bằng một việc thật của mình.

### Dùng công cụ AI miễn phí để làm việc có an toàn không?

Có thể, nếu bạn cẩn thận với thứ mình dán vào. Tránh dữ liệu mật của khách hàng, mật khẩu và thông tin cá nhân, trừ khi bạn đã xem chính sách dữ liệu của công cụ và quy định của nơi làm việc.

### Có thể làm việc kinh doanh chỉ bằng gói AI miễn phí không?

Với khối lượng nhẹ thì được, nhiều freelancer vẫn làm vậy. Hãy lường trước giới hạn về tin nhắn, tệp tải lên và tính năng nâng cao, và cả việc chúng sẽ thay đổi. Xây quy trình có thể chuyển giữa các công cụ, và chỉ cân nhắc gói trả phí khi một giới hạn làm bạn mất thời gian thật.

### Vì sao công cụ AI miễn phí lại có giới hạn sử dụng?

Chạy mô hình lớn tốn tiền, nên nhà cung cấp giới hạn phần miễn phí. Mức giới hạn thường phụ thuộc vào mô hình, độ dài cuộc trò chuyện và kích thước tệp, và trang giá của nhà cung cấp là nơi ghi con số hiện hành.

### Tự vận hành công cụ tự động hóa có thật sự miễn phí không?

Phần mềm có thể miễn phí theo một số giấy phép, nhưng bạn có thể phải trả tiền máy chủ hoặc bỏ công của mình. Giấy phép của n8n có quy định về việc dùng thương mại, nên hãy đọc kỹ trước khi đưa vào sản phẩm cho khách.
