---
id: n8n-vs-zapier-make
title: n8n hay Zapier hay Make? So sánh qua một quy trình
description: n8n hay Zapier hay Make? So sánh ba nền tảng tự động hóa bằng cùng một quy trình ba bước, từ độ dễ dùng, cách tính phí đến quyền riêng tư.
date: 2026-12-15
publish_at: 2026-12-15T01:00
order: 108
category: workflows
tags: so sánh công cụ|tự động hóa|n8n
tagkeys: comparison|automation|n8n
flow: Chọn một việc lặp lại>Dựng trên 3 nền tảng>So sánh cách tính phí>Cân nhắc dữ liệu>Chọn và thử nhỏ
glance: Dễ nhất cho người mới=Zapier|Linh hoạt, tự lưu trữ=n8n|Trực quan, nhiều nhánh=Make
anchors: n8n hay Zapier hay Make|n8n vs Zapier|so sánh n8n Zapier Make|chọn công cụ tự động hóa
sources: n8n Docs|https://docs.n8n.io/;;n8n Docs: Sustainable Use License|https://docs.n8n.io/n8n-community-license/sustainable-use-license;;Zapier: Pricing và cách tính task|https://zapier.com/pricing;;Make Help Center: Credits|https://help.make.com/credits
related: automation, free-workflow, ai-changelog-2026-12, n8n-docker, n8n-tutorial-beginners, best-free-ai-tools
value: Ước tính chi phí task/credit với giả định nêu rõ cho cùng một workflow ba bước trên cả ba nền tảng, bản đặc tả workflow trung lập nền tảng dùng lại được, và danh sách kiểu lỗi (chạy trùng, thử lại) kèm quy tắc khi nào không nên tự động hóa.
level: Người mới
verified: 2026-12-02
format: head-to-head
opening: command-or-code
---

```text
số lần chạy mỗi tháng x số bước mỗi lần = đơn vị tính phí
200 x 3 = 600   (là 600 task của Zapier, 600 thao tác của Make hay 200 lần thực thi của n8n?)
```

Phép nhân thì dễ. Câu hỏi trong ngoặc mới là thứ quyết định phần lớn cuộc tranh luận **n8n hay Zapier hay Make**. Cả ba đều nối ứng dụng bằng trình chỉnh sửa trực quan, nhưng mỗi nền tảng đếm mức dùng bằng một đơn vị khác nhau, nên chỉ nhìn bảng giá thì chưa biết cái nào rẻ hơn cho việc của bạn.

Bài này so sánh trực tiếp ba công cụ: trước hết là bảng tiêu chí, sau đó là kết luận cho từng tiêu chí, cuối cùng là các gợi ý "chọn cái này nếu". Để công bằng, chúng tôi dùng một việc mẫu có đủ các khối cơ bản của hầu hết quy trình: một phản hồi biểu mẫu đến, thêm một dòng vào bảng tính, một mô hình AI tóm tắt tin nhắn trong hai câu và gắn nhãn bán hàng, hỗ trợ hoặc khác, rồi đăng bản tóm tắt vào nhóm chat. Chúng tôi mô tả cách mỗi công cụ được thiết kế để xử lý việc này dựa trên tài liệu của nhà cung cấp, không phải một bài đo thực nghiệm do chúng tôi chạy. Giao diện, giới hạn và giá thay đổi thường xuyên, nên hãy xác nhận lại trên trang của từng hãng.

## Bảng tiêu chí

| Tiêu chí | Zapier | Make | n8n |
| --- | --- | --- | --- |
| Đơn vị công việc | Zap: một trigger và các hành động | Scenario gồm các module | Workflow gồm các node |
| Đơn vị tính mức dùng (xem trang giá hiện hành) | Task | Operation hoặc credit | Tùy bản và gói |
| Chạy ở đâu | Zapier lưu trữ | Make lưu trữ | n8n Cloud hoặc tự lưu trữ |
| Kiểu giao diện | Danh sách từng bước có hướng dẫn | Sơ đồ các vòng tròn nối nhau | Sơ đồ node, có node mã và HTTP |
| Mức am hiểu kỹ thuật cần có | Thấp nhất | Trung bình | Cao nhất |
| Ai bảo trì | Nhà cung cấp | Nhà cung cấp | Nhà cung cấp nếu dùng Cloud, bạn nếu tự lưu trữ |

