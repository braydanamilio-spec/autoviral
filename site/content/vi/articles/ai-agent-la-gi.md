---
id: agents
title: AI Agent là gì? Cách hoạt động và giới hạn
description: AI agent là gì, vòng lặp dùng công cụ hoạt động ra sao, agent giúp ích và thất bại ở đâu, và cách bắt đầu an toàn với agent đầu tiên nhỏ gọn.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: A cost-per-step calculation, a bounded tool-loop template, and an OWASP-based risk checklist that turn the definition into a design decision.
verified: 2026-12-02
---

"AI agent" là một trong những thuật ngữ bị dùng bừa nhiều nhất trong công nghệ hiện nay. Nhà cung cấp gán nhãn này cho đủ thứ, từ một chatbot được đặt tên bóng bẩy đến phần mềm có thể duyệt web, sửa tệp và chạy chương trình. Bài viết này gỡ rối bằng một định nghĩa thực tế, bức tranh rõ ràng về cách agent hoạt động, cái nhìn thẳng thắn về giới hạn của chúng và một cách bắt đầu an toàn.

## Một định nghĩa thực tế

Chatbot trả lời một tin nhắn. **AI agent** theo đuổi một mục tiêu qua nhiều bước. Nó tự quyết định làm gì tiếp theo, dùng **công cụ** (tool) để tác động lên thế giới bên ngoài, xem kết quả và tiếp tục cho đến khi cho rằng mục tiêu đã đạt hoặc cần được giúp đỡ.

Các thành phần chính:

1. **Một mô hình** có khả năng suy luận và ra quyết định, chẳng hạn một mô hình ngôn ngữ lớn.
2. **Công cụ** mà mô hình có thể gọi: tìm kiếm web, máy tính, truy vấn cơ sở dữ liệu, trình chỉnh sửa tệp, trình chạy mã, hàm soạn nháp email.
3. **Một vòng lặp** đưa kết quả của công cụ trở lại mô hình để nó chọn bước kế tiếp.
4. **Mục tiêu và chỉ dẫn** xác định thế nào là thành công và điều gì bị cấm.

Không có gì huyền bí ở đây. Bài [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) của Anthropic kẻ một ranh giới hữu ích giữa **workflow**, nơi các bước do mã cố định sẵn, và **agent**, nơi mô hình tự điều khiển các bước của mình. Nhiều sản phẩm thực tế thực ra là workflow, và thường đó là lựa chọn tốt hơn.

## Vòng lặp của agent

```
mục tiêu -> mô hình suy nghĩ -> chọn công cụ -> công cụ chạy -> trả kết quả
              ^                                                    |
              +--------------- lặp lại đến khi xong ---------------+
```

Một ví dụ cụ thể: bạn nhờ agent, "Tìm ba loại mực in rẻ nhất tương thích với máy in model X và ghi vào bảng tính."

1. Mô hình quyết định tìm kiếm trên web.
2. Nó đọc kết quả và nhận ra cần một trang về độ tương thích.
3. Nó mở trang, trích xuất mã linh kiện, rồi tìm giá.
4. Nó gọi công cụ bảng tính để ghi các dòng.
5. Nó kiểm tra lại công việc và báo cáo kèm nguồn.

Ở mỗi bước, mô hình thấy toàn bộ lịch sử, đó là lý do agent tiêu tốn nhiều [token](@guide:tokens) và cần [quản lý ngữ cảnh](@guide:context) cẩn thận.

## Công cụ hoạt động thế nào

Công cụ là một hàm mà mô hình có thể yêu cầu gọi. Bạn mô tả nó bằng tên, một mô tả ngắn và các đầu vào nó nhận. Mô hình không tự chạy công cụ. Nó xuất ra một yêu cầu có cấu trúc, phần mềm của bạn chạy công cụ, rồi kết quả được đưa lại cho mô hình dưới dạng văn bản. Thiết kế công cụ tốt chiếm phần lớn chất lượng của agent: tên rõ ràng, mô tả rõ ràng, hành động nhỏ và tập trung, thông báo lỗi hữu ích.

