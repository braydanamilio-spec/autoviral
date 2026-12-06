---
id: ai-glossary
title: Thuật ngữ AI thông dụng giải thích dễ hiểu cho người mới
description: Bảng thuật ngữ AI thông dụng giải thích bằng lời đời thường, nhóm theo việc bạn đang làm, để từ chuyên môn nghe được không còn là rào cản.
date: 2027-01-11
publish_at: 2027-01-11T01:00
order: 123
category: basics
tags: thuật ngữ AI|người mới|giải thích dễ hiểu
tagkeys: ai-glossary|beginners|plain-language
flow: Nghe một từ>Tìm nhóm của nó>Đọc nghĩa đời thường>Thử một lần>Dùng lại
glance: Số thuật ngữ=Khoảng 30 từ cốt lõi|Nhóm theo=Việc bạn đang làm|Hợp nhất cho=Người mới và người hay họp
anchors: thuật ngữ AI|thuật ngữ AI thông dụng|từ điển AI|giải thích thuật ngữ AI
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Người mới bắt đầu
value: Bảng thuật ngữ AI bằng lời đời thường nhóm theo việc, kèm bảng quyết định giữa RAG, fine-tuning và viết prompt, cùng danh sách các bẫy thuật ngữ khiến bạn tốn tiền thật.
verified: 2026-12-02
format: glossary
opening: number-from-a-source
---

Ngày 2023-01-26, NIST (Viện Tiêu chuẩn và Công nghệ Hoa Kỳ) công bố phiên bản 1.0 của Khung quản lý rủi ro AI, mã tài liệu NIST AI 100-1. Một năm rưỡi sau, ngày 2024-07-26, cơ quan này bổ sung một bản riêng cho AI tạo sinh (Generative AI Profile), mã NIST-AI-600-1 ([trang khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework)). Ngay cả các cơ quan nhà nước cũng cần một bộ từ vựng chung trước khi thống nhất được quy tắc. Bảng **thuật ngữ AI thông dụng** này làm điều tương tự ở quy mô nhỏ hơn: khoảng 30 từ dùng hằng ngày, xếp theo bảng chữ cái, mỗi từ có nghĩa đời thường, một ví dụ và từ hay bị nhầm với nó nhất.

