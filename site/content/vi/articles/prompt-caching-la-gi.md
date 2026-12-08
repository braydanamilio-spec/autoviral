---
id: caching
title: Prompt caching: dự án nhỏ 45 phút để thấy cache hoạt động
description: Prompt caching giúp tái sử dụng phần đầu prompt để giảm chi phí. Mô phỏng offline, tính điểm hòa vốn, tìm chỗ làm mất cache rồi kiểm tra bằng API.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Trình mô phỏng tính tiền cache chạy offline (sống 5 phút hay 1 giờ, theo giờ làm việc của một bot chăm sóc khách), bảng hòa vốn theo hệ số đọc và công cụ tìm điểm làm vỡ tiền tố.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic: Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI: Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API: Caching|https://aistudio.google.com/docs/caching;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
ai_review: a171d2a7feb290d0 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-08
---

"Cache read tokens are 0.1 times the base input", tức đọc từ cache chỉ tính một phần mười giá đầu vào gốc, theo [tài liệu của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) (có ngoại lệ theo mô hình). Nghe như bật lên là lãi. Nhưng cùng tài liệu đó cũng nói lần **ghi** cache đắt hơn đầu vào thường. Vậy cửa hàng của bạn, với lượng khách của bạn, lời hay lỗ?

Dự án nhỏ này trả lời câu đó trước khi bạn tốn đồng nào. Khoảng 45 phút: tính điểm hòa vốn, mô phỏng một ngày của bot chăm sóc khách, viết công cụ tìm chỗ làm vỡ cache, cuối cùng mới (tùy chọn) gọi API thật. Ba bước đầu chỉ cần Python 3. Nếu bạn chỉ dùng ứng dụng chat, bạn không điều khiển được cache, nhưng nguyên tắc sắp xếp prompt ở bước 3 vẫn dùng được.

## Caching là gì, nói ngắn

Mô hình xử lý đầu vào ở mỗi yêu cầu. Một bot shop có vài nghìn [token](@guide:tokens) chính sách đổi trả, bảng size, phí ship thì cứ mỗi câu hỏi "ship về Đà Nẵng bao lâu?" lại xử lý lại cả khối đó. Prompt caching lưu phần **đầu** prompt đã xử lý trong một khoảng ngắn. Yêu cầu sau mở đầu y hệt thì đọc lại với giá rẻ. Câu trả lời vẫn sinh ra như cũ, chỉ khác cách xử lý và tính tiền.

## Bước 1: bao nhiêu lượt thì hòa vốn?

Coi giá phần tiền tố theo giá đầu vào gốc là 1. Hệ số Anthropic công bố (kiểm tra 2026-12-04): ghi loại 5 phút là 1,25, ghi loại 1 giờ là 2, đọc là 0,1, một số mô hình mới đọc còn 0,05 hoặc 0,025. Giả sử mọi lượt sau lượt đầu đều trúng:

```python
def gia_co_cache(n, ghi, doc):
    return ghi + doc * (n - 1)

print("ghi    đọc     rẻ hơn từ lượt thứ   giá 10 lượt (không cache = 10)")
for ghi in (1.25, 2.0):
    for doc in (0.1, 0.05, 0.025):
        n = next(n for n in range(1, 100) if gia_co_cache(n, ghi, doc) < n)
        print(f"{ghi:<6} {doc:<7} {n:<20} {gia_co_cache(10, ghi, doc):.3f}")
```

```text
ghi    đọc     rẻ hơn từ lượt thứ   giá 10 lượt (không cache = 10)
1.25   0.1     2                    2.150
1.25   0.05    2                    1.700
1.25   0.025   2                    1.475
2.0    0.1     3                    2.900
2.0    0.05    3                    2.450
2.0    0.025   3                    2.225
```

Loại 5 phút chỉ cần lượt thứ hai là có lời. Loại 1 giờ cần tới lượt thứ ba. Đây mới là phần tiền tố, chưa gồm câu hỏi thay đổi và đầu ra.

## Bước 2: mô phỏng một ngày bán hàng