Về cách tính, [trang giá của Zapier](https://zapier.com/pricing) tính theo task, tức mỗi bước hành động chạy thành công, và bước kích hoạt không tính task tại thời điểm viết bài. Phần giải thích đơn vị tính của Make nằm ở [trang trợ giúp về credit](https://help.make.com/credits): đơn vị hiện là credit (trước đây gọi là operation), thường một thao tác dùng một credit, còn tính năng AI có thể tính khác. Với n8n, [tài liệu giấy phép Sustainable Use](https://docs.n8n.io/n8n-community-license/sustainable-use-license) cho biết bản Community tự lưu trữ không theo giấy phép mã nguồn mở chuẩn, và [tài liệu n8n](https://docs.n8n.io/) so sánh Cloud với tự lưu trữ.

Nếu các khối của một quy trình còn mới với bạn, bài [tự động hóa AI cho người mới](@guide:automation) và [hướng dẫn n8n](@guide:n8n-tutorial-beginners) giải thích chậm rãi hơn.

## Kết luận theo từng tiêu chí

### Tốc độ có kết quả đầu tiên

**Zapier thắng.** Trình chỉnh sửa gần với việc điền biểu mẫu nhất: chọn ứng dụng biểu mẫu làm trigger, chọn hành động bảng tính, ghép các trường bằng danh sách thả xuống, thêm bước AI, kết thúc bằng tin nhắn chat. Dữ liệu thử hiện sau mỗi bước nên lỗi dễ thấy. Với Make bạn phải nghĩ nhiều hơn một chút lúc đầu, còn n8n đòi hỏi nhiều nhất ở lần đầu. Danh mục ứng dụng của Zapier cũng rất rộng, nên với các dịch vụ phổ biến, bạn hiếm khi phải cấu hình tay.

### Nhìn thấy quy trình đang làm gì

**Make và n8n thắng.** Nhìn trên sơ đồ, bạn dễ hình dung nhánh, bộ lọc và các mục lặp hơn so với một danh sách thẳng. Với Make, bạn thấy dữ liệu chảy qua từng khối, rẽ nhánh, lặp qua danh sách và có đường xử lý lỗi riêng. Zapier cũng có nhánh và vòng lặp nhưng giao diện gò bó hơn. Đổi lại, người mới cần thêm thời gian làm quen cách dữ liệu được đặt tên và chuyển đổi giữa các khối.

### Linh hoạt cho yêu cầu lạ

**n8n thắng.** Bạn thả một node mã, gọi bất kỳ dịch vụ web nào bằng node HTTP và nối nhiều bước AI với nhau. Các tính năng AI của n8n hợp với quy trình kiểu agent; bạn có thể tham khảo ý tưởng trong [bài AI agent](@guide:agents). Make có công cụ dữ liệu mạnh để lặp danh sách và biến đổi văn bản. Zapier có danh mục kết nối rất lớn nhưng ít cho can thiệp sâu hơn.

### Mô hình chi phí

**Chưa ai thắng nếu chưa đếm.** Zapier đếm task, Make đếm credit, n8n tùy bản. Theo trang giá Zapier ngày 2026-12-02, gói miễn phí có 100 task mỗi tháng và Multi-step Zaps nằm trong danh sách tính năng của gói trả phí, nghĩa là quy trình nhiều bước có thể không chạy trên gói miễn phí. Ở Make, một scenario lặp qua nhiều mục có thể tốn rất nhiều credit trong một lần chạy. Phần sau chỉ cách đếm.

### Bảo trì và kiểm soát dữ liệu

**Bản do nhà cung cấp vận hành đỡ tốn công hơn, n8n tự lưu trữ cho nhiều quyền kiểm soát hơn.** Với Zapier, Make hay n8n Cloud, người khác lo máy chủ. Với n8n tự lưu trữ, bạn lo cài đặt, cập nhật, sao lưu, bảo mật và thời gian hoạt động. Giấy phép Sustainable Use cho dùng nội bộ miễn phí nhưng hạn chế việc bán lại hay cho người khác trả tiền để dùng bản bạn lưu trữ, nên cần đọc kỹ trước khi dùng thương mại. "Miễn phí" không có nghĩa là không tốn công. Với dữ liệu nhạy cảm, hãy đọc trang bảo mật của từng nhà cung cấp và [checklist dùng AI an toàn](@res:safety).

## Đi sâu hơn: đếm trước khi so giá

Các trang giá khó so sánh vì đơn vị khác nhau. Hãy tự đếm, với giả định ghi rõ.

**Giả định (thay bằng số của bạn):** 200 phản hồi biểu mẫu mỗi tháng, một trigger và ba bước (dòng bảng tính, tóm tắt AI, đăng chat), không có lần chạy lỗi, không thử lại, trigger kiểu sự kiện. Hãy kiểm tra ở từng trang giá xem trigger có tính không và thử lại tính thế nào.

| Nền tảng | Cách đếm | Ước tính mỗi tháng |
| --- | --- | --- |
| Zapier | 3 bước hành động mỗi lần, trigger không tính | khoảng 3 x 200 = 600 task (bước AI có thể tính khác) |
| Make | 4 module mỗi lần nếu tính cả trigger | khoảng 4 x 200 = 800 credit |
| n8n | So với giới hạn thực thi của gói Cloud, hoặc tính tiền máy chủ cộng công của bạn | tùy gói |

Nếu sau này quy trình lặp qua danh sách 20 mục, số đếm của Zapier và Make nhân lên khoảng 20 lần ở các bước nằm trong vòng lặp. Riêng quyết định thiết kế này thường quan trọng hơn việc bạn chọn công cụ nào. Trigger kiểu thăm dò mỗi vài phút cũng có thể tốn thao tác khi không có gì mới, nên ưu tiên trigger tức thời (webhook) nếu có.

**Đoạn mã dùng được ở bước AI của bất kỳ nền tảng nào.** Nhãn do AI trả về hay lộn xộn: "Sales.", "sales", "Bán hàng". Hãy chuẩn hóa trước khi rẽ nhánh. Trong n8n, node Code ở chế độ "Run Once for All Items" làm được việc này (Zapier và Make có bước định dạng văn bản cho cùng mục đích):

```javascript
// n8n Code node, chế độ: Run Once for All Items
// Giả định bước AI lưu câu trả lời vào trường tên "label"
const allowed = ["sales", "support", "other"];
return $input.all().map((item) => {
  const raw = String(item.json.label || "").toLowerCase();
  const found = allowed.find((a) => raw.includes(a)) || "other";
  return { json: { ...item.json, label: found } };
});
```

**Lỗi chung của cả ba:** webhook hỏng âm thầm, đăng nhập ứng dụng hết hạn, bước AI trả văn bản mà bước sau không đọc được, chạy trùng làm khách nhận hai email, vòng lặp khi bước cuối ghi vào chính bảng làm trigger, và không có cảnh báo khi một lần chạy lỗi. Hãy luôn đặt thông báo lỗi, dùng mã đơn làm khóa chống trùng, và để bước cuối chỉ lưu nháp để người duyệt trước khi gửi cho khách. Bài [quy trình AI miễn phí](@guide:free-workflow) nhắc thêm về bước duyệt của con người.

**Khi nào lời khuyên này không áp dụng:** Tổ chức lớn có yêu cầu quản trị, kiểm toán hay tuân thủ nên đánh giá tài liệu bảo mật và gói doanh nghiệp của từng hãng, không dựa vào một phép so sánh ba bước. Các quy trình xử lý khối lượng lớn có thể rẻ hơn và dễ kiểm thử hơn bằng một đoạn mã nhỏ cộng hàng đợi. Còn nếu quy trình chỉ chạy vài lần mỗi tuần, làm tay hoặc dùng mẫu email có sẵn có thể thắng cả ba, vì thời gian dựng có thể lớn hơn thời gian tiết kiệm. Quy trình chạm đến thanh toán hoặc dữ liệu y tế thì hỏi người phụ trách pháp lý và bảo mật trước khi so giá.

## Nên chọn cái nào

Hãy hỏi bốn điều: ai sẽ bảo trì, logic phức tạp đến đâu, chạy bao nhiêu lần (số lần nhân số bước, đem so với từng mô hình tính phí), và ứng dụng của bạn có kết nối làm đúng hành động cần không. Rồi áp dụng:

| Tình huống của bạn | Nghiêng về |
| --- | --- |
| Không rành kỹ thuật, vài quy trình đơn giản theo đường thẳng, muốn có kết quả ngay | Zapier, chấp nhận trả theo bước khi khối lượng lớn |
| Quy trình rẽ nhánh, lặp danh sách, biến đổi dữ liệu, bạn thích thấy dữ liệu chạy trên sơ đồ | Make |
| Cần mã tùy biến, gọi HTTP, quy trình kiểu agent, hoặc dữ liệu phải nằm trên máy chủ của bạn | n8n, kèm trách nhiệm cập nhật, sao lưu, bảo mật (hoặc trả tiền cho Cloud) |
| Dữ liệu nhạy cảm và có người quản trị máy chủ | n8n tự lưu trữ |
| Không ai bảo trì máy chủ | Bản đám mây, đừng tự lưu trữ |

Nếu hai công cụ ngang nhau, hãy dựng đúng quy trình ba bước của bạn trên cả hai bản miễn phí và giữ cái bạn hiểu nhanh hơn. Chất lượng prompt bên trong quy trình quan trọng không kém nền tảng, xem [hướng dẫn viết prompt](@guide:prompt-engineering-guide) và [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools). Lưu ý là các nền tảng này không có định dạng nhập xuất chung, nên muốn chuyển thì thường phải dựng lại. Hãy ghi sẵn logic của quy trình bằng lời để lúc đó đỡ vất vả.

Mẫu mô tả quy trình dùng chung, dán vào ghi chú rồi dựng trên bất kỳ nền tảng nào (phần trong ngoặc vuông bạn tự điền):

```text
Kích hoạt: [biểu mẫu/bảng tính] có dòng mới
Khóa chống trùng: [mã đơn]   // bỏ qua nếu mã này đã xử lý
Bước 1 (AI): tóm tắt [ghi chú khách] trong 2 câu; cấm bịa giá, ngày giao
Bước 2: LƯU NHÁP email (không gửi) và gán nhãn "chờ duyệt"
Bước 3: đăng vào [kênh chat] "Đơn [mã đơn]: [tóm tắt]"
Khi lỗi: báo [người phụ trách], không thử lại vô hạn
```

## Lên kế hoạch trước khi dựng

Dù chọn nền tảng nào, hãy viết quy trình ra giấy trước: trigger, đầu vào, từng bước, kết quả mong đợi, điều gì xảy ra khi lỗi và ai nhận thông báo. Thử bằng dữ liệu giả, thêm bước duyệt thủ công trước mọi thứ gửi cho khách, và xem lịch sử chạy trong tuần đầu. [Kế hoạch tự động hóa đầu tiên](@res:automation) là một trang giấy làm việc miễn phí cho đúng việc này, dùng được với cả ba công cụ. Hãy tải về trước khi mở trình chỉnh sửa.

## Những điều cần nhớ

- Zapier, Make và n8n đều dựng quy trình bằng giao diện trực quan, nhưng khác về thuật ngữ, mức kiểm soát và cách tính phí.
- Zapier đếm task, Make đếm credit, n8n tùy bản; luôn xác nhận trên trang giá hiện hành.
- Zapier thường dễ học nhất, Make mạnh ở việc nhìn dòng dữ liệu, n8n cho nhiều tự do kỹ thuật nhất kèm nhiều trách nhiệm nhất.
- Tự lưu trữ không miễn phí công sức: bạn lo máy chủ, cập nhật và bảo mật.
- Lên kế hoạch trên giấy và thử bản miễn phí trước khi trả tiền.

## Câu hỏi thường gặp

### n8n hay Zapier hay Make dễ dùng nhất cho người mới?

Zapier thường được xem là dễ làm quen nhất, vì quy trình chỉ là một danh sách các bước nối tiếp nhau. Make và n8n dùng sơ đồ, mạnh hơn khi có nhiều nhánh nhưng cần thêm thời gian học. Trải nghiệm còn tùy từng người, nên hãy thử miễn phí trước.

### n8n có thật sự miễn phí không?

Bản Community tự lưu trữ dùng miễn phí theo giấy phép Sustainable Use, có hạn chế về việc dùng thương mại, nên hãy đọc kỹ điều khoản trước khi xây sản phẩm trên đó. Bạn vẫn phải trả tiền máy chủ và công sức của mình. n8n Cloud là gói trả phí, hãy xem trang giá hiện hành.

### Task của Zapier khác credit của Make thế nào?

Task của Zapier là đơn vị mức dùng, phần lớn hành động tính một task, còn Make tính credit cho mỗi lần module chạy trong scenario. Vì hai thứ đo khác nhau, bạn chưa so giá công bằng được cho đến khi ước tính quy trình của mình dùng bao nhiêu mỗi loại.

### Nền tảng nào tốt nhất cho tự động hóa có AI?

Cả ba đều gửi được văn bản cho mô hình AI và dùng kết quả. n8n hay được chọn khi cần quy trình linh hoạt kiểu agent, còn Zapier và Make phổ biến cho việc nối nhanh các ứng dụng thường ngày. Tính năng đổi nhanh, hãy thử đúng trường hợp của bạn.

### Có thể chuyển quy trình sang nền tảng khác sau này không?

Được, nhưng thường phải dựng lại vì không có định dạng nhập xuất chung giữa các công cụ. Giữ một bản kế hoạch bằng lời về trigger, các bước và quy tắc sẽ giúp việc chuyển dễ hơn nhiều.
