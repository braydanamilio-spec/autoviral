---
id: context
title: Vì sao AI quên chỉ dẫn của bạn: xử lý sự cố cửa sổ ngữ cảnh
description: Vì sao cuộc chat dài càng lúc càng tệ: năm triệu chứng, nguyên nhân và cách sửa, kèm prompt bàn giao 200 từ và phép tính token cho cuộc chat 20 lượt.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: cửa sổ ngữ cảnh | chat dài | quên chỉ dẫn | tóm tắt bàn giao | token | tài liệu dài
value: Bảng triệu chứng và cách sửa cho chat dài và tài liệu dán lớn, một prompt bàn giao sẵn để chép, và phép tính token cho thấy phần lớn chuyện "quên" không phải do cửa sổ đầy.
image: /img/resources/checklist-cua-so-ngu-canh.svg
image_alt: Bảng nối năm triệu chứng của cuộc chat AI dài, như bỏ qua quy tắc hoặc câu trả lời bị cắt, với nguyên nhân có thể và cách sửa.
---

Cuộc chat đang rất tốt trong mười phút đầu. Rồi AI bỏ định dạng bạn yêu cầu, nói lặp, hoặc lờ trang cuối của tài liệu. Người ta thường đoán "cửa sổ đầy rồi". Nhiều khi không phải. Một cuộc chat 20 lượt chỉ khoảng 9.000 token (phép tính ở dưới), thấp hơn nhiều so với giới hạn của phần lớn mô hình hiện nay. Nguyên nhân thường là rối ngữ cảnh, vị trí hoặc lạc đề, và mỗi thứ có cách sửa khác nhau.

![Triệu chứng của chat dài, nguyên nhân và cách sửa|Năm triệu chứng nối với nguyên nhân và cách sửa](/img/resources/checklist-cua-so-ngu-canh.svg)

Hãy dùng trang này như sổ tay sửa chữa: tìm triệu chứng, kiểm tra nguyên nhân, áp dụng cách sửa, rồi xác nhận. Muốn hiểu nền tảng, đọc [cửa sổ ngữ cảnh là gì](@guide:context).

## Trước hết: trong cửa sổ có gì

Cửa sổ ngữ cảnh là mọi thứ mô hình đọc cho một lần trả lời. Mọi phần trong bảng đều được tính, và cả câu trả lời bạn đang chờ cũng chiếm chỗ.

| Thành phần | Có được tính? |
| --- | --- |
| Chỉ dẫn hệ thống | Có |
| Mọi tin nhắn trước đó | Có |
| Tệp dán vào hoặc đính kèm | Có |
| Kết quả công cụ và tìm kiếm | Có |
| Câu trả lời đang được viết | Có |

Kích thước cửa sổ khác nhau theo mô hình và gói dịch vụ, và thay đổi thường xuyên. [Tài liệu về cửa sổ ngữ cảnh của Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) nêu giới hạn khác nhau cho từng mô hình, nên hãy kiểm tra đúng mô hình bạn dùng. Một số ứng dụng còn tự cắt hoặc tóm tắt tin nhắn cũ mà không báo; nếu hành vi đổi đột ngột, hãy nghĩ tới khả năng này.

## Triệu chứng 1: "Nó bỏ qua phần cuối tài liệu của tôi"

**Nguyên nhân có thể.** Bạn dán quá nhiều so với nhu cầu, nên phần hữu ích nằm giữa một đầu vào dài. Liu và cộng sự ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) thấy rằng mô hình dùng thông tin kém ổn định hơn khi nó nằm giữa đầu vào dài so với ở đầu hoặc cuối.

**Cách sửa.**

- Tự hỏi: tôi cần cả tài liệu hay chỉ một phần? Hãy dán đúng phần đó.
- Bỏ phần thừa: tiêu đề, chữ ký, văn bản lặp lại.
- Nêu mục tiêu và định dạng đầu ra trong một hai câu.
- Đặt câu hỏi cạnh tài liệu, hoặc nhắc lại sau đó. [Hướng dẫn viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) gợi ý với đầu vào dài thì đặt tài liệu trước, câu hỏi ở cuối, và nói điều này có thể cải thiện chất lượng trong các thử nghiệm của họ. Hãy coi đó là gợi ý cần tự kiểm chứng trên bài của bạn.

**Kiểm tra.** Hỏi một câu mà đáp án chỉ nằm ở phần giữa. Nếu vẫn trượt, hãy tách tài liệu và hỏi từng phần.

## Triệu chứng 2: "Nó thôi làm theo chỉ dẫn ban đầu"

