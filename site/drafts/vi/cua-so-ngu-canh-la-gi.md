---
id: context
title: Cửa sổ ngữ cảnh: vì sao AI quên và cách sửa
description: Context window là gì, điều gì lấp đầy nó, vì sao chat dài kém dần và cách quản lý khi dùng ChatGPT, Claude hay Gemini, kèm mô phỏng chạy được.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Mô phỏng chạy được ba cách xử lý khi cửa sổ đầy (mất gì, tốn bao nhiêu), hàm tính ngân sách, công cụ tạo bài thử vị trí và hành vi tràn đã đối chiếu tài liệu.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
sources: Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic: Compaction|https://platform.claude.com/docs/en/build-with-claude/compaction;;Anthropic: Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Anthropic: Effective context engineering|https://www.anthropic.com/research/effective-context-engineering-for-ai-agents;;Liu và cộng sự: Lost in the Middle|https://arxiv.org/abs/2307.03172
format: troubleshooting
opening: mistake
ai_review: 4e00061b333d8830 2026-12-05 AI reviewer (not the author)
---

Chat được vài chục lượt, bạn nhận ra AI làm sai đúng cái điều bạn dặn từ đầu. Phản xạ thường gặp là nhắc lại, gắt hơn một chút. Nhưng nhiều khi đoạn dặn dò ấy đã không còn được gửi đi nữa, hoặc nằm lọt thỏm giữa một đống chữ. Thủ phạm là **cửa sổ ngữ cảnh** (context window): toàn bộ văn bản, tính bằng [token](@guide:tokens), mà mô hình có thể tham chiếu khi viết câu trả lời, *tính luôn cả câu trả lời đó*. Mô hình không tự giữ cuộc trò chuyện trong đầu giữa các lượt. Ứng dụng gửi lại lịch sử mỗi lần.

Bài này xếp theo triệu chứng: tìm đúng cái bạn đang gặp, kiểm tra nhanh rồi sửa. Phía dưới có một mô phỏng nhỏ cho thấy vì sao các cách sửa cho kết quả rất khác nhau.

## Bạn đang gặp chuyện nào?

| Hiện tượng | Nguyên nhân hay gặp | Xem |
| --- | --- | --- |
| Quên chỉ dẫn ban đầu | Tin cũ bị bỏ, bị tóm tắt hoặc bị chôn | Ca 1 |
| Càng chat càng trả lời chung chung | Cửa sổ quá bừa bộn | Ca 2 |
| Báo "prompt is too long", lỗi 400 | Đầu vào không lọt | Ca 3 |
| Bỏ sót một chi tiết đã dán | Chi tiết nằm giữa tài liệu dài | Ca 4 |
| Chậm và tốn tiền dần | Mỗi lượt gửi lại tất cả | Ca 5 |

## Ca 1: "Tôi dặn rồi mà nó quên"

Có ba khả năng. Một là ứng dụng đã bỏ các tin cũ nhất; tài liệu Anthropic ghi nhận giao diện chat có thể quản lý cửa sổ theo kiểu vào trước, ra trước. Hai là ứng dụng thay đoạn cũ bằng bản tóm tắt, và quy tắc của bạn rơi mất khi tóm tắt. Ba là quy tắc vẫn còn nhưng bị chôn dưới rất nhiều tin sau.

**Kiểm tra:** yêu cầu "Trích nguyên văn chỉ dẫn đầu tiên của tôi". Không trích được thì nghiêng về hai khả năng đầu. Trích đúng mà vẫn làm sai thì là khả năng thứ ba.

**Sửa:** đặt quy tắc thường trực vào nơi được gửi kèm mọi lượt, thường là [system prompt](@guide:system-prompts) hoặc phần chỉ dẫn của dự án. Nếu không có, hãy nhắc lại trong tin gần đây. Với việc kéo dài nhiều ngày, mở chat mới kèm một bản tóm tắt do chính bạn kiểm tra.

## Ca 2: "Càng chat dài càng tệ"

Bản nháp cũ, tệp chỉ liên quan một nửa, ý tưởng đã bỏ đều tranh chỗ với câu hỏi hiện tại. Anthropic gọi hiện tượng này là **context rot**: số token càng tăng, độ chính xác và khả năng nhớ lại càng giảm.

**Kiểm tra:** dán câu hỏi mới nhất vào một chat trắng, chỉ kèm dữ kiện cần thiết. Trả lời khá hơn hẳn nghĩa là do bừa bộn.

**Sửa:** việc mới thì chat mới. Mang theo quyết định và ràng buộc, đừng mang cả cuộc bàn luận. Cửa sổ lớn cho phép nhét nhiều hơn, không có nghĩa là nên nhét.

## Ca 3: "Tin nhắn quá dài" hoặc lỗi 400

Có thể riêng đầu vào đã vượt cửa sổ, hoặc còn những thứ bạn chưa đếm: system prompt, định nghĩa công cụ, tài liệu truy xuất, hình ảnh, khối suy luận được giữ lại.

