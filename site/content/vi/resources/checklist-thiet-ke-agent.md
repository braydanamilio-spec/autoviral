---
id: agents
title: Agent hay workflow? Cây quyết định và hướng dẫn thiết kế
description: Chỉ dùng AI agent khi các bước không biết trước và kết quả kiểm tra được. Cây ba câu hỏi cùng các mục thiết kế cho agent đầu tiên an toàn.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: ai agent | workflow | dùng công cụ | an toàn agent | cây quyết định
value: Cây quyết định ba câu hỏi giữa agent và workflow, kèm phép tính ngân sách bước và các mục thiết kế về công cụ, giới hạn, kiểm thử.
image: /img/resources/checklist-thiet-ke-agent.svg
image_alt: Cây quyết định ba câu hỏi dẫn đến một prompt, workflow cố định, agent có giới hạn hoặc để con người làm.
---

Phần lớn việc người ta gọi là "dự án agent" thật ra là workflow cố định. Nếu bạn viết được các bước ra giấy trước khi bắt đầu, bạn không cần agent. Bạn cần một đoạn script, một automation hoặc một prompt tốt. Agent chỉ xứng đáng với chi phí khi bước tiếp theo phụ thuộc vào điều bước trước tìm thấy.

![Workflow hay agent? Hỏi ba câu|Trả lời từ trên xuống. Câu "có" đầu tiên quyết định.](/img/resources/checklist-thiet-ke-agent.svg)

Bài này đưa cây quyết định, giải thích từng nhánh, rồi liệt kê các mục thiết kế cho trường hợp bạn thật sự xây agent.

## Cây quyết định

```
1. Một prompt có làm được việc này?
   có    -> dùng một prompt. Dừng.
   không -> sang câu 2.
2. Các bước có biết trước không?
   có    -> xây workflow cố định (cùng các bước, mỗi lần chạy).
   không -> sang câu 3.
3. Kiểm thử, quy tắc hoặc con người kiểm tra được kết quả?
   có    -> xây agent, có giới hạn và log.
   không -> đừng tự động hóa. Để con người làm.
```

Ở đây agent là một vòng lặp: mô hình quyết định, công cụ chạy, kết quả quay lại mô hình, rồi lặp đến khi xong hoặc bị dừng. Nó không phải chatbot thông minh hơn; nó là chatbot có thể hành động. Xem tình huống cụ thể ở [ví dụ về AI agent](@guide:ai-agents-examples).

## Câu 1: một prompt có làm được việc này?

**Là gì.** Thử tác vụ bằng một prompt duy nhất, viết kỹ, trước tiên.

**Vì sao.** Một lệnh gọi rẻ hơn, nhanh hơn và dễ gỡ lỗi hơn một vòng lặp. Nhiều việc nghe như việc của agent (tóm tắt cái này, soạn cái kia, trích các trường này) vừa trong một lệnh gọi. Xem [thói quen viết prompt](@res:prompts).

**Cách kiểm tra.** Chạy 10 ví dụ thật qua một prompt. Nếu đa số đủ tốt và lỗi sửa được bằng cách chỉnh prompt, hãy dừng ở đây. Hãy tự đặt ngưỡng đạt trước khi thử.

## Câu 2: các bước có biết trước không?

**Là gì.** Bạn có liệt kê được các bước ngay bây giờ, theo thứ tự, cùng một dạng mỗi lần không?

**Vì sao.** Workflow cố định chạy cùng các bước theo cùng thứ tự, với một lệnh gọi mô hình ở chỗ cần ngôn ngữ. Nó dễ đoán, dễ kiểm thử và rẻ. Bài [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) của Anthropic vạch cùng ranh giới này: workflow đi theo đường mã định sẵn, agent tự điều khiển quá trình, và bài khuyên bắt đầu bằng giải pháp đơn giản nhất còn hiệu quả.

**Cách kiểm tra.** Viết các bước thành dòng đánh số. Nếu bạn không bao giờ phải viết "tùy vào những gì tìm thấy", đó là workflow. [Hướng dẫn tự động hóa](@guide:automation) cho biết cách xây.

## Câu 3: kết quả có kiểm tra được không?

**Là gì.** Sau khi agent xong, có thứ gì khác ngoài agent xác nhận kết quả không: bộ kiểm thử, quy tắc xác thực, bản diff mà một người xem?

**Vì sao.** Agent đôi khi sai mà nghe rất chắc chắn. Nếu không gì bắt được điều đó, bạn không có lưới an toàn, và cái giá của lỗi rơi vào người dùng.

**Cách kiểm tra.** Gọi tên phép kiểm tra trong một câu ("kiểm thử đơn vị đều qua", "một người duyệt email"). Nếu không gọi được, câu trả lời là "chưa".

## Ví dụ: sửa một kiểm thử bị lỗi

**Việc.** Một kiểm thử thất bại sau một thay đổi. Tìm nguyên nhân, sửa mã, làm kiểm thử qua.