**Nguyên nhân có thể.** Chỉ dẫn ở lượt 1 phải cạnh tranh với mọi thứ nói sau đó. Một quy tắc chỉ nói một lần, từ xa, rất dễ bị bỏ sót.

**Cách sửa.** Nhắc lại quy tắc bằng một dòng ngắn ở đầu tin nhắn kế tiếp. Với quy tắc cần luôn đúng, hãy đặt vào chỉ dẫn hệ thống hoặc chỉ dẫn dự án thay vì trong chat. Xem [system prompt là gì](@guide:system-prompts).

**Kiểm tra.** Sau khi nhắc lại, yêu cầu một kết quả thử và kiểm tra. Nếu quy tắc có hiệu lực trở lại trong vài lượt, nguyên nhân là lạc hướng dần.

## Triệu chứng 3: "Chat càng dài, chất lượng càng tệ"

**Nguyên nhân có thể.** Lạc đề. Cuộc chat chứa ba chủ đề, và chi tiết cũ kéo câu trả lời lệch đi.

**Cách sửa.**

- Chủ đề vẫn như cũ chứ? Nếu không, hãy mở chat mới.
- Đã quá khoảng 20 lượt? Nhờ tóm tắt rồi tiếp tục trong chat mới. Con số 20 là kinh nghiệm của chúng tôi, không phải giới hạn có trong tài liệu.
- Dùng prompt bàn giao bên dưới.

**Kiểm tra.** Trong chat mới, hỏi một câu cần dùng các quyết định cũ. Nếu bản tóm tắt tốt, câu trả lời sẽ khớp.

### Bản tóm tắt bàn giao 200 từ

```text
Tóm tắt cuộc trò chuyện của chúng ta trong dưới 200 từ:
1. Mục tiêu
2. Các quyết định đã có
3. Ràng buộc và ưu tiên
4. Câu hỏi còn mở
5. Bước tiếp theo
```

Dán kết quả làm tin nhắn đầu tiên của một cuộc chat mới. Hãy đọc lại trước khi dán: một bản tóm tắt sai sẽ mang dữ kiện sai sang chat mới.

## Triệu chứng 4: "Câu trả lời dừng giữa chừng"

**Nguyên nhân có thể.** Đầu vào và đầu ra dùng chung một cửa sổ. Một lần dán khổng lồ chừa rất ít chỗ cho câu trả lời dài.

**Cách sửa.** Chừa chỗ cho câu trả lời dài: rút gọn đầu vào, hoặc yêu cầu trả lời theo phần ("viết mục 1 đến 3 trước"). **Kiểm tra:** câu trả lời giờ kết thúc bình thường, không đứt giữa câu.

## Triệu chứng 5: "Nó lặp lại hoặc tự mâu thuẫn"

**Nguyên nhân có thể.** Các tin nhắn trước chứa cả hai phiên bản của một quyết định (bản nháp một và bản nháp hai), và mô hình không có lý do để ưu tiên bản mới nhất.

**Cách sửa.** Nói rõ bản nào là chốt: "Bỏ qua bản nháp 1. Bản 3 là bản hiện hành." Hoặc mở chat mới chỉ với văn bản cuối.

## Ví dụ tính toán: chat 20 lượt lớn cỡ nào?