Với API của Anthropic, theo [trang context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) (kiểm tra 2026-12-04): đầu vào tự nó đã vượt cửa sổ thì nhận lỗi 400 `invalid_request_error`. Từ các mô hình Claude 4.5 trở lên, nếu đầu vào cộng `max_tokens` vượt cửa sổ thì yêu cầu vẫn được nhận; khi việc sinh chạm trần, nó dừng với `stop_reason: "model_context_window_exceeded"`. Mô hình cũ hơn trả lỗi kiểm tra hợp lệ. Nhà cung cấp khác có thể làm khác.

**Sửa:** gửi đúng phần cần, ví dụ chương 3 thay vì cả cuốn. Kho tài liệu lớn thì dùng [truy xuất (RAG)](@guide:rag) để chọn đoạn theo từng câu hỏi.

## Ca 4: "Nó bỏ qua chi tiết tôi đã dán"

Vị trí có ảnh hưởng. Nghiên cứu ["Lost in the Middle"](https://arxiv.org/abs/2307.03172) quan sát thấy mô hình thường làm tốt nhất khi thông tin cần dùng nằm ở đầu hoặc cuối đầu vào, và kém đi đáng kể khi nó ở giữa. Đó là các mô hình thời điểm nghiên cứu, nên hãy tự thử với công cụ bên dưới.

**Sửa:** tài liệu dài đặt trước, câu hỏi đặt cuối, và yêu cầu trích đoạn làm căn cứ. [Hướng dẫn prompting của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) khuyên đặt tài liệu dài (từ 20 nghìn token) phía trên câu hỏi, và cho biết trong thử nghiệm của họ, để câu hỏi ở cuối có thể cải thiện chất lượng tới 30%, nhất là với đầu vào phức tạp nhiều tài liệu.

## Ca 5: "Chậm và tốn"

Lịch sử được gửi lại ở mỗi lượt nên token đầu vào cứ phình ra; kết quả công cụ trong vòng lặp [agent](@guide:agents) cũng chồng lên y như vậy. **Kiểm tra** số liệu usage mà API trả về. **Sửa** bằng cách tóm tắt, dọn kết quả công cụ cũ và dùng [prompt caching](@guide:caching) cho phần đầu ổn định. Caching chỉ đổi giá bạn trả, các token đó vẫn chiếm chỗ trong cửa sổ.

## Mô phỏng: mỗi cách xử lý đánh đổi điều gì

Đoạn mã dưới là **mô phỏng, không phải thử nghiệm một sản phẩm nào**. Giả định: cửa sổ đồ chơi 8.000 token, chừa 700 cho câu trả lời, system prompt 300, quy tắc 100 token nằm ở tin đầu tiên, mỗi lượt sau thêm 600 token. Chạy 30 lượt với ba chính sách.

```python
CUA_SO, CHUA, SYSTEM, QUY_TAC, LUOT, SO_LUOT = 8000, 700, 300, 100, 600, 30

def chay(chinh_sach):
    lich_su = [("quytac", QUY_TAC)]      # tin nhắn đầu tiên của bạn
    tong, mat_o = 0, None
    for t in range(1, SO_LUOT + 1):
        lich_su.append(("luot", LUOT))
        co = lambda: SYSTEM + sum(n for _, n in lich_su)
        if co() > CUA_SO - CHUA:
            if chinh_sach == "bỏ tin cũ":
                while co() > CUA_SO - CHUA:
                    lich_su.pop(0)
            elif chinh_sach == "ghim quy tắc":
                while co() > CUA_SO - CHUA:
                    lich_su.pop(1)
            else:                        # tóm tắt: giữ 3 lượt cuối, phần cũ còn 500 token
                lich_su = [("tomtat", 500)] + lich_su[-3:]
        if mat_o is None and all(k != "quytac" for k, _ in lich_su):
            mat_o = t
        tong += co()
    return mat_o, tong

print("chính sách     mất nguyên văn ở lượt   token vào sau 30 lượt")
for c in ("bỏ tin cũ", "ghim quy tắc", "tóm tắt"):
    mat, tong = chay(c)
    print(f"{c:<14} {str(mat or 'không mất'):<23} {tong:,}")
```

```text
chính sách     mất nguyên văn ở lượt   token vào sau 30 lượt
bỏ tin cũ      12                      175,100
ghim quy tắc   không mất               177,000
tóm tắt        12                      128,800
```

Bỏ tin cũ làm mất quy tắc ngay lần đầu cửa sổ đầy. Ghim quy tắc giữ được nó với chi phí gần như ngang nhau. Tóm tắt rẻ nhất trong mô phỏng này vì mỗi lần đầy nó dọn cửa sổ sạch hơn hẳn, nhưng câu chữ gốc không còn, và quy tắc có sống sót hay không tùy vào bản tóm tắt. Các tổng số chỉ đúng với giả định đã nêu; hãy sửa hằng số cho giống cuộc chat của bạn.

Với người viết tiếng Việt có thêm một điểm: cùng nội dung thường tốn nhiều token hơn tiếng Anh, nên cửa sổ đầy sớm hơn bạn ước từ số chữ. Xem [số đo tiếng Việt tốn bao nhiêu token](@guide:vietnamese-token-cost).

## Đi sâu hơn

**Tính ngân sách trước khi gửi.** Mọi thứ trong yêu cầu đều được tính: system prompt, các tin nhắn (gồm kết quả công cụ, ảnh, tài liệu), định nghĩa công cụ. Đầu ra, kể cả phần suy luận, cũng tính.

```python
def cho_tai_lieu(cua_so, tra_loi, system=0, cong_cu=0, lich_su=0):
    return cua_so - tra_loi - system - cong_cu - lich_su

for cua_so in (200_000, 1_000_000):
    con = cho_tai_lieu(cua_so, tra_loi=8_000, system=2_000, cong_cu=3_000, lich_su=20_000)
    print(f"cửa sổ {cua_so:>9,}: còn {con:>9,} token cho tài liệu")
```

```text
cửa sổ   200,000: còn   167,000 token cho tài liệu
cửa sổ 1,000,000: còn   967,000 token cho tài liệu
```

Hai kích thước cửa sổ là loại Anthropic công bố (1 triệu ở một nhóm mô hình mới, 200 nghìn ở các mô hình Claude khác); các số còn lại là giả định.

**Tạo bài thử vị trí.** Hàm sau dựng ba bản của cùng một văn bản dài, cài một dữ kiện ở đầu, giữa, cuối. Dán từng bản vào mô hình bạn dùng, hỏi, lặp ba lần và đếm số lần đúng.

```python
def bai_thu(du_kien, dong_nen, so_dong=400):
    than = [f"{i:03d}. {dong_nen}" for i in range(so_dong)]
    kq = {}
    for ten, vi_tri in (("đầu", 5), ("giữa", so_dong // 2), ("cuối", so_dong - 5)):
        van_ban = than[:vi_tri] + [du_kien] + than[vi_tri:]
        kq[ten] = "\n".join(van_ban) + "\n\nCâu hỏi: mã kho lưu trữ là gì? Trích nguyên dòng."
    return kq

for ten, noi_dung in bai_thu("Mã kho lưu trữ là KV-4821.", "Ghi chú định kỳ, không có gì mới.").items():
    dong = next(i for i, s in enumerate(noi_dung.splitlines(), 1) if "KV-4821" in s)
    print(f"{ten:<5} dữ kiện ở dòng {dong:>3} / {len(noi_dung.splitlines())}")
```

```text
đầu   dữ kiện ở dòng   6 / 403
giữa  dữ kiện ở dòng 201 / 403
cuối  dữ kiện ở dòng 396 / 403
```

Phần nền cố ý đơn điệu nên bài thử này khá dễ. Muốn sát thực tế, hãy thay bằng tài liệu của bạn. Chúng tôi chưa chạy bài thử này trên mô hình nào.

**Hỗ trợ phía máy chủ.** Anthropic có [compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) (Claude tự tóm tắt các lượt cũ trên máy chủ) và context editing (xóa kết quả công cụ hoặc khối suy luận cũ). Compaction đang ở bản beta, hãy xem mô hình nào được hỗ trợ trước khi dựa vào. Bài [context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) của họ nêu mục tiêu rất gọn: tập token nhỏ nhất mà giàu tín hiệu nhất.

**Khi nào không cần bận tâm.** Chat ngắn, tệp nhỏ thì khó chạm giới hạn. Còn nếu việc thật sự cần đọc toàn văn, như đối chiếu hợp đồng từ đầu đến cuối, cắt bớt sẽ mất ý: chọn mô hình có cửa sổ lớn và kiểm tra lại kết quả. Với phiên lập trình, xem [hướng dẫn Claude Code](@guide:claude-code).

[Checklist cửa sổ ngữ cảnh](@res:context) miễn phí giúp bạn rà nhanh trước khi dán tài liệu lớn, và [bài về prompt](@guide:prompts) giúp viết chỉ dẫn gọn.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)
- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Liu và cộng sự: Lost in the Middle](https://arxiv.org/abs/2307.03172)

## Câu hỏi thường gặp

### Cửa sổ ngữ cảnh có phải bộ nhớ của mô hình không?

Nó giống bộ nhớ làm việc cho câu trả lời hiện tại. Tính năng "memory" ở một số ứng dụng là lớp riêng: lưu thông tin rồi chèn lại vào cửa sổ.

### Cửa sổ càng lớn thì trả lời càng tốt?

Không hẳn. Nó chứa được nhiều hơn, nhưng đầu vào càng dài thì độ chính xác có thể giảm, và token gửi lại đều tốn thời gian, tiền bạc.

### Token đã cache có giải phóng chỗ trống không?

Không. Phần đầu được cache vẫn nằm trong cửa sổ, chỉ khác giá.

### Tôi tự nới cửa sổ được không?

Không. Đó là thuộc tính của mô hình, đôi khi của gói dịch vụ. Bạn chỉ có thể dùng khéo hơn hoặc đổi mô hình.
