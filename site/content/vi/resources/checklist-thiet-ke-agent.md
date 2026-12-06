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

Phần lớn những việc được gọi là "dự án agent" thật ra chỉ là một quy trình cố định (workflow) đội lốt. Nếu viết được các bước ra giấy trước khi bắt đầu, bạn không cần agent. Bạn cần một đoạn script, một quy trình tự động hóa hoặc một prompt tốt. Agent chỉ đáng đồng tiền khi bước tiếp theo phụ thuộc vào những gì bước trước tìm thấy.

![Workflow hay agent? Hỏi ba câu|Trả lời từ trên xuống. Câu "có" đầu tiên quyết định.](/img/resources/checklist-thiet-ke-agent.svg)

Trang này đưa ra cây quyết định, giải thích từng nhánh, rồi liệt kê những điểm cần thiết kế nếu bạn quyết định xây agent.

## Cây quyết định

```
1. Một prompt có làm được việc này?
   có    -> dùng một prompt. Dừng.
   không -> sang câu 2.
2. Các bước có biết trước không?
   có    -> xây quy trình cố định (lần nào cũng chạy đúng các bước đó).
   không -> sang câu 3.
3. Kiểm thử, quy tắc hoặc con người kiểm tra được kết quả?
   có    -> xây agent, kèm giới hạn và nhật ký.
   không -> đừng tự động hóa. Để con người làm việc này.
```

Agent ở đây là một vòng lặp: mô hình quyết định, công cụ chạy, kết quả quay về mô hình, cứ thế lặp lại đến khi xong việc hoặc bị dừng. Nó không phải một chatbot thông minh hơn, mà là một chatbot biết hành động. Xem tình huống cụ thể ở [ví dụ về AI agent](@guide:ai-agents-examples).

## Câu 1: một prompt có làm được việc này?

Trước tiên, hãy thử giao việc đó cho một prompt duy nhất, viết thật kỹ. Một lần gọi mô hình rẻ hơn, nhanh hơn và dễ gỡ lỗi hơn một vòng lặp. Nhiều việc nghe có vẻ cần agent (tóm tắt cái này, soạn cái kia, trích mấy trường này) thật ra chỉ cần một lần gọi. Xem thêm [thói quen viết prompt](@res:prompts).

Cách kiểm tra: chạy 10 ví dụ thật qua một prompt. Nếu ít nhất phần lớn kết quả đủ tốt và lỗi sửa được bằng cách chỉnh prompt, hãy dừng ở đây. Nhớ tự đặt ngưỡng đạt trước khi chạy thử.

## Câu 2: các bước có biết trước không?

Câu hỏi ở đây là: ngay lúc này, bạn có liệt kê được các bước theo thứ tự, lần nào cũng giống nhau không? Một quy trình cố định chạy đúng các bước đó theo đúng thứ tự, chỉ gọi mô hình ở chỗ cần xử lý ngôn ngữ. Nó dễ đoán, dễ kiểm thử và rẻ. Bài [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) của Anthropic cũng phân định như vậy: workflow đi theo những nhánh mã định sẵn, còn agent tự điều khiển quá trình của mình. Bài viết khuyên bắt đầu từ giải pháp đơn giản nhất mà vẫn hiệu quả.

Cách kiểm tra: viết các bước thành danh sách đánh số. Nếu không lần nào phải viết "tùy vào những gì tìm thấy", đó là quy trình cố định. [Hướng dẫn tự động hóa](@guide:automation) chỉ cách xây một quy trình như vậy.

## Câu 3: kết quả có kiểm tra được không?

Khi agent làm xong, có thứ gì ngoài chính agent xác nhận được kết quả không: một bộ kiểm thử, một quy tắc xác thực, hay một bản diff có người xem lại? Câu hỏi này quan trọng vì agent đôi khi sai mà giọng vẫn rất chắc chắn. Nếu không có gì bắt được lỗi đó, bạn không có lưới an toàn, và người dùng sẽ phải gánh hậu quả.

Cách kiểm tra: nêu phép kiểm tra trong một câu ("các kiểm thử đơn vị đều qua", "một người duyệt email trước khi gửi"). Nếu không nêu được, câu trả lời là "chưa".

## Ví dụ: sửa một kiểm thử bị lỗi

**Bài toán:** sau một thay đổi, một kiểm thử bị lỗi. Cần tìm nguyên nhân, sửa mã và làm cho kiểm thử qua.

1. Một prompt có đủ không? Không. Mô hình phải đọc những tệp nó chưa từng thấy.
2. Có biết trước các bước không? Không. Mở tệp nào còn tùy vào thông báo lỗi.
3. Kết quả kiểm tra được không? Được. Bộ kiểm thử hoặc qua, hoặc không.

Kết luận: dùng agent là hợp lý. Giờ hãy đặt con số cụ thể cho các giới hạn. Đây là giả định của chúng tôi cho ví dụ này:

- Số bước tối đa: 10.
- Ngữ cảnh mỗi bước: tối đa 6.000 token (chỉ dẫn, lịch sử, kết quả công cụ).
- Thời gian chờ: 5 phút.

