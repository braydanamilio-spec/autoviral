---
id: llm-explained
title: LLM là gì? Mô hình ngôn ngữ lớn giải thích dễ hiểu
description: LLM là gì? Hiểu mô hình ngôn ngữ lớn hoạt động ra sao khi chỉ đoán từ tiếp theo, vì sao vẫn viết được cả bài văn và vì sao đôi khi nó nói sai.
date: 2026-12-24
publish_at: 2026-12-24T01:00
order: 113
category: basics
tags: LLM|mô hình ngôn ngữ|kiến thức nền tảng
tagkeys: llm|language-model|basics
flow: Văn bản được chia thành token>Mô hình tính xác suất>Chọn token tiếp theo>Lặp lại nhiều lần>Thành câu trả lời
glance: Cốt lõi=Dự đoán token tiếp theo|Học từ=Lượng văn bản rất lớn|Điểm yếu=Có thể nói sai rất tự tin
anchors: LLM là gì|mô hình ngôn ngữ lớn|LLM hoạt động thế nào|mô hình ngôn ngữ
sources: Google Developers: Introduction to Large Language Models|https://developers.google.com/machine-learning/crash-course/llm;;OpenAI Docs: Embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude Docs: Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
related: tokens, context, hallucination, prompt-engineering-guide
value: Demo temperature/softmax 15 dòng chạy được cho thấy vì sao cùng một prompt lại cho câu trả lời khác nhau, cách đọc chi phí và độ trễ của vòng lặp từng token một, và bảng quyết định khi nào LLM là công cụ sai.
level: Người mới
verified: 2026-12-02
format: explainer-deep
opening: question
---

Nếu một mô hình ngôn ngữ lớn chỉ đoán từ tiếp theo, vì sao nó viết được cả một bài luận? Nói thật thì "đoán từ tiếp theo" là việc phức tạp hơn nhiều so với nghe qua, và bài này giải thích **LLM là gì** bằng cách tháo cỗ máy ra từng lớp. LLM, tức mô hình ngôn ngữ lớn, là công nghệ nằm sau ChatGPT, Claude, Gemini và nhiều trợ lý khác. Bạn không cần biết toán, nhưng chúng tôi vẫn đưa bạn đi tới tận một đoạn mã chạy được.

## Một phép so sánh: bàn phím gợi ý đã đọc cả thư viện

Hãy nhớ thanh gợi ý phía trên bàn phím điện thoại. Gõ "hẹn gặp" là nó đề xuất ba từ. Giờ hãy tưởng tượng một phiên bản không học từ tin nhắn của bạn, mà học từ một kho khổng lồ gồm sách, bài báo, mã nguồn và hội thoại, lại còn được dạy làm theo chỉ dẫn chứ không chỉ viết tiếp câu. Đưa nó "Hôm nay trời", nó sẽ nghiêng về "nắng" hoặc "mưa". Đưa cả một đoạn rồi bảo viết tiếp, nó cứ chọn mẩu tiếp theo, hết lần này đến lần khác.

Phép so sánh này có giới hạn, và chúng tôi sẽ chỉ ra dần. Bàn phím điện thoại chỉ nhìn một hai từ cuối. LLM nhìn toàn bộ cuộc trò chuyện từ đầu. Chính khác biệt đó làm nên cả một bài luận.

## Toàn bộ cỗ máy trong một sơ đồ

```text
văn bản của bạn
   |
   v
[ 1. Bộ cắt token ]   "Hôm nay trời" -> [Hôm][ nay][ trời] -> các con số
   |
   v
[ 2. Transformer ]    nhiều tầng; attention quyết định những token trước
   |                  đó nào quan trọng cho token tiếp theo
   v
[ 3. Điểm số ]        mỗi token có thể đến tiếp có một điểm
   |
   v
[ 4. Lấy mẫu ]        softmax -> xác suất -> chọn một token (temperature)
   |
   v
token mới --> nối vào văn bản --> quay lại bước 1 (lặp)
```

