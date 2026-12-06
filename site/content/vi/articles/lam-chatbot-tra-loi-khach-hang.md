---
title: Làm chatbot trả lời khách hàng đơn giản cho cửa hàng
seo_title: Làm chatbot trả lời khách hàng cho shop nhỏ
description: Làm chatbot trả lời khách hàng bằng Python thuần cho shop hoặc website: câu trả lời đã duyệt, chuyển người khi cần, có bài thử và giới hạn rõ.
tags: chatbot|cửa hàng online|Python
tagkeys: chatbot|small-business|python
flow: Gom câu hỏi>Chọn việc chuyển người>Chạy mã>Cố tình thử sai>Đưa cho khách dùng
glance: Cần=thư viện chuẩn Python|Trả lời=chữ đã duyệt|Khi không chắc=hỏi lại hoặc chuyển người
anchors: làm chatbot trả lời khách hàng|chatbot cho cửa hàng|chatbot trả lời tự động cho shop|chatbot chuyển cho nhân viên
level: Người mới
value: Bộ khớp từ khóa tiếng Việt chạy được, xử lý không dấu, có ca hòa điểm và chuyển người, nêu rõ chỗ hỏng.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-15
publish_at: 2027-03-15T01:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Khách nhắn lúc khuya hỏi shop có giao hàng không, và đến sáng mới có người trả lời. Với cửa hàng nhỏ, bạn có thể **làm chatbot trả lời khách hàng** theo cách đơn giản: giữ một danh sách câu trả lời đã duyệt, ghép câu hỏi với một câu trong đó, còn lại chuyển cho người. Bot này không cần mô hình ngôn ngữ, và không thể tự bịa chính sách đổi trả, vì nó chỉ lặp lại chữ bạn viết.

Dưới đây là cách dựng bằng Python thuần, kiểm thử, rồi cân nhắc đưa ra cho khách dùng.

## Chọn loại bot

| Loại | Cách trả lời | Rủi ro chính |
| --- | --- | --- |
| Nút bấm theo menu | Khách chọn mục | Không xử lý được câu tự do |
| Khớp từ khóa (bài này) | Tìm câu đã duyệt gần nhất | Hiểu sai cách nói lạ |
| Mô hình ngôn ngữ đọc tài liệu | Tự viết câu mới | Có thể nói điều không đúng |

Hãy bắt đầu bằng loại đơn giản nhất mà vẫn lo được các câu hay gặp. Nếu sau này thêm mô hình, hãy đọc trước vì sao [AI bịa thông tin](@guide:hallucination).

## Bước 1: gom câu hỏi thật

Xem lại những tin nhắn bạn được phép dùng và chia nhóm. Xóa tên, số điện thoại, địa chỉ. Giờ mở cửa, giao hàng, đổi trả, thanh toán là các nhóm thường thấy, nhưng hãy theo đúng điều khách của bạn hỏi.

Mỗi nhóm viết một câu trả lời được chủ shop duyệt, ngắn gọn và có đủ thông tin. Những thứ hay thay đổi như tồn kho hay trạng thái đơn thì đừng viết thành câu trả lời cố định.

## Bước 2: định rõ việc nào phải có người

Viết danh sách này trước khi viết mã:

- tranh chấp tiền bạc, hoàn tiền;
- hàng hỏng hoặc thất lạc;
- khách bực hoặc khiếu nại;
- chuyện liên quan sức khỏe, an toàn, pháp lý;
- khách muốn gặp người thật;
- câu bot không khớp được rõ ràng.

Tin chuyển tiếp phải tới tay một người cụ thể. Hãy báo khách khi nào sẽ có phản hồi, và nhớ kiểm tra hàng chờ.

## Bước 3: chạy mã

Lưu thành `faq_bot.py` rồi chạy `python3 faq_bot.py`. Chỉ dùng thư viện chuẩn. Cửa hàng và chính sách trong mã là giả định.

