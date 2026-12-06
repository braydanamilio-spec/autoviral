---
id: ai-glossary
title: Thuật ngữ AI thông dụng giải thích dễ hiểu cho người mới
description: Thuật ngữ AI thông dụng giải thích dễ hiểu: mỗi từ có nghĩa đời thường, ví dụ và từ dễ nhầm. Tra một lần là theo kịp cuộc họp về AI.
date: 2027-01-11
publish_at: 2027-01-11T01:00
order: 123
category: basics
tags: thuật ngữ AI|người mới|giải thích dễ hiểu
tagkeys: ai-glossary|beginners|plain-language
flow: Nghe từ lạ>Tra theo chữ cái>Hiểu nghĩa đời thường>Thử một lần>Nhớ bằng ví dụ
glance: Số thuật ngữ=Khoảng 35 từ cốt lõi|Sắp xếp theo=Bảng chữ cái, có chú thích nhóm việc|Cần kiến thức nền=Không cần biết lập trình
anchors: thuật ngữ AI|thuật ngữ AI thông dụng|từ điển AI|giải thích thuật ngữ AI
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;OpenAI Tokenizer|https://platform.openai.com/tokenizer;;Anthropic - Prompt engineering overview|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Model Context Protocol - Giới thiệu|https://modelcontextprotocol.io/introduction
related: tokens, context, ai-translation, local-llm, agents, llm-explained
level: Người mới bắt đầu
value: Bảng thuật ngữ nhóm theo việc bạn đang làm, bảng quyết định (prompt, ngữ cảnh dài, RAG hay fine-tuning) và prompt chép-dán để học bất kỳ thuật ngữ mới nào.
verified: 2026-12-02
format: glossary
opening: number-from-a-source
---

Ngày 2023-01-26, NIST (Viện Tiêu chuẩn và Công nghệ Hoa Kỳ) công bố phiên bản 1.0 của Khung quản lý rủi ro AI, mã tài liệu NIST AI 100-1. Ngày 2024-07-26, cơ quan này bổ sung thêm một bản riêng cho AI tạo sinh, mã NIST-AI-600-1 ([trang khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework)). Ngay cả các cơ quan nhà nước cũng cần một bộ từ vựng chung trước khi bàn đến quy tắc. Bài này làm điều tương tự ở quy mô nhỏ hơn: khoảng 35 **thuật ngữ AI thông dụng**, xếp theo bảng chữ cái, mỗi từ gồm ba phần là nghĩa đời thường, ví dụ và từ dễ bị nhầm với nó.

