---
id: n8n-tutorial-beginners
title: n8n là gì? Cách dùng n8n cho người mới bắt đầu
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
related: agents, safety, best-free-ai-tools, prompt-engineering-guide
level: Người mới
verified: 2026-12-02
value: A pre-activation checklist, a copy-paste de-duplication snippet for the n8n Code node and a cloud vs self-host decision table that flags licence limits.
---

Mỗi sáng thứ Hai, Hương mở một bảng tính, chép từng dòng đơn hàng cuối tuần sang bảng khác, rồi gửi một tin nhắn nhắc cả nhóm. Việc đó chỉ mất một lúc, nhưng cô làm đi làm lại hằng tuần và hay quên bước cuối. Một hôm, đồng nghiệp chỉ cho cô một quy trình tự động: hệ thống tự đọc bảng tính, sao chép dữ liệu và gửi tin nhắn đúng giờ. Từ đó thứ Hai của cô nhẹ đi.

Công cụ đứng sau những quy trình kiểu này có thể là **n8n**. Nếu bạn đang hỏi **n8n là gì và dùng thế nào cho người mới**, bài này sẽ giải thích bằng ngôn ngữ đơn giản: n8n làm được gì, các khái niệm cơ bản, cách dựng workflow đầu tiên, chọn tự lưu trữ hay dùng cloud, và những điều cần cẩn thận về bảo mật. Giao diện và tính năng của n8n được cập nhật thường xuyên, nên hãy đối chiếu với tài liệu chính thức khi làm theo.

## n8n là gì?

Trang chủ tài liệu của n8n mô tả đây là công cụ tự động hóa quy trình làm việc theo giấy phép "fair-code". Hiểu đơn giản: bạn nối các ứng dụng và dịch vụ lại với nhau trên một khung vẽ bằng cách kéo thả, và n8n tự chạy chuỗi bước đó khi có sự kiện xảy ra hoặc theo lịch.

Một vài điểm giúp n8n khác với nhiều công cụ cùng loại:

- Bạn có thể chạy n8n trên máy chủ của mình (tự lưu trữ) hoặc dùng bản cloud do n8n vận hành.
- Giao diện trực quan, nhưng bạn vẫn có thể chèn đoạn mã khi cần.
- Có thể gọi mô hình AI như một bước trong quy trình, ví dụ tóm tắt, phân loại hoặc soạn thư.

"Fair-code" không đồng nghĩa với mã nguồn mở thuần túy. Bản tự lưu trữ dùng giấy phép Sustainable Use License, có giới hạn về mục đích sử dụng, mình sẽ nói kỹ hơn ở phần sau.

## Các khái niệm cần nắm

Bạn chỉ cần bốn từ để đọc hiểu hầu hết hướng dẫn:

| Khái niệm | Ý nghĩa | Ví dụ đời thường |
| --- | --- | --- |
| **Workflow** | Cả quy trình, gồm nhiều bước nối nhau | "Mỗi sáng thứ Hai, báo cáo đơn hàng" |
| **Trigger** | Thứ khiến workflow bắt đầu chạy | Một lịch giờ, một email mới, một dòng mới trong bảng tính |
| **Node** | Từng bước đơn lẻ, mỗi node làm một việc | Đọc bảng tính, gọi AI, gửi tin nhắn |
| **Credential** | Thông tin đăng nhập cho một dịch vụ | Quyền truy cập vào tài khoản bảng tính của bạn |

Theo trang hướng dẫn thử nhanh của n8n, workflow được dựng trên khung vẽ từ các node nối với nhau, và ví dụ mẫu dùng trigger lịch để chạy mỗi sáng. Đây chính là mô hình của câu chuyện thứ Hai ở trên.

## Dựng workflow đầu tiên

Hãy bắt đầu bằng một việc nhỏ, ít rủi ro. Ví dụ: mỗi sáng thứ Hai, lấy các dòng mới trong bảng tính và gửi bản tóm tắt cho bạn.

1. **Chọn một việc lặp lại** mà bạn đang làm tay, rõ ràng và không nhạy cảm.
2. **Tạo workflow mới** và thêm một trigger. Với việc theo lịch, hãy chọn trigger lịch và đặt giờ chạy.
3. **Thêm node đọc dữ liệu** từ nơi chứa nó, như bảng tính. Bạn sẽ được yêu cầu tạo credential để cấp quyền.
4. **Thêm node xử lý**: lọc dòng cần thiết, hoặc nhờ AI viết bản tóm tắt ngắn.
5. **Thêm node gửi kết quả**, ví dụ gửi email cho chính bạn trước khi gửi cho người khác.
6. **Chạy thử bằng tay** và xem dữ liệu đi qua từng node. Sửa cho đến khi kết quả đúng.
7. **Bật workflow** để nó chạy theo lịch, và kiểm tra các lần chạy đầu tiên.

