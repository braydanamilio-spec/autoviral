---
id: prompts
title: Mẫu prompt và phân tích prompt: từ yếu đến mạnh
description: Mổ xẻ một prompt yếu, viết lại bằng mẫu sáu dòng và bảy thói quen, rồi học cách chẩn đoán câu trả lời AI yếu bằng bảng triệu chứng và cách sửa.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompt | mẫu prompt | prompt engineering | viết với AI | xử lý lỗi
value: Một ví dụ trước và sau có thật cho thấy thay đổi nào sửa triệu chứng nào, kèm mẫu sáu dòng dùng lại được.
image: /img/resources/mau-prompt-cheat-sheet.svg
image_alt: So sánh song song một prompt một dòng yếu và bản cải thiện, kèm bốn thay đổi quan trọng nhất.
---

Phần lớn câu trả lời AI kém là do prompt sơ sài, không phải do mô hình kém. "Viết bài giới thiệu app mới" chỉ có vài chữ, và mô hình phải tự đoán đối tượng, độ dài, giọng điệu lẫn tính năng. Trang này mổ xẻ đúng prompt đó, viết lại qua bốn bước và chỉ ra mỗi bước sửa được điều gì.

![Một prompt một dòng, sửa lại bằng bốn bước|Trước và sau. Prompt bên phải cấp dữ kiện, đối tượng, định dạng và lối thoát khi thiếu thông tin.](/img/resources/mau-prompt-cheat-sheet.svg)

## Phân tích một prompt yếu

### Trước

```
Viết bài giới thiệu app mới của chúng tôi.
```

Những gì mô hình phải đoán: ai sẽ đọc, app làm được gì, bài dài bao nhiêu, dùng giọng nào, được phép nói những gì. Khi buộc phải đoán, mô hình thường viết ra một bài dài, chung chung, kèm cả những tính năng bạn chưa từng làm. Đó là lỗi của prompt, và bạn sửa được mà không cần đổi công cụ.

### Sau

```
Vai trò: Bạn là biên tập viên mạng xã hội của một công ty phần mềm nhỏ.
Mục tiêu: Thông báo phiên bản 2 của app lập hóa đơn cho người dùng hiện có.
Ngữ cảnh: Người đọc là chủ cửa hàng nhỏ, không rành kỹ thuật.
Dữ kiện (chỉ dùng những điều này):
- Mới: gửi hóa đơn qua email chỉ với một lần bấm.
- Mới: báo cáo doanh thu tháng dạng PDF.
- Đã sửa: app bị treo khi thuế suất có số thập phân.
Nhiệm vụ: Viết một bài đăng mạng xã hội.
Định dạng: Tối đa 90 từ, ba gạch đầu dòng, giọng thân thiện,
một lời kêu gọi hành động ở cuối.
Tiêu chuẩn chất lượng: Chỉ dùng dữ kiện ở trên. Nếu thiếu điều
cần thiết, hãy ghi KHÔNG RÕ thay vì đoán.
```

Đây là ví dụ do chúng tôi tự viết cho trang này. Prompt dài khoảng 100 từ, nên tốn thêm vài trăm token so với bản một dòng. Xem [bài về token](@res:tokens) để biết cách đếm.

### Đã đổi gì và vì sao

| Thay đổi | Thể hiện ở đâu | Vì sao hiệu quả |
| --- | --- | --- |
| Cung cấp dữ kiện | khối "Dữ kiện" | Mô hình không thể biết sản phẩm của bạn. Thiếu dữ kiện, nó sẽ tự bịa ra. |
| Nêu rõ đối tượng | "chủ cửa hàng nhỏ, không rành kỹ thuật" | Từ ngữ, độ dài và mức chi tiết sẽ bám theo người đọc. |
| Định dạng và giới hạn | "90 từ, ba gạch đầu dòng" | Bạn nhận được thứ có thể kiểm tra trong vài giây. |
| Lối thoát khi thiếu dữ kiện | "ghi KHÔNG RÕ" | Mô hình có lựa chọn an toàn thay vì bịa. |

Dòng vai trò là thay đổi nhỏ nhất trong danh sách, chỉ giúp giọng văn khá lên đôi chút. Dữ kiện và lối thoát mới là phần gánh phần lớn hiệu quả.

## Mẫu, từng dòng một

```
Vai trò: Bạn là [vai trò] đang hỗ trợ [đối tượng].
Mục tiêu: [kết quả dùng để làm gì].
Ngữ cảnh: [dữ kiện, tài liệu dán vào, ràng buộc].
Nhiệm vụ: [việc cụ thể cần làm].
Định dạng: [cấu trúc, độ dài, giọng điệu].
Tiêu chuẩn chất lượng: [quy tắc cần theo; nói rõ nếu không chắc].
```

