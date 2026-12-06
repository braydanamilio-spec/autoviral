---
id: compare
title: ChatGPT, Claude hay Gemini: chọn trợ lý AI theo nhu cầu
description: Chọn trợ lý AI theo tiêu chí: tác vụ, ngữ cảnh, quyền riêng tư, mô hình giá, hệ sinh thái, kèm bài thử 3 tác vụ thật và bảng chấm điểm.
date: 2026-11-26
order: 9
related: context, prompts, free-workflow
sources: Anthropic - Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Liu et al. - Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic Privacy Center - Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;OpenAI Help - Data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;Google Gemini Help - Gemini Apps Activity|https://support.google.com/gemini/answer/13594961;;Model Context Protocol|https://modelcontextprotocol.io/;;Anthropic - Models overview và giá|https://platform.claude.com/docs/en/about-claude/models/overview;;OpenAI - Models (API docs)|https://developers.openai.com/api/docs/models;;Gemini models|https://aistudio.google.com/docs/models;;NIST - AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework;;Claude - gói và giá|https://claude.com/pricing;;Claude API - bảng giá|https://platform.claude.com/docs/en/about-claude/pricing;;ChatGPT - các gói|https://chatgpt.com/pricing;;Google AI - các gói Gemini|https://gemini.google/us/subscriptions/?hl=en
verified: 2026-12-06
value: Bảng chấm điểm có trọng số kèm ví dụ thực hành, checklist chép dùng ngay về xử lý dữ liệu cho trang quyền riêng tư của từng hãng, và danh sách những cách bài thử trợ lý cá nhân đi sai.
format: head-to-head
opening: question
---

Khi cả ba trợ lý đều trả lời trôi chảy, bạn đang so sánh cái gì? Không phải độ trôi chảy, vì cả ba đều có. Sự khác biệt thật nằm ở năm chỗ, và phần lớn phụ thuộc vào bạn chứ không phải sản phẩm. Mô hình, giới hạn và gói dịch vụ của OpenAI, Anthropic và Google cũng thay đổi liên tục, nên mọi bảng xếp hạng cố định, kể cả của chúng tôi, đều nhanh lỗi thời. Vì vậy, bài này đưa ra tiêu chí trước, rồi kết luận cách đánh giá từng tiêu chí, sau đó là bảng "chọn khi nào". Cuối cùng là một bài thử trong một giờ, để quyết định cuối cùng dựa trên bằng chứng của chính bạn.

## Bảng tiêu chí tổng quan