Mẹo nhỏ: luôn cho bản thử gửi đến chính bạn, đừng gửi thẳng cho khách hay đồng đội. Sau vài lần chạy ổn, hãy mở rộng dần.

### Dùng AI trong workflow

Khi đã quen, bạn có thể thêm một node AI để tóm tắt, phân loại hoặc soạn nháp. Chất lượng đầu ra phụ thuộc rất nhiều vào cách bạn viết chỉ dẫn, nên bài [cách viết prompt](@guide:prompt-engineering-guide) sẽ giúp bạn nhiều. Hãy nhớ rằng mô hình có thể sai, vì vậy với việc quan trọng, hãy để một con người duyệt trước khi hành động cuối cùng được thực hiện.

## Tự lưu trữ hay dùng cloud?

Đây là câu hỏi người mới hay gặp. Tài liệu của n8n nêu cả hai hướng: bản cloud có thời gian dùng thử miễn phí trước khi chọn gói, còn bản tự lưu trữ bạn tự cài và tự vận hành.

- **Cloud**: nhanh để bắt đầu, không phải lo máy chủ. Chi phí và hạn mức theo gói, hãy xem trang giá hiện hành của n8n.
- **Tự lưu trữ**: bạn kiểm soát môi trường và dữ liệu hơn, nhưng cũng phải tự cài đặt, cập nhật, sao lưu và bảo mật.

Về giấy phép, theo tệp LICENSE trong kho mã của n8n, Sustainable Use License cho phép dùng cho công việc nội bộ của công ty hoặc mục đích cá nhân phi thương mại, và chia sẻ lại chỉ khi miễn phí và phi thương mại. Nếu bạn muốn dựng workflow cho khách hàng, hoặc để người ngoài tự tạo workflow trên hệ thống của bạn, hãy đọc kỹ các điều kiện này, vì có trường hợp cần giấy phép thương mại. Đừng dựa vào bài viết của bên thứ ba, hãy đọc trang giấy phép chính thức.

Người mới hoàn toàn thường nên bắt đầu bằng bản dùng thử cloud hoặc bản chạy thử trên máy cá nhân để học khái niệm, rồi mới quyết định hướng lâu dài.

## Bảo mật: phần không nên bỏ qua

Một workflow tự động có thể đọc dữ liệu, gửi tin nhắn và chạm vào tài khoản thật. Vì vậy hãy áp dụng vài thói quen ngay từ đầu:

- Chỉ cấp cho credential quyền tối thiểu cần thiết, ưu tiên quyền chỉ đọc nếu được.
- Không dán khóa API hay mật khẩu vào nội dung node hoặc ghi chú. Hãy dùng chỗ lưu credential riêng của n8n.
- Khi dùng AI trong workflow, đừng để nội dung từ bên ngoài như email lạ điều khiển trực tiếp hành động nhạy cảm. Hãy xem bài [dùng AI an toàn](@guide:safety).
- Thêm bước duyệt của con người trước các hành động khó hoàn tác như gửi hàng loạt hoặc xóa dữ liệu.
- Nếu tự lưu trữ, hãy giữ máy chủ được cập nhật và đừng để lộ giao diện ra internet khi chưa bảo vệ.

## Từ workflow đến agent

Workflow là chuỗi bước cố định do bạn thiết kế. Agent AI thì linh hoạt hơn: nó tự quyết định bước tiếp theo để đạt mục tiêu. Hai thứ này bổ sung cho nhau, và bạn nên bắt đầu từ workflow đơn giản trước. Để hiểu khác biệt, hãy đọc bài [AI agent là gì](@guide:agents). Nếu đang tìm công cụ nên thử trước khi chi tiền, bạn có thể xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

