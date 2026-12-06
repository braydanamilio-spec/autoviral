---
id: caching
title: Prompt caching: dự án nhỏ 45 phút để thấy cache hoạt động
description: Prompt caching giúp nhà cung cấp AI tái sử dụng phần đầu vào lặp lại, giảm chi phí và độ trễ. Cách cấu trúc prompt để hưởng lợi.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Phép tính điểm hòa vốn từ hệ số giá được công bố, đoạn mã cache_control viết đúng cách và quy trình gỡ lỗi khi cache không trúng.
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
---

Tài liệu prompt caching của Anthropic nói, đại ý (chúng tôi diễn đạt lại), rằng nhà cung cấp có thể tái sử dụng phần đầu prompt đã lưu thay vì xử lý lại, và báo cáo usage sẽ cho bạn biết đã ghi bao nhiêu, đọc bao nhiêu. Hướng dẫn của OpenAI và Google mô tả cùng ý tưởng với chi tiết riêng. Đọc xong thì gật gù rất dễ, nhưng tận mắt thấy con số thay đổi trên màn hình của mình thì thuyết phục hơn nhiều.

Trong dự án nhỏ này, bạn sẽ viết một script Python ngắn, chạy bốn lần và quan sát cache được ghi, được dùng lại, bị phá rồi phục hồi. Bạn cần khoảng 30 đến 45 phút và vài cent tiền API, cùng một API key Anthropic trong biến môi trường và Python 3. Nếu bạn chỉ dùng ứng dụng chat, bạn không tự điều khiển caching được (các công cụ bạn dùng có thể đã làm việc đó ngầm), nhưng cách hiểu dưới đây vẫn giúp bạn sắp xếp prompt dài cho hợp lý.

## Vì sao nên quan tâm: vấn đề tóm trong một đoạn

Mô hình ngôn ngữ đọc toàn bộ đầu vào ở mỗi yêu cầu. Hình dung một bot chăm sóc khách hàng có 6.000 token chỉ dẫn và một câu hỏi 50 token của khách. Không có caching, với mỗi câu trong cả nghìn câu hỏi mỗi ngày, mô hình phải xử lý khoảng 6.050 token, và 99% trong số đó giống hệt nhau. Đầu vào được tính theo [token](@guide:tokens), và đầu vào dài cũng mất nhiều thời gian xử lý hơn. Với caching, nhà cung cấp lưu trạng thái đã xử lý của **phần đầu** prompt trong một thời gian ngắn. Nếu yêu cầu kế tiếp bắt đầu bằng đúng đoạn văn bản đó, nhà cung cấp nạp trạng thái đã lưu và chỉ xử lý phần mới. Câu trả lời vẫn như bình thường; caching thay đổi cách xử lý và tính phí đầu vào, không thay đổi hành vi của mô hình.

## Sáu cột mốc, từ con số 0 đến điểm hòa vốn

### Cột mốc 0: chuẩn bị (5 phút)

```
pip install anthropic
export ANTHROPIC_API_KEY="khóa của bạn"   # đừng dán vào mã nguồn hay khung chat
```

Chọn một tên mô hình hiện hành từ danh sách mô hình của Anthropic. Dưới đây chúng tôi cố ý để trống vì tên mô hình hay thay đổi.

**Kết quả mong đợi:** lệnh `python -c "import anthropic"` không in gì và thoát bình thường.

### Cột mốc 1: dựng phần đầu đủ dài (5 phút)

Prompt phải đạt độ dài tối thiểu thì caching mới được áp dụng. Anthropic nêu ngưỡng từ 512 đến 4.096 token tùy mô hình; prompt ngắn hơn vẫn được xử lý bình thường, chỉ là không được cache và cũng không báo lỗi. Vì vậy hãy làm phần cố định thật dài. Lưu thành `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # đọc ANTHROPIC_API_KEY từ môi trường
MODEL = "MODEL_ID_HERE"         # chỗ trống: chọn một mô hình hiện hành

SENTENCE = "Yêu cầu hoàn tiền được bộ phận hỗ trợ xem xét trong thời hạn nêu ở mục bốn của chính sách. "
STABLE = "Bạn là trợ lý hỗ trợ khách hàng. Hãy tuân thủ chính sách sau.\n" + SENTENCE * 400   # dài, không bao giờ đổi

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # điểm đánh dấu sau khối này
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("ghi:", u.cache_creation_input_tokens or 0,
          "| đọc:", u.cache_read_input_tokens or 0,
          "| không cache:", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Tóm tắt chính sách trong một câu.")
elif mode == "b":
    ask("Thời hạn xem xét được gọi là gì?")
elif mode == "c":   # cố ý phá phần đầu
    ask("Tóm tắt chính sách trong một câu.", prefix=f"Giờ: {time.time()}\n" + STABLE)
```

