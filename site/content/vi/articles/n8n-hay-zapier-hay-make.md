---
id: n8n-vs-zapier-make
title: n8n hay Zapier hay Make? So sánh qua một quy trình
description: n8n hay Zapier hay Make? So sánh ba nền tảng tự động hóa bằng cùng một quy trình ba bước, từ độ dễ dùng, cách tính phí đến quyền riêng tư.
date: 2026-12-10
publish_at: 2026-12-10T01:00
order: 108
category: workflows
tags: so sánh công cụ|tự động hóa|n8n
tagkeys: comparison|automation|n8n
flow: Chọn một việc lặp lại>Dựng trên 3 nền tảng>So sánh cách tính phí>Cân nhắc dữ liệu>Chọn và thử nhỏ
glance: Dễ nhất cho người mới=Zapier|Linh hoạt, tự lưu trữ=n8n|Trực quan, nhiều nhánh=Make
anchors: n8n hay Zapier hay Make|n8n vs Zapier|so sánh n8n Zapier Make|chọn công cụ tự động hóa
sources: n8n Docs|https://docs.n8n.io/;;n8n Docs: Sustainable Use License|https://docs.n8n.io/n8n-community-license/sustainable-use-license;;Zapier: Pricing và cách tính task|https://zapier.com/pricing;;Make Help Center: Credits|https://help.make.com/credits
related: automation, free-workflow, n8n-tutorial-beginners, best-free-ai-tools
value: A stated-assumption task/credit cost estimate for the same three-step workflow on all three platforms, a reusable platform-neutral workflow spec, and a failure-mode list (duplicate runs, retries) with a rule for when not to automate.
level: Người mới
verified: 2026-12-02
---

Anh Tuấn bán đồ thủ công qua một biểu mẫu đặt hàng. Mỗi đơn mới, anh phải làm ba việc bằng tay: chép thông tin sang bảng tính, nhờ AI soạn email xác nhận cho khách và nhắn một dòng vào nhóm chat để xưởng biết. Một buổi tối anh quyết định giao cả ba bước cho phần mềm, rồi phát hiện câu hỏi khó nhất không phải "làm thế nào" mà là **n8n hay Zapier hay Make**. Để khỏi cãi nhau với chính mình, anh dựng đúng một quy trình trên cả ba nền tảng và so sánh.

Bài này đi theo cách đó. Thay vì liệt kê tính năng khô khan, chúng ta nhìn cùng một quy trình ba bước trên ba nền tảng, rồi rút ra khi nào nên chọn cái nào. Lưu ý: giao diện, giá và giới hạn của các nền tảng thay đổi thường xuyên, nên hãy coi bài viết là bản đồ tư duy, còn con số chính xác phải xem ở trang giá chính thức.

## Quy trình ba bước dùng để so sánh

Quy trình của anh Tuấn gồm:

1. **Kích hoạt**: có một đơn mới trong biểu mẫu hoặc bảng tính.
2. **Xử lý bằng AI**: gửi tên sản phẩm và ghi chú của khách cho một mô hình ngôn ngữ để soạn nháp email xác nhận bằng giọng thân thiện.
3. **Hành động**: gửi email (hoặc lưu thành nháp) và đăng một tin nhắn vào nhóm chat của xưởng.

Đây là mô hình "kích hoạt, xử lý, hành động" quen thuộc mà bài [tự động hóa AI cho người mới](@guide:automation) đã giải thích. Cả ba nền tảng đều làm được nó. Khác biệt nằm ở trải nghiệm, cách tính phí và nơi dữ liệu đi qua.

## Zapier: dễ nhất để bắt đầu

Trên Zapier, quy trình được gọi là Zap. Bạn chọn ứng dụng kích hoạt, chọn hành động, điền từng ô theo biểu mẫu từng bước. Hướng dẫn gần như cầm tay, và danh mục ứng dụng kết nối rất rộng, nên với các dịch vụ phổ biến bạn hiếm khi phải tự cấu hình thủ công.