Hòa vốn giả định cache luôn trúng, còn trúng hay không phụ thuộc khoảng cách giữa các tin nhắn. Đoạn sau là **mô phỏng** theo quy tắc trong tài liệu Anthropic: thời gian sống tính từ lúc bắt đầu yêu cầu và được làm mới mỗi lần dùng. Lịch khách hỏi là giả định của chúng tôi cho một shop online.

```python
def tinh_tien(moc, song, ghi, doc=0.1):
    het_han, tien, trung = -1, 0.0, 0
    for t in moc:                      # t: phút tính từ lúc mở cửa
        if t <= het_han:
            tien += doc
            trung += 1
        else:
            tien += ghi
        het_han = t + song             # làm mới khi ghi và khi đọc
    return trung, round(tien, 2)

lich = {
    "giờ vàng: 2 phút/tin, 2 giờ":  list(range(0, 120, 2)),
    "buổi sáng: 8 phút/tin, 4 giờ": list(range(0, 240, 8)),
    "đêm khuya: 90 phút/tin":       list(range(0, 900, 90)),
}
print(f"{'khung giờ':<30}{'không cache':>12}{'5 phút':>14}{'1 giờ':>14}")
for ten, moc in lich.items():
    t5, c5 = tinh_tien(moc, 5, 1.25)
    t60, c60 = tinh_tien(moc, 60, 2.0)
    print(f"{ten:<30}{len(moc):>12}{c5:>8} ({t5:>2}t){c60:>8} ({t60:>2}t)")
```

```text
khung giờ                      không cache        5 phút         1 giờ
giờ vàng: 2 phút/tin, 2 giờ             60    7.15 (59t)     7.9 (59t)
buổi sáng: 8 phút/tin, 4 giờ            30    37.5 ( 0t)     4.9 (29t)
đêm khuya: 90 phút/tin                  10    12.5 ( 0t)    20.0 ( 0t)
```

(Số trong ngoặc là số lượt trúng.) Giờ vàng thì cả hai loại đều lãi lớn, loại ghi rẻ nhỉnh hơn. Buổi sáng lác đác 8 phút một tin, cache 5 phút **đắt hơn không dùng** vì lượt nào cũng ghi lại, còn loại 1 giờ rẻ hơn hẳn. Đêm khuya thì cả hai đều lỗ. Hãy thay danh sách bằng mốc thời gian lấy từ log của bạn.

## Bước 3: tìm chỗ làm vỡ tiền tố

Phần khớp tính từ đầu, theo thứ tự công cụ, system, rồi tin nhắn. Khác một chỗ ở sớm là mọi thứ phía sau mất tác dụng. Hàm này chỉ ra điểm lệch đầu tiên giữa hai yêu cầu:

```python
import json

def diem_lech(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 15): i + 20]

chinh_sach = "Đơn đổi trả được xét trong thời hạn ghi ở mục bốn. " * 40
tot = ({"system": chinh_sach, "hoi": "Đơn của em đâu?"},
       {"system": chinh_sach, "hoi": "Đổi size được không?"})
hong = ({"system": "Khách: Lan. " + chinh_sach, "hoi": "Đơn của em đâu?"},
        {"system": "Khách: Minh. " + chinh_sach, "hoi": "Đơn của em đâu?"})

for ten, (a, b) in (("cố định đứng trước", tot), ("tên khách đứng trước", hong)):
    i, tong, quanh = diem_lech(a, b)
    print(f"{ten:<21} chung {i:>5}/{tong} ký tự, lệch tại: {quanh!r}")
```

```text
cố định đứng trước    chung  2064/2080 ký tự, lệch tại: 'n. ", "hoi": "Đơn của em đâu?"}'
tên khách đứng trước  chung    19/2092 ký tự, lệch tại: 'stem": "Khách: Lan. Đơn đổi trả đượ'
```

Chỉ một cái tên khách ở đầu là gần như không còn gì dùng chung. (Đếm ký tự chỉ để minh họa; nhà cung cấp khớp theo token hoặc khối nội dung.) Bố cục nên giữ:

```
[ cố định ]  định nghĩa công cụ
[ cố định ]  chỉ dẫn, chính sách, ví dụ mẫu
[ thay đổi ] giờ, thông tin khách, câu hỏi hiện tại
```

## Bước 4 (tùy chọn): xác nhận trên API thật

