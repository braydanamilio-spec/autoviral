---
id: ai-glossary
title: Thuật ngữ AI thông dụng giải thích dễ hiểu cho người mới
description: Thuật ngữ AI thông dụng giải thích dễ hiểu, gom theo việc bạn đang làm: hỏi đáp, viết prompt, tự động hóa và an toàn. Đọc một lần là hiểu cuộc họp.
date: 2026-12-25
publish_at: 2026-12-25T01:00
order: 123
category: basics
tags: thuật ngữ AI|người mới|giải thích dễ hiểu
tagkeys: ai-glossary|beginners|plain-language
flow: Nghe từ lạ>Xếp vào nhóm việc>Hiểu nghĩa đời thường>Thử một lần>Nhớ bằng ví dụ
glance: Số nhóm thuật ngữ=5 nhóm theo việc bạn làm|Thời gian đọc=Khoảng 10 phút|Cần kiến thức nền=Không cần biết lập trình
anchors: thuật ngữ AI|thuật ngữ AI thông dụng|từ điển AI|giải thích thuật ngữ AI
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;OpenAI Tokenizer|https://platform.openai.com/tokenizer;;Anthropic - Prompt engineering overview|https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview;;Model Context Protocol - Giới thiệu|https://modelcontextprotocol.io/introduction
related: tokens, context, agents, llm-explained
level: Người mới bắt đầu
verified: 2026-12-25
---

Trong buổi họp thứ Hai, đồng nghiệp bảo: "Mình đang dùng agent có RAG, nhưng bị hallucination nhiều vì context window đầy." Bạn gật đầu, ghi chữ "RAG" vào sổ rồi lén tra Google dưới bàn. Nếu cảnh này nghe quen, bạn không một mình. Hầu hết người dùng ChatGPT, Claude hay Gemini đều từng nghe những từ mà không ai dừng lại giải thích.

Bài này tập hợp **thuật ngữ AI thông dụng** và giải thích bằng lời đời thường. Thay vì xếp theo bảng chữ cái như từ điển, mình gom theo việc bạn đang làm: trò chuyện với trợ lý, viết prompt, đưa tài liệu cho AI, giao việc cho agent và dùng AI an toàn. Cách này giúp bạn nhớ từ nào dùng vào lúc nào, chứ không phải học thuộc lòng.

## Nhóm 1: Khi bạn trò chuyện với một trợ lý AI

Đây là những từ bạn gặp ngay trong lần đầu mở ChatGPT, Claude hay Gemini.

