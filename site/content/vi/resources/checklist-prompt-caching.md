---
id: caching
title: Thí nghiệm prompt caching: tính chi phí và tự kiểm chứng
description: Prompt caching có đáng không? Phép tính cho prompt 8.000 token: 10 yêu cầu tốn 19.200 đơn vị thay vì 82.000, nhưng yêu cầu thưa quá lại tốn thêm 24%.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | chi phí | thí nghiệm | điểm hòa vốn | api llm | tiền tố
value: Phép tính chi phí có giả định rõ ràng và giá để ở dạng ký hiệu, điểm hòa vốn, trường hợp caching bị lỗ, và bài thử ba lần gọi để tự kiểm chứng việc trúng cache.
image: /img/resources/checklist-prompt-caching.svg
image_alt: Biểu đồ cột chi phí tương đối của 10 yêu cầu: 82.000 đơn vị khi không cache, 19.200 khi cache trong vòng năm phút, 102.000 khi các yêu cầu cách nhau quá xa.
---

Caching không phải tiền từ trên trời rơi xuống. Với các hệ số Anthropic công bố, mười yêu cầu dùng chung một tiền tố 8.000 token chỉ tốn khoảng **19.200 đơn vị thay vì 82.000** nếu chúng đến trong thời gian sống của cache. Cũng mười yêu cầu đó nhưng cách nhau hơn năm phút thì tốn **102.000**, nhiều hơn 24% so với hoàn toàn không dùng cache. Trang này trình bày phép tính, rồi đưa ra ba lần chạy thử để bạn tự kiểm chứng với prompt của mình.

![Chi phí tương đối của mười yêu cầu có và không có caching|82.000 khi không cache, 19.200 khi cache trong cửa sổ, 102.000 khi các yêu cầu cách nhau quá xa](/img/resources/checklist-prompt-caching.svg)

## Câu hỏi và giả thuyết

**Câu hỏi:** Với prompt có phần tiền tố dài và ổn định, nhịp gửi yêu cầu nào khiến hóa đơn giảm, và nhịp nào khiến nó tăng?

**Giả thuyết:** Caching có lợi khi có ít nhất hai yêu cầu dùng lại cùng một tiền tố trước khi cache hết hạn, và bị lỗ khi yêu cầu nào cũng trả phí ghi cao hơn mà không lần nào trúng cache.

Chúng tôi không gọi API để thử. Các con số dưới đây là phép tính dựa trên các hệ số đã công bố. Phần thứ ba cung cấp các lần chạy để bạn tự đo.

## Giả định (nêu rõ, đổi được)

Theo [tài liệu prompt caching của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), như chúng tôi đọc ngày 2026-12-02:

- Ghi cache mặc định 5 phút tốn **1,25 lần** giá đầu vào cơ bản. Lựa chọn 1 giờ tốn **2 lần**.
- Đọc từ cache tốn **0,1 lần** giá đầu vào cơ bản với phần lớn mô hình. Một số mô hình có hệ số đọc thấp hơn (0,05 hoặc 0,025), nên hãy kiểm tra mô hình của bạn.
- Thời gian sống mặc định là 5 phút, và được làm mới miễn phí mỗi khi nội dung đã cache được dùng lại.
- Prompt ngắn hơn độ dài tối thiểu sẽ không được cache, và cũng không có thông báo lỗi nào. Mức tối thiểu tùy mô hình (trang tài liệu liệt kê 512, 1.024, 2.048 và 4.096 token cho các mô hình khác nhau).

Kịch bản của chúng tôi (minh họa, không phải benchmark):

- Tiền tố ổn định: T = 8.000 token (chỉ dẫn, văn bản tham khảo, ví dụ).
- Phần mới mỗi yêu cầu: 200 token (câu hỏi của người dùng).
- Bỏ qua token đầu ra, vì caching không làm đổi chúng.
- Chi phí được đo bằng **đơn vị token** theo giá đầu vào cơ bản. Nhân với giá mỗi token của bạn để ra số tiền. Chúng tôi cố ý để giá ở dạng ký hiệu: hãy lấy giá từ trang giá hiện hành của nhà cung cấp.

## Thí nghiệm 1: không cache so với cache trong cửa sổ

Mười yêu cầu, tất cả trong vòng 5 phút.

| Trường hợp | Phép tính | Đơn vị token |
| --- | --- | --- |
| Không cache | 10 x (8.000 + 200) | 82.000 |
| Cache, đọc 0,1 | ghi 8.000 x 1,25 + 200, rồi 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Cache, đọc 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Mức tiết kiệm: 19.200 / 82.000 = 23,4% chi phí gốc, tức **rẻ hơn 76,6%**. Với hệ số đọc 0,05, rẻ hơn 81%.