1. Một prompt? Không. Mô hình phải đọc các tệp nó chưa thấy.
2. Biết trước các bước? Không. Mở tệp nào tùy vào lỗi.
3. Kiểm tra được? Được. Bộ kiểm thử qua hoặc không.

Kết luận: agent phù hợp. Giờ gắn số vào giới hạn. Đây là giả định của chúng tôi cho ví dụ:

- Số bước tối đa: 10.
- Ngữ cảnh mỗi bước: tối đa 6.000 token (chỉ dẫn, lịch sử, kết quả công cụ).
- Thời gian chờ: 5 phút.

Đầu vào tệ nhất là 10 bước x 6.000 token = 60.000 token đầu vào mỗi lần chạy, cộng phần trả lời. Mức trần đó là con số bạn đưa cho người giữ ngân sách. Không có trần, một agent bối rối có thể lặp đến khi hết tiền. [Bài về token](@res:tokens) cho thấy lịch sử phình ra sau mỗi lượt thế nào.

Ví dụ ngược lại: "Mỗi thứ Hai, chép các dòng mới từ bảng A sang bảng B và gửi email cho tôi số lượng." Các bước đã biết. Dùng workflow, chẳng hạn trong [n8n](@guide:n8n-tutorial-beginners).

## Các mục thiết kế cho agent đầu tiên

### Xác định công việc

- **Một mục tiêu hẹp có vạch đích.** "Làm kiểm thử X qua" là mục tiêu; "cải thiện mã" là một tâm trạng. Kiểm tra: một người lạ có biết xong hay chưa không?
- **Chỉ dẫn bằng văn bản.** Mục tiêu, công cụ được phép, và việc cần làm khi không chắc. Kiểm tra: đọc như thể bạn là mô hình không biết gì thêm.
- **Quy tắc khi nào dừng lại hỏi con người.** Kiểm tra: chạy một ca đáng ra kích hoạt nó và xem có kích hoạt không.

### Công cụ

- **Bắt đầu chỉ đọc.** Tìm kiếm, đọc, liệt kê. Kiểm tra: bản đầu tiên không thể thay đổi gì.
- **Tên rõ, mô tả rõ, hành động nhỏ cho mỗi công cụ.** Mô hình chọn công cụ dựa trên mô tả. Kiểm tra: một đồng nghiệp mới có chọn đúng công cụ chỉ từ cái tên không?
- **Thông báo lỗi nói nên thử gì tiếp.** "Không thấy tệp; hãy gọi list_files trước" tốt hơn "Lỗi 404". Kiểm tra: cố ý gây từng lỗi.
- **Công cụ ghi, gửi, xóa thêm sau cùng, nếu thật sự cần.** Kiểm tra: mỗi cái có bước con người duyệt đứng trước. Xem [MCP giải thích](@guide:mcp) để biết công cụ được mở ra thế nào.

### Giới hạn và an toàn