Nhiều công cụ có thể được kết nối qua các chuẩn mở như **Model Context Protocol (MCP)** (xem [bài về MCP](@guide:mcp) và [đặc tả chính thức](https://modelcontextprotocol.io/specification/latest)), định nghĩa một cách chung để ứng dụng AI giao tiếp với công cụ và nguồn dữ liệu bên ngoài. Bạn không cần biết chi tiết vẫn hưởng lợi được từ những công cụ hỗ trợ chuẩn này.

## Agent giúp ích ở đâu

Agent phát huy khi nhiệm vụ **nhiều bước, đường đi chưa chắc chắn và kiểm tra được**:

- Lập trình: đọc codebase, sửa đổi, chạy kiểm thử, sửa lỗi.
- Nghiên cứu: thu thập nguồn, so sánh, soạn bản tóm tắt kèm liên kết.
- Việc dữ liệu: làm sạch tệp, gộp bảng tính, tạo báo cáo.
- Vận hành: phân loại phiếu hỗ trợ, soạn nháp phản hồi để con người duyệt.

Chúng hoạt động tốt nhất khi kết quả có thể được xác minh bằng kiểm thử, quy tắc hoặc người duyệt.

## Agent gặp khó ở đâu

- **Lỗi cộng dồn.** Một sai sót nhỏ ở đầu có thể kéo các bước sau đi lệch. Chuỗi càng dài càng dễ trôi dạt.
- **Chi phí và thời gian.** Nhiều bước và lượt gọi công cụ nghĩa là nhiều token và kết quả chậm hơn một câu trả lời đơn lẻ.
- **Quá tự tin.** Mô hình có thể tuyên bố thành công mà chưa kiểm chứng đầy đủ.
- **Mục tiêu mơ hồ.** "Cải thiện marketing của chúng tôi" không phải việc agent hoàn thành được. "Soạn ba tiêu đề dưới 50 ký tự cho thông báo này" thì được.
- **Hành động rủi ro.** Xóa dữ liệu, gửi tin nhắn hay chi tiền không nên diễn ra khi chưa được duyệt.
- **Prompt injection.** Nếu agent đọc trang web hoặc email, văn bản ẩn trong đó có thể cố đưa cho nó chỉ dẫn mới. Hãy coi nội dung từ bên ngoài là dữ liệu, không phải mệnh lệnh, và giới hạn những gì agent được phép làm. [OWASP Top 10 cho ứng dụng LLM](https://genai.owasp.org/llm-top-10/) xếp prompt injection và "excessive agency" (agent được trao quá nhiều quyền) vào danh sách rủi ro hàng đầu.

## Workflow hay agent? Hướng dẫn quyết định đơn giản

| Tình huống | Nên dùng |
| --- | --- |
| Các bước luôn giống nhau | Workflow cố định, có thể mỗi bước một lần gọi mô hình |
| Các bước phụ thuộc vào những gì tìm thấy dọc đường | Agent |
| Một câu hỏi, một câu trả lời | Prompt thường, không cần agent |
| Câu trả lời phải đến từ tài liệu của bạn | [RAG](@guide:rag), có thể là một công cụ của agent |
| Hành động rủi ro cao | Con người duyệt ở mỗi bước rủi ro |

Hãy bắt đầu với thiết kế đơn giản nhất mà vẫn hiệu quả. Chỉ thêm tính tự chủ khi nó xứng đáng với chi phí.

## Thiết kế agent đầu tiên an toàn

1. **Chọn một công việc hẹp** với điểm kết thúc rõ ràng: "mỗi sáng tóm tắt các phiếu hỗ trợ mới thành một bảng."
2. **Chỉ cho công cụ chỉ đọc trước.** Tìm kiếm, đọc và liệt kê trước khi ghi, gửi hay xóa.
3. **Viết chỉ dẫn tường minh**: mục tiêu, công cụ được phép, việc cần làm khi không chắc chắn, và lúc nào phải dừng lại hỏi con người.
4. **Đặt giới hạn**: số bước tối đa, ngân sách token và thời gian chờ.
5. **Yêu cầu duyệt** với mọi việc không thể hoàn tác.
6. **Ghi log mọi thứ** để bạn xem lại agent đã làm gì và vì sao.
7. **Kiểm thử với ví dụ thật** và giữ một bộ đánh giá nhỏ. Theo dõi tỷ lệ thành công, chi phí và các kiểu thất bại.
8. **Cải thiện công cụ và chỉ dẫn** trước khi nghĩ đến một mô hình lớn hơn.

## Hệ thống nhiều agent

Một số hệ thống dùng nhiều agent, ví dụ một agent lập kế hoạch, một agent nghiên cứu và một agent rà soát. Cách này có thể giúp với các nhiệm vụ lớn, nhưng làm tăng chi phí và độ phức tạp, và lỗi phối hợp trở thành những điểm hỏng mới. Hãy thử một agent đơn được thiết kế tốt trước.

## Những ví dụ hằng ngày bạn có thể đã dùng

Trợ lý lập trình sửa tệp và chạy kiểm thử, chế độ nghiên cứu trong ứng dụng chat biết duyệt web và tổng hợp báo cáo, và các công cụ tự động hóa gọi mô hình bên trong quy trình đều mang tính agent. Nếu muốn thử trực tiếp một agent lập trình, hãy xem [hướng dẫn Claude Code cho người mới](@guide:claude-code).

## Đi sâu hơn

Bài này giải thích khái niệm. Muốn xem agent làm việc thật, hãy đọc [các ví dụ agent thực tế](@guide:ai-agents-examples); muốn tự động hóa không cần mô hình tự quyết, xem [tự động hóa AI cho người mới](@guide:automation).

**1. Vòng lặp tối thiểu có chặn an toàn (mã giả, không phải API cụ thể).**

```
MAX_STEPS = 8
ALLOWED = {"search", "read_file"}          # chỉ công cụ chỉ đọc
lich_su = [muc_tieu]
for buoc in range(MAX_STEPS):
    tra_loi = goi_mo_hinh(lich_su, cong_cu=ALLOWED)   # thay bằng SDK bạn dùng
    if tra_loi.xong:
        break
    if tra_loi.cong_cu not in ALLOWED:
        lich_su.append("Công cụ không được phép."); continue
    ket_qua = chay(tra_loi.cong_cu, tra_loi.tham_so)   # kiểm tra đầu vào trước
    lich_su.append(ket_qua[:4000])          # cắt kết quả quá dài
else:
    bao_cao("Hết số bước, chuyển cho con người")
```

Anthropic cũng khuyên đặt điều kiện dừng như số vòng lặp tối đa. Mẫu "suy luận rồi hành động" bắt nguồn từ bài báo [ReAct (Yao và cộng sự)](https://arxiv.org/abs/2210.03629). Với API thật, hãy xem tài liệu hiện hành của nhà cung cấp.

**2. Tính chi phí với giả định rõ ràng.** Giả sử (chỉ để minh họa) chỉ dẫn hệ thống 2.000 token và mỗi bước thêm khoảng 1.000 token. Vì mô hình đọc lại toàn bộ lịch sử ở mỗi bước, tổng token đầu vào sau 10 bước là 10 x 2.000 + 1.000 x (1 + 2 + ... + 10) = 75.000, so với khoảng 3.000 cho một câu trả lời đơn. Chi phí tăng gần theo bình phương số bước, nên giảm số bước, cắt kết quả công cụ và dùng [prompt caching](@guide:caching) đều có ý nghĩa.

**3. Checklist rủi ro.**
- Quyền tối thiểu: mỗi công cụ một việc, ghi và xóa tách riêng.
- Văn bản từ web, email, tệp là dữ liệu không đáng tin, không bao giờ là lệnh.
- Hành động không hoàn tác cần người duyệt.
- Log đủ để dựng lại từng bước.

**Khi lời khuyên này không áp dụng.** Nếu việc chỉ có vài bước cố định, đừng dùng agent: workflow đơn giản rẻ và dễ dự đoán hơn. Con số ở trên chỉ là phép tính minh họa, chi phí thực tế phụ thuộc mô hình, bảng giá và caching của bạn.

## Những điểm cần nhớ

- Agent là mô hình cộng công cụ cộng vòng lặp, hướng tới một mục tiêu.
- Workflow cố định thường đơn giản và đáng tin cậy hơn agent mở.
- Agent mạnh nhất ở các nhiệm vụ nhiều bước và kiểm chứng được.
- Rủi ro: lỗi cộng dồn, chi phí, hành động nguy hiểm và prompt injection.
- Hãy bắt đầu hẹp, chỉ đọc, có log, giới hạn và con người duyệt.

Hãy dùng checklist thiết kế agent miễn phí bên dưới trước khi bạn xây dựng hoặc đưa vào sử dụng một agent.

**Nguồn (đã kiểm tra 2026-12-02)**

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao và cộng sự: ReAct](https://arxiv.org/abs/2210.03629)
- [Đặc tả Model Context Protocol](https://modelcontextprotocol.io/specification/latest)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Câu hỏi thường gặp

### AI agent có giống chatbot không?

Không. Chatbot trả lời tin nhắn. Agent theo đuổi một mục tiêu qua nhiều bước và dùng công cụ để hành động. Một số chatbot có tích hợp tính năng agent.

### Agent có tự suy nghĩ không?

Chúng chọn các bước dựa trên lập luận của mô hình về mục tiêu và kết quả, trong phạm vi công cụ và quy tắc bạn cung cấp. Chúng không có mục tiêu riêng ngoài những chỉ dẫn đó.

### Cho agent truy cập tệp hoặc email của tôi có an toàn không?

Chỉ khi cẩn thận. Chỉ cấp quyền tối thiểu cần thiết, ưu tiên chỉ đọc lúc đầu, yêu cầu duyệt trước khi gửi hoặc xóa, và thận trọng với nội dung không đáng tin như trang web.

### Tôi có cần biết lập trình để dùng agent không?

Không phải lúc nào cũng cần. Nhiều sản phẩm có sẵn agent với giao diện trò chuyện. Tự xây một agent riêng thường cần viết mã hoặc dùng công cụ tự động hóa trực quan.

### MCP là gì?

Model Context Protocol là một chuẩn mở để kết nối ứng dụng AI với công cụ và nguồn dữ liệu theo cách nhất quán.