**Kết quả mong đợi:** tệp chạy không lỗi cú pháp. Hãy thay `MODEL_ID_HERE` trước bước sau.

### Cột mốc 2: ghi cache (5 phút)

Chạy `python cache_test.py a`.

**Kết quả mong đợi:** "ghi" là số lớn (cỡ độ dài phần đầu), "đọc" bằng 0, "không cache" nhỏ (chỉ câu hỏi). Theo tài liệu, tổng đầu vào là số token đọc cộng ghi cộng không cache. Lần ghi có thể đắt hơn đầu vào thường một chút, đó là chi phí ban đầu phải trả.

### Cột mốc 3: trúng cache (5 phút)

Trong vòng năm phút, chạy `python cache_test.py b`. Câu hỏi khác nhưng phần đầu giống hệt.

**Kết quả mong đợi:** "đọc" lúc này xấp xỉ "ghi" của lần trước, "ghi" bằng 0 và "không cache" nhỏ. Đó là một lần trúng cache: với phần dài, bạn chỉ trả mức giá đọc thấp.

### Cột mốc 4: cố ý phá (5 phút)

Chạy `python cache_test.py c`. Lần này có một dấu thời gian thay đổi nằm ngay ở đầu.

**Kết quả mong đợi:** "đọc" tụt về 0 và "ghi" lại lớn. Một thay đổi nhỏ ở đầu làm mất hiệu lực mọi thứ phía sau, vì phần khớp phải nằm ở **đầu** và giống hệt từng ký tự (khớp tiền tố).

Thứ tự rất quan trọng, nên đây là bố cục bạn nên giữ trong dự án thật:

```
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại của người dùng
```

Những nguyên nhân phá cache khác: tên người dùng hay ID ngẫu nhiên đặt gần đầu, đổi thứ tự ví dụ hoặc công cụ giữa các yêu cầu, sửa nhỏ phần chỉ dẫn, và một mục thay đổi chen giữa (mọi thứ sau chỗ khác biệt đầu tiên đều bị tính lại).

### Cột mốc 5: tính điểm hòa vốn (5 đến 10 phút)

Dùng hệ số Anthropic công bố, đã kiểm tra ngày 2026-12-02 (ghi bằng 1,25 lần giá gốc với thời gian sống mặc định 5 phút, 2 lần với tùy chọn 1 giờ, đọc bằng 0,1 lần theo mặc định). Chi phí tính theo đơn vị, mỗi đơn vị bằng kích thước phần đầu nhân giá đầu vào gốc:

| Số yêu cầu trong thời gian sống của cache (N) | Không caching | Có caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

