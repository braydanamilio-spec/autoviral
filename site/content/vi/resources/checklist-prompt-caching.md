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

Caching không phải tiền cho không. Với các hệ số Anthropic công bố, mười yêu cầu dùng chung tiền tố 8.000 token tốn khoảng **19.200 đơn vị thay vì 82.000** nếu chúng đến trong thời gian sống của cache. Cũng mười yêu cầu đó nhưng cách nhau hơn năm phút thì tốn **102.000**, nhiều hơn 24 phần trăm so với không cache. Trang này trình bày phép tính, rồi ba lần chạy thử để bạn kiểm chứng trên prompt của chính mình.

![Chi phí tương đối của mười yêu cầu có và không có caching|82.000 khi không cache, 19.200 khi cache trong cửa sổ, 102.000 khi các yêu cầu cách nhau quá xa](/img/resources/checklist-prompt-caching.svg)

## Câu hỏi và giả thuyết

**Câu hỏi.** Với prompt có tiền tố ổn định dài, kiểu lưu lượng nào làm hóa đơn giảm, và kiểu nào làm nó tăng?

**Giả thuyết.** Caching có lợi khi có ít nhất hai yêu cầu dùng lại cùng tiền tố trước khi cache hết hạn, và bị lỗ khi mỗi yêu cầu đều trả phí ghi cao hơn mà không bao giờ trúng.

Chúng tôi không gọi API để thử. Các con số dưới đây là phép tính từ các hệ số đã công bố. Phần thứ ba đưa bạn các lần chạy để tự đo.

## Giả định (nêu rõ, đổi được)

Theo [tài liệu prompt caching của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), như chúng tôi đọc ngày 2026-12-02:

- Ghi cache mặc định 5 phút tốn **1,25 lần** giá đầu vào cơ bản. Lựa chọn 1 giờ tốn **2 lần**.
- Đọc từ cache tốn **0,1 lần** giá đầu vào cơ bản với phần lớn mô hình. Một số mô hình có hệ số đọc thấp hơn (0,05 hoặc 0,025), nên hãy kiểm tra mô hình của bạn.
- Thời gian sống mặc định là 5 phút, được làm mới miễn phí mỗi khi nội dung đã cache được dùng.
- Prompt ngắn hơn độ dài tối thiểu sẽ không được cache và không báo lỗi. Mức tối thiểu tùy mô hình (trang tài liệu liệt kê 512, 1.024, 2.048 và 4.096 token cho các mô hình khác nhau).

Kịch bản của chúng tôi (minh họa, không phải benchmark):

- Tiền tố ổn định: T = 8.000 token (chỉ dẫn, văn bản tham khảo, ví dụ).
- Phần mới mỗi yêu cầu: 200 token (câu hỏi của người dùng).
- Bỏ qua token đầu ra, vì caching không làm đổi chúng.
- Chi phí đo bằng **đơn vị token** theo giá đầu vào cơ bản. Nhân với giá mỗi token của bạn để ra tiền. Giá cố ý để ở dạng ký hiệu: hãy lấy từ trang giá hiện hành của nhà cung cấp.

## Thí nghiệm 1: không cache so với cache trong cửa sổ

Mười yêu cầu, tất cả trong vòng 5 phút.

| Trường hợp | Phép tính | Đơn vị token |
| --- | --- | --- |
| Không cache | 10 x (8.000 + 200) | 82.000 |
| Cache, đọc 0,1 | ghi 8.000 x 1,25 + 200, rồi 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Cache, đọc 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Tiết kiệm: 19.200 / 82.000 = 23,4 phần trăm chi phí gốc, tức **rẻ hơn 76,6 phần trăm**. Với hệ số đọc 0,05, rẻ hơn 81 phần trăm.

**Điểm hòa vốn.** Chi phí tiền tố có cache sau N yêu cầu là `T x (1,25 + 0,1 x (N - 1))`; không cache là `T x N`. Giải `1,25 + 0,1 (N - 1) < N` ra N > 1,22. Vậy **yêu cầu thứ hai đã có lãi**, miễn là nó trúng cache.

## Thí nghiệm 2: khi caching bị lỗ

Nếu các yêu cầu cách nhau hơn 5 phút, mỗi yêu cầu gặp cache đã hết hạn và phải trả phí ghi lần nữa.

| Trường hợp | Phép tính | Đơn vị token |
| --- | --- | --- |
| Không cache | 10 x 8.200 | 82.000 |
| Có cache, mọi yêu cầu đều trượt | 10 x (8.000 x 1,25 + 200) | 102.000 |
| Cache 1 giờ, khoảng cách dưới 1 giờ | 8.000 x 2 + 200, rồi 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Lưu lượng thưa với cache mặc định: **đắt hơn 24,4 phần trăm** so với không cache. Lựa chọn 1 giờ có phí ghi lớn hơn nhưng có lợi nếu khoảng cách giữa các yêu cầu từ 5 đến 60 phút. Hãy tính khoảng cách thực từ log trước khi chọn.

**Tổng một ngày.** Năm đợt, mỗi đợt mười yêu cầu: không cache 5 x 82.000 = 410.000 đơn vị; có cache 5 x 19.200 = 96.000 đơn vị. Vẫn là 76,6 phần trăm, nhân với giá của bạn.

## Thí nghiệm 3: tự chạy trong ba lần gọi

