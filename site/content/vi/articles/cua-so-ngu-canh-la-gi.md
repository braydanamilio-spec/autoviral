---
id: context
title: Cửa sổ ngữ cảnh là gì? Bộ nhớ làm việc của AI
description: Context window là gì, điều gì lấp đầy nó, vì sao chat dài kém dần và cách quản lý khi dùng ChatGPT, Claude hay Gemini, kèm ví dụ tính ngân sách.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: A concrete context-budget calculation, a pre-paste checklist and a list of API overflow behaviours, each tied to primary documentation.
verified: 2026-12-02
---

Bạn dán một tài liệu dài vào trợ lý AI, hỏi năm câu, và đến khoảng câu thứ sáu thì câu trả lời bắt đầu lạc đề. Hoặc ứng dụng báo rằng cuộc trò chuyện đã quá dài. Nguyên nhân hầu như luôn giống nhau: **cửa sổ ngữ cảnh** (context window). Hiểu nó giúp biến một giới hạn khó chịu thành thứ bạn có thể chủ động quản lý.

## Cửa sổ ngữ cảnh là gì?

Cửa sổ ngữ cảnh là lượng văn bản tối đa, đo bằng [token](@guide:tokens), mà một mô hình có thể xem xét tại một thời điểm. Hãy hình dung nó như **bộ nhớ làm việc** của mô hình, hay một chiếc bàn có kích thước cố định. Mọi thứ mô hình cần cho câu trả lời hiện tại phải nằm vừa trên bàn. [Tài liệu của Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) cũng mô tả cửa sổ ngữ cảnh gồm cả câu trả lời mà mô hình sinh ra. Thứ gì không vừa thì đơn giản là vô hình với nó.

Mô hình ngôn ngữ không nhớ bạn giữa các cuộc trò chuyện như con người. Mỗi lần trả lời, nó nhận lại phần văn bản liên quan làm đầu vào, và cửa sổ ngữ cảnh là giới hạn kích thước cho phần đầu vào đó cộng với câu trả lời sắp được viết.

## Những gì được tính vào cửa sổ?

Nhiều người nghĩ chỉ tin nhắn mới nhất mới được tính. Thực tế cửa sổ thường chứa tất cả những thứ sau:

- **Chỉ dẫn hệ thống** do ứng dụng hoặc bạn đặt ra, ví dụ "Bạn là một gia sư tận tâm."
- **Toàn bộ cuộc trò chuyện từ đầu**, gồm tin nhắn của bạn và các câu trả lời trước đó của mô hình.
- **Tài liệu đính kèm hoặc dán vào**: văn bản, mã nguồn, bảng tính, trang web, hình ảnh.
- **Kết quả từ công cụ và tìm kiếm** mà ứng dụng lấy về giúp bạn.
- **Câu trả lời đang được viết**, cũng cần có chỗ trống.

Vì vậy, một cuộc chat có thể ổn trong mười lượt rồi bỗng chạm giới hạn. Mỗi lượt đều chất thêm vào đống đó.

## Cửa sổ ngữ cảnh lớn đến mức nào?

Kích thước đã tăng rất nhiều qua các năm, từ vài nghìn token lên hàng trăm nghìn và, với một số mô hình và gói dịch vụ, khoảng một triệu hoặc hơn. Kích thước khác nhau theo mô hình và theo gói sản phẩm, lại thay đổi thường xuyên, nên hãy xem tài liệu của đúng mô hình bạn dùng thay vì tin vào một con số đọc được ở đâu đó. Ví dụ, [tài liệu Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-sizes-by-model) hiện liệt kê một số mô hình có cửa sổ 1 triệu token trong khi các mô hình khác là 200 nghìn. Để hình dung, theo [quy tắc của OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) 100 token xấp xỉ 75 từ tiếng Anh, nên 100.000 token khoảng 75.000 từ, tương đương một chương sách dài hoặc vài báo cáo dài.

Cửa sổ lớn rất hữu ích, nhưng nó không phải phép màu.

## Chuyện gì xảy ra khi chạm giới hạn?

Mỗi sản phẩm xử lý cửa sổ đầy theo cách khác nhau:

1. **Từ chối** và yêu cầu bạn rút ngắn đầu vào hoặc mở cuộc trò chuyện mới.
2. **Âm thầm bỏ các tin nhắn cũ nhất**, khiến mô hình quên phần đầu.
3. **Tóm tắt** phần cũ của cuộc trò chuyện và giữ bản tóm tắt thay cho nội dung gốc.

Cách thứ hai giải thích một lời phàn nàn quen thuộc: "Nó quên điều tôi dặn lúc đầu." Rất có thể chỉ dẫn đó đã bị đẩy ra khỏi cửa sổ.

## Vì sao cuộc trò chuyện dài kém đi ngay cả trước khi chạm giới hạn

