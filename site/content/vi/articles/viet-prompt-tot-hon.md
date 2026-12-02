---
id: prompts
title: Cách viết prompt AI tốt hơn: 7 thói quen hiệu quả
description: Bảy thói quen giúp prompt AI rõ ràng hơn, kèm ví dụ trước và sau, mẫu prompt dùng lại được và cách sửa câu trả lời yếu.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
---

Prompt là đoạn văn bản bạn đưa cho mô hình AI để nói rằng bạn muốn gì. Prompt hay không phải là câu thần chú hay cụm từ bí mật. Đó là **chỉ dẫn rõ ràng kèm đủ ngữ cảnh**, đúng thứ bạn sẽ đưa cho một đồng nghiệp mới giỏi việc nhưng chưa biết gì về hoàn cảnh của bạn. Bài viết này gợi ý bảy thói quen cải thiện kết quả với mọi trợ lý lớn, một mẫu bạn có thể dùng lại và một cách đơn giản để sửa câu trả lời gây thất vọng.

## Vì sao prompt quan trọng

Mô hình dự đoán một câu trả lời hữu ích từ văn bản nó nhận được. Nếu yêu cầu của bạn mơ hồ, mô hình phải đoán đối tượng, độ dài, định dạng và mục tiêu, và những phỏng đoán đó thường khác với điều bạn nghĩ trong đầu. Cách khắc phục hiếm khi là "diễn đạt khéo hơn". Thường là **cung cấp thông tin cụ thể hơn**.

## Thói quen 1: Nêu mục tiêu và đối tượng

Yếu: "Giải thích token."

Tốt hơn: "Giải thích token là gì cho một chủ cửa hàng nhỏ chưa từng dùng API AI. Họ muốn hiểu vì sao hóa đơn của mình tăng lên."

Nêu rõ người đọc giúp mô hình biết nên đưa gì vào, bỏ gì đi và dùng giọng điệu nào. Nêu rõ mục đích giúp nó biết một câu trả lời tốt trông như thế nào.

## Thói quen 2: Cung cấp ngữ cảnh mà mô hình không thể biết

Mô hình không biết công ty bạn, các tệp của bạn, ràng buộc của bạn hay hôm qua bạn đã thử gì. Hãy bổ sung những dữ kiện quan trọng:

- bạn là ai và tác vụ phục vụ mục đích gì
- thông tin nền liên quan, dán vào hoặc tóm tắt lại
- ràng buộc như ngân sách, thời hạn, công cụ hay giới hạn số từ
- những gì bạn đã thử

Tuy nhiên đừng dán hết mọi thứ. Văn bản thừa tốn [token](/vi/guides/token-la-gi/) và có thể gây nhiễu. Hãy đưa vào những gì một người ngoài thông minh cần để hiểu.

## Thói quen 3: Nói rõ đầu ra trông như thế nào

Hãy mô tả định dạng: một bảng, năm gạch đầu dòng, một email 150 từ, JSON với các trường đặt tên sẵn, một kế hoạch đánh số. Nếu muốn một thứ tự hay các đề mục cụ thể, hãy liệt kê chúng.

Yếu: "Cho tôi ý tưởng cho bản tin."

Tốt hơn: "Cho tôi 8 ý tưởng chủ đề bản tin dành cho người mới học chụp ảnh. Xuất ra một bảng ba cột: tiêu đề, góc tiếp cận trong một câu, và lý do người đọc sẽ mở bản tin."

## Thói quen 4: Đưa một ví dụ

Một hoặc hai ví dụ về phong cách hay cấu trúc bạn muốn thường hiệu quả hơn nhiều đoạn mô tả. Kỹ thuật này gọi là **few-shot prompting**.

```
Viết lại tên sản phẩm theo phong cách này:
Đầu vào: "Máy xay Super Mega 3000"
Đầu ra: "Máy xay 3000 - êm, cối 1,5 L"
Đầu vào: "Máy hút bụi Ultra Clean X"
Đầu ra:
```

Hãy bảo đảm ví dụ khớp với điều bạn thực sự muốn, vì mô hình sẽ bắt chước các khuôn mẫu trong đó, kể cả những khuôn mẫu ngẫu nhiên.

## Thói quen 5: Chia việc lớn thành các bước

Yêu cầu lớn và rối rắm cho ra câu trả lời lộn xộn. Hãy tách công việc:

1. Yêu cầu một dàn ý.
2. Xem lại và chỉnh sửa nó.
3. Yêu cầu từng phần theo thứ tự.
4. Yêu cầu một lượt biên tập cuối dựa trên checklist.

Bạn cũng có thể nhờ mô hình lập kế hoạch trước: "Trước khi viết, hãy liệt kê các bước bạn sẽ làm và thông tin bạn còn thiếu." Để mô hình đặt câu hỏi ngược lại thường tiết kiệm được vài vòng chỉnh sửa.

## Thói quen 6: Định nghĩa thế nào là "tốt"

Hãy đưa cho mô hình những tiêu chí nó có thể tự đối chiếu: "Chỉ dùng các dữ kiện trong văn bản dưới đây", "Giữ câu dưới 20 từ", "Ghi số đoạn cho mỗi nhận định", "Nếu không chắc, hãy nói rõ thay vì đoán."

Chỉ dẫn cuối cùng đó rất quan trọng. Mô hình ngôn ngữ có thể viết ra những đoạn văn đầy tự tin nhưng sai. Yêu cầu chúng phân biệt dữ kiện với giả định, và tự mình kiểm chứng các nhận định quan trọng, là một phần của việc dùng AI có trách nhiệm.

## Thói quen 7: Chỉnh sửa như một biên tập viên