Đoạn mẫu dùng Messages API của Anthropic. Chúng tôi chưa chạy đúng đoạn code này tại đây; hãy đối chiếu tên trường với tài liệu. Dùng tiền tố dài hơn mức tối thiểu của mô hình.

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

Ba con số là token ghi cache, đọc cache và đầu vào thường. Theo tài liệu, tổng đầu vào là tổng của ba số này. Nếu ghi và đọc đều bằng 0, prompt đã không được cache.

Hình dạng kỳ vọng của bảng kết quả (điền bằng số của bạn):

| Lần chạy | Ghi | Đọc | Đầu vào thường |
| --- | --- | --- | --- |
| 1: lần gọi đầu | khoảng T | 0 | khoảng 200 |
| 2: lần gọi thứ hai, cùng tiền tố | 0 | khoảng T | khoảng 200 |
| 3: lần gọi thứ hai, thêm một dấu thời gian ở đầu | khoảng T | 0 | khoảng 200 |

Lần 3 cho thấy lỗi kinh điển: mọi thay đổi trong tiền tố làm tính lại toàn bộ phần sau chỗ khác biệt đầu tiên.

## Quy tắc cấu trúc và lý do

Caching tái sử dụng **tiền tố** của prompt, nên thứ tự rất quan trọng.

```text
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại   <- chỉ phần này là mới
```

- **Nội dung ổn định đứng trước.** Vì sao: cache khớp từ đầu. Kiểm tra: số đọc cache bằng kích thước phần ổn định.
- **Nội dung thay đổi đứng sau cùng.** Vì sao: câu hỏi mỗi lần một khác nên phải nằm sau phần được cache.
- **Không có dấu thời gian, tên người dùng hay ID ngẫu nhiên ở gần đầu.** Vì sao: đổi một ký tự sớm là hỏng khớp. Kiểm tra: so 500 ký tự đầu của hai yêu cầu.
- **Công cụ, ví dụ và tài liệu luôn theo cùng thứ tự.** Vì sao: đổi thứ tự cũng là một thay đổi.
- **Tránh sửa nhỏ lời văn trong phần ổn định.** Vì sao: mỗi lần sửa buộc ghi lại với giá cao hơn.

## Lỗi thường gặp

- Bật caching cho prompt chỉ dùng một lần.
- Chỉ nhìn tổng token đầu vào, không xem riêng ghi và đọc.
- Cho rằng đã trúng cache trong khi prompt ngắn hơn mức tối thiểu.
- Đặt ngày hiện tại vào chỉ dẫn hệ thống.
- So sánh nhà cung cấp theo mức giảm giá nổi bật mà không xét phí ghi và thời gian sống.

## Đào sâu cho người có kinh nghiệm

**Nhà cung cấp khác.** [Hướng dẫn prompt caching của OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) mô tả caching được bật mặc định cho các mô hình hỗ trợ, với đầu vào được cache giảm giá theo mức tùy mô hình. [Tài liệu caching của Gemini](https://aistudio.google.com/docs/caching) mô tả caching ngầm định và caching tường minh do bạn tự quản lý. Cách tính hòa vốn giống nhau; con số thì khác.

**Độ trễ.** Caching cũng có thể giảm thời gian đến token đầu tiên với tiền tố dài. Hãy đo thay vì giả định.

**Đợt song song.** Nếu bạn bắn nhiều yêu cầu giống hệt nhau cùng một lúc, yêu cầu đầu có thể vẫn đang ghi cache khi các yêu cầu khác bắt đầu. Chúng tôi chưa thử điều này; hãy đo bằng bài thử ba lần gọi trước khi dựa vào nó.

**Khi lời khuyên của chúng tôi không áp dụng.** Prompt ngắn, tác vụ dùng một lần và prompt thay đổi ở phần đầu thì không được gì. Và caching đổi cách tính tiền và tốc độ, không đổi câu trả lời.

## Câu hỏi thường gặp

### Caching có làm đổi câu trả lời của mô hình không?

Không. Nó chỉ đổi cách đầu vào lặp lại được xử lý và tính phí.

### Làm sao biết nó có hiệu quả?

Đọc các trường usage: số đọc cache lớn hơn 0 từ yêu cầu thứ hai trở đi. Nếu số đọc vẫn bằng 0, hãy so hai prompt liên tiếp và tìm chỗ khác biệt đầu tiên.

### Nếu các yêu cầu cách nhau vài phút thì sao?

So cache 5 phút mặc định với lựa chọn 1 giờ bằng khoảng cách thực của bạn, như Thí nghiệm 2.

### Tiền tố của tôi có quá ngắn không?

Mỗi mô hình có độ dài tối thiểu để cache. Dưới mức đó, không có gì được cache và cũng không báo lỗi.

### Có dùng các con số này cho nhà cung cấp khác được không?

Không. Hệ số, mức tối thiểu và thời gian sống khác nhau. Hãy tính lại bảng bằng bảng giá hiện hành của họ.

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
- [ ] Số lần đọc cache lớn hơn không từ yêu cầu thứ hai trở đi.
- [ ] Nếu số đọc bằng không, tôi so sánh hai prompt liên tiếp để tìm chỗ khác biệt đầu tiên.

### Lưu ý

- [ ] Tôi đã xem tài liệu hiện hành của nhà cung cấp về giá, độ dài tối thiểu và thời gian sống.
- [ ] Tôi nhớ rằng caching không làm thay đổi câu trả lời, chỉ thay đổi cách đầu vào lặp lại được xử lý và tính phí.
