---
id: hallucination
title: Checklist kiểm tra thông tin AI: cách xác minh một câu trả lời
description: Cách kiểm tra câu trả lời của AI trong 20 phút: một tình huống minh họa với sáu khẳng định, tám loại thông tin luôn phải kiểm chứng và checklist để in.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: ai bịa thông tin | kiểm chứng thông tin | xác minh câu trả lời ai | trích dẫn | prompt chính xác
value: Một tình huống minh họa cho thấy cách sáu khẳng định trong một câu trả lời AI được kiểm tra, sửa hoặc bỏ, cùng các loại thông tin lúc nào cũng cần kiểm tra.
image: /img/resources/checklist-kiem-tra-thong-tin-ai.svg
image_alt: Bảng sáu khẳng định từ một câu trả lời AI, mỗi dòng có việc đã kiểm tra và kết quả: giữ hai, sửa hai, bỏ hai.
---

Một câu trả lời AI có sáu thông tin thì thường có khoảng hai thông tin sai hoặc không tìm ra nguồn. Đây không phải nhận định về một mô hình cụ thể nào, mà là lý do để kiểm tra trước khi công bố. Dưới đây là một tình huống minh họa, tiếp theo là checklist được dùng trong tình huống đó.

![Sáu khẳng định trong một câu trả lời AI và kết quả kiểm tra|Tình huống minh họa: số liệu tự đặt, cách làm là thật.](/img/resources/checklist-kiem-tra-thong-tin-ai.svg)

## Tình huống: một bản thuyết trình với sáu "sự thật"

**Ghi rõ: đây là tình huống minh họa, không phải sự kiện có thật. Cửa hàng, tên và số liệu đều là giả định để cho thấy cách làm.**

Mai có một cửa hàng bán xe đạp điện. Thứ Sáu cô họp với ngân hàng. Tối thứ Tư cô hỏi trợ lý AI: "Cho tôi tổng quan ngắn về thị trường xe đạp điện, có số liệu, một nguồn học thuật và một câu trích của chuyên gia."

Chỉ vài giây sau, câu trả lời hiện ra, trông rất chỉn chu. Trong đó có sáu khẳng định kiểm tra được:

1. Thị trường xe đạp điện tăng 38% năm 2023.
2. Một bài báo năm 2022 của "Chen và Ruiz" cho thấy xe đạp điện làm giảm số chuyến đi làm bằng ô tô.
3. Câu trích của CEO một hãng nổi tiếng: "Khách hàng cần quãng đường xa hơn mọi thứ."
4. Một đường link tới báo cáo ngành.
5. Hãng dẫn đầu thành lập năm 2015.
6. Pin thông thường đi được 80 km.

Mai không tin vào giọng văn trôi chảy đó. Cô làm đúng theo checklist: đánh dấu mọi khẳng định kiểm tra được, rồi mở từng nguồn ra xem.

### Cô tìm thấy gì (khoảng 20 phút)

| # | Khẳng định | Việc đã làm | Kết quả |
| --- | --- | --- | --- |
| 1 | Tăng 38% | Tìm báo cáo thị trường gốc | Báo cáo ghi 12%. **Sửa lại.** |
| 2 | Chen và Ruiz, 2022 | Tìm tiêu đề và tác giả trong cơ sở dữ liệu bài báo | Không có bài nào như vậy. **Bỏ.** |
| 3 | Lời CEO | Tìm trong bản ghi bài phỏng vấn | Không có. **Bỏ.** |
| 4 | Link báo cáo ngành | Mở ra, đọc trang tương ứng | Link mở được, nội dung khớp với câu trả lời. **Giữ.** |
| 5 | Thành lập năm 2015 | Xem trang chính thức của hãng | Đúng. **Giữ.** |
| 6 | Pin 80 km | Đọc bảng thông số của nhà sản xuất | Mẫu đó ghi 60 km. **Sửa lại.** |

Giữ hai, sửa hai, bỏ hai. Hãy để ý quy luật ở đây. Câu trả lời đúng ở những chỗ *chung chung* (một năm thành lập, một đường link dễ tìm). Nó sai ở những chỗ *rất cụ thể và khó tra*: một tỷ lệ phần trăm, một bài báo, một câu trích.

Mai gửi đi một bản tóm tắt gọn gàng hơn, gồm ba thông tin chắc chắn, mỗi thông tin đều ghi rõ nguồn. Ngân hàng hỏi về con số 12%. Bản báo cáo đã mở sẵn trên máy cô.

## Vì sao chuyện này cứ lặp lại

Mô hình ngôn ngữ viết ra những từ có khả năng xuất hiện tiếp theo cao nhất. Nó không tra cứu dữ kiện, trừ khi bạn cho nó công cụ tìm kiếm hoặc văn bản của chính bạn. Khi không biết, mô hình đưa ra một câu đoán trôi chảy cũng dễ như nói một điều đúng. Vì vậy câu sai nghe y hệt câu đúng. Đó là lý do chúng tôi luôn nhắc: trôi chảy không có nghĩa là đúng.

