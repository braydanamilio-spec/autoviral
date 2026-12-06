---
id: sharpen-photo
title: Làm nét ảnh bằng AI: cách làm và giới hạn cần biết
seo_title: Làm nét ảnh bằng AI: cách làm và giới hạn
description: Làm nét ảnh bằng AI đúng cách: nhận diện kiểu mờ, chọn bộ lọc hay mô hình phục hồi, và soát những chi tiết phần mềm có thể đã tự vẽ thêm.
order: 237
category: workflows
tags: làm nét ảnh|phóng to ảnh AI|chỉnh ảnh
tagkeys: photo-sharpening|ai-upscaling|image-editing
flow: Tìm ảnh gốc>Nhận diện kiểu mờ>Chọn cách sửa>So ở cỡ thật>Ghi rõ đã xử lý
glance: Hơi mềm nét=thử bộ lọc|Kết quả AI=ước đoán, không phải khôi phục|Không tin cậy cho=khuôn mặt, biển số, giấy tờ
anchors: làm nét ảnh bằng AI|sửa ảnh bị mờ|prompt làm nét ảnh bằng gemini|giới hạn phóng to ảnh AI
sources: Google Photos: tính năng chỉnh sửa|https://www.google.com/photos/editing/;;Pillow: tài liệu ImageFilter|https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html;;Kho mã Real-ESRGAN|https://github.com/xinntao/Real-ESRGAN;;Kho mã PULSE và ghi chú|https://github.com/adamian98/pulse;;Google: tạo và sửa ảnh bằng Gemini|https://aistudio.google.com/docs/image-generation
related: free-ai-image-generators, spot-ai-images, ocr-text, ai-privacy-checklist
level: Người mới
value: Mã chạy được cho thấy hai tín hiệu khác nhau làm mờ ra cùng một giá trị, kèm bảng chọn cách sửa theo triệu chứng và cách soát chi tiết bịa.
format: troubleshooting
opening: myth
date: 2027-03-04
publish_at: 2027-03-04T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Trên phim, người ta phóng to một vệt nhòe, bấm "tăng nét" và sự thật hiện ra. Phần mềm ngoài đời không hứa được như vậy. Muốn **làm nét ảnh bằng AI** cho ổn, trước hết hãy tìm bản gốc tốt hơn, rồi xác định ảnh bị mờ kiểu gì, sau đó thử cách sửa nhẹ tay nhất mà vẫn có tác dụng. Công cụ AI có thể làm ảnh trông sắc hơn nhiều, nhưng một phần độ sắc đó có thể chỉ là mô hình đoán ra.

Với tấm ảnh du lịch bạn muốn in ra thì không sao. Nhưng nếu ảnh được dùng để xác định một người là ai, một con số ghi gì hay chuyện gì đã xảy ra thì không ổn.

## Trước hết, tìm tệp tốt hơn

Nhiều ảnh "mờ" thật ra chỉ là bản nhỏ hoặc bị nén mạnh.

- Tìm trong thư viện ảnh gốc hoặc kho lưu trữ đám mây, đừng dùng bản gửi qua ứng dụng nhắn tin.
- Xin người gửi đúng tệp, không phải ảnh chụp màn hình.
- Xem các ảnh chụp liền trước và sau. Trong loạt ảnh chụp liên tiếp hay lần chụp lại có thể có tấm nét.
- Với ảnh giấy, lau mặt kính rồi quét lại thay vì phóng bản quét cũ.
- Giữ nguyên bản gốc, chỉ sửa trên bản sao.

Một tấm nét thật luôn hơn mọi bản dựng lại, vì nó chứa thông tin máy ảnh thực sự đã ghi được.

## Nhận diện kiểu mờ

Phóng ảnh lên cỡ thật và nhìn các cạnh nhỏ.

| Bạn thấy gì | Nguyên nhân thường gặp | Thử trước |
| --- | --- | --- |
| Hơi mềm đều cả ảnh | Lệch nét nhẹ hoặc do đổi cỡ | Bộ lọc làm nét, mức thấp |
| Cạnh bị đôi hoặc kéo vệt | Rung tay hay vật chuyển động | Tính năng khử mờ, đừng kỳ vọng nhiều |
| Chủ thể mờ, nền nét | Lấy nét trượt ra sau | Khử mờ AI, rồi soát kỹ khuôn mặt |
| Ô vuông, viền lạ | Nén quá mạnh | Tìm tệp gốc |
| Nét nhưng rất nhỏ | Độ phân giải thấp | Công cụ phóng to |
| Hạt và đốm màu | Nhiễu do thiếu sáng | Giảm nhiễu trước khi làm nét |

Phóng to và làm nét là hai việc khác nhau. Phóng to thêm điểm ảnh. Làm nét hay khử mờ thay đổi cách các cạnh hiện ra. Một công cụ có thể giỏi việc này mà dở việc kia.

## Cách 1: bộ lọc làm nét thông thường

