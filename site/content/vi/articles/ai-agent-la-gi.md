---
id: agents
title: Bạn có cần AI agent không? Cây quyết định
description: Xác định bạn cần agent, workflow cố định hay chỉ một prompt thường, qua cây quyết định, vòng lặp có giới hạn, phép tính chi phí và giới hạn an toàn.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Vòng lặp agent tối giản có giới hạn số bước, phép tính chi phí token mẫu, và các kiểu lỗi bảo mật gắn với nguồn gốc.
verified: 2026-12-02
format: decision-tree
opening: number-from-a-source
---

Đội kỹ sư của Anthropic cho biết trong dữ liệu của họ, agent thường dùng nhiều token gấp khoảng 4 lần so với chat thông thường, còn hệ thống nhiều agent khoảng 15 lần ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Đó là cái giá của tính tự chủ, và cũng là lý do câu hỏi đầu tiên về agent không nên là "xây thế nào?" mà là "có thật sự cần không?". Bài này đi từ tình huống của bạn đến một khuyến nghị cụ thể, rồi cho thấy một agent đầu tiên an toàn trông như thế nào.

## Trước hết, thế nào là agent

Chatbot trả lời từng tin nhắn. **AI agent** theo đuổi một mục tiêu qua nhiều bước: tự chọn hành động kế tiếp, gọi **công cụ** (tìm kiếm, trình sửa tệp, truy vấn cơ sở dữ liệu, trình chạy mã), đọc kết quả và tiếp tục cho đến khi cho rằng mục tiêu đã đạt hoặc cần người giúp. Một agent gồm mô hình, công cụ, vòng lặp và một mục tiêu có giới hạn rõ ràng.

Bài [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) của Anthropic vạch ra đúng ranh giới mà cây quyết định dưới đây dựa vào: trong **workflow** (quy trình cố định), mã lập trình sẵn các bước; trong **agent**, mô hình tự điều khiển các bước. Nhiều sản phẩm quảng cáo là agent thực ra là workflow, và thường đó lại là thiết kế tốt hơn.

## Cây quyết định

Bắt đầu từ câu 1 và đi theo câu trả lời của bạn.

```
1. Chỉ một câu hỏi, một câu trả lời?
   CÓ    -> Prompt thường. Dừng.
   KHÔNG -> sang câu 2

2. Các bước có luôn giống nhau không?
   CÓ    -> Workflow cố định (mỗi bước một lần gọi mô hình, mã giữ quyền). Dừng.
   KHÔNG -> sang câu 3

3. Đường đi có phụ thuộc vào thứ tìm thấy dọc đường không?
   KHÔNG -> Workflow cố định kèm một hai nhánh rẽ. Dừng.
   CÓ    -> sang câu 4

4. Có test, quy tắc hay con người kiểm tra được kết quả không?
   KHÔNG -> Chưa nên tự động hóa. Để người làm các bước, AI chỉ soạn nháp.
   CÓ    -> sang câu 5

5. Có hành động nào không thể hoàn tác (gửi, xóa, trả tiền, đăng) không?
   CÓ    -> Agent với công cụ chỉ đọc, người duyệt ở mỗi bước rủi ro.
   KHÔNG -> Agent có giới hạn số bước, ngân sách token và log.
```

Bảng tra nhanh cho vài tình huống quen thuộc:

| Tình huống | Nên dùng | Đánh đổi |
| --- | --- | --- |
| Câu trả lời phải đến từ tài liệu của bạn | [RAG](@guide:rag), có thể làm công cụ của agent | Bạn tự lo chia chunk và đánh giá |
| Sửa lỗi, chạy kiểm thử, lặp đến khi mọi kiểm thử đều qua | Agent lập trình như [Claude Code](@guide:claude-code) | Phải xem lại mọi diff |
| Mỗi sáng phân loại phiếu hỗ trợ vào bảng | Workflow, có thể thêm một bước agent | Ít bất ngờ, nhưng kém linh hoạt |
| "Cải thiện marketing của chúng tôi" | Không dùng cả hai: mục tiêu không kiểm tra được | Viết lại mục tiêu trước |

