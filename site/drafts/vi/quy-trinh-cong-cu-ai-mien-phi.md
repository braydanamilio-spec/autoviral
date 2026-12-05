---
id: free-workflow
title: Quy trình công cụ AI miễn phí: checklist dùng được
description: Checklist nối các công cụ AI miễn phí cho lập kế hoạch, nghiên cứu, viết nháp, chỉnh sửa và hình ảnh, kèm nhật ký giới hạn và quy tắc khi nào nên trả phí.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
format: checklist
opening: command-or-code
value: Nhật ký giới hạn dạng CSV điền sẵn từ trang chính thức, script chỉ ra ô còn thiếu và dòng đã cũ, cùng checklist theo giai đoạn.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
code_data: limits.csv
sources: Gemini Notebook (NotebookLM): usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM): plans|https://support.google.com/notebooklm/answer/16213268;;Gemini API Additional Terms|https://aistudio.google.com/docs/terms;;OpenAI: Data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
ai_review: 5495d3a0aa4e6228 2026-12-05 AI reviewer (not the author)
---

```
Công cụ | Giai đoạn | Loại giới hạn | Khi nào làm mới | Có huấn luyện bằng dữ liệu của tôi? | Dùng thương mại được? | URL nguồn | Ngày kiểm tra
```

Dòng duy nhất trên đây là thói quen hữu ích nhất của bài này: một **nhật ký giới hạn**, mỗi công cụ miễn phí một hàng. Gói miễn phí đổi liên tục, nên kỹ năng bền vững là kiểm tra nhanh chứ không phải thuộc lòng con số. Dưới đây là cả quy trình dưới dạng checklist để bạn đánh dấu cho mỗi dự án: lập kế hoạch, nghiên cứu, viết nháp, chỉnh sửa, hình ảnh, xuất bản. Số nào xuất hiện bên dưới đều có ngày kiểm tra; hãy mở lại trang của nhà cung cấp trước khi tin.

## Chuẩn bị: trước khi bắt đầu bất kỳ dự án nào

- [ ] Tạo nhật ký giới hạn ở trên trong một tệp văn bản thuần do bạn nắm, để ghi chú chuyển được giữa các công cụ.
- [ ] Với mỗi công cụ định dùng, điền hàng của nó từ trang chính thức, không chép từ blog.
- [ ] Kiểm tra lại mọi hàng cũ hơn một tháng trước khi dựa vào nó.
- [ ] Tắt huấn luyện hoặc lịch sử ở nơi công cụ cho phép (xem nhóm quyền riêng tư bên dưới).
- [ ] Quyết định công cụ nào lo giai đoạn nào, để dành mô hình mạnh nhất cho bước khó.

## Nhật ký đã điền sẵn ba hàng

Chúng tôi điền ba hàng từ các trang chính thức ngày 2026-12-04. `unknown` nghĩa là chúng tôi không thấy câu trả lời trên những trang đã mở, không có nghĩa là "không giới hạn". Lưu khối sau thành `limits.csv`:

```text
tool,limit,reset,input_used_to_improve,source,checked
ChatGPT personal,unknown,unknown,on by default (can turn off),help.openai.com/en/articles/7730893-data-controls-faq,2026-12-04
Gemini API unpaid,unknown,unknown,yes (EEA/CH/UK differ),aistudio.google.com/docs/terms,2026-12-04
Gemini Notebook no plan,100 notebooks; 50 sources each,every 5 h up to a weekly cap,no unless you send feedback,support.google.com/notebooklm/answer/16213268,2026-12-04
```

Rồi chạy đoạn này trong cùng thư mục. Nó báo dòng quá 30 ngày và những ô bạn còn phải tra:

```python
import csv, datetime

today = datetime.date(2026, 12, 4)    # đổi thành datetime.date.today()
with open("limits.csv", newline="") as f:
    for row in csv.DictReader(f):
        age = (today - datetime.date.fromisoformat(row["checked"])).days
        gaps = [k for k, v in row.items() if v == "unknown"]
        status = "CŨ" if age > 30 else "còn mới"
        print(row["tool"], "|", status, "| cần tra:", ", ".join(gaps) or "không")
```

```
ChatGPT personal | còn mới | cần tra: limit, reset
Gemini API unpaid | còn mới | cần tra: limit, reset
Gemini Notebook no plan | còn mới | cần tra: không
```