**Điểm hòa vốn.** Chi phí phần tiền tố khi có cache sau N yêu cầu là `T x (1,25 + 0,1 x (N - 1))`; khi không cache là `T x N`. Giải bất phương trình `1,25 + 0,1 (N - 1) < N` được N > 1,22. Vậy **ngay từ yêu cầu thứ hai đã có lãi**, miễn là nó trúng cache.

## Thí nghiệm 2: khi caching bị lỗ

Nếu các yêu cầu cách nhau hơn 5 phút, yêu cầu nào cũng gặp cache đã hết hạn và phải trả phí ghi thêm lần nữa.

| Trường hợp | Phép tính | Đơn vị token |
| --- | --- | --- |
| Không cache | 10 x 8.200 | 82.000 |
| Có cache, mọi yêu cầu đều trượt | 10 x (8.000 x 1,25 + 200) | 102.000 |
| Cache 1 giờ, khoảng cách dưới 1 giờ | 8.000 x 2 + 200, rồi 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Yêu cầu thưa thớt với cache mặc định: **đắt hơn 24,4%** so với không cache. Lựa chọn 1 giờ có phí ghi cao hơn nhưng sẽ có lợi nếu khoảng cách giữa các yêu cầu từ 5 đến 60 phút. Hãy tính khoảng cách thực tế từ nhật ký trước khi chọn.

**Tổng một ngày.** Năm đợt mỗi ngày, mỗi đợt mười yêu cầu: không cache tốn 5 x 82.000 = 410.000 đơn vị; có cache tốn 5 x 19.200 = 96.000 đơn vị. Vẫn là mức 76,6% đó, nhân với giá của bạn.

## Thí nghiệm 3: tự chạy trong ba lần gọi