- **Mô hình (model)**: "bộ não" phía sau trợ lý. ChatGPT, Claude và Gemini là sản phẩm, còn mỗi sản phẩm chạy trên một hoặc nhiều mô hình, và nhà cung cấp thường xuyên đổi tên cũng như phiên bản.
- **LLM (mô hình ngôn ngữ lớn)**: loại mô hình học từ lượng văn bản rất lớn để dự đoán phần tiếp theo của câu. Nếu muốn hiểu sâu hơn, bài [LLM là gì](@guide:llm-explained) giải thích từ gốc.
- **Prompt**: thứ bạn gõ vào, gồm câu hỏi, yêu cầu, ví dụ và cả tài liệu đính kèm.
- **Token**: mẩu văn bản nhỏ mà mô hình dùng để đọc, viết và tính phí. Một từ tiếng Việt có thể bị cắt thành vài token. Bạn có thể thử trên [công cụ Tokenizer của OpenAI](https://platform.openai.com/tokenizer) để thấy tận mắt, hoặc đọc [token trong AI là gì](@guide:tokens).
- **Cửa sổ ngữ cảnh (context window)**: lượng nội dung tối đa mô hình "giữ trong đầu" ở một lượt, gồm cả câu hỏi, lịch sử trò chuyện và câu trả lời. Chi tiết nằm ở bài [cửa sổ ngữ cảnh](@guide:context).
- **Đầu ra (output)**: câu trả lời mô hình sinh ra. Mô hình viết từng token một nên cùng một câu hỏi có thể cho kết quả hơi khác nhau mỗi lần.

## Nhóm 2: Khi bạn viết prompt

Phần này liên quan đến cách bạn "nói chuyện" với AI để có kết quả tốt hơn.

- **System prompt**: chỉ dẫn nền mà ứng dụng hoặc người xây dựng gắn sẵn, ví dụ "luôn trả lời ngắn gọn, bằng tiếng Việt". Người dùng thường không nhìn thấy nó.
- **Few-shot**: bạn đưa vài ví dụ mẫu trong prompt để mô hình bắt chước định dạng. Ngược lại, **zero-shot** là hỏi thẳng không kèm ví dụ.
- **Vai trò (role)**: cách bạn bảo mô hình đóng vai, như "bạn là biên tập viên" để giọng văn và mức chi tiết phù hợp hơn.
- **Temperature**: tham số điều chỉnh độ "ngẫu nhiên" khi chọn token. Thấp thì ổn định, cao thì đa dạng hơn. Không phải ứng dụng nào cũng cho bạn chỉnh.
- **Chain-of-thought / suy luận từng bước**: yêu cầu mô hình trình bày các bước trước khi kết luận, thường hữu ích với bài toán nhiều bước. Một số mô hình hiện nay có chế độ suy luận riêng, nên bạn hãy xem tài liệu của sản phẩm bạn dùng.

Muốn đi tiếp, hãy đọc [hướng dẫn viết prompt tốt hơn](@guide:prompts) và [prompt engineering cơ bản](@guide:prompt-engineering-guide).

## Nhóm 3: Khi bạn đưa tài liệu của mình cho AI

Mô hình không biết tài liệu nội bộ của bạn. Các thuật ngữ dưới đây mô tả cách đưa thông tin vào.

| Thuật ngữ | Nghĩa đời thường | Ví dụ |
| --- | --- | --- |
| **RAG** | Tìm đoạn liên quan trong kho tài liệu rồi đưa cho mô hình đọc trước khi trả lời | Hỏi chính sách nghỉ phép, AI lấy đúng đoạn trong sổ tay nhân viên |
| **Embedding** | Biến văn bản thành dãy số để máy so sánh độ gần nghĩa | Tìm "đơn xin nghỉ" ra cả "phép năm" |
| **Vector database** | Nơi lưu các dãy số đó để tra cứu nhanh | Kho tri thức của chatbot công ty |
| **Fine-tuning** | Huấn luyện thêm mô hình trên dữ liệu riêng để đổi hành vi hoặc phong cách | Dạy mô hình viết theo giọng thương hiệu |
| **Caching (prompt caching)** | Tái dùng phần prompt lặp lại để nhanh và rẻ hơn ở những nhà cung cấp có hỗ trợ | Cùng một tài liệu dài, hỏi nhiều câu |

Hai bài nên đọc là [RAG cho người mới](@guide:rag) và [prompt caching là gì](@guide:caching). Một mẹo nhỏ: nếu chỉ cần mô hình đọc vài tài liệu, hãy dán thẳng hoặc đính kèm trước, chưa cần dựng RAG.

## Nhóm 4: Khi bạn giao việc cho AI tự làm

Đây là nhóm từ đang xuất hiện dày nhất trong tin tức công nghệ.

- **Agent**: hệ thống AI không chỉ trả lời mà còn tự lên bước, gọi công cụ, kiểm tra kết quả rồi làm tiếp. Xem [AI agent là gì](@guide:agents).
- **Tool / function calling**: khả năng để mô hình yêu cầu chạy một công cụ, như tra lịch, tìm kiếm web hoặc truy vấn dữ liệu.
- **MCP (Model Context Protocol)**: chuẩn mở để ứng dụng AI kết nối với công cụ và dữ liệu theo một cách chung. Tài liệu chính thức nằm ở [trang giới thiệu MCP](https://modelcontextprotocol.io/introduction), còn bản dễ hiểu có trong bài [MCP là gì](@guide:mcp).
- **Workflow / tự động hóa**: chuỗi bước cố định, ví dụ "có email mới thì tóm tắt rồi lưu vào bảng". Công cụ như n8n phục vụ kiểu việc này, bạn có thể xem [n8n cho người mới](@guide:n8n-tutorial-beginners).
- **Human-in-the-loop**: bạn giữ bước duyệt cuối. Với việc có hậu quả thật như gửi email hay thanh toán, đây là thói quen nên giữ.

Một cách phân biệt nhanh: workflow là đường ray đã đặt sẵn, còn agent là người lái tự chọn đường. Đường ray dễ đoán hơn, người lái linh hoạt hơn nhưng cần giám sát hơn.

## Nhóm 5: Khi bạn quan tâm đến độ tin cậy và an toàn

- **Hallucination (ảo giác)**: mô hình nói điều nghe rất hợp lý nhưng sai hoặc bịa, kể cả nguồn trích dẫn. Cách giảm rủi ro nằm ở bài [AI bịa thông tin](@guide:hallucination).
- **Grounding**: neo câu trả lời vào nguồn thật, như tài liệu bạn đưa hoặc kết quả tìm kiếm.
- **Prompt injection**: kẻ xấu giấu chỉ dẫn trong trang web hay tài liệu để lừa AI làm điều không mong muốn. Rủi ro tăng khi AI có quyền hành động.
- **Bias (thiên lệch)**: mô hình phản ánh thiên lệch có trong dữ liệu huấn luyện.
- **Benchmark**: bài kiểm tra chuẩn để so sánh mô hình. Điểm cao không đảm bảo hợp với việc của bạn, nên hãy tự thử trên tác vụ thật.

Đọc thêm về thói quen dùng AI an toàn tại [dùng AI an toàn](@guide:safety).

## Cách học thuật ngữ mà không bị ngợp

1. Chọn đúng một nhóm theo việc bạn đang làm tuần này, đừng học cả năm nhóm cùng lúc.
2. Với mỗi từ, tự đặt một ví dụ từ công việc của bạn, ví dụ "RAG" thì nghĩ đến sổ tay nhân viên.
3. Thử trực tiếp: dán một đoạn văn vào công cụ đếm token, hoặc đổi prompt có ví dụ và không có ví dụ để thấy khác biệt.
4. Khi gặp từ lạ, hỏi chính trợ lý AI: "Giải thích như cho người mới, cho một ví dụ văn phòng."
5. Tra lại các định nghĩa chính xác trong [từ điển học máy của Google](https://developers.google.com/machine-learning/glossary) khi cần.

Lưu ý quan trọng: lĩnh vực này đổi nhanh, tên sản phẩm và tính năng thay đổi liên tục. Khái niệm nền (token, ngữ cảnh, RAG, agent) bền hơn nhiều so với tên gọi của từng phiên bản.

Nếu bạn muốn một điểm khởi đầu cụ thể, hãy lấy [bảng tra token miễn phí](@res:tokens) về làm tài liệu tham khảo cạnh bàn làm việc, vì token là khái niệm gắn với nhiều từ khác trong bài này.

## Tóm tắt nhanh

- Học thuật ngữ theo nhóm việc đang làm sẽ dễ nhớ hơn học theo bảng chữ cái.
- Token và cửa sổ ngữ cảnh là hai khái niệm nền, giải thích giới hạn và chi phí.
- RAG đưa tài liệu của bạn cho mô hình, fine-tuning thay đổi cách mô hình hành xử, hai thứ này khác nhau.
- Agent tự quyết bước đi, workflow đi theo đường đã định, nên mức giám sát cần khác nhau.
- Ảo giác và prompt injection là hai rủi ro cần nhớ trước khi giao quyền cho AI.
- Tên sản phẩm đổi liên tục, hãy ưu tiên hiểu khái niệm.

## Câu hỏi thường gặp

### Người mới nên học thuật ngữ AI nào trước?

Hãy bắt đầu với bốn từ: prompt, token, cửa sổ ngữ cảnh và hallucination. Chúng giải thích hầu hết những gì bạn thấy khi dùng ChatGPT, Claude hay Gemini hằng ngày. Sau đó mới đến RAG, agent và MCP khi bạn thực sự cần.

### AI, machine learning và LLM khác nhau thế nào?

AI là khái niệm rộng nhất, chỉ các hệ thống làm việc cần trí thông minh. Machine learning là cách tạo ra AI bằng cách học từ dữ liệu. LLM là một loại mô hình machine learning chuyên về ngôn ngữ, nằm bên trong hai khái niệm kia.

### Hallucination có phải là lỗi phần mềm không?

Không hẳn. Mô hình được thiết kế để sinh ra nội dung nghe hợp lý chứ không phải tra cứu sự thật, nên đôi khi nó sai một cách tự tin. Bạn giảm rủi ro bằng cách cung cấp nguồn, yêu cầu trích dẫn và tự kiểm tra các con số quan trọng.

### RAG và fine-tuning nên chọn cái nào?

Nếu vấn đề là mô hình thiếu thông tin cụ thể của bạn, RAG hoặc đính kèm tài liệu thường là bước đầu hợp lý. Fine-tuning phù hợp hơn khi bạn muốn đổi phong cách hoặc định dạng ổn định. Nhiều trường hợp chỉ cần viết prompt tốt hơn là đủ.

### Có cần học lập trình để hiểu các thuật ngữ này không?

Không. Phần lớn khái niệm trong bài hiểu được bằng ví dụ đời thường. Lập trình chỉ cần khi bạn muốn tự xây ứng dụng, còn để dùng AI hiệu quả trong công việc văn phòng thì không bắt buộc.