Prompt đầu tiên của bạn chỉ là bản nháp. Hãy đọc câu trả lời, tìm chỗ còn thiếu, và phản hồi bằng một đề nghị sửa có trọng tâm:

- "Ngắn hơn, và bỏ thuật ngữ chuyên môn."
- "Giữ phần 1 và 3, viết lại phần 2 cho người mới."
- "Bạn đã giả định độc giả ở Mỹ. Độc giả của tôi ở Brazil."

Phản hồi cụ thể thắng câu "thử lại đi". Nếu cuộc trò chuyện dài và lộn xộn, hãy mở chat mới kèm bản tóm tắt ngắn những gì bạn đã học. Xem [hướng dẫn về cửa sổ ngữ cảnh](/vi/guides/cua-so-ngu-canh-la-gi/) để hiểu vì sao cách này hiệu quả.

## Một mẫu prompt dùng lại được

Hãy sao chép mẫu này và điền vào các ô trong ngoặc:

```
Vai trò: Bạn là [vai trò] đang hỗ trợ [đối tượng].
Mục tiêu: [kết quả dùng để làm gì].
Ngữ cảnh: [dữ kiện, tài liệu dán vào, ràng buộc].
Nhiệm vụ: [việc cụ thể cần làm].
Định dạng: [cấu trúc, độ dài, giọng điệu].
Tiêu chuẩn chất lượng: [quy tắc cần theo; nói rõ nếu không chắc].
```

Bạn không cần đủ mọi dòng mỗi lần. Một yêu cầu ngắn với mục tiêu và định dạng rõ ràng đã tốt hơn phần lớn các prompt một dòng.

## Sửa câu trả lời yếu: chẩn đoán nhanh

| Triệu chứng | Nguyên nhân có thể | Cách sửa |
| --- | --- | --- |
| Quá chung chung | Thiếu đối tượng hoặc ngữ cảnh | Thêm người đọc là ai và một tình huống cụ thể |
| Sai định dạng | Chưa nêu định dạng | Chỉ rõ cấu trúc và độ dài |
| Quá dài | Không có giới hạn độ dài | Đặt số từ hoặc số mục |
| Bịa dữ kiện | Mô hình đang đoán | Cung cấp văn bản nguồn, cho phép trả lời "không rõ" |
| Bỏ qua một quy tắc | Quy tắc bị chìm trong prompt dài | Chuyển xuống cuối, viết ngắn và rõ ràng |
| Không nhất quán giữa các lần | Chỉ dẫn mơ hồ | Thêm ví dụ và checklist |

## "Câu thần chú" có tác dụng không?

Những cụm như "hãy hít một hơi thật sâu" hay "bạn là chuyên gia giỏi nhất thế giới" phần lớn chỉ là truyền miệng. Chỉ dẫn về vai trò có thể giúp mô hình chọn từ vựng và mức độ, nhưng một nhiệm vụ cụ thể, ngữ cảnh và định dạng quan trọng hơn nhiều. Hãy thử các thay đổi trên chính tác vụ của bạn thay vì tin một mẹo lan truyền.

## Những điều cơ bản về an toàn và quyền riêng tư

Đừng dán mật khẩu, dữ liệu riêng tư của khách hàng hay tài liệu bảo mật vào một công cụ nếu bạn chưa hiểu và chấp nhận chính sách dữ liệu của nó. Hãy kiểm tra cài đặt của ứng dụng bạn dùng về việc các cuộc trò chuyện có thể được dùng để cải thiện mô hình hay không.

## Điểm cần nhớ

- Cụ thể thắng khéo léo: mục tiêu, đối tượng, ngữ cảnh, định dạng và tiêu chuẩn chất lượng.
- Ví dụ dạy phong cách nhanh hơn mô tả.
- Chia việc lớn thành các bước và chỉnh sửa bằng phản hồi có trọng tâm.
- Yêu cầu mô hình nêu rõ chỗ không chắc, và tự kiểm chứng các dữ kiện quan trọng.
- Lưu lại những prompt hiệu quả thành mẫu.

Hãy tải mẫu prompt và cheat-sheet chẩn đoán miễn phí bên dưới để luôn có những thói quen này trong tầm tay.

## Câu hỏi thường gặp

### Prompt nên dài bao nhiêu?

Đủ dài để bao gồm mục tiêu, ngữ cảnh thiết yếu và định dạng, và không dài hơn. Một prompt ngắn, chính xác tốt hơn một prompt dài, mơ hồ.

### Tôi có nên lịch sự với AI không?

Sự lịch sự không bắt buộc để có kết quả tốt. Chỉ dẫn rõ ràng quan trọng hơn. Hãy dùng giọng điệu nào giúp bạn nhất quán và khiến cả nhóm thấy thoải mái.

### Prompt có hoạt động giống nhau trên mọi mô hình không?

Các thói quen áp dụng tốt giữa các mô hình, nhưng mỗi mô hình có phong cách và thế mạnh riêng. Nếu prompt chưa hiệu quả, hãy thử các thay đổi nhỏ trên đúng mô hình bạn đang dùng.

### System prompt khác user prompt thế nào?

System prompt đặt các quy tắc cố định và vai trò cho cả cuộc trò chuyện, thường do ứng dụng hoặc nhà phát triển cài sẵn. User prompt là yêu cầu của bạn ở thời điểm đó. Cả hai đều được tính vào cửa sổ ngữ cảnh.

### AI có viết prompt giúp tôi được không?

Được. Bạn có thể nhờ mô hình biến một ý tưởng thô thành prompt có cấu trúc hoặc đặt câu hỏi làm rõ trước. Hãy xem lại kết quả và thử nghiệm trước khi tin dùng.