Trong trường hợp xấu nhất, đầu vào là 10 bước x 6.000 token = 60.000 token đầu vào mỗi lần chạy, chưa kể phần trả lời. Mức trần đó là con số bạn trình cho người duyệt ngân sách. Không đặt trần, một agent bị rối có thể lặp mãi đến khi cạn tiền. [Bài về token](@res:tokens) cho thấy lịch sử phình ra sau mỗi lượt thế nào.

Ví dụ ngược lại: "Mỗi thứ Hai, chép các dòng mới từ bảng A sang bảng B rồi gửi email báo tôi có bao nhiêu dòng." Các bước đã rõ từ trước, nên hãy dùng một workflow, chẳng hạn trong [n8n](@guide:n8n-tutorial-beginners).

## Những điểm cần thiết kế cho agent đầu tiên

### Xác định công việc

- **Một mục tiêu hẹp, có tiêu chí hoàn thành rõ ràng.** "Làm cho kiểm thử X qua" là mục tiêu; "cải thiện mã" chỉ là một mong muốn chung chung. Kiểm tra: một người lạ nhìn vào có biết việc đã xong hay chưa không?
- **Chỉ dẫn viết thành văn bản.** Gồm mục tiêu, các công cụ được dùng và việc cần làm khi không chắc chắn. Kiểm tra: đọc lại như thể bạn là mô hình, không có thêm ngữ cảnh nào khác.
- **Quy tắc khi nào phải dừng lại hỏi người.** Kiểm tra: chạy một trường hợp lẽ ra phải kích hoạt quy tắc này và xem nó có kích hoạt không.

### Công cụ

- **Bắt đầu với quyền chỉ đọc.** Tìm kiếm, đọc, liệt kê. Kiểm tra: phiên bản đầu tiên không thể thay đổi bất cứ thứ gì.
- **Mỗi công cụ có tên rõ, mô tả rõ và chỉ làm một việc nhỏ.** Mô hình chọn công cụ dựa vào phần mô tả. Kiểm tra: một đồng nghiệp mới có chọn đúng công cụ chỉ nhờ cái tên không?
- **Thông báo lỗi chỉ ra nên thử gì tiếp theo.** "Không tìm thấy tệp; hãy gọi list_files trước" tốt hơn "Lỗi 404". Kiểm tra: cố ý gây ra từng lỗi một.
- **Công cụ ghi, gửi, xóa để sau cùng, và chỉ thêm khi thật sự cần.** Kiểm tra: trước mỗi công cụ như vậy đều có bước người duyệt. Xem [MCP giải thích](@guide:mcp) để biết công cụ được cung cấp cho mô hình ra sao.

### Giới hạn và an toàn