Chúng tôi **chưa chạy** phần này vì cần khóa API của bạn; mã theo đúng dạng yêu cầu trong tài liệu Anthropic. Cài `anthropic`, đặt `ANTHROPIC_API_KEY` trong biến môi trường, thay tên mô hình, rồi chạy hai lần cách nhau dưới năm phút.

```py
import anthropic

client = anthropic.Anthropic()
CO_DINH = "Bạn là trợ lý bán hàng. " + "Đơn đổi trả được xét theo mục bốn. " * 600
r = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": CO_DINH, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Tóm tắt chính sách."}],
)
u = r.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Lần đầu, con số thứ nhất lớn; lần sau, con số thứ hai lớn. `input_tokens` chỉ đếm phần sau điểm đánh dấu cuối, nên tổng đầu vào thật là cộng cả ba.

Nếu mãi không trúng, kiểm tra lần lượt:

1. Tiền tố đã đủ độ dài tối thiểu chưa? Anthropic nêu 512 đến 4.096 token tùy mô hình; ngắn hơn thì vẫn chạy nhưng không cache và không báo lỗi.
2. Dùng hàm ở bước 3 so hai yêu cầu thật.
3. Tên, mô tả hay tham số công cụ có đổi không? Đổi là mất toàn bộ cache.
4. Hai lần gọi có cách nhau quá thời gian sống không?
5. Có bắn song song không? Mục cache chỉ dùng được sau khi phản hồi đầu tiên bắt đầu trả về.
6. `cache_control` có đang đặt trên khối hay thay đổi không?

## Đi sâu hơn

**Giới hạn ít người để ý.** Anthropic cho tối đa 4 điểm cache, mỗi điểm chỉ dò ngược 20 khối, nên cuộc chat phình quá nhanh giữa hai lần ghi có thể trượt. Cache không chia sẻ giữa các tổ chức khác nhau.

**Nhà cung cấp khác (kiểm tra 2026-12-04).** [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) mô tả mức tối thiểu 1.024 token với GPT-5.6 trở lên, ghi cache giá 1,25 lần cho thời gian sống mặc định 30 phút, đọc 0,1 hoặc 0,05 lần tùy mô hình. [Gemini](https://aistudio.google.com/docs/caching) có caching ngầm không phụ phí ghi, tối thiểu 4.096 token với Gemini 3 và 4, và nói rõ là không bảo đảm thời gian giữ hay mức tiết kiệm.

**Vị trí trong bức tranh tiết kiệm.** Rút ngắn prompt, dùng [RAG](@guide:rag) thay vì gửi cả tài liệu, tóm tắt lịch sử đều giảm thứ bạn gửi đi. Token đã cache vẫn chiếm [cửa sổ ngữ cảnh](@guide:context). Cách xếp hay gặp là [system prompt](@guide:system-prompts) cố định được cache, phần biến động đặt sau. Công cụ lập trình như [Claude Code](@guide:claude-code) cũng hưởng lợi khi phần đầu ổn định.

**Riêng tư.** Nội dung được cache vẫn là dữ liệu của bạn. Đọc điều khoản lưu giữ, đừng đặt thông tin riêng của từng khách vào tiền tố dùng chung.

**Khi KHÔNG áp dụng.** Prompt dưới ngưỡng, việc chạy một lần, lưu lượng quá thưa. Chúng tôi không đo độ trễ nên không đưa ra con số nào về tốc độ.

Tải [checklist prompt caching](@res:caching) miễn phí để rà prompt trước khi đưa vào dùng.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Câu hỏi thường gặp

### Caching có làm câu trả lời khác đi không?

Nó đổi cách xử lý và tính phí đầu vào, không đổi điều mô hình được hỏi.

### Prompt được cache sống bao lâu?

Tùy nhà cung cấp và mô hình: Anthropic có loại 5 phút và 1 giờ, nơi khác có mặc định khác.

### Caching có phải mô hình nhớ tôi không?

Không. Đó là tối ưu tạm thời cho nội dung giống hệt, không phải trí nhớ về bạn.

### Có khi nào bật caching lại tốn hơn không?

Có, khi ghi cache bị tính thêm mà mục cache hết hạn trước khi ai đọc, như khung "8 phút/tin" ở trên.
