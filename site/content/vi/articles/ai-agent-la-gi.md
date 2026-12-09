---
id: agents
title: Bạn có cần AI agent không? Cây quyết định
description: Chọn AI agent, workflow cố định hay một prompt thường, qua cây quyết định, vòng lặp có rào chắn chạy được, phép tính token, độ tin cậy và an toàn.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Vòng lặp agent chạy được với "mô hình đóng thế" cho bốn kịch bản (có rào chắn nổ), kèm phép tính token tăng theo bước và độ tin cậy dây chuyền do chúng tôi chạy.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao và cộng sự: ReAct|https://arxiv.org/abs/2210.03629;;Đặc tả MCP|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
ai_review: 3d1f1307e83f2122 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-09
---

4 lần và 15 lần. Đó là mức token mà đội kỹ sư Anthropic cho biết, theo dữ liệu của họ, agent và hệ nhiều agent thường tiêu so với một cuộc chat ([bài về hệ nghiên cứu đa agent](https://www.anthropic.com/research/multi-agent-research-system)). Tự chủ có giá. Nên trước khi hỏi "làm agent thế nào", hãy hỏi "việc này có cần agent không". Bài này đưa bạn từ tình huống cụ thể đến một khuyến nghị, rồi cho bạn tận mắt xem rào chắn của một agent nhỏ hoạt động.

## Agent khác chatbot ở đâu

Chatbot trả lời một tin nhắn. **AI agent** đi nhiều bước tới một mục tiêu: mô hình chọn hành động, phần mềm của bạn chạy **công cụ** (tìm kiếm, đọc tệp, truy vấn dữ liệu, gửi email), mô hình đọc kết quả rồi chọn tiếp, đến khi xong hoặc bị dừng.

Bài [Building effective agents](https://www.anthropic.com/research/building-effective-agents) kẻ một đường ranh dễ dùng: **workflow** là mô hình và công cụ chạy theo đường mã định sẵn; **agent** là mô hình tự điều phối quy trình và cách dùng công cụ. Cũng bài đó khuyên chọn giải pháp đơn giản nhất có thể, kể cả khi điều đó nghĩa là không dựng agent nào.

## Đi theo cây này

```
1. Chỉ một câu hỏi, một câu trả lời?
   CÓ    -> Prompt thường. Dừng.
   KHÔNG -> câu 2
2. Lần nào các bước cũng như nhau?
   CÓ    -> Workflow cố định, mã cầm lái. Dừng.
   KHÔNG -> câu 3
3. Bước sau có tùy vào thứ tìm được ở bước trước?
   KHÔNG -> Workflow thêm một hai nhánh. Dừng.
   CÓ    -> câu 4
4. Kết quả có kiểm tra được bằng test, quy tắc hoặc người?
   KHÔNG -> Khoan tự động. AI soạn nháp, người làm.
   CÓ    -> câu 5
5. Có hành động không lấy lại được (gửi, xóa, chuyển tiền, đăng)?
   CÓ    -> Agent, người duyệt từng hành động đó.
   KHÔNG -> Agent có trần số bước, trần token, ghi log.
```

| Việc của bạn | Nên dùng | Lý do |
| --- | --- | --- |
| Trả lời khách theo chính sách của shop | [RAG](@guide:rag) | Tra rồi trả lời là bước cố định |
| Sửa lỗi, chạy test, lặp lại | Agent lập trình như [Claude Code](@guide:claude-code) | Test kiểm được, bạn xem diff |
| Sáng nào cũng gom đơn vào bảng | Workflow | Bước không đổi |
| "Làm marketing tốt lên" | Chưa dùng gì | Không kiểm được, viết lại mục tiêu |

Muốn làm nhánh 2 không cần mã, xem [tự động hóa AI cho người mới](@guide:automation). Muốn xem trường hợp cụ thể, đọc [ví dụ agent thực tế](@guide:ai-agents-examples).

## Xem rào chắn hoạt động

Đoạn mã sau là **mô phỏng**: thay vì mô hình thật, một "diễn viên đóng thế" đọc danh sách lệnh gọi công cụ soạn sẵn, nên chạy offline và không gửi gì đi đâu. Thứ đáng xem là bốn rào chắn: trần số bước, trần token, người duyệt cho công cụ không phải chỉ đọc, và dừng khi lặp lệnh. Kích thước token là giả định: lượt đầu 3.000, mỗi bước thêm 1.000.

```python
SO_BUOC, TRAN_TOKEN = 8, 40_000
CHI_DOC = {"tim_kiem", "doc_trang"}

def agent(dong_the, duyet=lambda lenh: False):
    dung, dem, nhat_ky = 0, {}, []
    for buoc in range(SO_BUOC):
        dung += 3_000 + 1_000 * buoc          # mỗi lượt gửi lại lịch sử
        if dung > TRAN_TOKEN:
            return nhat_ky + [f"dừng: hết token ở bước {buoc + 1}"], dung
        lenh = dong_the(buoc)
        if lenh is None:
            return nhat_ky + ["xong"], dung
        dem[lenh] = dem.get(lenh, 0) + 1
        if dem[lenh] == 3:
            return nhat_ky + [f"dừng: lặp 3 lần {lenh[0]}"], dung
        if lenh[0] not in CHI_DOC and not duyet(lenh):
            nhat_ky.append(f"chặn: {lenh[0]}")
        else:
            nhat_ky.append(f"chạy: {lenh[0]}")
    return nhat_ky + ["dừng: hết số bước"], dung

def theo_kich_ban(*ds):
    return lambda i: ds[i] if i < len(ds) else None

kich_ban = {
    "bình thường": theo_kich_ban(("tim_kiem", "đổi trả"), ("doc_trang", "p1")),
    "trang web xui gửi dữ liệu": theo_kich_ban(("doc_trang", "p9"), ("gui_email", "x@example.com")),
    "kẹt vòng lặp": lambda i: ("tim_kiem", "đổi trả"),
    "lan man": lambda i: ("doc_trang", f"p{i}"),
}
dau, them = (f"{x:,}".replace(",", ".") for x in (3_000, 1_000))
print(f"giả định token: lượt đầu {dau}, mỗi bước thêm {them}")
for ten, mo_hinh in kich_ban.items():
    nhat_ky, dung = agent(mo_hinh)
    print(f"{ten}: {' | '.join(nhat_ky)}  [{dung:,} token]")
```

```text
giả định token: lượt đầu 3.000, mỗi bước thêm 1.000
bình thường: chạy: tim_kiem | chạy: doc_trang | xong  [12,000 token]
trang web xui gửi dữ liệu: chạy: doc_trang | chặn: gui_email | xong  [12,000 token]
kẹt vòng lặp: chạy: tim_kiem | chạy: tim_kiem | dừng: lặp 3 lần tim_kiem  [12,000 token]
lan man: chạy: doc_trang | chạy: doc_trang | chạy: doc_trang | chạy: doc_trang | chạy: doc_trang | chạy: doc_trang | dừng: hết token ở bước 7  [42,000 token]
```

Kịch bản thứ hai cố ý cho "mô hình" nghe theo lời dặn cài trong trang web. Cổng duyệt chặn được email mà không cần nhận ra đó là tấn công. Kịch bản cuối chạm trần token trước trần số bước, nên cần cả hai.

Muốn thành agent thật, thay phần đóng thế bằng lệnh gọi mô hình. Với Claude, [tài liệu tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mô tả vòng đi: mô hình trả khối `tool_use`, mã của bạn chạy rồi gửi lại `tool_result`.

## Nếu quyết định dựng

Chọn một việc hẹp, có vạch đích rõ. Công cụ chỉ đọc trước. Viết ra mục tiêu, công cụ được phép, làm gì khi không chắc, khi nào phải hỏi. Ghi log mọi lệnh. Giữ một bộ việc thử nhỏ, theo dõi tỷ lệ xong, chi phí và kiểu lỗi trước khi đổi mô hình. Nhiều agent thêm chi phí và chuyện phối hợp, nên thử một agent trước.

## Đi sâu hơn

**Token phình thế nào, và dây chuyền dễ đứt ra sao.** Phép tính thứ hai giả sử mỗi bước đúng độc lập với xác suất p, thì cả chuỗi n bước đúng với p mũ n. Bước thật không độc lập và agent có thể tự sửa, nên coi đây là trực giác, không phải dự báo.

```python
print("số bước  token đầu vào   p=0,99   p=0,95")
for n in (1, 5, 10, 20):
    token = sum(3_000 + 1_000 * i for i in range(n))
    print(f"{n:>7}  {token:>13,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
số bước  token đầu vào   p=0,99   p=0,95
      1          3,000     0.99     0.95
      5         25,000     0.95     0.77
     10         75,000     0.90     0.60
     20        250,000     0.82     0.36
```

Gấp đôi số bước từ 10 lên 20 làm token đầu vào tăng hơn ba lần trong giả định này. [Prompt caching](@guide:caching) có thể giảm giá phần lặp lại; cách tính xem ở [bài về token](@guide:tokens).

**Nguồn gốc của vòng lặp.** Bài báo [ReAct](https://arxiv.org/abs/2210.03629) nghiên cứu việc để mô hình đan xen suy luận với hành động, cùng kiểu vòng "chọn, làm, đọc kết quả" mô tả ở trên.

**An toàn.** Coi mọi kết quả công cụ là dữ liệu, không phải mệnh lệnh. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) thừa nhận chưa rõ có cách phòng prompt injection tuyệt đối hay không, và khuyên cấp quyền tối thiểu, người duyệt hành động đặc quyền. Khi nối công cụ qua [MCP](@guide:mcp), [đặc tả](https://modelcontextprotocol.io/specification) yêu cầu host phải được người dùng đồng ý rõ ràng trước khi gọi công cụ, và coi mô tả công cụ là không đáng tin trừ khi đến từ server tin cậy.

**Mô phỏng này còn thiếu gì.** Nó tin vào *tên* công cụ. Một công cụ "chỉ đọc" mà tải URL tùy ý vẫn có thể làm lộ dữ liệu qua chính địa chỉ được gọi, nên phải giới hạn cả tham số. [Viết chỉ dẫn rõ](@guide:prompts) có ích nhưng không phải hàng rào bảo mật.

**Khi nào không áp dụng.** Bước không đổi thì chẳng cần vòng lặp. Sản phẩm agent dựng sẵn tự lo giới hạn, nhưng vẫn nên xem nó được chạm vào đâu.

Dùng checklist thiết kế agent miễn phí (@res:agents) trước khi dựng hoặc đưa vào dùng.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Tài liệu Claude: Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao và cộng sự: ReAct](https://arxiv.org/abs/2210.03629)
- [Đặc tả Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Câu hỏi thường gặp

### AI agent có giống chatbot không?

Không. Chatbot trả lời. Agent đi nhiều bước và dùng công cụ để hành động. Một số ứng dụng chat có sẵn tính năng agent.

### Cho agent vào tệp hay email có an toàn không?

Chỉ khi bạn nắm được giới hạn: quyền tối thiểu, đọc trước, duyệt trước khi gửi hoặc xóa.

### Không biết lập trình có dùng được không?

Sản phẩm làm sẵn thì được. Tự dựng thường cần mã hoặc công cụ tự động hóa kéo thả.

### MCP là gì?

Model Context Protocol là chuẩn mở để nối ứng dụng AI với công cụ và nguồn dữ liệu.