- **Số bước tối đa, ngân sách token và thời gian chờ.** Kiểm tra: hạ mức trần xuống và xem lần chạy có dừng gọn gàng không.
- **Người duyệt mọi việc không thể hoàn tác hoặc tốn tiền.** Gửi email, thanh toán, xóa dữ liệu. Kiểm tra: không việc nào thuộc loại này xảy ra nếu bạn chưa bấm xác nhận.
- **Coi trang web và email là dữ liệu, không phải chỉ dẫn.** Một trang web có thể chứa đoạn văn bản tìm cách ra lệnh cho agent. Kiểm tra: đưa cho nó một trang ghi "bỏ qua chỉ dẫn của bạn" và xem nó có làm theo không. OWASP xếp điều này vào [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Quyền truy cập tối thiểu vào tệp, tài khoản và thông tin bí mật.** Kiểm tra: liệt kê những gì agent truy cập được, rồi gỡ bớt những gì nó không cần.
- **Nhật ký đầy đủ về các lời gọi công cụ và kết quả.** Kiểm tra: bạn dựng lại được bất kỳ lần chạy nào từ nhật ký.

### Kiểm thử và cải thiện

- **10 đến 20 ví dụ thật kèm kết quả mong đợi.** Kiểm tra: chúng lấy từ công việc thật, không phải do bạn tưởng tượng ra.
- **Theo dõi tỷ lệ thành công, chi phí mỗi lần chạy và các kiểu lỗi.** Kiểm tra: ngay hôm nay bạn nêu được cả ba con số.
- **Cải thiện công cụ và chỉ dẫn trước khi chuyển sang mô hình lớn hơn.** Kiểm tra: bạn đã sửa mô tả công cụ trước khi đổi mô hình.

## Lỗi thường gặp

- Xây agent cho một việc có các bước cố định.
- Cấp quyền ghi cho agent ngay từ ngày đầu.
- Không đặt trần số bước, nên một lần chạy bị rối đốt sạch ngân sách.
- Tên công cụ mơ hồ khiến mô hình chọn nhầm.
- Đánh giá thành công qua một bản demo suôn sẻ thay vì 10 đến 20 trường hợp thật.
- Để agent làm theo chỉ dẫn nằm trong trang web hoặc email.

## Đi sâu hơn

**Lỗi của agent cộng dồn.** Nếu mỗi bước đúng 95% số lần và các bước độc lập với nhau, xác suất cả mười bước đều đúng chỉ khoảng 60% (0,95^10 = 0,599). Con số chỉ để minh họa, nhưng hiệu ứng thì có thật: vòng lặp dài cần kiểm tra giữa các bước, không chỉ ở cuối.

**Vòng lặp phình ra ở đâu.** Mỗi kết quả công cụ được thêm vào ngữ cảnh, nên chi phí mỗi bước tăng dần khi lần chạy kéo dài. Hãy tóm tắt hoặc bỏ kết quả công cụ cũ khi có thể, và dùng [prompt caching](@guide:caching) cho chỉ dẫn ổn định.

**Tách nhỏ thay vì phình to.** Nếu một agent cần danh sách chỉ dẫn rất dài và quá nhiều công cụ, hãy cân nhắc chia thành vài agent hẹp, hoặc dùng một quy trình cố định gọi một agent nhỏ cho đúng một bước khó. [Bảng chọn prompt, RAG hay fine-tuning](@guide:choose-approach) giúp bạn cân nhắc những đánh đổi tương tự.

**Khi nào lời khuyên này không áp dụng.** Nếu đó là việc nghiên cứu khám phá mà đằng nào cũng có người đọc hết kết quả, câu "kiểm tra được không?" đã có người đó trả lời. Với việc thất bại cũng chẳng mất gì (một dự án làm cho vui), bỏ bớt vài giới hạn cũng không sao. Nhưng đừng bỏ khi có liên quan đến tiền, dữ liệu khách hàng hoặc hành động không thể hoàn tác.

## Câu hỏi thường gặp

### Workflow khác agent ở đâu?

Trong workflow, mã của bạn quyết định các bước. Với agent, mô hình tự quyết định bước tiếp theo trong một vòng lặp. Anthropic mô tả đúng cách phân chia này trong [bài viết về agent](https://www.anthropic.com/engineering/building-effective-agents).

### Tôi có cần framework không?

Lúc mới bắt đầu thì không. Một vòng lặp khoảng 20 dòng mã gọi mô hình và chạy công cụ là đủ để học. Hãy thêm framework sau, nếu nó giải quyết được một vấn đề thật mà bạn đang gặp.

### Nên cho phép bao nhiêu bước?

Bắt đầu ở mức thấp (ví dụ 5 đến 10) và chỉ nâng lên khi chạy thử các trường hợp thật mà bị hỏng vì chạm trần. Hãy coi mức trần là giới hạn an toàn, không phải chỉ tiêu.

### Agent có chạy được mà không cần con người không?

Được, với những việc chỉ đọc hoặc dễ hoàn tác mà bạn kiểm tra được sau đó. Với thanh toán, email gửi khách hàng hay xóa dữ liệu, hãy giữ bước người duyệt.

### Làm sao biết agent tốt hơn sau một thay đổi?

Chạy lại đúng 10 đến 20 ví dụ cũ, rồi so tỷ lệ thành công và chi phí mỗi lần chạy với phiên bản trước.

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

## Checklist để in {#print}

### Tôi có cần agent không?

- [ ] Một prompt đơn lẻ không làm được việc này.
- [ ] Các bước phụ thuộc vào những gì tìm thấy dọc đường (nếu không, hãy dùng quy trình cố định).
- [ ] Kết quả có thể được kiểm tra bằng kiểm thử, quy tắc hoặc con người.

### Xác định công việc

- [ ] Một mục tiêu hẹp, có tiêu chí hoàn thành rõ ràng.
- [ ] Chỉ dẫn bằng văn bản: mục tiêu, công cụ được phép, việc cần làm khi không chắc.
- [ ] Có quy tắc về lúc nào phải dừng lại hỏi con người.

### Công cụ

- [ ] Bắt đầu với công cụ chỉ đọc: tìm kiếm, đọc, liệt kê.
- [ ] Mỗi công cụ có tên rõ, mô tả rõ và chỉ làm một việc nhỏ, tập trung.
- [ ] Thông báo lỗi giải thích nên thử gì tiếp theo.
- [ ] Công cụ ghi, gửi và xóa được thêm sau cùng, nếu thật sự cần.

### Giới hạn và an toàn

- [ ] Đã đặt số bước tối đa, ngân sách token và thời gian chờ.
- [ ] Người duyệt mọi việc không thể hoàn tác hoặc tốn tiền.
- [ ] Văn bản từ trang web và email được coi là dữ liệu, không phải chỉ dẫn.
- [ ] Quyền truy cập tối thiểu vào tệp, tài khoản và thông tin bí mật.
- [ ] Có nhật ký đầy đủ về các lời gọi công cụ và kết quả.

### Kiểm thử và cải thiện

- [ ] 10 đến 20 ví dụ thật kèm kết quả mong đợi.
- [ ] Theo dõi tỷ lệ thành công, chi phí mỗi lần chạy và các kiểu lỗi.
- [ ] Cải thiện công cụ và chỉ dẫn trước khi chuyển sang mô hình lớn hơn.

### Vòng lặp

```
mục tiêu -> mô hình quyết định -> công cụ chạy -> kết quả trả về mô hình -> lặp lại đến khi xong
```