Bộ lọc cổ điển không vẽ thêm đồ vật. Nó tăng tương phản quanh những cạnh vốn có. Với thư viện Pillow của Python, [tài liệu ImageFilter](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html) ghi `UnsharpMask` có ba thông số: bán kính, phần trăm (độ mạnh) và ngưỡng chênh sáng tối thiểu để làm nét. Các trình sửa ảnh cũng có tùy chọn tương tự, tên gọi khác nhau.

Hãy bắt đầu từ mức thấp. Viền sáng quanh cạnh tối, da sần sùi và hạt rõ hơn là dấu hiệu bạn đã quá tay. Đánh giá ở cỡ thật, rồi xem lại ở cỡ mà người khác sẽ thực sự nhìn.

## Cách 2: nút khử mờ trong ứng dụng ảnh

[Trang chỉnh sửa của Google Photos](https://www.google.com/photos/editing/) mô tả Photo Unblur giúp cải thiện ảnh mất nét, cả mới lẫn cũ, và phần hỏi đáp nói tính năng nhắm tới nhòe do chuyển động và rung máy. Các bước trang đó nêu: mở ảnh mờ, chạm Edit, chạm Actions, chọn Unblur. Giao diện có thể đổi, tên nút tiếng Việt có thể khác, và không phải máy hay tài khoản nào cũng có tính năng này, nên nếu máy bạn khác đi, hãy làm theo trang hướng dẫn hiện tại.

Hãy thử trên bản sao rồi đặt cạnh bản gốc để so.

## Cách 3: mô hình phục hồi và phóng to

[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) là dự án mã nguồn mở để phục hồi và phóng to ảnh, video. Kho mã cho biết mô hình được huấn luyện trên dữ liệu tổng hợp và có mô hình riêng cho ảnh anime. Dự án có script Python và chương trình chạy sẵn, đồng thời lưu ý bản chạy sẵn có thể cho kết quả hơi khác và lộ khối không đều do xử lý theo từng mảnh.

Hãy chọn mô hình hợp với loại ảnh. Mô hình dành cho tranh vẽ có thể làm ảnh chụp mất chất liệu, trông phẳng lì. Nếu chạy script, dùng [môi trường ảo Python](@guide:python-venv) để thư viện không lẫn với dự án khác.

## Cách 4: nhờ công cụ sửa ảnh bằng prompt

Một số trợ lý sửa được ảnh tải lên theo yêu cầu bằng chữ. Google có tài liệu về [sửa ảnh bằng Gemini](https://aistudio.google.com/docs/image-generation), ghi rằng ảnh tạo ra có dấu chìm SynthID và nhắc người dùng phải có quyền với ảnh tải lên. Cách này vẽ lại nội dung, nên hãy yêu cầu thật hẹp. Prompt làm nét ảnh bạn có thể sửa theo ý:

```text
Giảm độ mờ của ảnh này và giữ nguyên mọi thứ khác.
Không đổi khuôn mặt, biểu cảm, chữ, logo, màu sắc hay khung hình.
Không thêm hoặc bớt đồ vật.
Chi tiết nào không đọc được thì để mờ, đừng đoán.
```

Lời dặn này giảm khả năng ảnh bị đổi, nhưng không bảo đảm gì. Bạn vẫn phải so lại. Muốn hiểu thêm về loại công cụ này, xem [AI tạo ảnh miễn phí](@guide:free-ai-image-generators).

## Vì sao chi tiết đã mất không tự quay về

Làm mờ là trộn các giá trị cạnh nhau. Hai ảnh gốc khác nhau có thể cho cùng một kết quả mờ, và khi đó chỉ nhìn kết quả thì không cách nào biết gốc là ảnh nào. Đoạn mã nhỏ này minh họa trên một hàng độ sáng:

```python
def blur(row):
    """Lấy trung bình mỗi cụm ba điểm ảnh liền nhau."""
    return [sum(row[i:i + 3]) // 3 for i in range(len(row) - 2)]

flat = [100] * 9              # xám phẳng
striped = [160, 40, 100] * 3  # nhiều chi tiết nhỏ

assert flat != striped
assert blur(flat) == blur(striped) == [100] * 7
print("gốc A:", flat)
print("gốc B:", striped)
print("làm mờ ra:", blur(flat))
```

Hàng xám phẳng và hàng sọc đậm trở thành y hệt nhau. Nhòe của máy ảnh phức tạp hơn, và có trường hợp đảo ngược được một phần, nhất là khi mờ nhẹ và biết rõ kiểu mờ. Nhưng điều cốt lõi vẫn đúng: ở chỗ chi tiết đã mất hẳn, nếu công cụ vẫn hiện ra chi tiết thì nó đã lấy từ nơi khác, ví dụ từ dữ liệu huấn luyện.

Dự án phóng to khuôn mặt [PULSE](https://github.com/adamian98/pulse) nói thẳng điều này: nó tạo ra khuôn mặt tưởng tượng của những người không tồn tại, và không giúp nhận dạng hay dựng lại ảnh gốc. Ghi chú đó nói về PULSE, không phải mọi sản phẩm, nhưng vẫn là lời cảnh báo đáng nhớ khi dùng bất kỳ công cụ làm nét khuôn mặt nào.

## Soát chi tiết bị bịa

Đặt hai bản cạnh nhau ở cùng mức phóng, rồi kiểm tra lần lượt từng mục.

- **Khuôn mặt:** hình mắt, răng, nốt ruồi, nếp nhăn. Hỏi người quen xem còn giống không.
- **Chữ:** biển hiệu, nhãn, biển số. Chữ sắc nét vẫn có thể là chữ sai.
- **Hoa văn:** vải, tóc, lá, tường gạch. Để ý kết cấu lặp lại hoặc bề mặt bóng như sáp.
- **Bàn tay và vật nhỏ:** đếm ngón tay, cúc áo, ô cửa.
- **Đường viền:** tìm viền sáng và nét bị xê dịch.

Chi tiết nào chỉ có ở bản đã xử lý thì coi là chưa được xác nhận. Cần lấy chữ trong ảnh thì làm từ bản gốc và kiểm tra lại bằng mắt, xem [chuyển ảnh thành chữ](@guide:ocr-text).

## Khi nào nên dừng

Hãy dừng khi mỗi lần xử lý chỉ làm ảnh gắt hơn mà không thêm được gì kiểm chứng được. Chạy nối nhiều công cụ dễ chồng các phỏng đoán lên nhau. Đôi khi cách trung thực nhất là in nhỏ lại: một tấm ảnh hơi mềm in nhỏ thường trông đẹp hơn bản in lớn với khuôn mặt như nhựa.

Đừng dùng ảnh đã tăng nét bằng AI để nhận dạng nghi phạm, phân xử tranh chấp, đọc ảnh y khoa hay xác nhận giấy tờ. Giữ bản gốc và đưa cho người có chuyên môn.

## Riêng tư và trung thực

Nhiều công cụ sẽ tải ảnh của bạn lên máy chủ. Trước khi gửi ảnh gia đình, trẻ em, giấy tờ tùy thân hay tài liệu công việc, hãy đọc cách dịch vụ xử lý ảnh. Xem [checklist quyền riêng tư](@guide:ai-privacy-checklist) và [chính sách riêng tư](@page:privacy) của trang này. Hiện chúng tôi chưa có công cụ làm nét ảnh. [Công cụ nén ảnh](/vi/apps/image-compressor/) dùng để đổi cỡ và giảm dung lượng tệp, không khôi phục chi tiết.

Khi chia sẻ ảnh đã xử lý trong ngữ cảnh cần chính xác, hãy ghi rõ có dùng AI và giữ bản gốc. Mặt bên kia của vấn đề này nằm ở bài [cách nhận biết ảnh AI](@guide:spot-ai-images).

## Đi sâu hơn

**Thứ tự thao tác.** Một trình tự hợp lý là cắt khung, giảm nhiễu, khử mờ hoặc phóng to, rồi làm nét nhẹ cho cỡ cuối. Làm nét trước khi giảm nhiễu sẽ biến nhiễu thành "chi tiết".

**Lưu mà không làm hỏng thêm.** Giữ bản làm việc không nén mất dữ liệu, chỉ xuất bản nén ở bước cuối.

**Nhòe chuyển động và lệch nét.** Nhòe chuyển động có hướng, lệch nét lan đều hơn. Công cụ giỏi một loại chưa chắc giỏi loại kia.

**So cho công bằng.** Bản phóng to đặt cạnh bản gốc nhỏ lúc nào cũng trông ấn tượng. Hãy xem cả hai ở cùng kích thước hiển thị.

**Ghi lại cách làm.** Ghi công cụ, mô hình và thông số cạnh tệp xuất ra, để sau này bạn hoặc người khác làm lại hay đặt câu hỏi về kết quả được.

## Câu hỏi thường gặp

### AI có làm ảnh mờ thành nét hoàn toàn được không?

Không chắc chắn. Ảnh hơi mềm thường cải thiện được. Chỗ thiếu thông tin thì mô hình ước đoán, và có thể đoán sai mà trông rất thuyết phục.

### Không dùng AI có làm nét được không?

Được, nếu mờ nhẹ. Unsharp mask tăng tương phản ở cạnh mà không cần mô hình tạo sinh. Nó không khôi phục được chi tiết chưa từng được ghi lại.

### Phóng to ảnh và khử mờ có giống nhau không?

Không. Phóng to tăng số điểm ảnh. Khử mờ cố sửa độ mềm hoặc vệt nhòe. Có sản phẩm làm cả hai.

### Ảnh đã làm nét có dùng để nhận ra một người được không?

Đừng dựa vào nó. Xử lý có thể làm đổi nét mặt. Hãy dùng tệp gốc và nhờ người giám định có chuyên môn.