Đoạn mã mẫu dưới đây dùng Messages API của Anthropic. Chúng tôi chưa chạy chính xác đoạn mã này; hãy đối chiếu tên các trường với tài liệu. Dùng tiền tố dài hơn mức tối thiểu của mô hình bạn chọn.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # tiền tố ổn định của bạn

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="MÔ-HÌNH-CỦA-BẠN", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Câu hỏi một?")   # kỳ vọng: ghi > 0, đọc = 0
ask("Câu hỏi hai?")   # kỳ vọng: ghi = 0, đọc > 0
```

Ba con số lần lượt là token ghi cache, token đọc cache và token đầu vào thường. Theo tài liệu, tổng đầu vào bằng tổng của ba số này. Nếu số ghi và số đọc đều bằng 0, prompt đã không được cache.

Bảng kết quả bạn có thể kỳ vọng (điền số của bạn vào):

| Lần chạy | Ghi | Đọc | Đầu vào thường |
| --- | --- | --- | --- |
| 1: lần gọi đầu | khoảng T | 0 | khoảng 200 |
| 2: lần gọi thứ hai, cùng tiền tố | 0 | khoảng T | khoảng 200 |
| 3: lần gọi thứ hai, thêm một dấu thời gian ở đầu | khoảng T | 0 | khoảng 200 |

Lần 3 cho thấy lỗi kinh điển: bất kỳ thay đổi nào trong tiền tố cũng buộc tính lại toàn bộ phần nằm sau chỗ khác biệt đầu tiên.

## Quy tắc cấu trúc và lý do

Caching tái sử dụng **tiền tố** của prompt, nên thứ tự rất quan trọng.

```text
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại   <- chỉ phần này là mới
```

- **Nội dung ổn định đứng trước.** Vì sao: cache so khớp từ đầu prompt. Kiểm tra: số token đọc cache bằng kích thước phần ổn định.
- **Nội dung thay đổi đứng sau cùng.** Vì sao: câu hỏi của người dùng mỗi lần một khác, nên phải nằm sau phần được cache.
- **Không có dấu thời gian, tên người dùng hay ID ngẫu nhiên ở gần đầu.** Vì sao: chỉ cần một ký tự ở đầu thay đổi là không khớp nữa. Kiểm tra: so sánh 500 ký tự đầu của hai yêu cầu.
- **Công cụ, ví dụ và tài liệu luôn theo cùng thứ tự.** Vì sao: đảo thứ tự cũng là một thay đổi.
- **Tránh sửa lặt vặt câu chữ trong phần ổn định.** Vì sao: mỗi lần sửa buộc phải ghi cache lại với giá cao hơn.

## Lỗi thường gặp

- Bật caching cho những prompt chỉ dùng một lần.
- Chỉ nhìn tổng token đầu vào mà không xem riêng số ghi và số đọc.
- Tưởng đã trúng cache trong khi prompt ngắn hơn mức tối thiểu.
- Đặt ngày hiện tại vào system prompt.
- So sánh các nhà cung cấp theo mức giảm giá quảng cáo mà không xét phí ghi và thời gian sống.

## Đi sâu hơn

**Nhà cung cấp khác.** [Hướng dẫn prompt caching của OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) cho biết caching được bật mặc định cho các mô hình hỗ trợ, và phần đầu vào được cache được giảm giá theo mức tùy mô hình. [Tài liệu caching của Gemini](https://aistudio.google.com/docs/caching) mô tả caching ngầm định và caching tường minh do bạn tự quản lý. Cách tính điểm hòa vốn vẫn vậy; chỉ có con số là khác.

**Độ trễ.** Với tiền tố dài, caching còn có thể rút ngắn thời gian đến token đầu tiên. Hãy đo thay vì đoán.

**Gửi song song hàng loạt.** Nếu bạn gửi nhiều yêu cầu giống hệt nhau vào cùng một thời điểm, yêu cầu đầu tiên có thể vẫn đang ghi cache khi các yêu cầu khác bắt đầu chạy. Chúng tôi chưa thử trường hợp này; hãy đo bằng bài thử ba lần gọi trước khi trông cậy vào nó.

**Khi nào lời khuyên này không áp dụng.** Prompt ngắn, tác vụ chỉ chạy một lần và prompt thay đổi ở phần đầu thì không được lợi gì. Ngoài ra, caching chỉ thay đổi cách tính tiền và tốc độ, không thay đổi câu trả lời.

## Câu hỏi thường gặp

### Caching có làm đổi câu trả lời của mô hình không?

Không. Nó chỉ thay đổi cách phần đầu vào lặp lại được xử lý và tính phí.

### Làm sao biết nó có hiệu quả?

Đọc các trường usage: từ yêu cầu thứ hai trở đi, số token đọc cache phải lớn hơn 0. Nếu số đọc vẫn bằng 0, hãy so hai prompt liên tiếp và tìm chỗ khác biệt đầu tiên.

### Nếu các yêu cầu cách nhau vài phút thì sao?

Hãy so cache 5 phút mặc định với lựa chọn 1 giờ, dùng khoảng cách thực tế giữa các yêu cầu của bạn, như trong Thí nghiệm 2.

### Tiền tố của tôi có quá ngắn không?

Mỗi mô hình có độ dài tối thiểu để cache. Dưới mức đó, không có gì được cache và cũng không báo lỗi.

### Có dùng các con số này cho nhà cung cấp khác được không?

Không. Hệ số, mức tối thiểu và thời gian sống đều khác nhau. Hãy tính lại bảng theo bảng giá hiện hành của họ.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Giá, độ dài tối thiểu và thời gian sống thay đổi, nên hãy kiểm tra lại trước khi dựa vào bất kỳ con số nào ở đây.

## Xem thêm

- [Prompt caching là gì](@guide:caching)
- [Token là gì](@guide:tokens)
- [Cửa sổ ngữ cảnh là gì](@guide:context)
- [System prompt là gì](@guide:system-prompts)
- [Vì sao AI quên: xử lý sự cố ngữ cảnh](@res:context)

## Checklist để in {#print}

### Caching có phù hợp với prompt này không?

- [ ] Cùng một đoạn văn bản dài (chỉ dẫn, tài liệu, ví dụ) được gửi nhiều lần.
- [ ] Yêu cầu đến đủ thường xuyên để tái sử dụng cache trước khi nó hết hạn.
- [ ] Prompt dài hơn độ dài tối thiểu có thể cache của nhà cung cấp.

Nếu cả ba điều đều đúng, caching nhiều khả năng sẽ có ích.

### Cấu trúc

- [ ] Nội dung ổn định đứng trước: chỉ dẫn, tài liệu tham khảo, ví dụ.
- [ ] Nội dung thay đổi đứng sau cùng: câu hỏi hiện tại của người dùng.
- [ ] Không có dấu thời gian, tên người dùng hay ID ngẫu nhiên ở gần đầu.
- [ ] Công cụ, ví dụ và tài liệu luôn theo cùng một thứ tự.
- [ ] Tôi tránh sửa nhỏ lời văn trong phần ổn định.

### Kiểm tra

- [ ] Tôi đã đọc báo cáo sử dụng: token ghi cache, đọc cache và đầu vào xử lý bình thường.
- [ ] Số token đọc cache lớn hơn 0 từ yêu cầu thứ hai trở đi.
- [ ] Nếu số đọc bằng 0, tôi so sánh hai prompt liên tiếp để tìm chỗ khác biệt đầu tiên.

### Lưu ý

- [ ] Tôi đã xem tài liệu hiện hành của nhà cung cấp về giá, độ dài tối thiểu và thời gian sống.
- [ ] Tôi nhớ rằng caching không làm thay đổi câu trả lời, chỉ thay đổi cách đầu vào lặp lại được xử lý và tính phí.