## Bước 1: trước khi hỏi

Bốn thói quen sau chặn được nhiều lỗi ngay từ trước khi chúng xuất hiện.

- **Dán văn bản nguồn** khi câu trả lời phải lấy từ một tài liệu. Khi đó mô hình tóm tắt văn bản của bạn thay vì dựa vào trí nhớ của nó. Cách kiểm tra: hỏi "Câu nào hỗ trợ điều này?" và tự tìm câu đó.
- **Dặn "Nếu không chắc, hãy nói rõ."** Việc này cho mô hình một lối thoát an toàn. Cách kiểm tra: thử với một câu hỏi bạn biết là không có đáp án; câu trả lời tốt sẽ thừa nhận.
- **Yêu cầu không bịa nguồn, link hay câu trích.** Cách này không chặn được hết, nhưng số mục giả sẽ giảm. Cách kiểm tra: mở thử từng link.
- **Giữ yêu cầu thật hẹp.** "Tóm tắt trang này trong năm ý" an toàn hơn "kể cho tôi mọi thứ về xe đạp điện." Cách kiểm tra: đếm số khẳng định bạn phải kiểm tra; càng ít càng tốt.

## Bước 2: tám loại thông tin luôn phải kiểm tra

| Loại khẳng định | Vì sao dễ sai | Cách xác minh |
| --- | --- | --- |
| Tên, chức danh, vai trò | Người ta đổi vị trí; tên dễ bị lẫn | Website chính thức hoặc danh bạ đáng tin |
| Con số và thống kê | Con số nghe hợp lý rất dễ bịa ra | Báo cáo hoặc bộ dữ liệu gốc |
| Ngày tháng và sự kiện gần đây | Dữ liệu huấn luyện có mốc dừng | Tin tức đáng tin hoặc thông báo chính thức |
| Trích dẫn và bài báo | Tiêu đề có thể ghép từ những từ có thật | Tìm tiêu đề và tác giả trong thư viện hoặc cơ sở dữ liệu |
| Link | Địa chỉ nhìn đúng nhưng không dẫn đến đâu | Mở ra và đọc đúng đoạn liên quan |
| Câu trích | Mô hình diễn đạt lại rồi thêm dấu ngoặc kép | Tìm văn bản gốc |
| Mã, lệnh, cài đặt | Tùy chọn đổi theo phiên bản | Tài liệu chính thức và chạy thử |
| Vấn đề pháp lý, y tế, tài chính | Quy định phụ thuộc nơi và người | Chuyên gia có chuyên môn hoặc nguồn chính thức |

## Bước 3: sau khi có câu trả lời

Làm theo thứ tự này. Mai cũng làm như vậy.

1. **Đánh dấu mọi khẳng định kiểm tra được.** Nếu bạn không nói được điều gì sẽ chứng minh nó sai, đó là ý kiến chứ không phải dữ kiện.
2. **Mở từng nguồn và xác nhận nguồn nói đúng điều câu trả lời khẳng định.** Nguồn thật vẫn có thể bị trích sai.
3. **Đối chiếu ý quan trọng với một nguồn thứ hai, độc lập.** Hai trang sao chép nhau chỉ là một nguồn.
4. **Với câu trả lời dựa trên tài liệu, hỏi "Đoạn nào trong văn bản của tôi hỗ trợ điều này?"** Rồi tự tìm đoạn đó.
5. **Hỏi lại theo cách khác và so sánh.** Nếu các câu trả lời mâu thuẫn, coi cả hai là chưa xác minh.
6. **Xóa hoặc làm nhẹ những gì không xác minh được.** "Có báo cáo cho rằng" chỉ trung thực nếu báo cáo đó tồn tại.
7. **Ghi lại các nguồn đã dùng.** Tuần sau bạn sẽ không nhớ.
8. **Nhờ người có chuyên môn xem lại nội dung quan trọng.** Sức khỏe, pháp lý, tiền bạc và an toàn thuộc nhóm này.

## Lỗi thường gặp

- **Chỉ kiểm tra những khẳng định trông lạ.** Thông tin bịa thường trông rất bình thường.
- **Hỏi lại chính mô hình đó "bạn chắc không?"** Nó có thể đồng ý hoặc đổi ý mà chẳng có bằng chứng mới nào. Hãy dùng nguồn bên ngoài.
- **Tin một nguồn chỉ vì nguồn đó có thật.** Hãy đọc trang đó; nhiều khẳng định sai vẫn trích dẫn tài liệu có thật.
- **Bỏ qua bước kiểm tra vì công cụ có tìm kiếm web.** Tìm kiếm có giúp ích, nhưng phần tóm tắt những gì nó tìm được vẫn có thể sai.

## Đi sâu hơn