- **Vai trò:** mô tả ngắn mô hình nên đóng vai ai. Dòng này định ra vốn từ và mức độ chuyên sâu. Cách kiểm tra: đọc hai câu đầu của câu trả lời; nghe có giống giọng người đó không?
- **Mục tiêu:** kết quả dùng để làm gì. "Để thông báo" và "để thuyết phục" sẽ cho ra hai bản nháp khác nhau. Cách kiểm tra: bạn có nói được trong một câu kết quả dùng vào việc gì không?
- **Ngữ cảnh:** dữ kiện và tài liệu mà mô hình không thể tự biết. Phần này thay phỏng đoán bằng dữ liệu của bạn. Cách kiểm tra: đánh dấu từng nhận định trong câu trả lời và tìm nó trong phần ngữ cảnh.
- **Nhiệm vụ:** một việc duy nhất cần làm. Giao nhiều việc lẫn lộn thì kết quả cũng lẫn lộn. Cách kiểm tra: câu trả lời có làm đúng một việc không?
- **Định dạng:** cấu trúc, độ dài, giọng điệu. Nhờ đó kết quả dễ kiểm tra và dễ dùng lại. Cách kiểm tra: đếm số từ và số gạch đầu dòng.
- **Tiêu chuẩn chất lượng:** các quy tắc, kèm quyền được nói "không rõ". Dòng này giúp giảm dữ kiện bịa. Cách kiểm tra: cố ý bỏ đi một dữ kiện và xem câu trả lời có ghi KHÔNG RÕ không.

## Bảy thói quen

1. **Nêu mục tiêu và đối tượng.** Thiếu hai thứ này, mô hình sẽ viết cho một người đọc chung chung không rõ là ai.
2. **Thêm ngữ cảnh mà mô hình không thể biết.** Tên, con số, chính sách, nguồn bạn dán vào.
3. **Mô tả chính xác định dạng và độ dài đầu ra.** "Bảng ba cột", "150 từ".
4. **Đưa một hai ví dụ khi phong cách là quan trọng.** Một câu mẫu dạy giọng điệu nhanh hơn cả tràng tính từ.
5. **Chia việc lớn thành nhiều bước.** Dàn ý trước, rồi bản nháp, rồi biên tập. Kiểm tra từng bước trước khi sang bước sau.
6. **Định nghĩa thế nào là tốt.** Kể cả câu "nói rõ nếu không chắc".
7. **Chỉnh sửa bằng phản hồi cụ thể.** "Rút ngắn gạch đầu dòng thứ hai và bỏ chữ 'đột phá'" tốt hơn "thử lại". [Hướng dẫn prompt engineering](@guide:prompt-engineering-guide) đi sâu hơn vào phần này.

## Chẩn đoán câu trả lời yếu

| Triệu chứng | Cách sửa |
| --- | --- |
| Quá chung chung | Thêm đối tượng và một tình huống cụ thể |
| Sai định dạng | Chỉ rõ cấu trúc và độ dài |
| Quá dài | Đặt số từ hoặc số mục |
| Bịa dữ kiện | Cung cấp văn bản nguồn; cho phép trả lời "không rõ" |
| Bỏ qua một quy tắc | Đặt quy tắc đó ở cuối, viết ngắn và rõ ràng |
| Không nhất quán | Thêm một ví dụ và một checklist |

## Lỗi thường gặp

- Dán một tài liệu dài rồi hỏi một câu mơ hồ về nó.
- Nhồi năm mục tiêu vào một prompt.
- Mô tả phong cách chỉ bằng tính từ ("chuyên nghiệp nhưng vui") mà không có ví dụ.
- Hỏi những dữ kiện mà mô hình không thể biết rồi tin luôn câu trả lời.
- Thử đi thử lại cùng một prompt thay vì sửa nó.
- Coi một lần trả lời may mắn là bằng chứng. Hãy chạy prompt vài lần trước khi dựa vào nó.

## Đi sâu hơn

**Thứ tự có ý nghĩa.** Đặt văn bản nguồn dài lên trước và câu hỏi ở sau thường hiệu quả hơn làm ngược lại. [Tổng quan prompt engineering của Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) là tài liệu gốc cho các kỹ thuật như chỉ dẫn rõ ràng, ví dụ và thẻ có cấu trúc.

**Chỉ dẫn dùng lại nên nằm trong system prompt.** Nếu lần nào bạn cũng dán cùng vai trò và quy tắc, hãy chuyển chúng vào system prompt. Xem [system prompt giải thích](@guide:system-prompts). Phần văn bản ổn định cũng có thể được cache; xem [prompt caching](@guide:caching).