```python
import re
import unicodedata

# Dữ liệu cửa hàng giả định. Thay bằng câu trả lời thật đã được duyệt.
FAQ = {
    "gio": ("giờ mở cửa đóng cửa mấy giờ",
            "Shop mở từ 9:00 đến 18:00, thứ Hai đến thứ Bảy."),
    "giao": ("giao hàng ship vận chuyển bao lâu nhận",
             "Giao hàng thường mất 2 đến 4 ngày làm việc."),
    "doi": ("đổi trả size cỡ chật rộng",
            "Shop nhận đổi trả hàng chưa dùng trong 14 ngày, kèm hóa đơn."),
    "tien": ("thanh toán chuyển khoản thẻ cod tiền mặt",
             "Shop nhận chuyển khoản, thẻ và tiền mặt khi nhận hàng."),
}
HUMAN = ["hoàn tiền", "khiếu nại", "bị rách", "bị vỡ", "bị hỏng", "bực", "nhân viên"]
HANDOFF = "Mình chuyển cho nhân viên nhé. Bạn để lại mã đơn giúp mình."
UNSURE = "Mình chưa hiểu rõ. Bạn hỏi về giờ mở cửa, giao hàng, đổi trả, thanh toán, hoặc gõ 'nhân viên'."


def plain(text):
    # bỏ dấu để "giao hang" khớp với "giao hàng"
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", text))


def reply(message):
    cleaned = plain(message)
    if any(f" {plain(p)} " in f" {cleaned} " for p in HUMAN):
        return "chuyen", HANDOFF
    asked = set(cleaned.split())
    scores = {k: len(asked & set(plain(keys).split())) for k, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [k for k, s in scores.items() if s == best]
    if best < 2 or len(winners) > 1:
        return "khongro", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("Shop mở cửa mấy giờ?", "gio"),
    ("giao hang bao lau vay shop", "giao"),
    ("Mình muốn đổi size", "doi"),
    ("Thanh toán bằng thẻ được không?", "tien"),
    ("Áo bị rách rồi", "chuyen"),
    ("Cho mình hoàn tiền", "chuyen"),
    ("Shop có gói quà không?", "khongro"),
    ("Alo", "khongro"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("đạt", len(TESTS), "câu thử")
```

