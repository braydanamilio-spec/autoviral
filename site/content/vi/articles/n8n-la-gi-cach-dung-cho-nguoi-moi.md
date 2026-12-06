---
id: n8n-tutorial-beginners
title: n8n là gì? Dựng workflow báo cáo tuần đầu tiên
description: n8n là gì và dùng thế nào? Hướng dẫn người mới: trigger, node, workflow đầu tiên, tự lưu trữ hay dùng cloud, và những lưu ý bảo mật quan trọng.
date: 2026-12-03
publish_at: 2026-12-03T01:00
order: 101
category: workflows
tags: n8n|Tự động hóa|Người mới
tagkeys: n8n|automation|beginners
flow: Chọn việc lặp lại>Đặt trigger>Nối các node>Chạy thử>Bật và theo dõi
glance: Bản chất=Công cụ tự động hóa dạng kéo thả|Khái niệm=Trigger, node, workflow|Lưu ý=Bảo mật và giấy phép
anchors: n8n là gì|n8n|công cụ tự động hóa|workflow tự động
sources: n8n Docs - Try it out|https://docs.n8n.io/try-it-out/;;n8n Docs - Trang chủ tài liệu|https://docs.n8n.io/;;n8n - Sustainable Use License (LICENSE.md)|https://github.com/n8n-io/n8n/blob/master/LICENSE.md
related: agents, safety, automate-email-with-n8n, best-free-ai-tools, prompt-engineering-guide
level: Người mới
verified: 2026-12-02
value: Checklist trước khi kích hoạt, đoạn mã chống trùng lặp dán thẳng vào node Code của n8n và bảng chọn cloud hay tự lưu trữ, nêu rõ giới hạn giấy phép.
format: mini-project
opening: myth
shots: https://docs.n8n.io/build-your-first-workflow/|main img.zoom-img|0|0.015,0.06,0.2,0.86|Workflow mẫu trong tài liệu n8n: trigger lịch lúc 8 giờ sáng nối với ba node lấy dữ liệu, soạn báo cáo và lưu lại|n8n Docs;;https://docs.n8n.io/build-your-first-workflow/|main img.zoom-img|10|0.025,0.475,0.29,0.085|Bảng cài đặt Schedule Trigger của n8n: chọn giờ chạy ở trường Trigger at Hour|n8n Docs
thumb: 1
shot_cap: Ảnh chụp màn hình
tldr: n8n là công cụ tự động hóa kéo thả: trigger khởi động workflow, mỗi node làm một việc, mỗi lần chạy được ghi thành một execution.|Dự án mẫu: tin nhắn doanh số tự gửi mỗi sáng thứ Hai, dựng trong khoảng 30 đến 60 phút qua sáu cột mốc.|Gửi cho chính bạn trước, nhập khóa qua màn hình credential và đọc giấy phép trước khi dùng cho việc thương mại.
tryit: Thử ngay|Mở hướng dẫn chính thức của n8n bên cạnh bài này và dựng workflow đầu tiên theo từng cột mốc.|Mở hướng dẫn n8n|https://docs.n8n.io/try-it-out/
---