Điểm mạnh là tốc độ làm quen. Người chưa từng làm tự động hóa thường có Zap đầu tiên chạy được trong một buổi tối. Điểm cần cân nhắc là cách tính phí theo "task", tức mỗi bước hành động chạy thành công. Theo [trang giá của Zapier](https://zapier.com/pricing) tại thời điểm viết bài, bước kích hoạt không tính task, còn các bước AI có thể tốn nhiều hơn tùy mô hình, và gói miễn phí có giới hạn số task mỗi tháng. Vì vậy một quy trình dài hoặc chạy nhiều lần sẽ tốn hạn mức nhanh hơn bạn nghĩ. Hãy tự xem trang giá hiện hành.

## Make: trực quan, mạnh ở các nhánh phức tạp

Make (trước đây là Integromat) trình bày quy trình thành một sơ đồ gồm các khối nối với nhau. Mỗi quy trình gọi là scenario. Bạn nhìn thấy dữ liệu chảy qua từng khối, rẽ nhánh, lặp qua danh sách và xử lý lỗi bằng đường riêng.

Với quy trình ba bước của anh Tuấn, Make hơi "thừa sức", nhưng khi anh muốn thêm điều kiện như "đơn trên một mức nhất định thì báo riêng cho chủ xưởng" hoặc "nếu địa chỉ trống thì hỏi lại khách", sơ đồ trực quan trở nên rất dễ sửa. Đổi lại, người mới sẽ mất thêm thời gian làm quen với cách dữ liệu được đặt tên, ánh xạ và chuyển đổi giữa các khối. Cách tính phí của Make dựa trên mức dùng: theo [trang trợ giúp của Make](https://help.make.com/credits), đơn vị tính hiện là credit (trước đây gọi là operation), với phần lớn thao tác thì một thao tác dùng một credit, còn tính năng AI có thể tốn khác. Hãy đọc trang đó để biết cách đếm cho gói bạn chọn.

## n8n: linh hoạt, có thể tự lưu trữ

n8n cũng dùng sơ đồ gồm các nút (node), nhưng khác ở hai điểm. Thứ nhất, n8n có thể tự lưu trữ trên máy chủ của bạn, và cũng có bản đám mây trả phí do n8n vận hành. Thứ hai, bản tự lưu trữ (Community) dùng [Sustainable Use License](https://docs.n8n.io/n8n-community-license/sustainable-use-license), một giấy phép kiểu "fair-code": miễn phí cho việc dùng nội bộ, nhưng hạn chế việc bán lại hay cho người khác trả tiền để dùng n8n do bạn lưu trữ. Hãy đọc kỹ điều khoản trước khi dùng cho mục đích thương mại.

Nếu bạn sẵn sàng bỏ công thiết lập, n8n cho phép kiểm soát nơi dữ liệu đi qua và dễ nhúng các bước tùy chỉnh. Cái giá là bạn phải tự lo cài đặt, cập nhật, sao lưu và bảo mật nếu tự lưu trữ. Nếu bạn mới bắt đầu, bài [hướng dẫn n8n cho người mới](@guide:n8n-tutorial-beginners) sẽ dẫn bạn dựng quy trình đầu tiên.

## Bảng so sánh nhanh

| Tiêu chí | Zapier | Make | n8n |
| --- | --- | --- | --- |
| Độ dễ cho người mới | Rất dễ | Trung bình | Trung bình đến khó |
| Cách dựng | Danh sách bước tuần tự | Sơ đồ trực quan | Sơ đồ các nút |
| Rẽ nhánh, lặp, xử lý lỗi | Có, đơn giản hơn | Mạnh | Mạnh |
| Tự lưu trữ dữ liệu | Không | Không | Có thể |
| Cách tính phí | Theo task | Theo thao tác | Tùy bản cloud hoặc tự lưu trữ |
| Phù hợp nhất | Việc nhỏ, làm nhanh | Quy trình nhiều nhánh | Cần kiểm soát hạ tầng, tùy biến |

Bảng chỉ là hướng dẫn tổng quát. Mỗi nền tảng liên tục thêm tính năng, nên hãy kiểm tra tài liệu mới nhất trước khi quyết định.

## Cách chọn: ba câu hỏi đơn giản

Thay vì tìm "nền tảng tốt nhất", hãy trả lời ba câu hỏi:

1. **Bạn có bao nhiêu thời gian để học?** Nếu chỉ có một buổi tối và muốn kết quả ngay, hãy bắt đầu với Zapier hoặc bản dùng thử của nền tảng bạn thấy dễ nhất.
2. **Quy trình có nhiều nhánh và điều kiện không?** Nếu có, sơ đồ của Make hoặc n8n dễ quản lý hơn.
3. **Dữ liệu có nhạy cảm không?** Nếu quy trình đi qua thông tin khách hàng và bạn cần kiểm soát nơi lưu, n8n tự lưu trữ đáng cân nhắc. Dù chọn nền tảng nào, hãy đọc chính sách dữ liệu của họ và của nhà cung cấp mô hình AI mà bạn nối vào. Tham khảo thêm [danh sách kiểm tra dùng AI an toàn](@res:safety).

## Những sai lầm thường gặp khi chọn

- **Chọn theo quảng cáo, không thử thực tế.** Hãy dựng cùng một quy trình nhỏ trên hai nền tảng rồi so.
- **Quên chi phí khi quy trình chạy nhiều.** Việc chạy thử vài lần thì rẻ, chạy mỗi ngày hàng trăm lần thì khác. Tính xem một lần chạy tốn bao nhiêu bước.
- **Để AI gửi thẳng email cho khách mà không duyệt.** Trong quy trình của anh Tuấn, bước cuối chỉ lưu nháp để anh đọc trước khi gửi, vì mô hình đôi khi viết sai chi tiết. Bài [quy trình công cụ AI miễn phí](@guide:free-workflow) cũng nhắc về bước duyệt của con người.
- **Dán khóa API vào chỗ không an toàn.** Dùng phần quản lý thông tin xác thực của nền tảng, đừng viết khóa vào ghi chú.

## Đi sâu hơn: ước lượng chi phí và những lỗi hay gặp

**Ước tính theo giả định rõ ràng.** Giả sử quy trình của anh Tuấn có 3 bước hành động mỗi đơn: gọi AI, lưu nháp email, đăng tin nhắn chat. Trên Zapier, bước kích hoạt không tính task nên mỗi đơn tốn khoảng 3 task (nếu mỗi bước tính một task; bước AI có thể tính khác). Trang giá Zapier ngày 2026-12-02 ghi gói miễn phí có 100 task mỗi tháng, tức chỉ khoảng 33 đơn, và Multi-step Zaps nằm trong danh sách tính năng của gói trả phí. Quy trình nhiều bước vì vậy có thể không chạy được trên gói miễn phí. Trên Make, mỗi khối chạy thường dùng một credit, nên ước tính 4 credit mỗi lần chạy nếu tính cả khối kích hoạt. Với n8n tự lưu trữ, bạn không trả theo bước mà trả tiền máy chủ và công bảo trì. Công thức chung: số đơn mỗi tháng nhân số bước nhân đơn giá, rồi cộng thêm phí mô hình AI. Đơn giá phải lấy từ trang giá hiện hành.

**Khung chọn theo quy mô và nhu cầu:**

| Tình huống | Nghiêng về |
| --- | --- |
| Dưới vài chục lần chạy mỗi tháng, cần xong ngay | Zapier, hoặc gói miễn phí của nền tảng nào chạy được quy trình của bạn |
| Nhiều nhánh, lặp qua danh sách, chạy thường xuyên | Make hoặc n8n |
| Dữ liệu khách hàng nhạy cảm, có người quản trị máy chủ | n8n tự lưu trữ |
| Không ai bảo trì máy chủ | Bản đám mây, đừng tự lưu trữ |

**Bản mô tả quy trình dùng chung** (dán vào ghi chú, dựng lại trên bất kỳ nền tảng nào, phần trong ngoặc vuông là chỗ bạn điền):

```text
Kích hoạt: [biểu mẫu/bảng tính] có dòng mới
Khóa chống trùng: [mã đơn]   // bỏ qua nếu mã này đã xử lý
Bước 1 (AI): soạn nháp email từ [tên sản phẩm] + [ghi chú khách]; cấm bịa giá, ngày giao
Bước 2: LƯU NHÁP email (không gửi) và gán nhãn "chờ duyệt"
Bước 3: đăng vào [kênh chat] "Đơn [mã đơn]: [tóm tắt]"
Khi lỗi: báo cho [người phụ trách], không thử lại vô hạn
```

**Lỗi thường gặp trong thực tế:**

- Chạy trùng: kích hoạt bắn hai lần hoặc bạn bật thử lại, khách nhận hai email. Dùng mã đơn làm khóa chống trùng.
- Vòng lặp: bước cuối ghi vào chính bảng đang làm kích hoạt, tạo vô hạn lần chạy và đốt hạn mức.
- Thiếu dữ liệu: ô địa chỉ trống làm AI đoán. Thêm điều kiện dừng và hỏi lại.
- Quên theo dõi lỗi: quy trình hỏng im lặng cả tuần. Đặt thông báo khi lỗi.

**Khi lời khuyên này không phù hợp:** nếu bạn chỉ xử lý vài đơn mỗi tuần, tự làm tay hoặc dùng mẫu email có sẵn có thể rẻ và an toàn hơn. Nếu quy trình đụng đến thanh toán hoặc dữ liệu y tế, hãy hỏi người phụ trách pháp lý và bảo mật trước, không chỉ so giá.

## Kết quả của anh Tuấn

Sau khi dựng thử, anh chọn một nền tảng để chạy hằng ngày và giữ phương án còn lại làm dự phòng. Lý do không nằm ở "cái nào tốt hơn" mà ở việc nó khớp với thói quen và mức độ thoải mái của anh. Với bạn cũng vậy: chọn công cụ bạn sẽ thật sự mở ra bảo trì. Muốn có kế hoạch từng bước cho quy trình đầu tiên, hãy tải [kế hoạch tự động hóa đầu tiên miễn phí](@res:automation). Nếu còn đang tìm ý tưởng công cụ, xem thêm [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

## Tóm tắt nhanh

- Cả ba nền tảng đều làm được quy trình "kích hoạt, xử lý bằng AI, hành động".
- Zapier dễ bắt đầu nhất, Make mạnh về sơ đồ nhiều nhánh, n8n linh hoạt và có thể tự lưu trữ.
- Cách tính phí khác nhau, nên hãy ước lượng số bước mỗi lần chạy và xem trang giá hiện hành.
- Quy trình có dữ liệu nhạy cảm cần xem kỹ chính sách dữ liệu và cân nhắc tự lưu trữ.
- Luôn giữ bước duyệt của con người trước khi AI gửi thứ gì ra ngoài.

## Câu hỏi thường gặp

### n8n hay Zapier hay Make dễ dùng nhất cho người mới?

Thông thường Zapier được xem là dễ làm quen nhất vì quy trình là danh sách bước tuần tự. Make và n8n dùng sơ đồ, mạnh hơn khi có nhiều nhánh nhưng cần thêm thời gian học. Trải nghiệm còn tùy từng người, nên hãy thử miễn phí trước.

### Có công cụ nào miễn phí hoàn toàn không?

Các nền tảng đều có gói miễn phí hoặc bản dùng thử với giới hạn riêng, và n8n có bản Community tự lưu trữ theo giấy phép Sustainable Use. Giới hạn và điều khoản thay đổi, vì vậy hãy xem trang giá và giấy phép hiện hành.

### Tự lưu trữ n8n có đáng không?

Đáng nếu bạn cần kiểm soát dữ liệu hoặc tùy biến sâu và có kỹ năng quản trị máy chủ. Nếu không, bạn sẽ mất thời gian cho cài đặt, cập nhật và bảo mật, và bản đám mây có thể tiện hơn.

### Có thể chuyển quy trình từ nền tảng này sang nền tảng khác không?

Thường phải dựng lại, vì mỗi nền tảng có cách đặt tên và cấu trúc riêng. Hãy ghi lại sơ đồ logic của quy trình bằng lời để dựng lại dễ hơn.

### Dữ liệu khách hàng đi qua các nền tảng này có an toàn không?

Mức an toàn phụ thuộc vào cách cấu hình, nhà cung cấp và loại dữ liệu. Hãy đọc chính sách bảo mật của nền tảng và nhà cung cấp AI, chỉ gửi dữ liệu thật sự cần thiết và tránh đưa thông tin nhạy cảm vào các bước không cần thiết.