Hàm `plain` chuyển chữ thường và bỏ dấu bằng module [`unicodedata`](https://docs.python.org/3/library/unicodedata.html), riêng chữ "đ" được thay tay. `reply` tìm cụm từ cần chuyển người trước. Sau đó đếm từ khóa trùng, và chỉ trả lời khi một chủ đề thắng với ít nhất hai từ. Tiếng Việt viết rời từng âm tiết, nên một âm tiết trùng chưa nói lên gì. Trong đoạn mã này, trường hợp chưa rõ chỉ gửi một tin nhắn, nên bản dùng thật cần đưa cả cuộc trò chuyện đó vào hàng chờ của nhân viên. Bỏ dấu còn khiến "bực" trùng với "bức" (như "bức ảnh"), nên hãy thử kỹ các từ chuyển người.

## Bước 4: cố tình làm bot trả lời sai

Tám câu thử chỉ cho biết tám câu đó chạy đúng như mong đợi. Chúng không nói được bot trả lời đúng thường xuyên đến đâu với khách thật. Hãy thử gõ sai, viết tắt như "ko", "bn", hỏi hai việc một lúc, hoặc câu phủ định như "mình không muốn đổi size". Câu cuối vẫn nhận câu trả lời đổi trả, vì đếm từ không hiểu nghĩa. Bỏ dấu cũng khiến vài từ khác nghĩa trở thành giống nhau.

Mỗi lần thấy sai, thêm câu đó vào `TESTS`, rồi chỉnh từ khóa đến khi mọi câu đều đạt. Đây cũng là thói quen của [bộ câu hỏi đánh giá nhỏ](@guide:llm-eval). Định kỳ xem các câu không khớp: chúng cho biết còn thiếu câu trả lời nào.

Đừng lấy các từ quá phổ biến như "shop", "mình", "không" làm từ khóa, vì chúng làm tăng điểm cho chủ đề sai.

## Bước 5: đưa ra cho khách

Đoạn mã chưa có khung chat. Có ba hướng: dùng tính năng trả lời tự động của nền tảng khách đang nhắn, dùng dịch vụ khung chat cho website, hoặc tự làm một dịch vụ web nhỏ gọi hàm `reply`. Hãy xem nền tảng cho phép gì và quy định ra sao trước khi nối. Nếu tự nối, nên học [API là gì](@guide:what-is-api) và [xác minh webhook](@guide:webhook).

Dù chọn hướng nào:

- nói ngay đầu cuộc trò chuyện rằng đây là trợ lý tự động;
- luôn có cách thấy rõ để gặp người;
- không hỏi mật khẩu, số thẻ hay giấy tờ tùy thân trong khung chat;
- chỉ lưu tin nhắn thật sự cần, và giới hạn người được đọc.

Về việc công khai, [Điều 50 của Đạo luật AI của Liên minh châu Âu](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) quy định nhà cung cấp phải thiết kế hệ thống AI tương tác trực tiếp với con người sao cho người dùng được biết họ đang làm việc với AI, trừ khi điều đó đã hiển nhiên. Một bộ khớp từ khóa có được coi là hệ thống AI không, và nơi bạn bán hàng áp dụng quy định nào, bài này không trả lời. Báo cho khách biết là trả lời tự động vẫn là mặc định hợp lý. Đây không phải tư vấn pháp lý.

## Nếu sau này thêm mô hình ngôn ngữ

Mô hình hiểu được nhiều cách nói hơn, nhưng cũng kéo theo những kiểu lỗi mới. Tài liệu [giảm bịa thông tin](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) của Anthropic khuyên cho phép mô hình nói thẳng là nó không biết. OWASP mô tả [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): đầu vào làm mô hình hành xử ngoài ý muốn, và cho rằng chưa rõ có cách phòng nào tuyệt đối hay không. Các biện pháp giảm thiểu gồm hạn chế quyền của mô hình và bắt người duyệt việc rủi ro cao.

Một thiết kế thận trọng sẽ giữ câu trả lời đã duyệt làm nguồn duy nhất, để mô hình chỉ chọn trong đó thay vì viết tự do, và không bao giờ cho nó tự hoàn tiền hay sửa đơn. Xem thêm [cách chặn prompt injection](@guide:prompt-injection).

## Đi sâu hơn

Muốn khớp theo nghĩa thay vì đúng từ, có thể dùng [embedding](@guide:embeddings). Muốn trả lời từ tài liệu dài, xem [dựng RAG từng bước](@guide:rag-hands-on-tutorial). Nhưng trước hết, hãy chắc rằng bản đơn giản thật sự không đủ dùng: nhật ký các câu không khớp sẽ cho bạn biết. Các việc khác AI có thể đỡ cho shop nằm ở bài [AI cho cửa hàng nhỏ](@guide:ai-for-small-business).

## Giữ câu trả lời luôn đúng

Giao một người chịu trách nhiệm nội dung. Khi chính sách giá, đơn vị giao hàng hay lịch nghỉ thay đổi, cập nhật bot ngay trong ngày và chạy lại bài thử. Một câu trả lời tự động sai có thể gây thiệt hại hơn một câu trả lời chậm. Hãy có sẵn cách tắt bot thật nhanh.

## Câu hỏi thường gặp
### Có phải trả tiền cho mô hình AI không?

Với bản này thì không, vì nó chạy không cần mô hình hay mạng. Dịch vụ lưu trữ web (hosting) và nền tảng chat thì có điều khoản riêng.

### Bot tra được trạng thái đơn hàng không?

Chưa. Việc đó cần nối với hệ thống đơn hàng và xác nhận đúng người hỏi, nên lúc đầu hãy chuyển cho nhân viên.

### Nên bắt đầu với bao nhiêu câu trả lời?

Chỉ những câu khách hỏi thường xuyên và lần nào cũng trả lời như nhau. Một danh sách ngắn mà đúng sẽ dễ duy trì hơn.

### Hai chủ đề cùng khớp thì sao?

Mã sẽ báo là chưa rõ và gợi ý các chủ đề. Hỏi lại khách vẫn tốt hơn đoán bừa giữa hai câu.