Đọc cột `input_used_to_improve` trước cột giới hạn. [Điều khoản Gemini API](https://aistudio.google.com/docs/terms) cho biết với dịch vụ không trả phí, người đánh giá có thể đọc đầu vào và đầu ra, và dặn đừng gửi thông tin nhạy cảm, bí mật hay cá nhân. Người dùng ở EEA, Thụy Sĩ và Anh theo quy định khác. Với ChatGPT cá nhân, [bấm đánh giá](https://help.openai.com/en/articles/7730893-data-controls-faq) một câu trả lời có thể đưa cả cuộc trò chuyện đó vào huấn luyện dù bạn đã tắt tùy chọn. Chat tạm thời không dùng để cải thiện mô hình, nhưng có thể được giữ tối đa 30 ngày vì lý do an toàn.

## Giai đoạn 1 và 2: lập kế hoạch và nghiên cứu

- [ ] Viết bốn dòng bằng lời của bạn: mục tiêu, đối tượng, định dạng và ràng buộc (độ dài, thời hạn, giọng điệu).
- [ ] Dán vào một trợ lý đa dụng, nhờ nó đưa dàn ý và danh sách câu hỏi nó cần bạn trả lời. Áp dụng thói quen từ [hướng dẫn viết prompt](@guide:prompts): mục tiêu rõ, ngữ cảnh, định dạng.
- [ ] Nạp các nguồn đáng tin vào một công cụ nghiên cứu dựa trên tài liệu như NotebookLM của Google. Đó chính là ý tưởng [RAG](@guide:rag) được đóng gói thành sản phẩm.
- [ ] Nhờ tóm tắt, so sánh và trích dẫn **kèm vị trí**, rồi mở các vị trí đó ra xem.
- [ ] Ưu tiên nguồn gốc: tài liệu chính thức, bài báo khoa học, thông báo của công ty.
- [ ] Coi mọi số liệu không có nguồn là chưa kiểm chứng và đừng đăng. [Khung quản trị rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là tài liệu gốc tốt để suy nghĩ về rủi ro AI.
- [ ] Ghi lại ngày bạn kiểm tra mỗi thông tin thay đổi nhanh.

## Giai đoạn 3 và 4: viết nháp và chỉnh sửa

- [ ] Đưa trợ lý dàn ý, ghi chú và đối tượng; nhờ từng phần một. Yêu cầu ngắn, cụ thể dùng ít [token](@guide:tokens) hơn.
- [ ] Dán một đoạn ngắn bài viết của chính bạn và nhờ mô hình bắt chước giọng điệu.
- [ ] Nếu chạm giới hạn, chuyển công cụ cho phần tiếp theo hoặc chờ làm mới.
- [ ] Đổi vai khi chỉnh sửa: trợ lý là biên tập viên, không phải tác giả. Nhờ nó liệt kê nhận định cần nguồn, tìm câu quá dài, khó đọc, đánh dấu thuật ngữ, kiểm tra tên, ngày, con số.
- [ ] Tự đọc to bài viết và sửa mọi chỗ nghe không ổn.
- [ ] Chạy thêm một lượt kiểm tra chính tả và ngữ pháp thông thường.

## Giai đoạn 5 và 6: hình ảnh và xuất bản

- [ ] Kiểm tra **giấy phép và điều khoản** cho mục đích thương mại với ảnh được tạo hoặc ảnh mẫu.
- [ ] Thêm văn bản thay thế (alt text) cho những ảnh quan trọng.
- [ ] Không tạo ảnh người thật theo cách gây hiểu lầm.
- [ ] Công khai nội dung do AI tạo khi nền tảng yêu cầu hoặc khi người đọc có lý do chính đáng muốn biết.
- [ ] Đối chiếu sự kiện và con số với nguồn, chắc chắn không lẫn thông tin riêng tư hay bí mật.
- [ ] Bấm thử mọi liên kết; kiểm tra có đủ thông báo cần thiết (sự hỗ trợ của AI, liên kết tiếp thị liên kết).
- [ ] Nhờ một người, tốt nhất không chỉ là tác giả, đọc qua.
- [ ] Sau khi đăng, ghi lại điều người đọc hỏi hoặc hiểu nhầm để đưa vào kế hoạch lần sau.

## Giữ hạn mức miễn phí dùng được lâu

- [ ] Dùng công cụ nhỏ nhất làm được việc.
- [ ] Mở cuộc trò chuyện mới cho việc mới để ngữ cảnh cũ không chất đống (xem [cửa sổ ngữ cảnh](@guide:context)).
- [ ] Gộp câu hỏi thành một tin nhắn có cấu trúc.
- [ ] Giới hạn đầu ra: "năm gạch đầu dòng" hoặc một mức trần số từ cụ thể.
- [ ] Giữ một thư viện prompt gồm các mẫu đã hiệu quả.
- [ ] Làm việc nặng ngay sau khi hạn mức được làm mới.

## Nhóm quyền riêng tư

- [ ] Đọc cài đặt quyền riêng tư của mọi công cụ miễn phí. Dịch vụ miễn phí có thể xử lý dữ liệu khác gói trả phí hay gói doanh nghiệp.
- [ ] Không bao giờ dán mật khẩu, danh sách khách hàng, báo cáo tài chính chưa công bố hay tài liệu mật vào công cụ bạn chưa thẩm định.
- [ ] Xem [checklist quyền riêng tư khi dùng AI](@guide:ai-privacy-checklist) để đi hết các cài đặt.

## Đi sâu: nguồn gốc nói gì, và khi nào nên trả phí

**Đã kiểm tra 2026-12-04.** Các trang trợ giúp của Google hiện đặt tên NotebookLM là "Gemini Notebook". [Trang giới hạn sử dụng](https://support.google.com/notebooklm/answer/17670842) không nêu con số cố định cho gói "standard" miễn phí, nói hạn mức làm mới mỗi 5 giờ cho đến một giới hạn theo tuần, và cảnh báo giới hạn có thể thay đổi. [Trang về các gói](https://support.google.com/notebooklm/answer/16213268) ghi 100 notebook mỗi người dùng và 50 nguồn mỗi notebook khi chưa dùng gói trả phí. Cùng trang đó nói dữ liệu không được dùng để huấn luyện Gemini Notebook trừ khi bạn gửi phản hồi, và khi đó Google có thể xem toàn bộ ngữ cảnh của lượt tương tác, gồm câu hỏi, tệp tải lên và câu trả lời. [Trang kiểm soát dữ liệu của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) nói tùy chọn "Improve the model for everyone" mặc định bật với tài khoản cá nhân và có thể tắt mà vẫn giữ lịch sử. Muốn so sánh từng sản phẩm, xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

**Quy tắc khi nào trả phí.** Chỉ trả khi cả ba điều đều đúng: cùng một giới hạn chặn bạn ít nhất mỗi tuần, việc đó giúp bạn kiếm hoặc tiết kiệm tiền, và không công cụ miễn phí nào lo được giai đoạn đó. Nếu không, hãy luân phiên công cụ theo giai đoạn. Đánh đổi: luân phiên tốn thời gian sao chép, và ghi chú của bạn phải nằm trong một tệp thuần do bạn nắm.

**Cạm bẫy**

- Tin con số giới hạn trích trong blog; chúng lỗi thời trong vài tuần.
- Nút phản hồi có thể thay đổi những gì đủ điều kiện để huấn luyện ở một số dịch vụ. Hãy đọc trang cài đặt, đừng chỉ nhìn tên công tắc.
- Trộn tài liệu của khách hàng vào tài khoản miễn phí cá nhân.
- Đăng một con số trợ lý đưa ra mà không mở nguồn của nó.

**Khi nào KHÔNG áp dụng.** Nếu bạn dùng tài khoản của cơ quan hoặc trường học, điều khoản và kiểm soát dữ liệu của tổ chức thay thế các quy tắc cá nhân ở trên; hãy hỏi quản trị viên. Nhóm cần dấu vết kiểm toán hoặc hạn mức được đảm bảo nên xem các gói doanh nghiệp. Nếu dùng AI ở quy mô tổ chức, khung của NIST ở trên là điểm tham chiếu. Với việc viết blog sâu hơn, xem [quy trình viết nội dung bằng AI](@guide:ai-content-writing-workflow).

Hãy tải checklist quy trình miễn phí bên dưới (@res:free-workflow) và dùng lại cho mọi dự án.

## Những điểm cần nhớ

- Nối công cụ theo giai đoạn: lập kế hoạch, nghiên cứu, viết nháp, chỉnh sửa, hình ảnh, xuất bản.
- Giữ nhật ký giới hạn điền từ trang chính thức và kiểm tra lại hằng tháng.
- Coi AI là trợ giúp viết nháp và chỉnh sửa, không phải nguồn chân lý.
- Chỉ trả phí cho một nút thắt đã được chứng minh, không phải cho mọi công cụ.
- Bảo vệ quyền riêng tư và công khai sự hỗ trợ của AI khi phù hợp.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Gemini Notebook (NotebookLM): usage limits](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM): plans](https://support.google.com/notebooklm/answer/16213268)
- [Gemini API Additional Terms](https://aistudio.google.com/docs/terms)
- [OpenAI: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Câu hỏi thường gặp

### Công cụ AI miễn phí nào tốt nhất?

Không có công cụ tốt nhất duy nhất. Mỗi trợ lý mạnh ở những việc khác nhau, và gói miễn phí cùng mô hình của chúng thay đổi thường xuyên. Hãy thử hai hoặc ba công cụ trên chính công việc của bạn và giữ lại những cái phù hợp.

### Tôi có dùng nội dung do AI tạo cho mục đích thương mại được không?

Thường là được, nhưng còn tùy điều khoản của từng công cụ, luật địa phương và nền tảng bạn đăng tải. Hãy đọc điều khoản giấy phép và công khai việc dùng AI khi được yêu cầu.

### Làm sao tránh thông tin sai?

Hãy yêu cầu nguồn, mở chúng ra xem, đối chiếu với tài liệu gốc và không bao giờ đăng số liệu chưa được kiểm chứng. Mô hình có thể nói rất tự tin ngay cả khi sai.

### Gói miễn phí có bảo vệ dữ liệu của tôi không?

Không nhất thiết. Điều khoản mỗi nơi khác nhau. Hãy kiểm tra cài đặt quyền riêng tư và tránh dán tài liệu mật.

### Nếu hết lượt dùng miễn phí giữa chừng dự án thì sao?

Hãy lưu ghi chú vào một tệp thuần, chuyển sang công cụ khác cho bước tiếp theo, hoặc chờ hạn mức được làm mới. Lập kế hoạch theo giai đoạn khiến việc này dễ dàng.