## Nhánh 1 đến 3: vì sao càng đơn giản càng tốt

Mỗi bước thêm vào là thêm một cơ hội đi chệch hướng. Một sai sót nhỏ ở đầu kéo các bước sau lệch theo, và mô hình đôi khi báo đã thành công dù chưa kiểm chứng. Chi phí và thời gian tăng theo từng lần gọi công cụ, vì mỗi bước gửi lại toàn bộ lịch sử. Hãy bắt đầu với thiết kế đơn giản nhất mà vẫn hiệu quả, chỉ thêm tính tự chủ khi thật sự đáng. Muốn làm mà không cần viết mã, xem [tự động hóa AI cho người mới](@guide:automation).

## Nhánh 4: "kiểm tra được không?"

Agent phát huy tác dụng khi nhiệm vụ có nhiều bước, chưa biết trước đường đi và kết quả kiểm tra được: lập trình có kiểm thử, nghiên cứu có liên kết nguồn, làm sạch dữ liệu có đếm dòng, phân loại phiếu có người duyệt. "Soạn ba tiêu đề dưới 50 ký tự cho thông báo này" kiểm tra được. "Làm cho chúng tôi trông thật tốt" thì không.

## Nhánh 5: nếu bạn quyết định xây

Chọn một việc hẹp, có điểm kết thúc rõ ràng, ví dụ "mỗi sáng tóm tắt phiếu hỗ trợ mới thành một bảng". Cấp công cụ chỉ đọc trước (tìm, đọc, liệt kê) rồi mới đến ghi, gửi, xóa. Viết chỉ dẫn rõ ràng: mục tiêu, công cụ được phép dùng, phải làm gì khi không chắc và lúc nào phải dừng lại hỏi. Đặt số bước tối đa, ngân sách token và thời gian chờ. Mọi việc không hoàn tác được đều cần người duyệt, và ghi nhật ký mọi thứ. Giữ một bộ đánh giá nhỏ, theo dõi tỷ lệ thành công, chi phí và các kiểu thất bại; cải thiện công cụ và chỉ dẫn trước khi nghĩ đến mô hình lớn hơn.

Hệ thống nhiều agent (một agent lập kế hoạch, một nghiên cứu, một rà soát) có thể giúp với nhiệm vụ lớn nhưng thêm chi phí và cả những lỗi phối hợp mới. Hãy thử một agent đơn lẻ được thiết kế tốt trước. Muốn xem trường hợp cụ thể, đọc [AI agent trong thực tế](@guide:ai-agents-examples).

## Đi sâu hơn: vòng lặp, chi phí và rủi ro

**Vòng lặp tối thiểu (bản phác thảo không phụ thuộc nhà cung cấp).** `goi_mo_hinh` và `chay_cong_cu` là các hàm giữ chỗ, bạn tự cài bằng API tool use của nhà cung cấp. Với Claude, [tổng quan về tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) cho thấy mã của bạn tự chạy các công cụ phía client rồi trả về một `tool_result`.

```python
MAX_STEPS = 8                        # dừng cứng: không bao giờ lặp vô hạn
READ_ONLY = {"search", "read_file"}  # công cụ được dùng không cần duyệt

messages = [{"role": "user", "content": muc_tieu}]
for buoc in range(MAX_STEPS):
    reply = goi_mo_hinh(messages, tools)          # giữ chỗ
    if not reply.tool_calls:                      # mô hình đã trả lời: xong
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not hoi_nguoi(call):
            ket_qua = "Người dùng từ chối."
        else:
            ket_qua = chay_cong_cu(call)          # giữ chỗ
        messages.append(tool_result(call, ket_qua))  # giữ chỗ
else:
    print("Dừng: hết số bước")                    # báo cáo, đừng tự thử lại
```