**Lầm tưởng: tự động hóa là chuyện của lập trình viên, người mới đừng đụng vào.** Trang [hướng dẫn thử nhanh của n8n](https://docs.n8n.io/try-it-out/) dựng một workflow chạy được từ các node trên khung vẽ, và một tin nhắn theo lịch cơ bản không cần viết mã. Bạn chỉ cần một việc nhỏ có quy tắc rõ ràng và đủ kiên nhẫn để thử từng bước. Dự án nhỏ trong bài đúng là như vậy: tự dựng một tin nhắn báo doanh số hằng tuần, xong trong một buổi.

Hãy dành khoảng 30 đến 60 phút. Đây là ước tính để bạn lên kế hoạch, không phải số đo, và giả định bạn đã có một bản n8n (dùng thử cloud hoặc tự cài) cùng một bảng tính hay API có vài dòng dữ liệu mẫu. Tên nút bấm có thể khác khi sản phẩm cập nhật, nên hãy mở [tài liệu chính thức](https://docs.n8n.io/) bên cạnh bài này.

## Bạn sẽ dựng gì

Mỗi sáng thứ Hai lúc 8 giờ, một workflow đọc dòng mới nhất của bảng doanh số, viết một câu như "Doanh số tuần này: 42 đơn" (con số chỉ để minh họa) và gửi cho chính bạn trước, sau đó mới tới cả nhóm. Ba khái niệm là đủ cho toàn bộ dự án:

| Khái niệm | Ý nghĩa | Trong dự án này |
| --- | --- | --- |
| Trigger | Node đầu tiên, thứ khiến workflow chạy: lịch giờ, biểu mẫu, webhook, tin nhắn | Schedule Trigger, thứ Hai lúc 8 giờ |
| Node | Mỗi node một việc: lấy, đổi, gửi, lưu. Đầu ra của node này là đầu vào của node sau | Đọc bảng tính, Edit Fields, gửi tin nhắn |
| Execution | Bản ghi của một lần chạy, cho biết node nào lỗi | Nhật ký bạn đọc khi có chuyện hỏng |

{{shot1}}

Trang tài liệu của n8n mô tả đây là công cụ tự động hóa theo giấy phép "fair-code", tức không phải mã nguồn mở thuần túy. n8n hợp khi bạn lặp lại các bước giữa nhiều ứng dụng, quy tắc rõ ràng và có thể muốn chèn một bước AI ở giữa. Nó không hợp với việc lần nào cũng cần phán đoán hoặc một năm chỉ làm một lần.

## Trước khi bắt đầu: cloud hay tự lưu trữ

| Lựa chọn | Hợp với | Cần biết |
| --- | --- | --- |
| Cloud | Khởi động nhanh nhất, không lo máy chủ | Tài liệu nhắc đến bản dùng thử miễn phí, hãy xem giá và hạn mức hiện hành |
| Tự lưu trữ | Học tập, dự án cá nhân, kiểm soát dữ liệu | Bạn tự cập nhật, sao lưu, bảo mật và giữ máy chủ chạy |

Theo tệp LICENSE trong kho mã của n8n, Sustainable Use License cho dùng cho công việc nội bộ của công ty hoặc mục đích cá nhân phi thương mại, và chỉ cho chia sẻ lại khi miễn phí và phi thương mại. [Câu hỏi thường gặp về giấy phép](https://docs.n8n.io/n8n-community-license/community-license/license-faq) giải thích rõ hơn: dựng tự động hóa cho khách trên máy chủ của chính bạn có thể ổn, nhưng để khách tự tạo hoặc sửa workflow, hay cho thuê n8n như một dịch vụ, thì bị hạn chế. Đọc trang giấy phép chính thức thay vì tin bài của bên thứ ba, kể cả bài này.

## Dựng thử: sáu cột mốc

### Cột mốc 1: viết việc cần làm thành các bước thường

Việc cần làm: viết "Mỗi thứ Hai lúc 8 giờ, đọc dòng mới nhất của bảng doanh số, viết một câu, gửi đi." Kết quả mong đợi: ba dòng mô tả mà bạn có thể đưa cho đồng nghiệp. Nếu không viết ra được bằng lời thường, việc đó chưa sẵn sàng để tự động hóa.

### Cột mốc 2: thêm trigger

Việc cần làm: thêm Schedule Trigger, chọn thứ Hai, 8:00 và kiểm tra múi giờ. Kết quả mong đợi: chạy node bằng tay thì ra một mục có trường ngày giờ, và node hiện dấu tích xanh.

{{shot2}}

### Cột mốc 3: đọc dữ liệu

Việc cần làm: thêm node cho dịch vụ bảng tính của bạn, hoặc node HTTP Request nếu dữ liệu đến từ API. Nối bằng credential nhập qua màn hình credential của n8n, đừng bao giờ dán thẳng vào ô của node. Kết quả mong đợi: chạy node thì thấy từng dòng dữ liệu hiện thành một mục để bạn xem.

### Cột mốc 4: soạn nội dung tin nhắn

Việc cần làm: thêm node Edit Fields và dựng câu chữ bằng biểu thức chèn giá trị thật. Nếu biểu thức rối, dùng node Code bên dưới. Kết quả mong đợi: một mục có trường `message` chứa câu của bạn.

### Cột mốc 5: thêm hành động, gửi cho chính mình

Việc cần làm: thêm node gửi tin nhắn hoặc email, đặt người nhận là chính bạn. Kết quả mong đợi: tin nhắn đến nơi và đọc đúng. Chỉ chuyển sang gửi cho nhóm sau vài lần chạy sạch.

### Cột mốc 6: chạy trọn vẹn rồi bật

Việc cần làm: chạy cả workflow một lần, rồi bật (publish) nó. Theo hướng dẫn chính thức, phải bật thì lịch mới tự chạy. Kết quả mong đợi: mọi node xanh, một tin nhắn được gửi và một bản ghi execution để mở lại sau.

```javascript
// Node Code (chế độ "Run Once for All Items"): dựng tin nhắn sáng thứ Hai
// Tên trường là ví dụ, hãy đổi theo dữ liệu của bạn và xem tài liệu node Code của phiên bản bạn dùng.
const rows = $input.all();                 // mọi mục từ node trước
if (rows.length === 0) {
  throw new Error("Không có dòng nào, kiểm tra lại bảng tính");  // báo lỗi rõ ràng để kích hoạt workflow xử lý lỗi
}
const latest = rows[rows.length - 1].json; // giả định dòng mới nhất nằm cuối
return [{ json: { message: `Doanh số tuần này: ${latest.orders} đơn` } }];
```

## Chạy không đúng thì sao

Bắt đầu từ triệu chứng, rồi mở execution bị lỗi để xem node nào hỏng.

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra hoặc sửa |
| --- | --- | --- |
| Lịch không bao giờ chạy | Workflow chưa được bật | Bật nó, chạy thử bằng tay không đặt lịch |
| Chạy sai giờ | Lệch múi giờ | Kiểm tra múi giờ của workflow và của hệ thống, nhất là khi đổi giờ mùa |
| Node đọc dữ liệu không trả gì | Sai bảng, sai vùng hoặc credential | Chạy riêng node đó và xem đầu ra |
| Tin nhắn ghi "undefined" | Tên trường trong biểu thức không khớp dữ liệu | Mở đầu ra của node trước và chép đúng tên trường |
| Chạy xanh nhưng tin nhắn trống | Thành công trong im lặng, không ai kiểm tra đầu vào | Thêm bước báo lỗi như node Code ở trên |
| Gửi hai tin nhắn | Một execution lỗi được chạy lại | Thêm cờ "đã gửi" hoặc bước duyệt trước khi gửi |

## Tùy chọn: thêm bước AI cho an toàn

Khi workflow cơ bản đã chạy, một bước AI có thể tóm tắt văn bản dài, phân loại tin nhắn khẩn hay thường, trích tên và ngày, hoặc soạn nháp thư để bạn duyệt. Hãy giữ bước đó nhỏ và kiểm tra được: yêu cầu định dạng cố định như trong bài [cách viết prompt](@guide:prompt-engineering-guide), và đặt một bước duyệt của con người trước mọi thứ đến tay khách hàng. Muốn thấy tự động hóa trở thành hệ thống tự quyết định ở chỗ nào, đọc bài [AI agent là gì](@guide:agents). Với người mới chưa quen viết chỉ dẫn, mục [prompt cho người mới](@guide:prompts) có sẵn mẫu cho node AI.

Tự động hóa chạy mà không có ai nhìn, nên lỗi sẽ lặp lại. Hãy bắt đầu ở chế độ chỉ đọc, dùng dữ liệu thử, cấp cho credential quyền tối thiểu, thêm bước duyệt trước hành động khó hoàn tác như gửi email hàng loạt, và đừng bao giờ dán khóa bí mật vào prompt hay ảnh chụp màn hình. Bài [dùng AI an toàn](@guide:safety) đi sâu hơn, còn [hướng dẫn MCP server](@guide:mcp-server-tutorial) nói về việc cho trợ lý dùng công cụ qua một giao thức chuẩn. Nếu ngân sách hạn hẹp, xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

## Đi sâu hơn: để workflow đáng tin

Một workflow chạy được một lần chứng minh rất ít. Câu hỏi thật là chuyện gì xảy ra ở tuần thứ chín, khi bảng tính có một dòng trống hoặc API quá thời gian.

### Workflow xử lý lỗi, từng bước

n8n có mô hình [error workflow](https://docs.n8n.io/flow-logic/error-handling) riêng. Tạo một workflow mới với node đầu tiên là **Error Trigger**, thêm node báo tin cho bạn, lưu tên "Error Handler". Mở workflow cần theo dõi, vào Options rồi Settings, đặt **Error workflow** là handler đó và lưu. Khi workflow đang được theo dõi bị lỗi, handler sẽ chạy; một handler có thể dùng chung cho nhiều workflow. Theo tài liệu, dữ liệu nhận được gồm ID execution, thông báo lỗi và tên workflow, và có dạng khác nếu chính trigger bị lỗi.

### Chống xử lý trùng

Nếu workflow đọc bảng tính mỗi tuần, cùng một dòng có thể bị xử lý hai lần. Node Code dưới đây lọc theo khóa duy nhất (ví dụ minh họa, hãy thử với dữ liệu mẫu trước):

```javascript
// Node "Code", chế độ chạy một lần cho tất cả mục
const seen = new Set();
const out = [];
for (const item of $input.all()) {
  const id = item.json.order_id;   // ĐỔI: tên cột là khóa duy nhất
  if (id && !seen.has(id)) { seen.add(id); out.push(item); }
}
return out;
```

Về lâu dài, hãy ghi vào một cột "đã xử lý" để lần chạy sau bỏ qua dòng cũ.

### Việc này có đáng tự động hóa không

Giả định mỗi tuần làm tay 10 phút, 50 tuần làm việc, và 2 giờ để dựng và thử. Làm tay tốn khoảng 500 phút (8,3 giờ) mỗi năm, nên điểm hòa vốn khoảng 12 tuần, chưa tính bảo trì. Nếu mỗi tháng còn phải sửa 15 phút, cộng thêm 3 giờ mỗi năm và điểm hòa vốn dời tới khoảng 19 tuần. Đây là giả định để bạn thay bằng số của mình, không phải kết quả đo.

### Chọn môi trường và phạm vi quyền

| Tình huống | Nên chọn | Đánh đổi |
| --- | --- | --- |
| Học khái niệm, việc cá nhân | Bản cloud dùng thử | Phụ thuộc gói và hạn mức |
| Dữ liệu phải nằm trong hạ tầng của bạn | Tự lưu trữ | Bạn tự cập nhật, sao lưu, bảo mật; không để giao diện lộ ra internet khi chưa có xác thực |
| Làm dịch vụ cho khách hàng | Đọc giấy phép trước, có thể cần giấy phép thương mại | Chi phí và pháp lý |

Một credential quản trị dùng chung cho mọi thứ biến lỗi nhỏ thành lỗi lớn, nên hãy tạo mỗi workflow một credential hẹp nếu dịch vụ cho phép. Lỗi hay gặp trong thực tế: quên bật workflow sau khi thử xong nên lịch không chạy; sửa dữ liệu mẫu rồi tưởng là dữ liệu thật; để API key hết hạn hoặc hạn mức cạn mà không ai hay.

**Khi nào lời khuyên này không áp dụng.** Với việc chỉ làm một hai lần mỗi năm hoặc lần nào cũng cần phán đoán, một checklist tốt hơn tự động hóa. Nếu quy trình liên quan tiền bạc, hợp đồng hay dữ liệu cá nhân của người khác, hãy hỏi bộ phận phụ trách trước. Và nếu bạn dùng cho khách hàng, trang giấy phép, không phải bài này, quyết định bạn được dựng gì.

Muốn biết khi nào tự động hóa đơn giản trở thành agent? Tải [tài nguyên về AI agent và tự động hóa](@res:agents) và dùng nó để chọn việc lặp lại nào đáng làm workflow trước.

## Tóm tắt nhanh

- n8n nối ứng dụng bằng một trigger rồi các node, và mỗi lần chạy là một execution bạn xem lại được.
- Bắt đầu với một việc nhỏ có quy tắc rõ, thử từng node trước khi bật.
- Gửi cho chính mình trước, chỉ đổi người nhận sau vài lần chạy sạch.
- Cloud khởi động nhanh hơn, tự lưu trữ cho nhiều quyền kiểm soát hơn nhưng thêm bảo trì và quy tắc giấy phép.
- Thêm AI theo từng bước nhỏ kiểm tra được, và có người duyệt trước hành động không hoàn tác được.

## Câu hỏi thường gặp

### n8n là gì?

n8n là công cụ tự động hóa quy trình làm việc, cho phép nối các ứng dụng bằng cách kéo thả các node trên một khung vẽ. Nó chạy theo lịch hoặc khi có sự kiện, và có thể gọi AI như một bước trong quy trình.

### n8n có miễn phí không?

Bản tự lưu trữ theo Sustainable Use License có thể dùng miễn phí cho mục đích nội bộ doanh nghiệp, nhưng bạn tự lo hạ tầng và có giới hạn về cách dùng. Bản cloud có dùng thử rồi tính theo gói, hãy xem trang giá hiện hành.

### Tôi có cần biết lập trình để dùng n8n không?

Không bắt buộc cho các workflow cơ bản vì giao diện trực quan. Một số việc dùng biểu thức hoặc đoạn mã nhỏ, dễ hơn nếu bạn biết chút lập trình, nhưng nhiều workflow cho người mới không cần.

### n8n khác gì Zapier hay Make?

Cả ba đều tự động hóa bằng cách nối ứng dụng. Điểm khác thường được nhắc đến là n8n có lựa chọn tự lưu trữ và nhiều quyền kiểm soát hơn, còn các công cụ kia là dịch vụ trên nền tảng của họ. Hãy thử nhu cầu thật của bạn ở gói miễn phí của từng bên, nếu có.

### Dùng n8n với AI có an toàn không?

Phụ thuộc vào cách bạn thiết kế. Hãy giới hạn quyền, bảo vệ API key, tránh để nội dung không đáng tin điều khiển hành động nhạy cảm và cho con người duyệt các bước quan trọng.