Công thức là `1,25 + 0,1 x (N - 1)`, giả sử mọi yêu cầu đều trúng. Với prompt chỉ dùng một lần, caching làm bạn lỗ. Nếu các yêu cầu cách nhau hơn 5 phút, yêu cầu nào cũng phải trả lại phí ghi, và tùy chọn 1 giờ có thể hợp hơn. Hãy tính lại bằng bảng giá hiện hành của nhà cung cấp. Các nhà cung cấp khác có điểm khác: [hướng dẫn prompt caching của OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) nói caching bật mặc định với mô hình được hỗ trợ và giảm giá đầu vào đã cache tới 95% tùy mô hình, còn [tài liệu caching của Gemini](https://aistudio.google.com/docs/caching) mô tả caching ngầm (không tính phụ phí ghi) và caching tường minh do bạn tự quản lý.

**Kết quả mong đợi:** một giá trị N mà từ đó caching bắt đầu có lợi với lưu lượng của bạn.

## Không chạy được? Quy trình gỡ lỗi

Nếu "đọc" cứ bằng 0 trong khi bạn mong trúng cache, hãy đi theo thứ tự này:

1. Phần đầu đã vượt độ dài tối thiểu của mô hình chưa? Prompt ngắn bị bỏ qua mà không báo gì. Thêm câu lặp lại rồi thử lại.
2. So sánh 500 ký tự đầu của hai yêu cầu. Dấu thời gian và ID thường là thủ phạm.
3. Định nghĩa công cụ hoặc thứ tự của chúng có đổi giữa các lần gọi không?
4. Khoảng cách giữa hai lần gọi có vượt thời gian sống của cache không? Hãy chạy a rồi b liền nhau.
5. `cache_control` có nằm ở khối ổn định cuối cùng không, và tên mô hình hai lần có giống nhau không?
6. Với OpenAI, hãy đọc `cached_tokens` trong usage và cân nhắc dùng một `prompt_cache_key` cố định; tham số này ảnh hưởng đến việc định tuyến nhưng không đảm bảo trúng cache.

## Đi sâu hơn

**Caching nằm ở đâu trong bức tranh tiết kiệm.** Caching chỉ là một trong nhiều cách giảm chi phí. Prompt ngắn hơn tiết kiệm mọi loại token, mô hình nhỏ hơn có giá mỗi token thấp hơn, [RAG](@guide:rag) giúp không phải gửi cả tài liệu, còn tóm tắt lịch sử giúp cắt gọn chat dài. Thiết kế phổ biến kết hợp [system prompt](@guide:system-prompts) được cache, truy xuất tài liệu liên quan và bản tóm tắt ngắn các lượt trước. Token được cache vẫn chiếm chỗ trong cửa sổ: caching thay đổi số tiền bạn trả, chứ không thay đổi việc chúng có được tính hay không. Xem thêm [bài về cửa sổ ngữ cảnh](@guide:context).

**Thời gian sống và giới hạn.** Trạng thái lưu chỉ tạm thời, thường vài phút, và được làm mới khi dùng lại. Nhà cung cấp cũng giới hạn số điểm cache bạn được đánh dấu. Thời lượng và ngưỡng tối thiểu thay đổi thường xuyên, nên hãy đọc tài liệu hiện hành cho mô hình của bạn.

**Caching bạn đã dùng sẵn.** Nhiều trợ lý lập trình dùng caching ngầm để phiên dài vẫn rẻ. Giữ phần mô tả dự án ổn định ở đầu ngữ cảnh giúp các công cụ này tái sử dụng cache. [Hướng dẫn Claude Code](@guide:claude-code) của chúng tôi giải thích cách tệp dự án và phiên làm việc gắn với điều này.

**Bảo mật và quyền riêng tư.** Nội dung được cache vẫn là dữ liệu của bạn. Hãy đọc điều khoản lưu giữ dữ liệu của nhà cung cấp, và đừng đưa bí mật riêng của từng người dùng vào phần đầu dùng chung.

**Khi nào lời khuyên này không áp dụng:** ứng dụng có lưu lượng thấp, prompt dưới ngưỡng tối thiểu và các yêu cầu rải rác cách nhau hàng giờ sẽ ít được lợi. Người dùng ứng dụng chat không điều khiển được những điều này. Ngoài ra, các con số của chúng tôi lấy từ hệ số được công bố và một script minh họa; chúng tôi không đo độ trễ, hãy tự đo.

## Những điều cần nhớ

- Prompt caching tái sử dụng kết quả xử lý của một phần đầu prompt giống hệt.
- Nó giảm chi phí và độ trễ cho nội dung lặp lại, không phải cho prompt dùng một lần.
- Đặt nội dung ổn định lên đầu và nội dung biến đổi xuống cuối.
- Đừng dựa vào giá hay giới hạn thời gian chính xác trong một bài viết. Hãy xem tài liệu hiện hành của nhà cung cấp.
- Dùng số liệu usage để xác nhận cache thực sự trúng, như ở các cột mốc 2 đến 4.

Hãy tải [checklist prompt caching](@res:caching) miễn phí bên dưới để rà soát prompt của bạn trước khi đưa vào sử dụng.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Câu hỏi thường gặp

### Prompt caching có làm thay đổi câu trả lời tôi nhận được không?

Không. Nó thay đổi cách đầu vào được xử lý và tính phí, không thay đổi điều mô hình được hỏi. Chất lượng đầu ra được cho là không bị ảnh hưởng.

### Prompt được cache tồn tại bao lâu?

Tùy nhà cung cấp và cấu hình. Nhiều cache tồn tại vài phút và được gia hạn mỗi khi dùng, và một số nhà cung cấp có tùy chọn lâu hơn. Hãy xem tài liệu để biết con số chính xác.

### Tôi có cần là lập trình viên mới dùng được không?

Muốn kiểm soát trực tiếp thì cần quyền truy cập API. Người không phải lập trình viên vẫn hưởng lợi gián tiếp vì nhiều sản phẩm AI dùng caching ở bên trong.

### Caching có phải là việc mô hình nhớ tôi không?

Không. Caching là một cách tối ưu hiệu năng tạm thời, áp dụng cho văn bản giống hệt. Nó không phải trí nhớ về bạn hay các cuộc chat trước của bạn.

### Điều gì làm mất cache?

Bất kỳ thay đổi nào ở tiền tố: lời văn khác đi, nội dung bị đổi thứ tự, dấu thời gian mới, hoặc mô hình và danh sách công cụ khác. Hãy giữ phần đầu prompt ổn định.