Bạn nên đọc song song [tài liệu n8n](https://docs.n8n.io/), trang [dùng thử nhanh](https://docs.n8n.io/try-it-out/) và [tệp giấy phép Sustainable Use License](https://github.com/n8n-io/n8n/blob/master/LICENSE.md), vì giao diện và điều khoản có thể thay đổi. Nếu bạn đã quen với prompt, mục [prompt cho người mới](@guide:prompts) sẽ giúp bạn viết chỉ dẫn tốt hơn cho node AI.

## Đi sâu hơn: làm workflow đủ tin cậy để bật thật

Workflow chạy được một lần chưa có nghĩa là chạy ổn mỗi thứ Hai. Ba chỗ người mới hay vấp là trùng dữ liệu, lỗi âm thầm và hành động không hoàn tác được.

**Khung chọn môi trường:**

| Tình huống | Nên chọn | Đánh đổi |
| --- | --- | --- |
| Học khái niệm, việc cá nhân | Bản cloud dùng thử | Phụ thuộc gói và hạn mức |
| Dữ liệu phải nằm trong hạ tầng của bạn | Tự lưu trữ | Bạn tự cập nhật, sao lưu, bảo mật |
| Làm dịch vụ cho khách hàng | Đọc giấy phép trước, có thể cần giấy phép thương mại | Chi phí và pháp lý |

**Chống trùng dữ liệu.** Nếu workflow đọc bảng tính mỗi tuần, cùng một dòng có thể bị xử lý hai lần. Ví dụ một node Code lọc theo khóa duy nhất (minh họa, hãy thử với dữ liệu mẫu trước):

```javascript
// Node "Code", chế độ chạy một lần cho tất cả mục
const seen = new Set();
const out = [];
for (const item of $input.all()) {
  const id = item.json.order_id;   // <ĐỔI: tên cột là khóa duy nhất>
  if (id && !seen.has(id)) { seen.add(id); out.push(item); }
}
return out;
```

Về lâu dài, hãy ghi lại ở đâu đó (một cột "đã xử lý") để lần chạy sau bỏ qua dòng cũ.

**Danh sách kiểm tra trước khi bật workflow:**

1. Đã chạy thử bằng tay trên dữ liệu mẫu và xem đầu ra của từng node.
2. Người nhận thử nghiệm là chính bạn.
3. Có cách biết khi workflow lỗi: thử tạo một workflow riêng để gửi cảnh báo, theo tài liệu hiện hành của n8n về xử lý lỗi.
4. Credential chỉ có quyền tối thiểu cần thiết.
5. Nếu có node AI: bắt đầu bằng đầu ra dạng nháp để con người duyệt, chưa cho gửi thẳng.
6. Giao diện n8n không mở ra internet khi chưa có xác thực.

**Lỗi thường gặp trong thực tế:** quên bật workflow sau khi thử xong nên lịch không chạy; sửa dữ liệu mẫu trong lúc thử rồi tưởng là dữ liệu thật; để hạn mức hoặc khóa API hết hạn mà không ai hay.

**Khi nào lời khuyên này không áp dụng:** nếu việc chỉ làm một hai lần mỗi tháng và mất vài phút, tự động hóa tốn nhiều công hơn lợi ích. Còn nếu quy trình liên quan tiền bạc, hợp đồng hay dữ liệu cá nhân của người khác, hãy hỏi bộ phận phụ trách trước, đừng chỉ dựa vào hướng dẫn nhập môn này.

**Thử ngay:** xem [tài nguyên về AI agent và tự động hóa](@res:agents) để chọn một việc lặp lại đầu tiên và vẽ ra các bước trước khi dựng trong n8n.

## Tóm tắt nhanh

- n8n là công cụ tự động hóa dạng kéo thả, nối ứng dụng thành workflow gồm trigger và các node.
- Có thể dùng bản cloud hoặc tự lưu trữ. Bản tự lưu trữ theo Sustainable Use License với những giới hạn riêng.
- Bắt đầu bằng một việc nhỏ, thử bằng tay, gửi kết quả cho chính mình trước.
- Cấp quyền tối thiểu, bảo vệ credential và giữ bước duyệt của con người cho hành động nhạy cảm.
- Tính năng và giá thay đổi, hãy đối chiếu với tài liệu chính thức của n8n.

## Câu hỏi thường gặp

### n8n là gì?

n8n là công cụ tự động hóa quy trình làm việc, cho phép nối các ứng dụng bằng cách kéo thả các node trên một khung vẽ. Nó có thể chạy theo lịch hoặc khi có sự kiện, và có thể gọi AI như một bước trong quy trình.

### n8n có miễn phí không?

Bản tự lưu trữ theo Sustainable Use License có thể dùng miễn phí cho mục đích nội bộ doanh nghiệp, nhưng bạn tự lo hạ tầng và có giới hạn về cách dùng. Bản cloud có dùng thử rồi tính theo gói, hãy xem trang giá hiện hành.

### Tôi có cần biết lập trình để dùng n8n không?

Không bắt buộc cho các workflow cơ bản vì giao diện trực quan. Biết một chút về dữ liệu (bảng, trường, định dạng) sẽ giúp ích. Với tình huống phức tạp, bạn có thể chèn đoạn mã, nhưng không phải lúc nào cũng cần.

### n8n khác gì Zapier hay Make?

Cả ba đều tự động hóa bằng cách nối ứng dụng. Điểm khác thường được nhắc đến là n8n có lựa chọn tự lưu trữ và cho nhiều quyền kiểm soát hơn, còn các công cụ kia là dịch vụ trên nền tảng của họ. Hãy so sánh theo nhu cầu và xem trang giá hiện hành của từng bên.

### Dùng n8n với AI có an toàn không?

Phụ thuộc vào cách bạn thiết kế. Hãy giới hạn quyền, bảo vệ khóa API, tránh để nội dung không đáng tin điều khiển hành động nhạy cảm và cho con người duyệt các bước quan trọng.
