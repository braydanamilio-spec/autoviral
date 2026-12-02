---
id: caching
title: Prompt caching là gì? Trả ít hơn cho văn bản lặp lại
description: Prompt caching giúp nhà cung cấp AI tái sử dụng phần đầu vào lặp lại, giảm chi phí và độ trễ. Cách cấu trúc prompt để hưởng lợi.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: A break-even calculation using documented multipliers, a copy-paste cache_control snippet that reads usage fields, and a failure-mode list for cache misses.
verified: 2026-12-02
---

Nếu bạn xây dựng ứng dụng với API AI, hoặc dùng các công cụ xây trên đó, có thể bạn đã nhận ra phần lớn yêu cầu đều lặp lại cùng một khối văn bản lớn: chỉ dẫn dài, hướng dẫn phong cách, tóm tắt mã nguồn, tài liệu tham khảo. Bạn phải trả tiền để xử lý đi xử lại đúng đoạn văn bản giống hệt đó. **Prompt caching** là tính năng một số nhà cung cấp đưa ra để phần lặp lại được tái sử dụng thay vì tính toán lại, nhờ đó có thể giảm cả chi phí lẫn thời gian chờ.

Bài viết này giải thích ý tưởng mà không đòi hỏi bạn là lập trình viên, rồi chỉ ra điều gì thay đổi nếu bạn là lập trình viên.

## Vấn đề mà caching giải quyết

Mô hình ngôn ngữ đọc toàn bộ đầu vào mỗi lần bạn gửi yêu cầu. Hình dung (ví dụ minh họa, không phải số đo thực) một bot hỗ trợ khách hàng có phần chỉ dẫn dài 6.000 token, theo sau là một câu hỏi của khách dài 50 token. Nếu không có caching, mỗi trong số một nghìn câu hỏi mỗi ngày khiến mô hình xử lý khoảng 6.050 token, và 99 phần trăm trong đó giống hệt nhau mọi lần.

Sự lặp lại này tốn tiền, vì đầu vào được tính theo [token](@guide:tokens), và tốn thời gian, vì xử lý đầu vào dài lâu hơn đầu vào ngắn.

## Prompt caching thực sự làm gì

Khi nhà cung cấp xử lý prompt của bạn, họ tạo ra một biểu diễn nội bộ của văn bản đó. Với caching, nhà cung cấp có thể **lưu trạng thái đã xử lý của phần đầu prompt** trong một khoảng thời gian ngắn. Nếu yêu cầu tiếp theo bắt đầu bằng đúng cùng đoạn văn bản, nhà cung cấp nạp trạng thái đã lưu thay vì tính lại, và chỉ xử lý phần mới.

Những điểm chính:

- Phần khớp phải nằm ở **đầu** prompt và phải **giống hệt**, từng ký tự một. Đây gọi là khớp tiền tố (prefix match).
- Trạng thái lưu chỉ là tạm thời. Nhà cung cấp giữ nó trong thời gian giới hạn, thường là vài phút, và gia hạn mỗi khi nó được dùng lại. Thời lượng cụ thể khác nhau và đôi khi có thể cấu hình, nên hãy đọc tài liệu.
- Câu trả lời bạn nhận được cùng loại với khi không dùng caching. Caching là tối ưu cách xử lý đầu vào, không thay đổi hành vi của mô hình.

## Cách tính giá thường thấy

Chi tiết giá thay đổi, nên hãy coi đây là một khuôn mẫu và xác nhận con số trên trang giá của nhà cung cấp.