| Tiêu chí | So sánh cái gì | Câu trả lời nằm ở đâu | Ai quyết định |
| --- | --- | --- | --- |
| Độ phù hợp với tác vụ | Giọng văn, cấu trúc, mức làm đúng hướng dẫn trên việc của bạn | Bài thử song song của bạn | Bạn |
| Ngữ cảnh và tệp | Dung lượng đầu vào, quy tắc tệp, hành vi khi vượt giới hạn | Trang mô hình của [Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI](https://developers.openai.com/api/docs/models), [Gemini](https://aistudio.google.com/docs/models) | Tài liệu của bạn |
| Riêng tư và dữ liệu | Công tắc huấn luyện, thời hạn lưu, chat tạm thời, khác biệt giữa các gói | [OpenAI data controls](https://help.openai.com/en/articles/7730893-data-controls-faq), [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training), [Gemini Apps Activity](https://support.google.com/gemini/answer/13594961) | Dữ liệu của bạn và nơi làm việc |
| Mô hình giá | Giới hạn gói miễn phí, thuê bao hay theo mức dùng, chat và API tính riêng | Trang giá hiện hành | Khối lượng dùng của bạn |
| Hệ sinh thái | Connector, ứng dụng, API, bộ công cụ bạn đang dùng hằng ngày | Tài liệu tích hợp của từng sản phẩm | Công cụ hằng ngày của bạn |

Hãy đọc bảng như một tấm bản đồ, không phải bảng điểm. Không hàng nào có người thắng vĩnh viễn.

## Kết luận theo từng tiêu chí

**Độ phù hợp với tác vụ: không có người thắng chung, và chúng tôi không giả vờ là có.** Các trợ lý khác nhau về giọng văn, mức bám hướng dẫn và cách xử lý loại tài liệu của bạn. Khác biệt này có thật nhưng mang tính cá nhân. Một bài benchmark về câu đố gần như không cho biết trợ lý nào viết email đúng giọng của bạn. Kết luận: chỉ tác vụ của chính bạn mới trả lời được (xem bài thử bên dưới).

**Ngữ cảnh và tệp: khớp con số với tài liệu của bạn.** [Cửa sổ ngữ cảnh](@guide:context) là lượng văn bản mô hình xem được cùng lúc. Cửa sổ lớn không mặc định tốt hơn: đầu vào dài tốn nhiều [token](@guide:tokens) hơn, có thể làm phản hồi chậm hơn, và mô hình dùng thông tin trong đầu vào rất dài kém ổn định hơn. Hãy kiểm tra thêm xem ứng dụng chat và API có giới hạn khác nhau không. Kết luận: chọn kích thước mà tài liệu thật của bạn cần, đừng chạy theo con số lớn nhất.

**Riêng tư: hòa về nguyên tắc, khác nhau ở cài đặt.** Mỗi nhà cung cấp có tài liệu riêng về công tắc huấn luyện và cách xử lý chat tạm thời, và quy tắc thường khác giữa gói miễn phí, trả phí, nhóm và doanh nghiệp. Tài khoản công việc hoặc trường học thường chặt hơn tài khoản cá nhân. Kết luận: sản phẩm tốt hơn là sản phẩm mà bạn đã đọc tài liệu hiện hành và đã chỉnh cài đặt. Nếu tổ chức của bạn có chính sách, hãy theo chính sách trước.

**Giá: so cách tính tiền, không so con số quảng cáo.** Thuê bao cố định dễ dự đoán. Tính theo mức dùng có thể rẻ hơn với việc nhẹ hoặc tự động hóa. Gói chat thường không bao gồm quyền dùng API. Kết luận: hãy tính theo khối lượng dùng của bạn (xem ví dụ tính tiền ở phần Đi sâu hơn bên dưới).

**Hệ sinh thái: thường là yếu tố quyết định thật sự.** Câu trả lời hay đến đâu cũng phí nếu bạn phải sao chép rồi dán năm lần. Nếu cả ngày bạn ở trong một bộ công cụ làm việc, hãy xem trợ lý của bộ đó đã tích hợp sẵn chưa. Nếu bạn xây sản phẩm, hãy so API, SDK và chuẩn kết nối như [MCP](@guide:mcp). Kết luận: độ tích hợp với công cụ đang dùng thường quyết định sự dễ chịu hằng ngày hơn chất lượng mô hình thuần túy.

## Chọn A, B hay C khi nào

Bảng dưới ghép hoàn cảnh với thứ cần cân nhắc, không gắn tên hãng, để vẫn dùng được khi sản phẩm thay đổi. Lựa chọn cụ thể theo hãng, có ghi ngày, nằm ở phần "Khuyến nghị theo nhu cầu" ngay sau.

| Hoàn cảnh của bạn | Nghiêng về trợ lý có... | Đánh đổi |
| --- | --- | --- |
| Thỉnh thoảng viết lách, hỏi đáp | Gói miễn phí rộng rãi và giao diện bạn thấy dễ dùng nhất | Giới hạn tin nhắn, chậm lúc đông |
| Báo cáo dài, hợp đồng, bản ghi cuộc họp | Nhận được tệp dài nhất của bạn mà không bị cắt | Nhiều token thì tốn tiền hơn, và thông tin có thể không được dùng đều |
| Cả ngày làm trong một bộ văn phòng | Trợ lý tích hợp sẵn trong bộ đó | Bạn bị gắn chặt vào một hệ sinh thái |
| Dữ liệu nhạy cảm hoặc có quy định | Điều khoản dữ liệu theo gói và công cụ quản trị kiểm chứng được | Gói doanh nghiệp đắt hơn |
| Đang xây ứng dụng | Giá API mỗi token tốt hơn và có SDK cho ngôn ngữ của bạn | Gói chat không bao gồm dùng API |
| Muốn ý kiến thứ hai cho việc quan trọng | Nhà cung cấp khác với trợ lý chính | Phải quản lý hai tài khoản, kèm quy tắc dữ liệu nào được đưa vào đâu |

Dùng nhiều hơn một trợ lý là hợp lý. Nhiều người giữ một trợ lý chính và một trợ lý phụ cho một số việc riêng, và gói miễn phí giúp thử cách này gần như không tốn gì. [Quy trình công cụ AI miễn phí](@guide:free-workflow) cho thấy một cách kết hợp. Nếu bạn quan tâm riêng đến lập trình, xem [ChatGPT hay Claude để lập trình](@guide:chatgpt-vs-claude-coding); còn chọn cỡ mô hình trong cùng một hãng thì xem [chọn mô hình AI nào](@guide:choosing-an-ai-model).

## Khuyến nghị theo nhu cầu

Nhiều bạn chỉ muốn một câu trả lời rõ ràng, nên phần này đưa ra lựa chọn cụ thể. Nhưng hãy đọc nhãn trước: **chúng tôi KHÔNG chạy bài thử đối đầu giữa ba trợ lý.** Mỗi lựa chọn dưới đây chỉ dựa trên trang gói và trang giá chính thức của từng hãng, đọc ngày 6/12/2026, cộng với các dữ kiện đã có nguồn trong bài. "Chọn" ở đây nghĩa là "gói được công bố khớp nhu cầu nhất trên giấy", không phải "trả lời hay hơn". Giá và nội dung gói đổi thường xuyên, hãy mở trang gốc trước khi trả tiền.

| Nhu cầu | Chọn | Lý do (trang của hãng, kiểm 6/12/2026) | Đánh đổi |
| --- | --- | --- | --- |
| Gói miễn phí | Trên giấy chưa có lựa chọn rõ: cứ thử cả ba | [Trang gói Gemini](https://gemini.google/us/subscriptions/?hl=en) chỉ ghi gói Free có "Access to Gemini" và 15 GB lưu trữ, không nêu tên mô hình. [Claude Free](https://claude.com/pricing) không có Opus, không có Claude Code và ghi "limited usage" theo mỗi 5 giờ và mỗi tuần; [ChatGPT Free](https://chatgpt.com/pricing) ghi GPT-6 Luna với ngữ cảnh 27K cho chế độ Instant và Codex giới hạn. | Không hãng nào công bố trần tin nhắn của gói Free, bạn chỉ biết khi chạm giới hạn. |
| Lập trình | Claude Pro | [Claude Pro](https://claude.com/pricing) (20 USD trả theo tháng) có Claude Code; Claude Free thì không. ChatGPT Plus cũng có Codex, nhưng giá không hiện trên trang chúng tôi tải về. | ChatGPT (Codex, giới hạn ở gói Free) và Google (Antigravity, giới hạn ở gói Free và AI Plus) cũng kèm agent lập trình; hãy chọn theo trình soạn thảo và repo của bạn. Xem [ChatGPT hay Claude để lập trình](@guide:chatgpt-vs-claude-coding). |
| Tài liệu dài | Claude | [Trang gói Claude](https://claude.com/pricing) ghi cửa sổ ngữ cảnh tới 1M (tùy mô hình) ở mọi gói, kể cả gói Free. ChatGPT ghi 256K (Plus) đến 400K (Pro) cho chế độ suy luận; trang gói Gemini có ghi cửa sổ ngữ cảnh 1 triệu token nhưng không nói rõ gói nào được dùng. | Cửa sổ lớn vẫn tốn token; hãy cắt bớt phần không cần dán vào. |
| Riêng tư và kiểm soát dữ liệu | Claude Team, hoặc gói mà công ty bạn đã duyệt | [Trang gói Claude](https://claude.com/pricing) ghi gói Team và Enterprise mặc định không dùng dữ liệu để huấn luyện. Gói cá nhân của Claude và ChatGPT đều theo kiểu tự tắt (opt-out). | Gói cá nhân cần bạn tự tắt huấn luyện; gói doanh nghiệp đắt hơn mỗi người dùng. |
| Hệ sinh thái | Gemini nếu bạn sống trong Google Workspace | [Google AI Pro](https://gemini.google/us/subscriptions/?hl=en) ghi có Gemini trong Docs, Sheets, Drive và Slides. Claude Pro ghi tích hợp Microsoft 365, nên công ty dùng Microsoft nên thử cả Claude. | Tích hợp sâu thì gắn chặt vào một hãng. |
| Giá | Google AI Plus nếu muốn gói trả phí rẻ nhất; Claude Pro hoặc Google AI Pro ở mức khoảng 20 USD | Trang Mỹ của Google ghi AI Plus 4,99 USD và AI Pro 19,99 USD mỗi tháng; [trang gói không chọn vùng](https://gemini.google/subscriptions/) khi chúng tôi mở thì hiện AI Plus 132.000 ₫ và AI Pro 489.000 ₫. Claude ghi Pro 20 USD theo tháng hoặc 17 USD/tháng khi trả theo năm. | Giá ChatGPT không hiện trong lần tải của chúng tôi nên không xếp hạng được; giá theo vùng khác nhau. |

Cách dùng bảng: tìm nhu cầu quan trọng nhất, mở gói miễn phí hoặc gói tháng của lựa chọn đó, rồi chạy bài thử 3 tác vụ bên dưới trước khi mua gói năm. Nếu hai nhu cầu kéo về hai phía, hàng hệ sinh thái thường thắng trong dùng hằng ngày.

## Bài thử 3 tác vụ song song

Bài thử mất khoảng một giờ và dùng bằng chứng thay cho cảm tính.

1. Chọn ba tác vụ thật trong công việc: một tác vụ viết, một tác vụ phân tích hoặc tóm tắt, một tác vụ dùng tệp hoặc đầu vào dài.
2. Viết một prompt cho mỗi tác vụ và giữ y nguyên giữa các trợ lý (xem [viết prompt tốt hơn](@guide:prompts)).
3. Chạy từng prompt trên từng trợ lý, đúng gói bạn sẽ trả tiền. Lưu kết quả.
4. Chấm 1 đến 5, tốt nhất là chấm mù: nhờ một người bạn xáo tên tệp để bạn không biết trợ lý nào viết gì.
5. Làm thêm một lượt với yêu cầu tiếp nối như "rút gọn và trang trọng hơn" để xem mỗi trợ lý chỉnh sửa tốt đến đâu.

| Tiêu chí (1-5) | Trợ lý A | Trợ lý B | Trợ lý C |
| --- | --- | --- | --- |
| Độ chính xác nội dung | | | |
| Làm theo hướng dẫn | | | |
| Hợp văn phong | | | |
| Xử lý tệp hoặc độ dài của tôi | | | |
| Tốc độ và độ dễ dùng | | | |
| Mức yên tâm về riêng tư | | | |
| Phù hợp chi phí | | | |

Hãy kiểm tra dữ kiện ở mọi kết quả. Câu trả lời tự tin chưa chắc đúng, như bài về [AI bịa thông tin](@guide:hallucination) đã giải thích.

## Đi sâu hơn: tính tiền và những cái bẫy thiên lệch

### Ví dụ tính tiền (nêu rõ giả định)

Giả sử bạn tóm tắt báo cáo qua API. Giả định: mỗi báo cáo 15.000 token đầu vào và 1.000 token đầu ra, 100 báo cáo mỗi tháng, giá 2 USD cho mỗi triệu token vào và 10 USD cho mỗi triệu token ra, đúng với mức [trang giá của Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) ghi cho Claude Sonnet 5.5 (kiểm ngày 6/12/2026). Đầu vào: 15.000 × 100 = 1,5 triệu token = 3,00 USD. Đầu ra: 1.000 × 100 = 0,1 triệu token = 1,00 USD. Tổng khoảng 4 USD mỗi tháng. Hãy thay bằng giá hiện hành của từng ứng viên và số token thật của bạn (xem [token là gì](@guide:tokens)). Với việc nhẹ, API có thể rẻ hơn thuê bao; với việc tương tác nhiều, gói cố định có thể lợi hơn.

### Điểm làm lệch kết quả khi so sánh

Tài liệu của [Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) nói cửa sổ lớn hơn không tự động tốt hơn, và nghiên cứu [Lost in the Middle](https://arxiv.org/abs/2307.03172) thấy mô hình thường dùng tốt thông tin ở đầu hoặc cuối đầu vào hơn ở giữa. Vì vậy khi thử tài liệu dài, hãy đặt thông tin quan trọng ở đầu hoặc cuối. Ngoài ra:

- Dùng prompt khác nhau, hoặc hạng mô hình khác nhau, cho mỗi trợ lý.
- Chỉ xét câu trả lời đầu tiên, bỏ qua bước yêu cầu chỉnh sửa.
- Coi câu trả lời dài là câu trả lời tốt.
- So gói miễn phí của hãng này với gói trả phí của hãng kia.
- Quên rằng sản phẩm đổi: ghi ngày và gói bên cạnh mỗi điểm số.

Trước khi dán tài liệu thật vào bất kỳ trợ lý nào, hãy ghi lại câu trả lời cho từng nhà cung cấp, kèm ngày kiểm tra:

```
Nhà cung cấp: {tên}   Gói: {miễn phí/trả phí/công việc}   Ngày kiểm: {YYYY-MM-DD}
- Tắt huấn luyện ở đâu? {đường dẫn trong Settings}
- Chat tạm thời: có/không, lưu bao lâu? {...}
- Có người xem lại hội thoại không, xóa rồi có còn không? {...}
```

Nếu nơi làm việc hỏi vì sao bạn chọn công cụ này, [khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) (tự nguyện) cho bạn bộ từ vựng để trình bày.

**Khi nào lời khuyên này không áp dụng.** Nếu tổ chức đã quy định một công cụ được duyệt, hoặc chỉ một sản phẩm được phép dùng với dữ liệu của bạn, việc so sánh không còn ý nghĩa. Nếu bạn chỉ chat vài lần mỗi tuần, bỏ ra một giờ thử nghiệm là quá công; hãy dùng gói miễn phí và đổi khi thấy vướng.

Muốn có bảng chấm điểm dùng lại được? Hãy tải [checklist so sánh](@res:free-workflow) miễn phí và thử hai trợ lý với cùng một bộ prompt.

## Những điều cần nhớ

- Bảng xếp hạng và bảng tính năng nhanh lỗi thời; tiêu chí và bài thử của chính bạn thì không.
- Đánh giá năm điều: độ phù hợp với tác vụ, ngữ cảnh, cài đặt riêng tư, mô hình giá và hệ sinh thái.
- Thử ba tác vụ thật của bạn song song với prompt giống nhau và chấm điểm.
- Đọc tài liệu hiện hành của từng nhà cung cấp về giới hạn, gói và chính sách dữ liệu.
- Dù chọn trợ lý nào, hãy kiểm chứng dữ kiện và tránh dán dữ liệu nhạy cảm khi chưa hiểu cài đặt.

## Nguồn

Kiểm tra lần cuối: 2026-12-06 (trang gói và giá), 2026-12-02 (các nguồn còn lại).

- [Claude - gói và giá](https://claude.com/pricing)
- [Claude API - bảng giá](https://platform.claude.com/docs/en/about-claude/pricing)
- [ChatGPT - các gói](https://chatgpt.com/pricing)
- [Google AI - các gói Gemini](https://gemini.google/us/subscriptions/?hl=en)
- [Anthropic - Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic - Models overview và giá](https://platform.claude.com/docs/en/about-claude/models/overview)
- [OpenAI - Models (API docs)](https://developers.openai.com/api/docs/models)
- [Gemini models](https://aistudio.google.com/docs/models)
- [Liu et al. - Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic Privacy Center - Is my data used for model training?](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)
- [OpenAI Help - Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [Google Gemini Help - Gemini Apps Activity](https://support.google.com/gemini/answer/13594961)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [NIST - AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Câu hỏi thường gặp

### Trợ lý nào là tốt nhất?

Không có đáp án chung, vì "tốt nhất" tùy vào tác vụ, ngân sách và nhu cầu riêng tư của bạn. Bảng "Khuyến nghị theo nhu cầu" cho bạn điểm xuất phát theo từng nhu cầu, dựa trên trang của chính các hãng; sau đó hãy chạy bài thử 3 tác vụ với công việc thật và để điểm số quyết định.

### Gói trả phí có đáng không?

Hãy thử gói miễn phí trước và ghi lại chỗ bị giới hạn, như số tin nhắn hoặc dung lượng tệp. Nếu những giới hạn đó cản trở việc thật, gói trả phí có thể hợp lý. Hãy xem chi tiết gói hiện hành của nhà cung cấp trước khi quyết định.

### Sau này tôi có đổi trợ lý được không?

Được. Hãy lưu những prompt hay nhất vào một tài liệu để dùng lại ở bất cứ đâu. Việc xuất hoặc xóa các cuộc trò chuyện cũ tùy từng sản phẩm, nên hãy xem phần cài đặt.

### Cửa sổ ngữ cảnh lớn hơn có cho câu trả lời tốt hơn không?

Không nhất thiết. Nó cho phép bạn đưa vào nhiều tài liệu hơn, nhưng đầu vào quá dài tốn kém hơn và có thể được xử lý kém ổn định hơn. Hãy dùng kích thước đúng với nhu cầu.

### Dán tài liệu công việc vào có an toàn không?

Tùy sản phẩm, gói dịch vụ và quy định của tổ chức bạn. Hãy đọc cài đặt dữ liệu và quyền riêng tư, tuân thủ chính sách nơi làm việc, và xóa chi tiết nhạy cảm khi không chắc.