Giả định (của chúng tôi, để minh họa): tin nhắn của bạn trung bình 80 từ, câu trả lời trung bình 250 từ, bạn dán một tài liệu 6.000 từ, và 100 token tương đương khoảng 75 từ tiếng Anh (theo [bài hỗ trợ của OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Tỷ lệ này tính cho tiếng Anh; bộ tách token mỗi nơi một khác và văn bản tiếng Việt có thể cho tỷ lệ khác, nên hãy coi đây là ước lượng.

- Số từ mỗi lượt: 80 + 250 = 330, vậy 20 lượt là 6.600 từ.
- Cộng tài liệu: 6.600 + 6.000 = 12.600 từ.
- Token: 12.600 / 0,75 = **16.800 token**.

Nếu cửa sổ của mô hình là 200.000 token thì đó là 8,4 phần trăm. Chưa có gì rơi khỏi cửa sổ. Vậy "nó quên" ở đây là chuyện chú ý và rối ngữ cảnh, không phải dung lượng. Nếu cắt tài liệu còn đúng một phần liên quan dài 1.500 từ, tổng giảm còn 8.100 từ, khoảng 10.800 token.

## Lỗi thường gặp

- Kết luận ngay "cửa sổ đầy" trước khi đo.
- Tiếp tục một cuộc chat trộn nhiều công việc.
- Dán cả báo cáo để hỏi về một bảng.
- Tin bản tóm tắt bàn giao mà không đọc lại.
- Nghĩ rằng cửa sổ lớn được quảng cáo nghĩa là chất lượng đều trên toàn bộ.

## Đào sâu cho người có kinh nghiệm

**Chi phí và tốc độ.** Mỗi lượt đều gửi lại toàn bộ lịch sử, nên chat dài tốn hơn và chậm hơn qua từng lượt. Nếu phần mở đầu giống hệt giữa các yêu cầu, [prompt caching](@guide:caching) có thể làm phần tiền tố lặp lại rẻ hơn.

**Kết quả công cụ và tìm kiếm.** Agent làm đầy cửa sổ bằng đầu ra của công cụ. Hãy yêu cầu công cụ trả kết quả nhỏ, và xóa hoặc tóm tắt kết quả cũ.

**Truy xuất thay vì dán.** Nếu bạn cứ cần từng phần của một kho tài liệu lớn, [RAG](@guide:rag) chỉ gửi các đoạn liên quan mỗi lần.

**Khi lời khuyên của chúng tôi không áp dụng.** Nếu công cụ của bạn tự quản lý ngữ cảnh (tóm tắt tự động, tính năng bộ nhớ), một số bước đã được làm sẵn. Hãy xem tài liệu của nó. Con số 20 lượt và giới hạn 200 từ là thói quen hiệu quả với chúng tôi, không phải đặc tả.

## Câu hỏi thường gặp

### Làm sao biết tôi đã dùng bao nhiêu token?

Dùng bộ đếm token của nhà cung cấp hoặc trường usage trong phản hồi API. Ứng dụng chat thường không hiện gì, nên hãy ước lượng: 100 token khoảng 75 từ tiếng Anh.

### Có nên luôn mở chat mới cho mỗi việc không?

Với các việc không liên quan, có. Với một việc liên tục, giữ một chat và tóm tắt khi nó dài.

### Cửa sổ lớn hơn có hết quên không?

Nó bỏ giới hạn cứng, nhưng không bỏ vấn đề về chú ý. Vị trí và độ rối vẫn quan trọng, nên hãy giữ đầu vào tập trung.

### Nên đặt câu hỏi ở đâu trong prompt dài?

Cạnh tài liệu, hoặc nhắc lại sau đó. Hãy kiểm tra cách nào hiệu quả hơn trên bài của bạn.

### Bản tóm tắt bàn giao có an toàn với dữ liệu riêng tư không?

Nó sao chép mọi thứ có trong chat. Hãy xóa những gì bạn không muốn dán vào công cụ mới. Xem [dùng AI an toàn](@guide:safety).

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu và cộng sự, Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Phép tính token là ước lượng của chúng tôi từ các giả định đã nêu, không phải số đo.

## Xem thêm

- [Cửa sổ ngữ cảnh là gì](@guide:context)
- [Token là gì](@guide:tokens)
- [Prompt caching là gì](@guide:caching)
- [RAG cho người mới](@guide:rag)
- [Tự xây RAG nhỏ và đo thử](@res:rag)

## Checklist để in {#print}

### Trước khi dán

- [ ] Tôi cần cả tài liệu hay chỉ một phần?
- [ ] Tôi đã bỏ phần thừa (tiêu đề, chữ ký, văn bản lặp lại) chưa?
- [ ] Tôi đã viết mục tiêu và định dạng đầu ra trong một hai câu chưa?
- [ ] Câu hỏi có nằm cạnh, hoặc được nhắc lại sau, phần tài liệu không?

### Trong cuộc chat dài

- [ ] Chủ đề vẫn như cũ chứ? Nếu không, hãy mở chat mới.
- [ ] Mô hình có ngừng làm theo một chỉ dẫn ban đầu không? Hãy nhắc lại.
- [ ] Tôi đã dùng hơn khoảng 20 lượt chưa? Hãy nhờ tóm tắt.
- [ ] Tôi có chừa chỗ cho một câu trả lời dài không?

### Khi chat trở nên dài

- [ ] Tôi đã dùng bản tóm tắt bàn giao 200 từ và dán làm tin nhắn đầu tiên của chat mới.
- [ ] Tôi nhớ những gì lấp đầy cửa sổ: chỉ dẫn, tin nhắn trước, tệp, kết quả công cụ và câu trả lời.
- [ ] Tôi đã xem tài liệu của mô hình đang dùng, vì kích thước cửa sổ khác nhau và thay đổi thường xuyên.