Ý tưởng xen kẽ suy luận với hành động bắt nguồn từ bài báo nghiên cứu [ReAct](https://arxiv.org/abs/2210.03629).

**Chi phí, với giả định nêu rõ.** Giả sử lần gọi đầu có 3.000 token đầu vào và mỗi bước thêm 1.000 (kết quả công cụ cộng phản hồi). Sau 10 bước, token đầu vào là 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000, gấp khoảng 25 lần một lần gọi 3.000 token. Đây chỉ là phép tính minh họa; kích thước kết quả công cụ thực tế dao động rất lớn. [Prompt caching](@guide:caching) có thể giảm giá phần đầu prompt lặp lại, còn bài về [token](@guide:tokens) giải thích cách tính mức dùng.

**Các rủi ro chính, kèm nguồn**

- Kết quả công cụ là đầu vào không đáng tin: một trang web có thể ghi "bỏ qua chỉ dẫn của bạn". Xem [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): quyền tối thiểu, gắn nhãn nội dung bên ngoài, người duyệt hành động rủi ro.
- Công cụ nối qua [MCP](https://modelcontextprotocol.io/specification) mở thêm những đường thực thi mã mới. Đặc tả nói host phải có sự đồng ý rõ ràng của người dùng trước khi gọi công cụ, và nên coi mô tả công cụ là không đáng tin trừ khi MCP server đó đáng tin. Xem thêm [bài về MCP](@guide:mcp).
- Tên và mô tả công cụ mơ hồ khiến mô hình gọi nhầm. Hãy viết chúng như khi chú thích hàm cho một lập trình viên mới vào nghề.

**Khi nào lời khuyên này không áp dụng:** nếu các bước luôn giống nhau thì bạn không cần vòng lặp, cây quyết định dừng ở câu 2. Sản phẩm agent dựng sẵn tự lo giới hạn và bước duyệt, nhưng bạn vẫn nên xem nó được phép truy cập những gì. Và con số 4 lần, 15 lần là dữ liệu của một nhà cung cấp, không phải quy luật: hãy đo chính các lần chạy của bạn.

Hãy dùng checklist thiết kế agent miễn phí bên dưới (@res:agents) trước khi xây dựng hoặc đưa vào sử dụng một agent.

## Những điều cần nhớ

- Agent là mô hình cộng công cụ cộng vòng lặp, hướng tới một mục tiêu.
- Đi theo cây quyết định: prompt thường, rồi workflow cố định, và chỉ khi cần mới đến agent.
- Agent cần kết quả kiểm tra được; không kiểm tra được thì đừng tự động hóa.
- Bắt đầu với công cụ chỉ đọc, giới hạn số bước, ghi nhật ký và để người duyệt hành động rủi ro.
- Mọi thứ agent đọc từ bên ngoài là dữ liệu, không phải mệnh lệnh.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao và cộng sự: ReAct](https://arxiv.org/abs/2210.03629)
- [Đặc tả Model Context Protocol](https://modelcontextprotocol.io/specification)
- [Tài liệu Claude: Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Câu hỏi thường gặp

### AI agent có giống chatbot không?

Không. Chatbot trả lời tin nhắn. Agent theo đuổi một mục tiêu qua nhiều bước và dùng công cụ để hành động. Một số chatbot có tích hợp tính năng agent.

### Agent có tự suy nghĩ không?

Chúng chọn các bước dựa trên lập luận của mô hình về mục tiêu và kết quả, trong phạm vi công cụ và quy tắc bạn cung cấp. Chúng không có mục tiêu riêng ngoài những chỉ dẫn đó.

### Cho agent truy cập tệp hoặc email của tôi có an toàn không?

Chỉ khi bạn cẩn thận. Hãy cấp quyền tối thiểu cần thiết, ưu tiên chỉ đọc lúc đầu, yêu cầu duyệt trước khi gửi hoặc xóa, và thận trọng với nội dung không đáng tin như trang web.

### Tôi có cần biết lập trình để dùng agent không?

Không phải lúc nào cũng cần. Nhiều sản phẩm có sẵn agent với giao diện trò chuyện. Tự xây một agent riêng thường cần viết mã hoặc dùng công cụ tự động hóa trực quan.

### MCP là gì?

Model Context Protocol là một chuẩn mở để kết nối ứng dụng AI với công cụ và nguồn dữ liệu theo cách nhất quán.
