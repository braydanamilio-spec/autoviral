---
id: choose-approach
title: Prompt, RAG hay fine-tuning: cây quyết định
description: Cây quyết định chọn prompt, RAG hay fine-tuning: dừng ở nhánh đầu tiên khớp, kèm bảng đánh đổi, phép tính hòa vốn và cách đọc kết quả đánh giá.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
format: decision-tree
opening: command-or-code
value: Hai phép tính chúng tôi đã chạy: tăng tỉ lệ đạt trên 30 ca thử có phải do may rủi, và so hòa vốn cho thấy prompt dài có cache có thể rẻ hơn fine-tune theo giả định nêu rõ.
verified: 2026-12-04
updated: 2026-12-07
code_test: run
sources: OpenAI: Optimizing LLM accuracy|https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy;;OpenAI: Model optimization|https://developers.openai.com/api/docs/guides/model-optimization;;OpenAI: Fine-tuning guide|https://developers.openai.com/api/docs/guides/fine-tuning;;Lewis et al.: Retrieval-Augmented Generation|https://arxiv.org/abs/2005.11401;;Anthropic: Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching
ai_review: 5e9b79035ddfdc1b 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-07
---

```
nếu mô_hình_thiếu_dữ_kiện_của_tôi:    dùng RAG
nếu hành_vi_lệch_khi_chạy_lớn:       sửa prompt trước, rồi mới cân nhắc fine-tuning
còn lại:                             viết prompt tốt hơn và đo kết quả
```

Ba dòng mã giả trên là tóm tắt cả bài. Khi một mô hình AI đa dụng chưa cho kết quả như ý, có ba hướng cải thiện: viết **prompt** tốt hơn, nối nó với tài liệu của bạn bằng **RAG (truy xuất để tăng cường sinh văn bản)**, hoặc **fine-tuning** trên các ví dụ của riêng bạn. Nhiều người nhảy thẳng sang hướng phức tạp nhất vì nghe có vẻ nghiêm túc nhất. Hướng dẫn tối ưu độ chính xác của OpenAI khuyên bắt đầu bằng một prompt đơn giản cùng bộ đánh giá, và lưu ý rằng prompt, RAG, fine-tuning là các đòn bẩy giải quyết những vấn đề khác nhau chứ không hẳn là ba nấc nối tiếp ([OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)). Vì vậy bài này đi từ tình huống của bạn: trả lời từng câu hỏi bên dưới và dừng ở nhánh đầu tiên khớp.

## Mỗi hướng thật sự thay đổi điều gì