Mỗi câu trả lời là vòng lặp này chạy đi chạy lại nhiều lần. Quá trình huấn luyện quyết định các con số bên trong bước 2. Phần còn lại chỉ là khâu ghi chép, sắp xếp.

## Bên trong, từng lớp một

### Token: thứ mô hình thật sự đọc

Mô hình không đọc từ như bạn. Văn bản được cắt thành **token**: đôi khi là cả từ, đôi khi một phần từ, một dấu câu hay một khoảng trắng. Mỗi token thành một danh sách con số. Giới hạn, tốc độ và hóa đơn thường tính theo token, không theo từ, và một từ tiếng Việt có thể bị tách thành nhiều token tùy bộ cắt của mô hình. Bài [token là gì](@guide:tokens) có ví dụ, và [cheat sheet về token](@res:tokens) miễn phí giúp bạn ước lượng chi phí và giới hạn.

### Attention: cách mô hình biết chữ "nó" chỉ cái gì

Phát minh then chốt là **transformer**, giới thiệu trong bài báo năm 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Cơ chế attention cho phép mô hình cân xem token nào ở phía trước quan trọng nhất đối với token tiếp theo. Trong câu "Chiếc cúp không vừa vali vì nó quá to", attention giúp nối "nó" với "chiếc cúp" chứ không phải "vali". Xếp chồng nhiều tầng như vậy giúp mô hình giữ được mạch của một bài luận qua nhiều đoạn. Đây là phần mà phép so sánh bàn phím điện thoại không giải thích nổi.

### Huấn luyện: các con số đến từ đâu

Huấn luyện diễn ra theo giai đoạn, và chi tiết khác nhau giữa các hãng.

| Giai đoạn | Điều xảy ra | Tác dụng |
| --- | --- | --- |
| Huấn luyện ban đầu (pre-training) | Đọc khối văn bản rất lớn và học đoán token tiếp theo | Năng lực ngôn ngữ, kiến thức rộng |
| Huấn luyện theo chỉ dẫn (instruction tuning) | Học từ ví dụ câu hỏi và câu trả lời tốt | Làm theo yêu cầu thay vì chỉ viết tiếp |
| Huấn luyện bằng phản hồi | Người hoặc quy trình tự động xếp hạng các đáp án; mô hình được chỉnh dần về phía đáp án được chuộng hơn | Hữu ích hơn, an toàn hơn, định dạng tốt hơn |
| Đánh giá | Nhóm kiểm tra lỗi, thiên lệch, lạm dụng | Sửa lỗi và ra phiên bản mới |