**Kiểm thử prompt như kiểm thử mã.** Giữ năm đầu vào thật cùng kết quả bạn mong đợi, và chạy lại sau mỗi lần sửa prompt. Một thay đổi sửa được trường hợp này có thể làm hỏng trường hợp khác, và bạn chỉ thấy điều đó khi có một bộ kiểm thử cố định.

**Khi nào lời khuyên này không áp dụng.** Câu hỏi tra cứu ngắn không cần mẫu. Với câu kiểu "lỗi này nghĩa là gì?", một câu hỏi bình thường là đủ. Quy định quá chi tiết cũng có thể khiến kết quả cứng nhắc, nên hãy bỏ những dòng không giúp ích.

## Câu hỏi thường gặp

### Lần nào cũng cần dòng vai trò không?

Không. Dòng này thường giúp giọng văn tốt hơn, nhưng dữ kiện, định dạng và lối thoát khi thiếu thông tin thường quan trọng hơn.

### Prompt nên dài bao nhiêu?

Đủ dài để mang dữ kiện và ràng buộc, và không dài hơn. Ví dụ ở trên khoảng 100 từ.

### Vì sao mô hình vẫn thêm dữ kiện tôi không đưa?

Theo mặc định, mô hình sẽ tự lấp chỗ trống. Hãy ghi "chỉ dùng dữ kiện ở trên" và cho phép trả lời KHÔNG RÕ. Sau đó tự kiểm chứng các nhận định quan trọng. [Bài về hiện tượng AI bịa thông tin](@guide:hallucination) giải thích vì sao điều này xảy ra.

### Có dùng cùng một mẫu cho mọi công cụ AI được không?

Được, vì mẫu chỉ là văn bản thuần. Mỗi công cụ xử lý đầu vào dài và chỉ dẫn hơi khác nhau, nên hãy thử với một ví dụ thật.

### Dán dữ liệu công ty vào prompt có an toàn không?

Không phải lúc nào cũng an toàn. Hãy kiểm tra công cụ dùng các cuộc trò chuyện của bạn thế nào trước khi dán bất kỳ thông tin riêng tư nào. [Hướng dẫn an toàn](@guide:safety) nói về những điều cơ bản.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: tổng quan prompt engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: rõ ràng và trực tiếp](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: dùng ví dụ (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: hướng dẫn prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)

## Bài liên quan

- [Viết prompt tốt hơn](@guide:prompts)
- [Hướng dẫn prompt engineering](@guide:prompt-engineering-guide)
- [System prompt giải thích](@guide:system-prompts)
- [Token: lầm tưởng và cách đếm](@res:tokens)
- [AI bịa thông tin là gì](@guide:hallucination)

## Checklist để in {#print}

### Mẫu điền vào

```
Vai trò: Bạn là [vai trò] đang hỗ trợ [đối tượng].
Mục tiêu: [kết quả dùng để làm gì].
Ngữ cảnh: [dữ kiện, tài liệu dán vào, ràng buộc].
Nhiệm vụ: [việc cụ thể cần làm].
Định dạng: [cấu trúc, độ dài, giọng điệu].
Tiêu chuẩn chất lượng: [quy tắc cần theo; nói rõ nếu không chắc].
```

### Bảy thói quen

- [ ] Tôi đã nêu mục tiêu và đối tượng.
- [ ] Tôi đã thêm ngữ cảnh mà mô hình không thể biết.
- [ ] Tôi đã mô tả định dạng và độ dài đầu ra chính xác.
- [ ] Tôi đã đưa một hai ví dụ khi phong cách quan trọng.
- [ ] Tôi đã chia việc lớn thành các bước.
- [ ] Tôi đã định nghĩa thế nào là tốt, gồm cả "nói rõ nếu không chắc".
- [ ] Tôi sẽ chỉnh sửa bằng phản hồi cụ thể, không chỉ nói "thử lại".

### Chẩn đoán câu trả lời yếu

- [ ] Quá chung chung: tôi đã thêm đối tượng và một tình huống cụ thể.
- [ ] Sai định dạng: tôi đã chỉ rõ cấu trúc và độ dài.
- [ ] Quá dài: tôi đã đặt số từ hoặc số mục.
- [ ] Bịa dữ kiện: tôi đã cung cấp văn bản nguồn và cho phép trả lời "không rõ".
- [ ] Bỏ qua một quy tắc: tôi đã đặt nó ở cuối, ngắn và rõ ràng.
- [ ] Không nhất quán: tôi đã thêm ví dụ và checklist.

### Trước khi gửi

- [ ] Không có mật khẩu, dữ liệu riêng tư của khách hàng hay tệp bảo mật.
- [ ] Tôi biết công cụ này dùng các cuộc trò chuyện của tôi như thế nào.
- [ ] Tôi sẽ tự kiểm chứng các dữ kiện quan trọng.