- [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching): ghi cache 5 phút tính 1,25 lần giá đầu vào gốc, ghi cache 1 giờ tính 2 lần, đọc từ cache thường tính 0,1 lần (một số mô hình mới có hệ số thấp hơn). Thời gian sống mặc định 5 phút và được làm mới mỗi lần trúng.
- [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching): caching bật mặc định trên các mô hình được hỗ trợ; tài liệu hiện nêu ngưỡng 1.024 token cho các mô hình mới nhất và mức giảm giá đầu vào đã cache lên tới 95% tùy mô hình. Số token trúng cache nằm ở `usage.input_tokens_details.cached_tokens`.
- [Google Gemini](https://aistudio.google.com/docs/caching): có caching ngầm bật mặc định (từ Gemini 2.5) và caching tường minh tạo qua API; ngưỡng tối thiểu và mức giảm giá khác nhau theo đời mô hình.

Vì việc ghi có thể tốn thêm một chút, caching chỉ có lợi khi cùng một tiền tố được dùng lại vài lần trong thời gian sống của cache. Với prompt chỉ gửi một lần, nó không giúp gì.

## Khi nào caching đáng dùng

Những ứng viên tốt:

1. **System prompt dài** dùng chung cho mọi người dùng, như chính sách, hướng dẫn giọng điệu và mô tả công cụ.
2. **Tài liệu tham khảo** mà nhiều câu hỏi cùng dựa vào: một cuốn sổ tay, một hợp đồng, một bài nghiên cứu.
3. **Ví dụ few-shot**, tức các cặp đầu vào và đầu ra mẫu bạn đưa vào để dạy một định dạng.
4. **Hội thoại nhiều lượt và agent**, nơi phần đầu cuộc trò chuyện được lặp lại ở mỗi lượt.
5. **Kho mã hoặc cơ sở kiến thức lớn** được đưa làm ngữ cảnh cho trợ lý lập trình.

Ứng viên kém: prompt ngắn, prompt thay đổi hoàn toàn ở mỗi yêu cầu và các công việc làm một lần.

## Cách cấu trúc prompt để dùng caching

Vì chỉ **tiền tố** giống hệt mới tái sử dụng được, thứ tự rất quan trọng.

**Đặt nội dung ổn định lên đầu, nội dung thay đổi xuống cuối.**

```
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại của người dùng
```

Những lỗi thường gặp làm hỏng cache:

- Đặt dấu thời gian, tên người dùng hoặc ID ngẫu nhiên ở đầu prompt.
- Đổi thứ tự ví dụ hoặc công cụ giữa các yêu cầu.
- Sửa nhỏ phần chỉ dẫn, làm tiền tố thay đổi và tạo ra một mục cache mới.
- Chèn một thành phần thay đổi vào giữa rồi mong phần văn bản sau nó được tái sử dụng. Mọi thứ sau chỗ khác biệt đầu tiên đều bị tính lại.

## Độ dài tối thiểu và các giới hạn khác

Nhà cung cấp thường yêu cầu prompt đạt một độ dài tối thiểu thì caching mới áp dụng, và mức này khác nhau theo nhà cung cấp và mô hình. Với Anthropic, tài liệu hiện nêu ngưỡng từ 512 đến 4.096 token tùy mô hình; prompt ngắn hơn được xử lý bình thường và không báo lỗi. Prompt quá ngắn đơn giản là không được cache. Họ cũng giới hạn số điểm cache bạn có thể đánh dấu và thời gian sống của mỗi mục. Hãy luôn xem tài liệu hiện hành của mô hình bạn dùng, vì các chi tiết này được cập nhật thường xuyên.

## Caching trong những công cụ bạn đã dùng

Bạn không nhất thiết phải gọi API mới hưởng lợi. Nhiều trợ lý lập trình và công cụ dựa trên chat dùng caching ngầm để những cuộc trò chuyện dài và ngữ cảnh dự án lớn vẫn có chi phí hợp lý và phản hồi nhanh. Dù vậy, thói quen của bạn vẫn quan trọng: giữ phần mô tả dự án ổn định ở đầu ngữ cảnh và tránh sửa nó không cần thiết sẽ giúp các hệ thống đó tái sử dụng những gì đã xử lý. Nếu bạn dùng một trợ lý như Claude Code, [hướng dẫn cho người mới](@guide:claude-code) của chúng tôi giải thích cách tệp dự án và phiên làm việc gắn với điều này.

## Caching so với các cách tiết kiệm khác

| Kỹ thuật | Tiết kiệm gì | Đánh đổi |
| --- | --- | --- |
| Prompt caching | Chi phí và thời gian cho đầu vào lặp lại | Cần tiền tố ổn định, lưu trữ tạm thời |
| Prompt ngắn hơn | Mọi loại token | Mô hình có ít chi tiết hơn |
| Mô hình nhỏ hơn | Giá trên mỗi token | Có thể giảm chất lượng ở tác vụ khó |
| [RAG](@guide:rag) | Không phải gửi cả tài liệu | Cần thiết lập truy xuất |
| Tóm tắt lịch sử | Token trong chat dài | Mất một ít chi tiết |

Các cách này kết hợp tốt với nhau. Một thiết kế phổ biến là system prompt được cache, truy xuất cho các tài liệu liên quan và một bản tóm tắt ngắn của các lượt trước.

## Cách kiểm tra caching có hoạt động

Nếu dùng API, hãy đọc thông tin sử dụng trả về cùng mỗi phản hồi. Nhà cung cấp báo cáo số token đầu vào đã được ghi vào cache, đọc từ cache và xử lý bình thường (với Anthropic là `cache_creation_input_tokens`, `cache_read_input_tokens` và `input_tokens`). Nếu số "đọc" cứ bằng không trong khi bạn mong có lượt trúng cache, nhiều khả năng tiền tố đang thay đổi giữa các yêu cầu, hoặc prompt ngắn hơn mức tối thiểu.

## Đi sâu hơn

### Điểm hòa vốn (tính với giả định rõ ràng)

Đặt giá đầu vào gốc là 1 đơn vị mỗi token và dùng hệ số 5 phút của Anthropic: ghi 1,25, đọc 0,1. Với tiền tố N token dùng lại k lần trong thời gian sống: có cache tốn N × (1,25 + 0,1 × (k − 1)), không cache tốn N × k. Với k = 1 là 1,25N so với N (lỗ). Với k = 2 là 1,35N so với 2N (tiết kiệm 32,5%). Với k = 10 là 2,15N so với 10N. Bot minh họa ở đầu bài (6.000 token, 1.000 yêu cầu), giả sử cache không hết hạn giữa chừng: 7.500 + 999 × 600 = 606.900 đơn vị so với 6.000.000, tức khoảng 10%. Thực tế mỗi lần hết hạn bạn trả lại phí ghi, nên hãy đo bằng số liệu `usage`.

### Mẫu mã (Anthropic, Python)

```python
# pip install anthropic ; đặt biến môi trường ANTHROPIC_API_KEY
import anthropic
client = anthropic.Anthropic()

LONG_STATIC_TEXT = "..."  # chỉ dẫn + tài liệu cố định, vượt ngưỡng tối thiểu

resp = client.messages.create(
    model="MODEL_ID",          # thay bằng mô hình bạn dùng
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STATIC_TEXT,
        "cache_control": {"type": "ephemeral"},  # điểm đánh dấu cache
    }],
    messages=[{"role": "user", "content": "Câu hỏi của khách"}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Lần gọi đầu bạn kỳ vọng thấy `cache_creation_input_tokens` lớn hơn 0; lần gọi lại trong vòng 5 phút nên thấy `cache_read_input_tokens` lớn hơn 0. Nếu cả hai bằng 0, prompt chưa được cache (thường vì ngắn hơn ngưỡng). Tên tham số có thể đổi, hãy kiểm tra tài liệu hiện hành.

### Lỗi thường gặp

- Dấu thời gian hoặc ID ngẫu nhiên đặt trước phần cố định.
- Danh sách công cụ hoặc ví dụ đổi thứ tự giữa các lần gọi.
- Lưu lượng thưa: cứ hơn 5 phút mới có một yêu cầu thì lần nào cũng trả phí ghi.
- Quên rằng caching không giảm số token tính vào [cửa sổ ngữ cảnh](@guide:context).

### Khi lời khuyên này KHÔNG áp dụng

Nếu prompt ngắn, chỉ gửi một lần, hoặc mỗi yêu cầu khác hẳn nhau, caching không có lợi, thậm chí lỗ do phí ghi. Với nhà cung cấp tự động cache (như OpenAI), bạn thường chỉ cần sắp xếp phần cố định lên đầu. Cách đếm [token](@guide:tokens) giúp bạn biết có vượt ngưỡng hay không.

## Điểm cần nhớ

- Prompt caching tái sử dụng dạng đã xử lý của một tiền tố prompt giống hệt.
- Nó giảm chi phí và độ trễ cho nội dung lặp lại, không phải cho prompt dùng một lần.
- Đặt nội dung ổn định lên đầu và nội dung biến đổi xuống cuối.
- Đừng dựa vào giá hay giới hạn thời gian chính xác trong một bài viết. Hãy xem tài liệu hiện hành của nhà cung cấp.
- Dùng báo cáo sử dụng để xác nhận cache thực sự được trúng.

Hãy tải checklist miễn phí bên dưới để rà soát prompt của bạn trước khi đưa vào sử dụng.

## Nguồn (đã kiểm tra 2026-12-02)

- Anthropic: [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- OpenAI: [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- Google: [Context caching (Gemini API)](https://aistudio.google.com/docs/caching)
- OpenAI: [Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering) (đặt nội dung dùng lại lên đầu để tận dụng cache)

## Câu hỏi thường gặp

### Prompt caching có làm thay đổi câu trả lời tôi nhận được không?

Không. Nó thay đổi cách đầu vào được xử lý và tính phí, không thay đổi điều mô hình được hỏi. Chất lượng đầu ra không được cho là bị ảnh hưởng.

### Prompt được cache tồn tại bao lâu?

Tùy nhà cung cấp và cấu hình. Nhiều cache tồn tại vài phút và được gia hạn mỗi khi dùng, và một số nhà cung cấp có tùy chọn lâu hơn. Hãy xem tài liệu để biết con số chính xác.

### Tôi có cần là lập trình viên mới dùng được không?

Muốn kiểm soát trực tiếp thì cần quyền truy cập API. Người không phải lập trình viên vẫn hưởng lợi gián tiếp vì nhiều sản phẩm AI dùng caching ở bên trong.

### Caching có phải là việc mô hình nhớ tôi không?

Không. Caching là một tối ưu hiệu năng tạm thời trên văn bản giống hệt. Nó không phải trí nhớ về bạn hay các cuộc chat trước của bạn.

### Điều gì làm mất cache?

Bất kỳ thay đổi nào ở tiền tố: lời văn khác đi, nội dung bị đổi thứ tự, dấu thời gian mới, hoặc mô hình và danh sách công cụ khác. Hãy giữ phần đầu prompt ổn định.