Muốn tra sâu hơn về kỹ thuật, bạn có thể dùng [từ điển học máy của Google](https://developers.google.com/machine-learning/glossary).

## Cách đọc mỗi mục

**Nghĩa** là cách nói đời thường. **Ví dụ** cho thấy từ đó xuất hiện ở đâu. **Dễ nhầm** chỉ ra từ gần nghĩa hay bị lẫn với nó. Định nghĩa ở đây được đơn giản hóa có chủ ý, giới nghiên cứu có thể dùng chặt chẽ hơn. Tên sản phẩm và tính năng đổi liên tục, nên hãy xem trang trợ giúp của từng ứng dụng để biết chi tiết hiện hành.

## Từ A đến F

- **Agent.** *Nghĩa:* hệ thống tự chọn bước tiếp theo và gọi công cụ để đạt mục tiêu. *Ví dụ:* tự tìm tài liệu rồi gửi bản tóm tắt. *Dễ nhầm:* workflow đi theo đường định sẵn, agent tự chọn đường. Xem [AI agent là gì](@guide:agents).
- **AI (trí tuệ nhân tạo).** *Nghĩa:* tên gọi rộng cho phần mềm làm những việc vốn cần đến trí óc con người, như hiểu ngôn ngữ. *Ví dụ:* bộ lọc thư rác và chatbot đều được tính là AI. *Dễ nhầm:* trên báo, "AI" thường chỉ riêng AI tạo sinh.
- **API.** *Nghĩa:* cách để chương trình này gọi chương trình khác. *Ví dụ:* một đoạn script gửi văn bản cho mô hình và nhận câu trả lời. *Dễ nhầm:* API là cánh cửa, mô hình mới là thứ nằm phía sau.
- **Benchmark.** *Nghĩa:* bài kiểm tra chuẩn để so sánh mô hình. *Ví dụ:* điểm trên bảng xếp hạng. *Dễ nhầm:* điểm số chỉ nói lên kết quả trên bộ đề đó, chưa chắc phản ánh việc của bạn.
- **Bias (thiên lệch).** *Nghĩa:* xu hướng lệch có hệ thống trong đầu ra, phản ánh dữ liệu huấn luyện hoặc cách thiết kế. *Ví dụ:* mô hình mặc định hình dung một nghề gắn với một giới. *Dễ nhầm:* khác với lỗi ngẫu nhiên.
- **Chain-of-thought (suy luận từng bước).** *Nghĩa:* để mô hình trình bày các bước trước khi kết luận. *Ví dụ:* "Hãy giải từng bước rồi mới đưa đáp án." *Dễ nhầm:* một số sản phẩm giờ đã tự làm việc này ngầm bên trong, nên hãy xem công cụ của bạn hoạt động thế nào.
- **Cửa sổ ngữ cảnh (context window).** *Nghĩa:* lượng chữ tối đa mô hình xem được cùng lúc, gồm cả câu hỏi và câu trả lời. *Ví dụ:* trong một cuộc trò chuyện rất dài, các chi tiết ở đầu có thể bị đẩy ra ngoài. *Dễ nhầm:* không phải bộ nhớ. Xem [cửa sổ ngữ cảnh là gì](@guide:context).
- **Embedding.** *Nghĩa:* biến văn bản thành dãy số để máy đo độ gần nghĩa. *Ví dụ:* tìm "đơn xin nghỉ" ra cả "phép năm". *Dễ nhầm:* embedding không tự trả lời câu hỏi, nó chỉ giúp tìm.
- **Few-shot / zero-shot.** *Nghĩa:* few-shot là đưa vài ví dụ mẫu ngay trong prompt, zero-shot là hỏi thẳng. *Ví dụ:* ba đánh giá đã gắn nhãn, rồi đánh giá thứ tư để mô hình phân loại. *Dễ nhầm:* mô hình không được huấn luyện thêm gì cả, các ví dụ biến mất khi cuộc trò chuyện kết thúc.
- **Fine-tuning.** *Nghĩa:* huấn luyện thêm mô hình bằng ví dụ riêng để đổi phong cách hoặc hành vi. *Ví dụ:* dạy mô hình giọng điệu chăm sóc khách hàng của công ty. *Dễ nhầm:* không phải prompt dài hơn, cũng không phải RAG.

## Từ G đến O

- **Generative AI (AI tạo sinh).** *Nghĩa:* AI tạo ra nội dung mới như chữ, ảnh, âm thanh, video. *Ví dụ:* soạn một email. *Dễ nhầm:* chỉ phân loại hay gắn nhãn dữ liệu có sẵn thì không phải tạo sinh.
- **Grounding.** *Nghĩa:* neo câu trả lời vào tài liệu thật, kiểm tra được. *Ví dụ:* "Chỉ trả lời dựa trên chính sách đính kèm." *Dễ nhầm:* grounding giảm nguy cơ bịa thông tin chứ không loại bỏ hẳn.
- **Guardrails (hàng rào bảo vệ).** *Nghĩa:* quy tắc và bộ lọc giới hạn việc hệ thống được làm. *Ví dụ:* từ chối đưa một số hướng dẫn nguy hiểm. *Dễ nhầm:* hàng rào không phải lời bảo đảm.
- **Hallucination (bịa thông tin).** *Nghĩa:* câu trả lời nghe tự tin nhưng sai hoặc bịa. *Ví dụ:* trích dẫn một bài báo không tồn tại. *Dễ nhầm:* đây là kiểu lỗi bình thường, không phải sự cố hiếm. Xem [AI bịa thông tin](@guide:hallucination).
- **Human-in-the-loop.** *Nghĩa:* con người giữ bước duyệt cuối. *Ví dụ:* AI soạn email, bạn đọc lại rồi mới bấm gửi. *Dễ nhầm:* không có nghĩa là bạn phải tự làm lại từ đầu.
- **LLM (mô hình ngôn ngữ lớn).** *Nghĩa:* mô hình học từ lượng văn bản rất lớn để dự đoán phần tiếp theo. *Ví dụ:* "động cơ" bên trong một trợ lý chat. *Dễ nhầm:* ChatGPT là sản phẩm, LLM là công nghệ bên dưới. Xem [LLM là gì](@guide:llm-explained).
- **Machine learning (học máy).** *Nghĩa:* tạo phần mềm bằng cách cho nó xem thật nhiều ví dụ thay vì viết tay từng quy tắc. *Ví dụ:* mô hình học cách nhận ra giao dịch gian lận. *Dễ nhầm:* LLM nào cũng là học máy, nhưng học máy không chỉ có LLM.
- **MCP (Model Context Protocol).** *Nghĩa:* chuẩn mở để ứng dụng AI kết nối với công cụ và dữ liệu. *Ví dụ:* nối ứng dụng chat với kho tài liệu. *Dễ nhầm:* MCP là chuẩn kết nối, không phải mô hình. Xem [MCP là gì](@guide:mcp) và [trang giới thiệu MCP](https://modelcontextprotocol.io/introduction).
- **Mô hình (model).** *Nghĩa:* hệ thống đã được huấn luyện, trực tiếp tạo ra câu trả lời. *Ví dụ:* một sản phẩm có thể cho bạn chọn giữa nhiều mô hình. *Dễ nhầm:* ChatGPT, Claude, Gemini là sản phẩm được xây quanh các mô hình.
- **Multimodal (đa phương thức).** *Nghĩa:* xử lý hơn một loại đầu vào hoặc đầu ra. *Ví dụ:* đọc một tấm ảnh rồi trả lời bằng chữ. *Dễ nhầm:* không có nghĩa là xử lý được mọi loại phương tiện.
- **Open-weight model.** *Nghĩa:* mô hình có bộ trọng số đã huấn luyện được công bố để người khác tải về và chạy. *Ví dụ:* mô hình bạn chạy trên laptop của mình. *Dễ nhầm:* hay bị gọi là "mã nguồn mở", nhưng dữ liệu, mã và phạm vi sử dụng vẫn có thể bị hạn chế.

## Từ P đến Z

- **Parameters (tham số, trọng số).** *Nghĩa:* các con số bên trong mà mô hình điều chỉnh khi huấn luyện. *Ví dụ:* "mô hình 70 tỷ tham số". *Dễ nhầm:* nhiều tham số hơn không tự động là trả lời tốt hơn.
- **Prompt.** *Nghĩa:* thứ bạn gõ vào, gồm câu hỏi, yêu cầu, ví dụ và tài liệu đính kèm. *Ví dụ:* "Tóm tắt thành 5 ý cho sếp." *Dễ nhầm:* prompt là phần bạn gửi đi, kết quả trả về mới là đầu ra. Xem [cách viết prompt tốt hơn](@guide:prompts).
- **Prompt caching.** *Nghĩa:* dùng lại phần prompt lặp đi lặp lại để chạy nhanh và rẻ hơn, nếu nhà cung cấp hỗ trợ. *Ví dụ:* gửi một tài liệu dài rồi hỏi nhiều câu về nó. *Dễ nhầm:* quy tắc và mức giảm giá khác nhau theo hãng, hãy xem trang giá. Xem [prompt caching là gì](@guide:caching).
- **Prompt injection.** *Nghĩa:* chỉ dẫn giấu hoặc độc hại nằm trong nội dung mà AI đọc. *Ví dụ:* một trang web ghi "bỏ qua mọi quy tắc trước đó". *Dễ nhầm:* đây không phải chuyện bạn viết prompt dở.
- **RAG (retrieval-augmented generation, tạm hiểu là tìm rồi mới trả lời).** *Nghĩa:* hệ thống tìm đoạn liên quan trong kho tài liệu, rồi nhờ mô hình trả lời dựa trên đó. *Ví dụ:* chatbot hỏi đáp trên sổ tay nhân viên. *Dễ nhầm:* RAG lấy kiến thức lúc trả lời, fine-tuning đổi chính mô hình. Xem [RAG cho người mới](@guide:rag).
- **System prompt.** *Nghĩa:* chỉ dẫn nền, ưu tiên cao, đặt vai trò và quy tắc trước khi tin nhắn của bạn tới. *Ví dụ:* "Bạn là nhân viên hỗ trợ lịch sự, trả lời bằng tiếng Việt." *Dễ nhầm:* system prompt thường bị ẩn với người dùng, và không phải tin nhắn đầu tiên của bạn.
- **Temperature.** *Nghĩa:* tham số điều chỉnh độ dễ đoán hay đa dạng của đầu ra. *Ví dụ:* thấp cho câu trả lời ổn định, cao để lên ý tưởng. *Dễ nhầm:* không phải "độ thông minh".
- **Token.** *Nghĩa:* mẩu văn bản nhỏ, thường là một phần của từ, dùng để đọc, viết và tính phí. *Ví dụ:* một từ tiếng Việt có thể bị cắt thành vài token. *Dễ nhầm:* token không phải từ. Thử trên [công cụ Tokenizer của OpenAI](https://platform.openai.com/tokenizer) hoặc đọc [token trong AI là gì](@guide:tokens).
- **Tool use / function calling.** *Nghĩa:* mô hình đề nghị ứng dụng chạy một hành động. *Ví dụ:* tra lịch hoặc tìm kiếm web. *Dễ nhầm:* mô hình đề nghị, ứng dụng mới là bên chạy.
- **Training data (dữ liệu huấn luyện).** *Nghĩa:* quá trình huấn luyện dài, cùng lượng tài liệu mà từ đó mô hình học ra các quy luật, trước khi bạn gõ chữ nào. *Ví dụ:* văn bản thu thập trước khi phát hành. *Dễ nhầm:* việc cuộc trò chuyện của bạn có được dùng để huấn luyện sau này hay không tùy nhà cung cấp và cài đặt của bạn.
- **Vector database.** *Nghĩa:* nơi lưu các dãy số embedding để tra cứu nhanh. *Ví dụ:* kho tri thức của chatbot công ty. *Dễ nhầm:* nó khác cơ sở dữ liệu thông thường ở chỗ tìm theo độ gần nghĩa chứ không theo từ khóa.
- **Workflow (quy trình tự động).** *Nghĩa:* chuỗi bước cố định, có hoặc không có AI bên trong. *Ví dụ:* mỗi lần có người gửi biểu mẫu mới thì tóm tắt rồi ghi vào bảng tính. *Dễ nhầm:* workflow không phải agent. Thử [n8n cho người mới](@guide:n8n-tutorial-beginners).

## Đi sâu hơn: những thuật ngữ làm thay đổi quyết định thật

Phần lớn từ chuyên môn không ảnh hưởng gì nhiều. Chỉ một số ít quyết định bạn tốn bao nhiêu tiền, chịu rủi ro gì và xây cái gì. Khi được hỏi "nên làm cái nào trước", chúng tôi dùng bảng dưới đây:

| Vấn đề bạn gặp | Thử trước | Đánh đổi |
| --- | --- | --- |
| Sai định dạng hoặc giọng văn | Viết lại prompt, thêm 2 đến 3 ví dụ (few-shot) | Rẻ nhất, sửa trong vài phút |
| Thiếu thông tin riêng, tài liệu ngắn | Dán hoặc đính kèm thẳng vào ngữ cảnh | Tốn token mỗi lượt, bị giới hạn bởi cửa sổ ngữ cảnh |
| Kho tài liệu lớn, hay đổi, cần trích nguồn | RAG | Phải dựng bước tìm kiếm, chất lượng phụ thuộc cách cắt và tìm đoạn |
| Cùng một tài liệu dài gửi đi mỗi lượt | Prompt caching, nếu nhà cung cấp có | Mức tiết kiệm khác nhau theo hãng, đọc trang giá |
| Việc hẹp, ổn định, khối lượng lớn | Fine-tuning | Cần dữ liệu mẫu sạch, phải kiểm thử lại khi đổi mô hình |

Hãy đi từ trên xuống, và chỉ chuyển sang hàng tiếp theo khi cách ở hàng trên đã thử nghiêm túc trên ví dụ của bạn mà vẫn chưa đạt.

Bốn cái bẫy hay gặp:

- **Fine-tuning không phải để AI "nhớ" tài liệu của bạn.** Nó chủ yếu dạy phong cách và định dạng. Muốn tra cứu dữ kiện, hãy dùng RAG hoặc đưa thẳng tài liệu vào ngữ cảnh.
- **Temperature bằng 0 không đảm bảo giống hệt nhau.** Tài liệu của các hãng, gồm cả tham chiếu API của Anthropic, cảnh báo đầu ra vẫn có thể khác nhau ở mức 0. Đừng xây quy trình cần kết quả trùng từng ký tự.
- **Ngữ cảnh dài không có nghĩa là nhớ hoàn hảo.** Nhóm nghiên cứu của Liu và cộng sự thấy mô hình có thể bỏ sót chi tiết nằm giữa đầu vào dài ([bài "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agent" hay bị dùng như từ quảng cáo.** Hãy hỏi lại một câu: hệ thống tự chọn bước tiếp theo, hay chạy theo đường cố định?

Mẫu prompt để tự học bất kỳ thuật ngữ nào, thay phần trong ngoặc vuông:

```text
Tôi làm [nghề/vai trò]. Giải thích thuật ngữ "[thuật ngữ]" trong 3 phần:
1) Một câu định nghĩa bằng lời đời thường, không dùng chính từ đó.
2) Một ví dụ từ công việc của tôi.
3) Một hiểu lầm phổ biến và cách phân biệt với "[thuật ngữ dễ nhầm]".
Nếu bạn không chắc về chi tiết nào, hãy nói rõ là không chắc.
```

Chatbot cũng có thể bịa thông tin, nên hãy coi câu trả lời là bản nháp và đối chiếu với [từ điển học máy của Google](https://developers.google.com/machine-learning/glossary) hoặc [tài liệu hướng dẫn prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).

**Khi nào lời khuyên này không áp dụng:** nếu bạn chỉ dùng chatbot để hỏi đáp và viết lách thường ngày, bạn không cần phân biệt RAG với fine-tuning, cứ bỏ qua bảng trên. Định nghĩa trong bài cũng đã được giản lược, nên với bài nghiên cứu hay hợp đồng, hãy theo định nghĩa của chính văn bản đó.

## Giữ một bản tra nhanh bên cạnh

Muốn có những từ hữu ích nhất trên một trang? Hãy tải [bảng tra token miễn phí](@res:tokens) và ghi thêm các thuật ngữ của riêng bạn vào đó. Sau đó đọc [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) và [hướng dẫn prompt engineering](@guide:prompt-engineering-guide), mở sẵn bảng thuật ngữ này bên cạnh. Về thói quen an toàn, xem [dùng AI an toàn](@guide:safety).

## Những điều cần nhớ

- Gặp từ lạ thì tra ngay, lần thứ hai bạn sẽ nhớ.
- Prompt, token, cửa sổ ngữ cảnh và hiện tượng bịa thông tin đủ để giải thích hầu hết những gì người mới gặp hằng ngày.
- RAG, fine-tuning, agent và MCP là các cách khác nhau để cho mô hình thêm kiến thức hoặc khả năng.
- Định nghĩa đổi theo sản phẩm, nên hãy xác nhận chi tiết trong tài liệu chính thức.
- Dùng một từ mới một lần trong công việc của chính bạn sẽ giúp nhớ lâu.

## Câu hỏi thường gặp

### Người mới nên học thuật ngữ AI nào trước?

Hãy bắt đầu với bốn khái niệm: prompt, token, cửa sổ ngữ cảnh và hiện tượng bịa thông tin (hallucination). Chúng giải thích hầu hết những gì bạn thấy khi dùng ChatGPT, Claude hay Gemini hằng ngày. Sau đó mới đến RAG, agent và MCP khi bạn thực sự cần.

### AI, học máy và LLM khác nhau thế nào?

AI là khái niệm rộng nhất, chỉ các hệ thống làm được những việc tưởng như cần trí thông minh. Học máy là cách tạo ra AI bằng cách học từ dữ liệu. LLM là một loại mô hình học máy chuyên về ngôn ngữ, nằm bên trong hai khái niệm kia.

### AI bịa thông tin có phải là lỗi phần mềm không?

Không hẳn. Mô hình được thiết kế để sinh ra nội dung nghe hợp lý chứ không phải tra cứu sự thật, nên đôi khi nó sai một cách tự tin. Bạn giảm rủi ro bằng cách cung cấp nguồn, yêu cầu trích dẫn và tự kiểm tra các con số quan trọng.

### RAG và fine-tuning nên chọn cái nào?

Nếu vấn đề là mô hình thiếu thông tin cụ thể của bạn, RAG hoặc đính kèm tài liệu thường là bước đầu hợp lý. Fine-tuning phù hợp hơn khi bạn muốn đổi phong cách hoặc định dạng ổn định. Nhiều trường hợp chỉ cần viết prompt tốt hơn là đủ.

### Có cần học lập trình để hiểu các thuật ngữ này không?

Không. Phần lớn khái niệm hiểu được bằng ví dụ đời thường. Lập trình chỉ cần khi bạn muốn tự xây ứng dụng, còn để dùng AI hiệu quả trong công việc văn phòng thì không bắt buộc.