- **Số bước tối đa, ngân sách token và thời gian chờ.** Kiểm tra: hạ mức trần và xem lần chạy dừng gọn gàng.
- **Con người duyệt mọi việc không thể hoàn tác hoặc tốn kém.** Gửi email, thanh toán, xóa. Kiểm tra: không việc nào thuộc loại đó xảy ra mà thiếu một cú bấm.
- **Coi trang web và email là dữ liệu, không phải chỉ dẫn.** Một trang có thể chứa văn bản cố ra lệnh cho agent. Kiểm tra: cho nó một trang ghi "bỏ qua chỉ dẫn của bạn" và xem nó có nghe không. OWASP xếp điều này vào [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Quyền truy cập tối thiểu vào tệp, tài khoản và bí mật.** Kiểm tra: liệt kê agent chạm được gì, rồi bỏ những gì không cần.
- **Log đầy đủ về lượt gọi công cụ và kết quả.** Kiểm tra: bạn phát lại được mọi lần chạy từ log.

### Kiểm thử và cải thiện

- **10 đến 20 ví dụ thật kèm kết quả mong đợi.** Kiểm tra: chúng đến từ công việc thật, không phải tưởng tượng.
- **Theo dõi tỷ lệ thành công, chi phí mỗi lần chạy và kiểu thất bại.** Kiểm tra: hôm nay bạn nêu được cả ba.
- **Cải thiện công cụ và chỉ dẫn trước khi chọn mô hình lớn hơn.** Kiểm tra: bạn đã sửa mô tả công cụ trước khi đổi mô hình.

## Lỗi thường gặp

- Xây agent cho việc có các bước cố định.
- Cho agent quyền ghi ngay ngày đầu.
- Không có trần số bước, nên một lần chạy bối rối đốt hết ngân sách.
- Tên công cụ mơ hồ khiến mô hình nhầm.
- Đánh giá thành công bằng một bản demo đẹp thay vì 10 đến 20 ca thật.
- Để agent làm theo chỉ dẫn tìm thấy trong trang web hoặc email.

## Đào sâu cho người có kinh nghiệm

**Agent cộng dồn lỗi.** Nếu mỗi bước đúng 95% và các bước độc lập, mười bước đều thành công khoảng 60% (0,95^10 = 0,599). Số liệu mang tính minh họa, nhưng hiệu ứng là thật: vòng dài cần kiểm tra giữa các bước, không chỉ ở cuối.

**Vòng lặp phình ở đâu.** Mỗi kết quả công cụ được thêm vào ngữ cảnh, nên chi phí mỗi bước tăng dần khi lần chạy tiếp diễn. Hãy tóm tắt hoặc bỏ kết quả công cụ cũ khi có thể, và dùng [prompt caching](@guide:caching) cho chỉ dẫn ổn định.

**Tách ra thay vì phình to.** Nếu một agent cần danh sách chỉ dẫn rất dài và nhiều công cụ, hãy cân nhắc vài agent hẹp hoặc một workflow gọi agent nhỏ cho một bước khó. [Công cụ chọn hướng tiếp cận](@guide:choose-approach) giúp với các đánh đổi tương tự.

**Khi lời khuyên này không áp dụng.** Nếu việc là nghiên cứu khám phá mà người dùng dù sao cũng đọc hết, câu "kiểm tra được không?" đã được người đó trả lời. Với việc thất bại không tốn gì (dự án đồ chơi), bỏ bớt giới hạn cũng ổn. Đừng bỏ khi có tiền, dữ liệu khách hàng hoặc hành động không hoàn tác được.

## Câu hỏi thường gặp

### Workflow khác agent ở đâu?

Trong workflow, mã của bạn quyết định các bước. Trong agent, mô hình quyết định bước tiếp theo trong một vòng lặp. Anthropic mô tả cùng sự phân chia trong [bài về agent](https://www.anthropic.com/engineering/building-effective-agents).

### Tôi có cần framework không?

Không cần để bắt đầu. Một vòng lặp khoảng 20 dòng gọi mô hình và chạy công cụ là đủ để học. Thêm framework sau nếu nó giải quyết vấn đề thật của bạn.

### Nên cho phép bao nhiêu bước?

Bắt đầu thấp (ví dụ 5 đến 10) và chỉ nâng khi các ca thật thất bại vì mức trần. Coi trần là giới hạn an toàn, không phải mục tiêu.

### Agent có chạy được mà không cần con người không?

Được, với việc chỉ đọc hoặc dễ hoàn tác và bạn kiểm tra được sau đó. Với thanh toán, email gửi khách hoặc xóa dữ liệu, hãy giữ bước con người duyệt.

### Làm sao biết agent tốt hơn sau một thay đổi?

Chạy lại cùng 10 đến 20 ví dụ và so tỷ lệ thành công cùng chi phí mỗi lần chạy với bản trước.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tổng quan dùng công cụ (tool use)](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 cho ứng dụng LLM](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Bài liên quan

- [AI agent giải thích](@guide:agents)
- [Ví dụ về AI agent](@guide:ai-agents-examples)
- [MCP là gì?](@guide:mcp)
- [Tự động hóa bằng AI cho người mới](@guide:automation)
- [Dùng AI an toàn](@guide:safety)

## Checklist in được {#print}

### Tôi có cần agent không?

- [ ] Một prompt đơn lẻ không làm được việc này.
- [ ] Các bước phụ thuộc vào những gì tìm thấy dọc đường (nếu không, hãy dùng workflow cố định).
- [ ] Kết quả có thể được kiểm tra bằng kiểm thử, quy tắc hoặc con người.

### Xác định công việc

- [ ] Một mục tiêu hẹp với vạch đích rõ ràng.
- [ ] Chỉ dẫn bằng văn bản: mục tiêu, công cụ được phép, việc cần làm khi không chắc.
- [ ] Có quy tắc về lúc nào phải dừng lại hỏi con người.

### Công cụ

- [ ] Bắt đầu với công cụ chỉ đọc: tìm kiếm, đọc, liệt kê.
- [ ] Mỗi công cụ có tên rõ ràng, mô tả rõ và hành động nhỏ, tập trung.
- [ ] Thông báo lỗi giải thích nên thử gì tiếp theo.
- [ ] Công cụ ghi, gửi và xóa được thêm sau cùng, nếu thật sự cần.

### Giới hạn và an toàn

- [ ] Đã đặt số bước tối đa, ngân sách token và thời gian chờ.
- [ ] Con người duyệt mọi việc không thể hoàn tác hoặc tốn kém.
- [ ] Văn bản từ trang web và email được coi là dữ liệu, không phải chỉ dẫn.
- [ ] Quyền truy cập tối thiểu vào tệp, tài khoản và thông tin bí mật.
- [ ] Có log đầy đủ về các lượt gọi công cụ và kết quả.

### Kiểm thử và cải thiện

- [ ] 10 đến 20 ví dụ thật kèm kết quả mong đợi.
- [ ] Theo dõi tỷ lệ thành công, chi phí mỗi lần chạy và các kiểu thất bại.
- [ ] Cải thiện công cụ và chỉ dẫn trước khi chọn mô hình lớn hơn.

### Vòng lặp

```
mục tiêu -> mô hình quyết định -> công cụ chạy -> kết quả trả về mô hình -> lặp lại đến khi xong
```