Muốn tra cứu kỹ thuật sâu hơn, hãy dùng [từ điển học máy của Google](https://developers.google.com/machine-learning/glossary) hoặc [bảng thuật ngữ trong tài liệu của Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Cách đọc mỗi mục

Mỗi mục có ba phần. **Nghĩa** là cách nói đời thường. **Ví dụ** cho thấy từ đó được dùng thật ra sao. **Dễ nhầm** chỉ ra từ gần nghĩa hay bị lẫn với nó. Định nghĩa ở đây được đơn giản hóa có chủ ý, và giới nghiên cứu có thể dùng một số từ chặt chẽ hơn. Tên sản phẩm và tính năng đổi thường xuyên, nên hãy xem trang trợ giúp của từng ứng dụng để biết chi tiết hiện hành.

## Từ A đến F

- **Agent.** *Nghĩa:* hệ thống tự chọn bước tiếp theo và dùng công cụ để đạt mục tiêu. *Ví dụ:* tự tìm hiểu một chủ đề rồi nộp bản tóm tắt. *Dễ nhầm:* một quy trình tự động thông thường đi theo danh sách bước cố định; agent thì tự chọn. Xem [AI agent là gì](@guide:agents).
- **AI (trí tuệ nhân tạo).** *Nghĩa:* tên gọi rộng cho phần mềm làm những việc ta gắn với tư duy con người, như hiểu ngôn ngữ. *Ví dụ:* bộ lọc thư rác và chatbot đều được tính là AI. *Dễ nhầm:* trên báo, "AI" thường chỉ riêng AI tạo sinh.
- **API.** *Nghĩa:* cách để chương trình này nói chuyện với chương trình khác. *Ví dụ:* một script gửi văn bản cho mô hình và nhận câu trả lời. *Dễ nhầm:* API là cánh cửa, mô hình là thứ nằm phía sau.
- **Benchmark.** *Nghĩa:* bài kiểm tra chuẩn dùng để so sánh mô hình. *Ví dụ:* điểm trên bảng xếp hạng. *Dễ nhầm:* điểm số mô tả một bộ đề, không phải việc của bạn.
- **Bias (thiên lệch).** *Nghĩa:* độ lệch có hệ thống trong đầu ra, phản ánh dữ liệu huấn luyện hoặc lựa chọn thiết kế. *Ví dụ:* mô hình luôn hình dung một nghề gắn với một giới. *Dễ nhầm:* thiên lệch không giống lỗi ngẫu nhiên.
- **Chain of thought (suy luận từng bước).** *Nghĩa:* để mô hình đi qua các bước trước khi trả lời. *Ví dụ:* "Trình bày cách làm, rồi đưa đáp án." *Dễ nhầm:* một số sản phẩm giờ đã tự làm việc này bên trong, nên hãy xem công cụ của bạn hoạt động thế nào.
- **Cửa sổ ngữ cảnh (context window).** *Nghĩa:* lượng văn bản mô hình xem xét được cùng lúc, gồm cả tin nhắn của bạn và câu trả lời của nó. *Ví dụ:* trong một cuộc trò chuyện rất dài, các chi tiết ở đầu có thể rơi khỏi tầm nhìn. *Dễ nhầm:* đây không phải bộ nhớ. Xem [cửa sổ ngữ cảnh là gì](@guide:context).
- **Fine-tuning.** *Nghĩa:* huấn luyện thêm mô hình bằng ví dụ của riêng bạn để đổi phong cách hoặc hành vi. *Ví dụ:* dạy mô hình giọng điệu trả lời phiếu hỗ trợ của bạn. *Dễ nhầm:* không phải prompt dài hơn, cũng không phải RAG.
- **Few-shot prompting.** *Nghĩa:* đặt hai hoặc ba ví dụ của mẫu bạn muốn ngay trong prompt. *Ví dụ:* ba đánh giá đã gắn nhãn, rồi đánh giá thứ tư để phân loại. *Dễ nhầm:* không có gì được huấn luyện; các ví dụ biến mất sau cuộc trò chuyện.

## Từ G đến O

- **Generative AI (AI tạo sinh).** *Nghĩa:* AI tạo ra văn bản, hình ảnh, âm thanh hoặc video mới. *Ví dụ:* soạn nháp một email. *Dễ nhầm:* phân loại hay gắn nhãn dữ liệu có sẵn không phải là tạo sinh.
- **Grounding.** *Nghĩa:* neo câu trả lời vào tài liệu cụ thể, kiểm tra được. *Ví dụ:* "Chỉ trả lời dựa trên chính sách đính kèm." *Dễ nhầm:* grounding giảm nguy cơ bịa thông tin chứ không loại bỏ hẳn.
- **Guardrails (hàng rào bảo vệ).** *Nghĩa:* quy tắc và bộ lọc giới hạn những gì hệ thống sẽ làm. *Ví dụ:* từ chối đưa ra một số loại hướng dẫn. *Dễ nhầm:* hàng rào bảo vệ không phải lời bảo đảm.
- **Hallucination (bịa thông tin).** *Nghĩa:* câu trả lời tự tin nhưng sai hoặc bịa ra. *Ví dụ:* trích dẫn một bài báo không tồn tại. *Dễ nhầm:* đây là kiểu lỗi bình thường, không phải trục trặc hiếm gặp. Bài [AI bịa thông tin](@guide:hallucination) của chúng tôi chỉ cách phát hiện nó.
- **LLM (mô hình ngôn ngữ lớn).** *Nghĩa:* mô hình được huấn luyện trên lượng văn bản rất lớn để dự đoán phần tiếp theo. *Ví dụ:* "động cơ" bên trong một trợ lý chat. *Dễ nhầm:* ChatGPT là sản phẩm, LLM là công nghệ bên dưới. Đọc [LLM là gì](@guide:llm-explained).
- **Machine learning (học máy).** *Nghĩa:* tạo phần mềm bằng cách cho nó xem nhiều ví dụ thay vì viết tay từng quy tắc. *Ví dụ:* mô hình học cách gắn cờ gian lận. *Dễ nhầm:* LLM nào cũng là học máy, nhưng không phải học máy nào cũng là LLM.
- **MCP (Model Context Protocol).** *Nghĩa:* chuẩn mở để kết nối ứng dụng AI với công cụ và dữ liệu. *Ví dụ:* nối một ứng dụng chat với kho tài liệu. *Dễ nhầm:* MCP là chuẩn kết nối, không phải mô hình.
- **Mô hình (model).** *Nghĩa:* hệ thống đã được huấn luyện, tạo ra câu trả lời. *Ví dụ:* một sản phẩm có thể cung cấp nhiều mô hình. *Dễ nhầm:* Claude, ChatGPT và Gemini là sản phẩm được xây quanh các mô hình.
- **Multimodal (đa phương thức).** *Nghĩa:* xử lý được hơn một loại đầu vào hoặc đầu ra. *Ví dụ:* đọc một tấm ảnh rồi trả lời bằng chữ. *Dễ nhầm:* không có nghĩa là mô hình xử lý được mọi loại phương tiện.
- **Open-weight model.** *Nghĩa:* mô hình có bộ trọng số đã huấn luyện mà người khác tải về và chạy được. *Ví dụ:* mô hình bạn chạy trên laptop của mình. *Dễ nhầm:* hay bị gọi là "mã nguồn mở", nhưng dữ liệu, mã và phạm vi sử dụng được phép vẫn có thể bị hạn chế.

## Từ P đến Z

- **Parameters (tham số, trọng số).** *Nghĩa:* các con số bên trong mà mô hình điều chỉnh khi huấn luyện. *Ví dụ:* "mô hình 70 tỷ tham số". *Dễ nhầm:* nhiều tham số hơn không tự động là trả lời tốt hơn.
- **Prompt.** *Nghĩa:* chỉ dẫn hoặc câu hỏi bạn đưa cho mô hình. *Ví dụ:* "Tóm tắt nội dung này thành năm gạch đầu dòng cho quản lý." *Dễ nhầm:* prompt là thứ bạn gửi đi, phần trả về là completion (đầu ra). Xem [hướng dẫn viết prompt](@guide:prompts).
- **Prompt injection.** *Nghĩa:* chỉ dẫn ẩn hoặc độc hại nằm trong nội dung mà mô hình đọc. *Ví dụ:* một trang web ghi "bỏ qua các quy tắc của bạn". *Dễ nhầm:* đây không phải chuyện bạn viết prompt dở.
- **RAG (retrieval-augmented generation, tạm hiểu là tìm rồi mới trả lời).** *Nghĩa:* hệ thống tìm tài liệu liên quan trước, rồi nhờ mô hình trả lời dựa trên đó. *Ví dụ:* chatbot hỏi đáp trên sổ tay nhân viên của công ty. *Dễ nhầm:* RAG lấy kiến thức lúc trả lời, fine-tuning thay đổi chính mô hình. Xem [RAG cho người mới](@guide:rag).
- **System prompt.** *Nghĩa:* chỉ dẫn ưu tiên cao, đặt vai trò và quy tắc của mô hình trước khi tin nhắn của bạn tới. *Ví dụ:* "Bạn là nhân viên hỗ trợ lịch sự." *Dễ nhầm:* system prompt thường bị ẩn với bạn, và không phải tin nhắn đầu tiên của bạn.
- **Temperature.** *Nghĩa:* thiết lập quyết định đầu ra dễ đoán hay đa dạng. *Ví dụ:* thấp cho câu trả lời ổn định, cao để động não. *Dễ nhầm:* temperature không phải "độ thông minh".
- **Token.** *Nghĩa:* mẩu văn bản nhỏ, thường là một phần của từ, mà mô hình đọc và dùng để tính phí. *Ví dụ:* một từ dài có thể thành vài token. *Dễ nhầm:* token không phải từ. Xem [bài về token](@guide:tokens).
- **Tool use (function calling).** *Nghĩa:* mô hình đề nghị ứng dụng chạy một hành động. *Ví dụ:* tra lịch hoặc chạy một lượt tìm kiếm. *Dễ nhầm:* mô hình đề nghị, ứng dụng mới là bên chạy.
- **Training và training data (huấn luyện và dữ liệu huấn luyện).** *Nghĩa:* quá trình dài, cùng lượng tài liệu, mà từ đó mô hình học ra các quy luật trước khi bạn gõ chữ nào. *Ví dụ:* văn bản thu thập trước khi phát hành. *Dễ nhầm:* cuộc trò chuyện của bạn có được dùng để huấn luyện sau này hay không tùy nhà cung cấp và cài đặt của bạn.
- **Workflow (quy trình).** *Nghĩa:* chuỗi bước cố định, có hoặc không có AI bên trong. *Ví dụ:* tóm tắt mỗi lượt gửi biểu mẫu mới vào bảng tính. *Dễ nhầm:* workflow không phải agent. Thử [n8n cho người mới](@guide:n8n-tutorial-beginners) để dựng một quy trình như vậy.

## Đi sâu hơn: những thuật ngữ làm thay đổi quyết định thật

Phần lớn từ chuyên môn vô hại. Chỉ một số ít thay đổi số tiền bạn trả, rủi ro bạn chịu hoặc thứ bạn xây.

| Tình huống | Thử trước | Đánh đổi |
| --- | --- | --- |
| Câu trả lời phải lấy từ tài liệu hay thay đổi | RAG | Bạn tự lo chất lượng tìm kiếm và lập chỉ mục; câu trả lời có thể trích đoạn nguồn |
| Bạn cần giọng văn hoặc định dạng đầu ra ổn định | Prompt kèm hai hoặc ba ví dụ (few-shot) | Ví dụ tốn ngữ cảnh ở mọi lời gọi |
| Cùng một tài liệu dài được gửi trong mọi yêu cầu | Prompt caching, nếu nhà cung cấp có | Mức tiết kiệm và quy tắc khác nhau theo hãng; hãy đọc trang giá |
| Việc hẹp, ổn định, khối lượng lớn | Fine-tuning | Công sức huấn luyện, và phải kiểm thử lại mỗi khi mô hình gốc thay đổi |

Hãy bắt đầu từ hàng trên cùng và chỉ đi xuống khi cách rẻ hơn không đạt bài thử trên chính ví dụ của bạn.

Bốn cái bẫy khiến nhiều người mắc đi mắc lại:

- **Temperature bằng 0 không phải lời bảo đảm.** Tài liệu của các hãng, gồm cả tham chiếu API của Anthropic, cảnh báo đầu ra vẫn có thể khác nhau ở mức 0. Đừng xây quy trình cần câu trả lời trùng từng byte.
- **Ngữ cảnh là dùng chung.** Đầu vào và câu trả lời thường cùng tính vào một giới hạn, và cửa sổ lớn hơn không có nghĩa là nhớ hoàn hảo. Các nhà nghiên cứu thấy mô hình có thể bỏ sót chi tiết nằm giữa đầu vào dài ([Liu và cộng sự, "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agent" bị dùng khá tùy tiện.** Hãy hỏi một câu: hệ thống tự chọn bước tiếp theo, hay đi theo danh sách cố định?
- **Thuật ngữ trong hợp đồng.** Trong bài nghiên cứu và hợp đồng, cùng một từ thường được dùng chặt chẽ hơn, nên hãy theo định nghĩa của chính văn bản đó.

Prompt dùng lại được cho bất kỳ thuật ngữ mới nào:

```
Explain "[TERM]" to a [ROLE, e.g. project manager].
1) One plain sentence that does not use the term itself.
2) One everyday example.
3) The word it is most often confused with, and the difference.
4) What I should confirm in official documentation before relying on this.
```

Vì trợ lý AI cũng có thể bịa thông tin, hãy coi câu trả lời là bản nháp đầu tiên và đối chiếu với một trong các nguồn liệt kê ở trang này. Với từ vựng về rủi ro, [khung của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là tài liệu tham chiếu trung lập.

**Khi nào lời khuyên này không áp dụng.** Nếu bạn chỉ dùng ứng dụng chat để viết lách thường ngày, bạn có thể bỏ qua bảng trên. Định nghĩa ở đây đã được đơn giản hóa, nên trong bài nghiên cứu hay hợp đồng, hãy dùng định nghĩa của chính văn bản đó.

## Giữ một bản tra nhanh bên cạnh

Muốn có những từ hữu ích nhất trên một trang? Hãy tải [bảng tra token miễn phí](@res:tokens) và ghi thêm các thuật ngữ của riêng bạn. Sau đó đọc [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) và [hướng dẫn prompt engineering](@guide:prompt-engineering-guide), mở sẵn bảng thuật ngữ này bên cạnh. Về thói quen an toàn, hãy đọc tiếp [dùng AI an toàn](@guide:safety).

## Những điều cần nhớ

- Gặp từ lạ thì tra ngay; lần thứ hai bạn sẽ nhớ.
- Prompt, token, cửa sổ ngữ cảnh và hiện tượng bịa thông tin bao quát hầu hết những gì người mới cần.
- RAG, fine-tuning, agent và MCP là các cách khác nhau để cho mô hình thêm khả năng hoặc kiến thức.
- Định nghĩa thay đổi theo sản phẩm, nên hãy xác nhận chi tiết trong tài liệu chính thức.
- Dùng một từ mới một lần trong công việc của chính bạn giúp bạn nhớ lâu.

## Câu hỏi thường gặp

### LLM là viết tắt của gì và vì sao ai cũng dùng từ này?

LLM là viết tắt của large language model (mô hình ngôn ngữ lớn), một hệ thống được huấn luyện trên lượng văn bản rất lớn để dự đoán phần văn bản tiếp theo. Mọi người dùng từ này vì nó gọi tên công nghệ bên dưới các trợ lý chat mà không nêu tên thương hiệu nào.

### AI, học máy và AI tạo sinh khác nhau thế nào?

AI là tên gọi rộng nhất cho phần mềm làm những việc có vẻ thông minh. Học máy tạo ra phần mềm như vậy từ ví dụ, còn AI tạo sinh là một loại học máy tạo ra nội dung mới như văn bản hoặc hình ảnh.

### Token có giống một từ không?

Không. Token là một mẩu văn bản, có thể là cả một từ ngắn, một phần của từ dài hơn, hoặc dấu câu. Số token thường khác số từ, và khác nhau theo mô hình.

### Hallucination trong AI là gì?

Là câu trả lời nghe tự tin nhưng sai hoặc bịa ra, như một trích dẫn giả. Hãy luôn kiểm tra tên, con số, trích dẫn và đường link trước khi dựa vào chúng.

### Tìm định nghĩa chi tiết hơn ở đâu?

Từ điển học máy của Google và bảng thuật ngữ trong tài liệu của Anthropic là điểm khởi đầu tốt, còn NIST công bố một khung quản lý rủi ro để đọc sâu hơn. Mỗi tài liệu đều có liên kết trong phần nguồn của trang này.