Giới nghiên cứu chia hiện tượng bịa thông tin (hallucination) thành hai nhóm lớn: đầu ra mâu thuẫn với nguồn được cung cấp, và đầu ra không có nguồn nào chứng minh được. Cách xử lý đầu tiên cho mỗi nhóm khác nhau. Với nhóm thứ nhất, hãy siết chặt ngữ cảnh và chỉ dẫn. Với nhóm thứ hai, hãy thêm bước truy xuất hoặc bước xác minh. Một bài khảo sát trong lĩnh vực này đưa ra cách phân loại đó, còn OpenAI đã công bố một phân tích lập luận rằng cách huấn luyện và đánh giá hiện nay thưởng cho việc đoán hơn là thừa nhận không chắc chắn, phần nào giải thích vì sao mô hình đoán rất tự tin.

Sinh nội dung có truy xuất (RAG, xem [RAG cho người mới](@guide:rag)) giảm bớt câu trả lời thiếu căn cứ nhưng không xóa hết được: mô hình vẫn có thể bỏ qua, đọc sai hoặc quá tin vào văn bản được truy xuất. Trong hệ thống của bạn, hãy ghi lại từng khẳng định cùng nguồn của nó và chạy một bộ câu hỏi cố định sau mỗi lần thay đổi.

**Khi nào lời khuyên này không áp dụng.** Với việc động não, đặt tên hay viết bản nháp đầu, kiểm chứng đầy đủ chỉ tốn thời gian. Hãy cân công sức theo mức độ hệ trọng. Một câu đùa sai thì chẳng mất gì; một liều thuốc sai thì khác.

## Câu hỏi thường gặp

### Có cách nào khiến AI thôi bịa thông tin không?

Không. Bạn có thể giảm bớt bằng cách đưa văn bản nguồn, giữ yêu cầu hẹp và cho phép nó nói "tôi không biết", nhưng không loại bỏ hoàn toàn được. Hãy luôn kiểm chứng những gì quan trọng.

### AI có tìm kiếm web thì trích dẫn có tính là đã xác minh không?

Không. Hãy mở link và đọc đoạn tương ứng. Trích dẫn chỉ cho biết công cụ đã xem ở đâu, không bảo đảm phần tóm tắt là đúng.

### Việc kiểm tra nên mất bao lâu?

Tùy mức độ hệ trọng. Trong tình huống trên, sáu khẳng định mất khoảng 20 phút. Một bản nháp thông thường có khi chỉ cần hai phút đọc lướt.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (tài liệu Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Xem thêm

- [AI bịa thông tin là gì](@guide:hallucination)
- [Dùng AI an toàn](@guide:safety)
- [RAG cho người mới](@guide:rag)
- [Checklist dùng AI an toàn](@res:safety)
- [Viết prompt tốt hơn](@guide:prompts)

## Checklist để in {#print}

### Trước khi hỏi

- [ ] Tôi đã dán văn bản nguồn khi câu trả lời phải lấy từ một tài liệu.
- [ ] Tôi đã dặn mô hình: "Nếu không chắc, hãy nói rõ."
- [ ] Tôi đã yêu cầu không bịa nguồn, link hay câu trích.
- [ ] Tôi giữ yêu cầu hẹp và cụ thể.

### Khẳng định rủi ro cao: luôn kiểm tra

| Loại khẳng định | Cách xác minh |
| --- | --- |
| Tên, chức danh, vai trò | Website chính thức hoặc danh bạ đáng tin |
| Con số và thống kê | Báo cáo hoặc bộ dữ liệu gốc |
| Ngày tháng và sự kiện gần đây | Tin tức đáng tin hoặc thông báo chính thức |
| Trích dẫn và bài báo | Tìm tiêu đề và tác giả trong thư viện hoặc cơ sở dữ liệu |
| Link | Mở ra và đọc đúng đoạn liên quan |
| Câu trích | Tìm văn bản gốc |
| Mã, lệnh, cài đặt | Tài liệu chính thức và chạy thử |
| Vấn đề pháp lý, y tế, tài chính | Chuyên gia có chuyên môn hoặc nguồn chính thức |

### Sau khi có câu trả lời

- [ ] Tôi đã đánh dấu mọi khẳng định có thể kiểm tra.
- [ ] Tôi đã mở từng nguồn và xác nhận nguồn nói đúng điều câu trả lời khẳng định.
- [ ] Tôi đã đối chiếu các ý quan trọng với nguồn thứ hai, độc lập.
- [ ] Tôi đã hỏi "Đoạn nào trong văn bản của tôi hỗ trợ điều này?" với câu trả lời dựa trên tài liệu.
- [ ] Tôi đã hỏi lại theo cách khác và so sánh các câu trả lời.
- [ ] Tôi đã xóa hoặc làm nhẹ những gì không xác minh được.
- [ ] Tôi đã ghi lại các nguồn đã dùng.
- [ ] Tôi đã nhờ người có chuyên môn xem lại nội dung quan trọng.

### Dấu hiệu cảnh báo

- Chi tiết rất chính xác về chủ đề ít người biết
- Nguồn bạn không tìm thấy
- Câu trả lời đổi khi bạn hỏi lại
- Giọng tự tin nhưng không nêu căn cứ

### Những điều cần nhớ

Đầu ra của AI là bản nháp. Trôi chảy không có nghĩa là đúng.