Bài báo về [huấn luyện mô hình làm theo chỉ dẫn bằng phản hồi của con người](https://arxiv.org/abs/2203.02155) mô tả một cách có ảnh hưởng để làm giai đoạn phản hồi. [Machine Learning Crash Course của Google](https://developers.google.com/machine-learning/crash-course/llm) là bước tiếp theo có hệ thống và miễn phí.

### Vì sao một bài luận xuất hiện

Để đoán tốt token tiếp theo trên hàng tỉ câu, mô hình phải nắm được ngữ pháp, giọng văn, những kiến thức phổ biến, cách dựng một lập luận và cách trình bày mã nguồn. Bài luận không được lên kế hoạch như khi người ta viết dàn ý. Nó hình thành từ hàng nghìn lần chọn token có căn cứ, mỗi lần dựa trên mọi thứ đã viết trước đó. Điều này cũng giải thích vì sao mô hình có thể mở đầu một câu rất tự tin rồi tự dồn mình vào ngõ cụt: lúc viết phần đầu, nó không phải lúc nào cũng biết kết thúc sẽ ra sao.

## Tận mắt xem mô hình chọn token

Mô hình cho ra một điểm số (logit) cho mỗi token có thể đứng tiếp theo. Hàm softmax đổi điểm thành xác suất, và temperature co giãn chúng trước khi một token được chọn. Đoạn mã chạy trên mọi Python 3. Điểm số ở đây là số bịa để minh họa, không lấy từ mô hình thật:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # trừ max để số không bị tràn
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["nắng", "mưa", "đẹp", "chính phủ"]   # token ứng viên sau "Hôm nay trời"
logits = [4.0, 3.0, 2.5, -2.0]                  # điểm số bịa để minh họa
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Kết quả chúng tôi chạy được: ở temperature 0,2 "nắng" chiếm khoảng 0,99; ở 1,0 còn 0,63; ở 2,0 giảm xuống khoảng 0,47 và các từ ít khả năng như "chính phủ" bắt đầu được chia phần. Temperature thấp làm đầu ra ổn định hơn, cao thì đa dạng hơn. Ngay cả ở mức rất thấp, mô hình chạy trên máy chủ của nhà cung cấp nhiều khi vẫn không cho ra kết quả y hệt mỗi lần, nên đừng viết bài kiểm thử đòi hai lần chạy ra đúng cùng một văn bản. [Hướng dẫn prompt](@guide:prompts) chỉ cách thử các tham số này, và [khuyến nghị viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) bàn về phía chỉ dẫn. Tên và khoảng giá trị tham số khác nhau giữa các nhà cung cấp.

## Khi phép so sánh không còn đúng: giới hạn và công cụ phù hợp

**LLM không phải là gì.** Nó không phải công cụ tìm kiếm: trừ khi nối với công cụ tìm kiếm hay tài liệu, nó sinh văn bản từ các mẫu chứ không tra cứu. Nó không phải cơ sở dữ liệu sự kiện: nó lưu các mẫu thống kê, nên có thể trộn lẫn hoặc bịa chi tiết. Và câu văn trôi chảy không bảo đảm nội dung chính xác.

**Vì sao nó bịa.** Mục tiêu của nó là viết tiếp sao cho nghe hợp lý, nên khi thiếu thông tin đáng tin, đoạn văn nghe hợp lý nhất vẫn có thể sai. Điều này dễ xảy ra hơn với sự kiện ít người biết, tin mới, trích dẫn nguyên văn, số liệu và tài liệu tham khảo. Xem [AI bịa thông tin](@guide:hallucination).

**Bộ nhớ là cửa sổ ngữ cảnh.** Mô hình chỉ "thấy" các token trong cửa sổ của nó: tin nhắn của bạn, câu trả lời của nó, tệp và kết quả công cụ. Nó không mang trí nhớ ẩn từ các cuộc chat trước, trừ khi tính năng ghi nhớ được bật. Xem [cửa sổ ngữ cảnh](@guide:context).

**Chi phí và độ trễ.** Vì token được sinh lần lượt và mỗi token lại được đưa ngược vào mô hình, câu trả lời 300 token cần 300 bước sinh, nên câu dài chậm hơn và thường tốn hơn câu ngắn. Phần chữ bạn gửi vào cũng được tính token. Trong thiết kế transformer chuẩn, khối lượng tính toán của attention tăng nhanh hơn tuyến tính theo độ dài đầu vào, đó là một lý do khiến đầu vào dài tốn tiền và chậm hơn. Nhà cung cấp tính phí theo token và công bố giá hiện hành, hãy xem trang giá của họ. Muốn bớt tốn khi gửi lặp một phần dài, xem [prompt caching](@guide:caching). Mô hình cũng không biết gì sau thời điểm dữ liệu huấn luyện kết thúc, trừ khi có công cụ cung cấp.

| Việc | Nên dùng | Vì sao |
| --- | --- | --- |
| Soạn nháp, viết lại, tóm tắt văn bản bạn đưa vào | LLM | Ngôn ngữ là sở trường |
| Tra một sự kiện hiện tại | Công cụ tìm kiếm, hoặc LLM có tìm kiếm | Cần nguồn mới, dẫn được |
| Số học, ngày tháng, đếm chính xác | Mã hoặc máy tính | Xác định và kiểm thử được |
| Trả lời từ tài liệu của bạn | LLM kèm truy xuất | Đưa đúng văn bản để nó đọc |

Từ cơ chế đó suy ra vài thói quen thực tế: nêu yêu cầu cụ thể (xem [viết prompt tốt hơn](@guide:prompts) và [hướng dẫn prompt engineering](@guide:prompt-engineering-guide)), đưa văn bản nguồn khi sự thật quan trọng, kiểm tra tên, số, ngày và trích dẫn, và coi câu trả lời đầu là bản nháp. Danh sách [công cụ AI miễn phí](@guide:best-free-ai-tools) cho thấy các trợ lý khác nhau thế nào. Đừng nhập dữ liệu nhạy cảm khi chưa hiểu chính sách của nhà cung cấp.

**Khi nào lời khuyên này không áp dụng:** Bức tranh "đoán token tiếp theo" đúng với cơ chế lõi, nhưng sản phẩm thật còn thêm các giai đoạn huấn luyện, công cụ, tìm kiếm và đôi khi các bước suy luận bổ sung. Với những hệ thống đó, nói "nó chỉ đoán từ tiếp theo" là đánh giá thấp những gì cả sản phẩm làm được, còn nói "nó hiểu" là đánh giá quá cao. Kích thước mô hình thường không được công bố, nên hãy dè dặt với bất kỳ con số tham số nào bạn thấy được trích.

## Luyện tay với token

Cách nhanh nhất để cảm nhận LLM vận hành ra sao là xem token và ngữ cảnh trong thực tế. Mở [cheat sheet về token](@res:tokens) miễn phí, thử một prompt của chính bạn và xem tin nhắn dài hơn chiếm nhiều cửa sổ hơn thế nào. Khi đã thấy điều đó, việc đoán token tiếp theo không còn là một khái niệm trừu tượng.

## Tóm tắt nhanh

- LLM là mô hình ngôn ngữ lớn, được huấn luyện để đoán token tiếp theo trong văn bản.
- Attention nhìn lại các token phía trước, và vòng lặp chạy đi chạy lại, nhờ vậy việc đoán token biến thành bài luận, mã nguồn và hội thoại.
- Huấn luyện kết hợp việc đọc khối văn bản lớn với ví dụ chỉ dẫn và phản hồi.
- Nó không phải công cụ tìm kiếm hay cơ sở dữ liệu, và văn bản trôi chảy vẫn có thể sai.
- Hãy đưa ngữ cảnh và văn bản nguồn, và kiểm chứng chi tiết quan trọng.

## Câu hỏi thường gặp

### LLM khác gì với ChatGPT?

LLM là loại mô hình nền tảng. ChatGPT là một sản phẩm chat do OpenAI làm, dùng các mô hình ngôn ngữ lớn của họ cùng giao diện, quy tắc an toàn và các tính năng bổ sung. Claude và Gemini cũng là sản phẩm xây dựng trên LLM của các hãng khác.

### LLM có thực sự hiểu điều nó viết không?

Đây là câu hỏi còn tranh luận. Mô hình làm được những việc trông như suy luận, nhưng nó vận hành bằng cách xử lý các con số học từ văn bản và có thể hỏng theo những cách bất ngờ. An toàn nhất là coi nó như một công cụ xử lý văn bản mạnh mà kết quả bạn phải duyệt lại, không phải một bộ óc không bao giờ sai.

### Vì sao LLM đôi khi bịa thông tin?

Vì nó sinh văn bản hợp lý chứ không truy xuất sự thật đã kiểm chứng. Khi thông tin hiếm, thiếu hoặc mơ hồ, phần tiếp theo hợp lý nhất có thể là sai. Cho nó tài liệu nguồn và kiểm chứng những điều quan trọng.

### LLM có tự cập nhật kiến thức mới không?

Không tự động. Kiến thức nền của mô hình dừng ở thời điểm huấn luyện. Sản phẩm có thể bổ sung thông tin mới bằng cách tìm kiếm web hoặc đọc tài liệu bạn cung cấp, nhưng đó là tính năng của sản phẩm chứ không phải mô hình tự học.

### Cần biết toán hay lập trình để dùng LLM không?

Không. Bạn chỉ cần biết nêu yêu cầu rõ ràng bằng ngôn ngữ thường ngày. Hiểu cơ chế cơ bản như bài này sẽ giúp bạn dùng hiệu quả và biết khi nào cần kiểm tra lại.