- **Prompt** thay đổi điều bạn *hỏi* và cách hỏi. Xem [viết prompt tốt hơn](@guide:prompts) và [system prompt](@guide:system-prompts).
- **RAG** thay đổi điều mô hình *nhìn thấy* khi trả lời: hệ thống tìm đoạn liên quan trong tài liệu của bạn lúc có câu hỏi rồi đặt vào prompt. Bài [RAG cho người mới](@guide:rag) giải thích cơ chế.
- **Fine-tuning** thay đổi cách mô hình *cư xử theo mặc định*, bằng việc huấn luyện tiếp trên các cặp đầu vào và đầu ra lý tưởng. Mô hình nào được hỗ trợ và phương pháp ra sao tùy nhà cung cấp, nên hãy xem tài liệu hiện hành, ví dụ [hướng dẫn fine-tuning của OpenAI](https://developers.openai.com/api/docs/guides/fine-tuning).

Công sức và chi phí tăng dần theo thứ tự đó, nên mỗi bước phải "xin" bằng bằng chứng.

## Cây quyết định

```
BẮT ĐẦU: kết quả AI của tôi chưa đủ tốt
|
+-- Q0. Tôi đã viết định nghĩa "tốt" và có 20-50 ca thử chưa?
|     +-- CHƯA -> làm trước (xem "Bước số không" bên dưới), rồi quay lại
|     +-- RỒI  -> tiếp tục
|
+-- Q1. Câu trả lời sai hoặc mơ hồ vì chỉ dẫn chưa rõ,
|        thiếu định dạng, hoặc chưa có ví dụ?
|     +-- CÓ    -> PROMPT. Sửa chỉ dẫn, thêm ví dụ, đo lại.
|     |            Xong? -> DỪNG.   Chưa? -> Q2
|     +-- KHÔNG -> Q2
|
+-- Q2. Mô hình cần dữ kiện nó chưa từng thấy, dữ kiện hay đổi
|        (chính sách, sổ tay, tài liệu mới), hoặc phải dẫn nguồn?
|     +-- CÓ    -> RAG (kèm luật trong prompt: "không biết thì nói không biết").
|     |            Xong? -> DỪNG.   Chưa? -> Q3
|     +-- KHÔNG -> Q3
|
+-- Q3. Hành vi (giọng văn, lược đồ chặt, nhóm phân loại riêng)
|        vẫn lệch khi chạy khối lượng lớn, hoặc prompt đã phình to?
|     +-- CÓ    -> Q4
|     +-- KHÔNG -> quay lại Q1: nhiều khả năng vấn đề vẫn nằm ở prompt
|
+-- Q4. Tôi có nhiều ví dụ tốt đã gán nhãn và người bảo trì chúng không?
      +-- CÓ    -> FINE-TUNE cho hành vi (không phải cho dữ kiện), rồi chạy lại bộ thử
      +-- KHÔNG -> ở lại PROMPT + RAG, hoặc tái cấu trúc prompt
```

## Bước số không: lập bộ đánh giá (Q0)

Dù đi nhánh nào, bạn cũng cần cách biết nó có hiệu quả không. Thu thập **20 đến 50 đầu vào thực tế** kèm ghi chú câu trả lời tốt cần có gì, thêm các ca khó và ca biên, trong đó có vài ca mà đáp án đúng là "tôi không biết". Chọn cách chấm đơn giản: đạt hoặc không đạt, hay thang ngắn về độ đúng, định dạng và giọng điệu. Chạy trước và sau mỗi thay đổi, lưu kết quả. Đừng tinh chỉnh trên đúng những ca bạn dùng để báo cáo: hãy để riêng vài ví dụ làm kiểm tra cuối. Nếu không đo được sự cải thiện, bạn không thể biết một hướng tốn kém có đáng hay không.

Một ca đánh giá dùng chung cho cả ba hướng có thể lưu mỗi ca một dòng (JSONL):

```
{"input": "<CÂU_HỎI_THẬT>", "expected": "<Ý_CẦN_CÓ>", "must_not": "<ĐIỀU_KHÔNG_ĐƯỢC_NÓI>", "type": "knowledge|style|refuse"}
```

Chạy cùng 30 ca qua: (a) prompt cơ bản, (b) prompt cải tiến, (c) cộng RAG, (d) bản fine-tune. Ghi tỉ lệ đạt theo từng `type` và bạn sẽ thấy hướng nào sửa đúng loại lỗi nào.

### 27/30 có thật sự hơn 24/30?

Trước khi ghi công cho một thay đổi, hãy xem 30 ca nói được đến đâu. Chúng tôi tính khoảng tin cậy Wilson 95% cho từng điểm số, và một phép kiểm dấu cho các ca đổi kết quả giữa hai phiên bản. Điểm số chỉ là ví dụ; phép tính giả định các ca độc lập và đại diện cho việc thật.

```python
import math

def wilson(passed, n, z=1.96):
    p = passed / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half

for passed, n in [(24, 30), (27, 30), (160, 200), (180, 200)]:
    lo, hi = wilson(passed, n)
    print(f"{passed}/{n}: khoảng tin cậy 95% từ {lo:.0%} đến {hi:.0%}")

def sign_test(fixed, broke):   # chỉ tính các ca đổi kết quả
    n, k = fixed + broke, min(fixed, broke)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

for fixed, broke in [(3, 0), (4, 1), (8, 0)]:
    print(f"sửa được {fixed}, làm hỏng {broke}: p = {sign_test(fixed, broke):.3f}")
```

```
24/30: khoảng tin cậy 95% từ 63% đến 90%
27/30: khoảng tin cậy 95% từ 74% đến 97%
160/200: khoảng tin cậy 95% từ 74% đến 85%
180/200: khoảng tin cậy 95% từ 85% đến 93%
sửa được 3, làm hỏng 0: p = 0.250
sửa được 4, làm hỏng 1: p = 0.375
sửa được 8, làm hỏng 0: p = 0.008
```

Hai khoảng của 24/30 và 27/30 chồng lên nhau rất nhiều. Chạy hai phiên bản trên cùng bộ ca thì đỡ hơn, nhưng sửa được ba ca, không hỏng ca nào vẫn cho p = 0,25. Tám ca sửa sạch mới là bằng chứng mạnh hơn hẳn. Bộ thử nhỏ rất giỏi tìm lỗi nhưng kém trong việc phân hơn thua giữa hai phương án sát nhau, nên hãy nới nó ra trước khi chi tiền huấn luyện.

## Đọc các nhánh: khuyến nghị và đánh đổi

| | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Sửa được | Chỉ dẫn, giọng điệu, định dạng, ví dụ | Kiến thức thiếu hoặc hay đổi | Hành vi nhất quán, prompt ngắn hơn |
| Tốc độ cập nhật | Vài phút | Nhanh bằng tốc độ lập lại chỉ mục | Phải huấn luyện lại |
| Chi phí chính | Token mỗi lần gọi | Chuẩn bị tài liệu, truy xuất, thêm token và độ trễ | Công làm dữ liệu cộng huấn luyện |
| Rủi ro chính | Đầu ra vẫn dao động | Truy xuất sai đoạn | Kiến thức nhúng bị lỗi thời; ví dụ tệ dạy thói quen tệ |
| Không hợp để | Dữ kiện mô hình chưa từng thấy | Đổi sâu văn phong hay kỹ năng | Thêm hoặc cập nhật dữ kiện |

| Triệu chứng | Nhánh |
| --- | --- |
| Câu trả lời mơ hồ hoặc sai định dạng | Prompt |
| Mô hình không biết chính sách của ta, hoặc thông tin đổi hằng tuần | RAG |
| Cần dẫn nguồn | RAG |
| Mô hình bịa về dữ liệu của ta | RAG cộng luật "nói không biết" |
| Cùng một giọng văn hoặc lược đồ chặt mọi lần, khối lượng lớn | Fine-tune, sau khi đã thử prompt |
| Prompt phình to với quy tắc và ví dụ | Tái cấu trúc, hoặc cân nhắc fine-tuning |

Ba hướng có thể xếp chồng lên nhau: prompt tốt, RAG cho dữ kiện và đôi khi một mô hình fine-tune cho hành vi. Hãy thêm từng thứ một và xác nhận mỗi thứ cải thiện kết quả đánh giá của bạn.

**Ví dụ minh họa (giả định, không phải khách hàng thật).** Đội hỗ trợ muốn trả lời từ trung tâm trợ giúp: Q1 không, Q2 có, nên dùng prompt cho giọng điệu rồi thêm RAG, vì bài viết thay đổi và fine-tuning là bước đầu tồi. Đội marketing cần mô tả sản phẩm đúng giọng thương hiệu: prompt kèm ví dụ trước, chỉ cân nhắc fine-tuning trên các mô tả đã duyệt nếu hàng trăm kết quả mỗi ngày vẫn lệch. Công ty gắn nhãn email đến vào 12 nhóm nội bộ: một prompt có định nghĩa nhóm và ví dụ có thể đã đủ; nếu khối lượng lớn và cần chi phí hay độ nhất quán, mô hình nhỏ được fine-tune có thể đáng giá, nhưng chỉ sau khi đánh giá cho thấy lợi ích. Đội pháp chế cần câu trả lời dựa trên hợp đồng hiện hành: RAG kèm trích dẫn và người duyệt, vì fine-tuning không đảm bảo chính xác về từng tài liệu cụ thể.

## Đi sâu: chẩn đoán, hòa vốn và lỗi vận hành

**Chẩn đoán trước khi chọn.** Với mỗi câu trả lời sai, hỏi: lỗi này do **thiếu thông tin** (mô hình chưa từng thấy dữ kiện) hay do **hành vi không nhất quán** (đủ thông tin nhưng trình bày lúc đúng lúc sai)? Thiếu thông tin thì xét RAG. Hành vi không nhất quán thì xét prompt rồi fine-tuning. Trong một ví dụ của hướng dẫn OpenAI nói trên, thêm RAG vào một vấn đề hành vi đã được fine-tune xử lý tốt lại làm điểm số giảm vì thêm nhiễu. Bài RAG gốc, [Lewis và cộng sự, 2020](https://arxiv.org/abs/2005.11401), đặt vấn đề thế này: dữ kiện lưu trong trọng số mô hình khó truy cập và khó cập nhật, nên một bộ truy xuất cung cấp chúng vào lúc hỏi. Phần thực hành nằm ở [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial).

**Chi phí RAG cộng thêm (mọi con số đầu vào đều là giả định minh họa).** Phép tính để bạn thay số, không phải số đo của chúng tôi:

```python
SO_DOAN, TOKEN_MOI_DOAN, TRUY_VAN = 3, 500, 10_000
them = SO_DOAN * TOKEN_MOI_DOAN
print(f"thêm mỗi truy vấn: {them:,} token đầu vào")
print(f"thêm mỗi tháng: {them * TRUY_VAN / 1e6:.0f} triệu token đầu vào")
```

```
thêm mỗi truy vấn: 1,500 token đầu vào
thêm mỗi tháng: 15 triệu token đầu vào
```

Nhân với giá đầu vào hiện hành của mô hình bạn chọn để ra chi phí thêm, rồi so với chi phí một chỉ dẫn dài không cần RAG.

**Hòa vốn, có tính cả cache (mọi giá đều tự đặt, hãy thay bằng số của bạn).** Giả sử prompt 1.500 token co còn 300 token sau khi fine-tune, ở mức 100.000 lần gọi mỗi tháng. Phương án hay bị bỏ quên là vẫn prompt dài đó nhưng được lưu đệm.

```python
CALLS = 100_000        # mỗi tháng, giả định
PRICE = 1.00           # giá tự đặt cho 1 triệu token đầu vào
ONE_OFF = 2_000.00     # chi phí làm dữ liệu và huấn luyện, tự đặt

def monthly(tokens, mult=1.0):
    return tokens * CALLS * PRICE * mult / 1_000_000

options = {"prompt dài": monthly(1500),
           "prompt dài, đọc cache 0.1x": monthly(1500, 0.1),
           "prompt ngắn sau fine-tune": monthly(300)}
for name, cost in options.items():
    print(f"{name:30} {cost:7.2f} mỗi tháng")
saving = options["prompt dài"] - options["prompt ngắn sau fine-tune"]
print(f"số tháng hoàn vốn fine-tuning, không cache: {ONE_OFF / saving:.1f}")
```

```
prompt dài                      150.00 mỗi tháng
prompt dài, đọc cache 0.1x       15.00 mỗi tháng
prompt ngắn sau fine-tune        30.00 mỗi tháng
số tháng hoàn vốn fine-tuning, không cache: 16.7
```

Theo giả định này, prompt dài có cache tốn ít hơn mỗi tháng so với prompt ngắn đã fine-tune, mà chẳng phải huấn luyện gì. Phép tính bỏ qua phí ghi cache và thời hạn cache, token đầu ra, và việc mô hình fine-tune có thể có giá khác. Hệ số đọc và độ dài tối thiểu để được cache tùy mô hình (có mô hình đòi 2.048 hoặc 4.096 token, khi đó prompt 1.500 token không được lưu đệm), xem [tài liệu caching của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) và [prompt caching là gì](@guide:caching).

**Lỗi vận hành.** RAG: tài liệu cũ không bị gỡ, chia đoạn cắt giữa ý, truy xuất đúng nhưng mô hình bỏ qua đoạn đó. Fine-tuning: dữ liệu huấn luyện lẫn câu trả lời sai, đổi mô hình nền là phải làm lại, dữ liệu cá nhân rò vào bộ huấn luyện, hoặc mô hình nền sắp bị nhà cung cấp ngừng ([hướng dẫn tối ưu mô hình của OpenAI](https://developers.openai.com/api/docs/guides/model-optimization) cho biết họ đang thu hẹp fine-tuning: khách hàng hiện có đủ điều kiện chỉ tạo được tác vụ huấn luyện mới đến ngày 15/12/2026, và mô hình đã tinh chỉnh ngừng phục vụ khi mô hình nền bị tắt). Prompt: thêm quy tắc mới làm hỏng quy tắc cũ, nên luôn chạy lại bộ thử. Chung: đổi cùng lúc prompt, truy xuất và mô hình thì không biết do đâu mà khác.

**Khi lời khuyên này KHÔNG áp dụng.** Nếu tài liệu nhỏ, vừa cửa sổ ngữ cảnh và ít đổi, dán thẳng vào prompt (có thể kèm caching) thường đơn giản hơn RAG; xem [cửa sổ ngữ cảnh](@guide:context). Nếu bạn cần mô hình nhỏ chạy cục bộ hoặc độ trễ rất thấp ở quy mô lớn, fine-tuning có thể hợp lý sớm hơn thứ tự trên. Khối lượng quá nhỏ thì mọi công kỹ thuật đều tốn hơn số token tiết kiệm, và trong môi trường bị quản lý thì quy định có thể áp sẵn cách làm. Về cách viết prompt, xem [hướng dẫn prompt engineering](@guide:prompt-engineering-guide).

Muốn có bản in của cây quyết định? Hãy tải [bảng chọn Prompt, RAG hay Fine-tuning miễn phí](@res:choose-approach) và để cạnh bộ ca thử của bạn.

## Những điều cần nhớ

- Prompt trước, vì rẻ nhất, nhanh nhất và dễ hoàn tác nhất.
- Dùng RAG khi mô hình cần kiến thức nó không có, hoặc kiến thức hay thay đổi.
- Dùng fine-tuning cho hành vi, phong cách hoặc định dạng nhất quán ở quy mô lớn, không phải để nhồi dữ kiện.
- Lập bộ đánh giá nhỏ trước khi bắt đầu và so sánh sau mỗi thay đổi.

**Nguồn (đã kiểm tra 2026-12-04)**

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [OpenAI: Model optimization](https://developers.openai.com/api/docs/guides/model-optimization)
- [OpenAI: Fine-tuning guide](https://developers.openai.com/api/docs/guides/fine-tuning)
- [Lewis et al.: Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

## Câu hỏi thường gặp

### Có thể dùng RAG và fine-tuning cùng nhau không?

Có. Mô hình phổ biến là RAG cho dữ kiện và mô hình fine-tune cho phong cách hoặc định dạng nhất quán. Hãy thêm từng thứ một và xác nhận mỗi thứ cải thiện kết quả đánh giá của bạn.

### Fine-tuning có tốt hơn prompt không?

Không tự động. Với nhiều tác vụ, một prompt viết tốt kèm ví dụ là đủ. Fine-tuning đáng giá chủ yếu khi bạn cần hành vi rất nhất quán ở quy mô lớn hoặc muốn prompt ngắn hơn, và khi có dữ liệu huấn luyện tốt.

### RAG có ngăn được việc AI bịa thông tin không?

Nó giảm bằng cách đưa văn bản nguồn thật cho mô hình, nhưng không loại bỏ hoàn toàn. Truy xuất có thể bỏ sót đoạn đúng, và mô hình vẫn có thể hiểu sai điều tìm được. Hãy yêu cầu trích dẫn và kiểm tra các câu trả lời quan trọng.

### Cần bao nhiêu dữ liệu để fine-tune?

Tùy tác vụ, nhà cung cấp và phương pháp, nên hãy xem tài liệu hiện hành. Chất lượng quan trọng hơn số lượng, và bạn còn cần thêm ví dụ để dành cho đánh giá.

### Nếu prompt của tôi quá dài thì sao?

Trước hết hãy dọn gọn: bỏ các quy tắc trùng lặp và giữ lại ví dụ quan trọng. Nếu một phần là tài liệu tham khảo, hãy chuyển sang truy xuất. Nếu đó là hành vi lặp lại ở quy mô rất lớn, cân nhắc fine-tuning hoặc [prompt caching](@guide:caching) để giảm chi phí.