Nghiên cứu ["Lost in the Middle" (Liu và cộng sự)](https://arxiv.org/abs/2307.03172) cho thấy mô hình trả lời tốt nhất khi thông tin liên quan nằm ở đầu hoặc cuối đầu vào dài, và kém đi rõ rệt khi nó nằm ở giữa. Tài liệu Anthropic gọi hiện tượng độ chính xác giảm khi ngữ cảnh dài là "context rot" và khuyên chọn lọc nội dung đưa vào, xem thêm [bài về context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). Kể cả không có hiệu ứng này, một cuộc chat dài chứa đầy văn bản cũ, liên quan lơ lửng, cạnh tranh sự chú ý với câu hỏi hiện tại của bạn. Ngữ cảnh khổng lồ cũng có thể chậm hơn và đắt hơn, vì mỗi lượt phải xử lý nhiều token hơn.

Vậy nên cửa sổ lớn không có nghĩa là bạn nên lấp đầy nó. Hãy coi nó như một ngân sách.

## Cách quản lý cửa sổ ngữ cảnh trong thực tế

### Đặt chỉ dẫn quan trọng ở nơi dễ được chú ý

Nêu rõ mục tiêu, ràng buộc và định dạng đầu ra, và nhắc lại các quy tắc chính trong một tin nhắn sau nếu cuộc chat dài. Với tác vụ trên tài liệu dài, hãy đặt câu hỏi gần phần tài liệu liên quan, hoặc nhắc lại nó ở cuối.

### Mở cuộc trò chuyện mới khi đổi chủ đề

Việc mới, chat mới. Bạn không mất gì quan trọng, còn mô hình bắt đầu với một chiếc bàn sạch. Nếu cần tính liên tục, hãy viết một bản tóm tắt ngắn các quyết định đã có và dán vào chat mới.

### Tóm tắt thay vì mang theo mọi thứ

Hãy nhờ mô hình: "Tóm tắt các quyết định, câu hỏi còn mở và ràng buộc của chúng ta trong dưới 200 từ." Sau đó mở chat mới với bản tóm tắt này. Đây là cách nén ngữ cảnh thủ công, và dùng được ở mọi ứng dụng. Với nhà phát triển, Anthropic cung cấp [compaction phía máy chủ](https://platform.claude.com/docs/en/build-with-claude/compaction) (bản beta theo tài liệu hiện hành) để tự tóm tắt phần cũ.

### Gửi đúng phần liên quan, không gửi cả tệp

Nếu chỉ chương 3 quan trọng, hãy dán chương 3. Với mã nguồn, hãy chia sẻ hàm cần sửa cùng các phần phụ thuộc trực tiếp thay vì cả kho mã. Với tập tài liệu rất lớn, hãy cân nhắc [truy xuất (RAG)](@guide:rag), kỹ thuật tự động tìm ra các đoạn liên quan.

### Tái sử dụng ngữ cảnh lặp lại với chi phí thấp

Nếu yêu cầu nào bạn cũng gửi cùng một chỉ dẫn dài hoặc tài liệu tham khảo, [prompt caching](@guide:caching) có thể giảm chi phí và độ trễ của phần lặp lại ở các nhà cung cấp có hỗ trợ.

### Nhớ dành chỗ cho phần đầu ra

Câu trả lời cũng cần không gian. Nếu bạn dán đầu vào rất dài rồi yêu cầu đầu ra rất dài, tổng có thể vượt giới hạn dù riêng đầu vào vẫn vừa.

## Cửa sổ ngữ cảnh và tính năng bộ nhớ

Nhiều trợ lý hiện có tính năng "memory" lưu thông tin về bạn qua các cuộc chat. Đây là thứ tách biệt với cửa sổ ngữ cảnh. Tính năng bộ nhớ lưu một số thông tin chọn lọc và chèn vào các cuộc trò chuyện sau, nghĩa là mỗi lần như vậy nó lại chiếm một phần cửa sổ. Nó không cho mô hình khả năng nhớ vô hạn. Cửa sổ vẫn là giới hạn cứng cho bất kỳ câu trả lời nào.

## Một mô hình tư duy đơn giản

Hãy tưởng tượng một tấm bảng trắng có kích thước cố định. Mỗi lượt, bạn và ứng dụng cùng viết lên đó. Khi bảng đầy, ai đó phải xóa bớt hoặc chuyển sang bảng mới. Mô hình chỉ suy luận được về những gì đang có trên bảng lúc này. Việc của bạn là giữ bảng gọn gàng: viết điều quan trọng, xóa điều không cần, và đặt các dữ kiện chính ở chỗ dễ tìm.

## Đi sâu hơn

### Tính ngân sách cửa sổ (số liệu minh họa)

Giả sử một mô hình có cửa sổ 200.000 token (giả định để tính). Chỉ dẫn hệ thống và định nghĩa công cụ chiếm 5.000, tài liệu bạn dán 60.000, hai mươi lượt chat trước mỗi lượt khoảng 1.500 nên 30.000, và bạn chừa 8.000 cho câu trả lời. Tổng 103.000, còn trống 97.000. Nếu mỗi lượt thêm khoảng 1.500 token thì còn khoảng 60 lượt, nhưng chất lượng có thể giảm sớm hơn nhiều. Hãy tự đếm bằng [bộ đếm token](@guide:tokens) cho đúng mô hình của bạn.

### Checklist trước khi dán tài liệu lớn

1. Tôi cần cả tài liệu hay chỉ vài phần? Nếu vài phần, chỉ dán phần đó hoặc dùng [RAG](@guide:rag).
2. Câu hỏi và quy tắc quan trọng đã đặt ở đầu hoặc cuối, không chìm giữa?
3. Đã chừa chỗ cho câu trả lời dài chưa?
4. Chat này còn đúng chủ đề không, hay nên mở chat mới kèm bản tóm tắt?
5. Phần lặp lại có thể [cache](@guide:caching) không?

### Hành vi khi tràn (theo tài liệu Anthropic, hãy kiểm tra bản mới nhất)

- Nếu riêng đầu vào đã vượt cửa sổ, API trả lỗi 400 "prompt is too long".
- Với các mô hình Claude 4.5 trở lên, nếu đầu vào cộng `max_tokens` vượt cửa sổ, yêu cầu vẫn được nhận và việc sinh dừng với `stop_reason` là `model_context_window_exceeded`.
- Phần prefix đã cache vẫn chiếm chỗ trong cửa sổ; caching chỉ đổi cách tính tiền.
- Trong agent, kết quả công cụ cũ tích tụ rất nhanh; [context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) cho phép xóa bớt chúng.

### Khi lời khuyên này KHÔNG áp dụng

Với tài liệu ngắn hoặc chat một lượt, bạn không cần lo về cửa sổ; tối ưu sớm chỉ tốn công. Nếu nhiệm vụ thật sự cần đọc toàn bộ văn bản (ví dụ đối chiếu hợp đồng từ đầu đến cuối), việc cắt bớt sẽ làm mất ý. Khi đó hãy chọn mô hình có cửa sổ lớn và kiểm tra kết quả. Cách viết chỉ dẫn gọn nằm trong [bài về prompt](@guide:prompts).

## Điểm cần nhớ

- Cửa sổ ngữ cảnh là số token tối đa mô hình xử lý cùng lúc, gồm cả đầu vào và đầu ra.
- Chỉ dẫn, lịch sử, tệp, kết quả công cụ và câu trả lời cùng chia sẻ không gian đó.
- Chat dài có thể kém đi trước khi chạm giới hạn, nên hãy giữ chúng tập trung.
- Bản tóm tắt, chat mới, trích đoạn có chọn lọc và caching là những công cụ chính.
- Kích thước cửa sổ thay đổi thường xuyên. Hãy xem tài liệu của đúng mô hình bạn dùng.

Checklist miễn phí bên dưới cho bạn một quy trình ngắn để chạy trước khi dán một tài liệu lớn hoặc tiếp tục một cuộc chat dài.

## Nguồn (đã kiểm tra 2026-12-02)

- Anthropic: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Anthropic: [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) và [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- Liu và cộng sự: [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- OpenAI Help Center: [What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- Anthropic Engineering: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## Câu hỏi thường gặp

### Cửa sổ ngữ cảnh có phải là bộ nhớ của mô hình không?

Gần như vậy, nó là bộ nhớ làm việc ngắn hạn của mô hình cho câu trả lời hiện tại. Nó không phải nơi lưu trữ dài hạn. Tính năng bộ nhớ ở một số ứng dụng là một lớp riêng, chèn lại các thông tin đã lưu vào cửa sổ.

### Cửa sổ ngữ cảnh lớn hơn có luôn cho câu trả lời tốt hơn không?

Không. Cửa sổ lớn cho phép đưa vào nhiều tài liệu hơn, nhưng đầu vào rất dài có thể chậm hơn, đắt hơn và đôi khi kém tin cậy hơn trong việc dùng các chi tiết nằm ở giữa. Ngữ cảnh tập trung thường thắng thế.

### Vì sao AI quên chỉ dẫn đầu tiên của tôi?

Hoặc cuộc trò chuyện đã vượt cửa sổ và các tin nhắn cũ nhất bị bỏ đi, hoặc chỉ dẫn bị chìm giữa nhiều tin nhắn sau đó. Hãy nhắc lại các quy tắc chính và giữ chat ngắn.

### Làm sao biết tôi đã dùng bao nhiêu cửa sổ?

Một số ứng dụng và API hiển thị mức sử dụng. Nếu không, hãy ước lượng bằng quy tắc khoảng bốn ký tự một token hoặc dùng công cụ đếm token của nhà cung cấp.

### Tôi có thể làm cửa sổ lớn hơn không?

Không tự làm được. Đó là thuộc tính của mô hình và đôi khi của gói dịch vụ. Bạn chỉ có thể dùng nó hiệu quả hơn hoặc chọn mô hình có cửa sổ lớn hơn.
