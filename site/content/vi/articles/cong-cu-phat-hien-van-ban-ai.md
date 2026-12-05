---
id: ai-writing-detectors
title: Công cụ phát hiện văn bản AI đáng tin đến đâu?
seo_title: Công cụ phát hiện văn bản AI đáng tin đến đâu?
description: Công cụ phát hiện văn bản AI chỉ ước đoán, không chứng minh. Xem các thử nghiệm đã công bố, rủi ro gắn nhầm và cách xử lý công bằng khi bị gắn cờ.
order: 235
category: basics
tags: Phát hiện văn bản AI|dương tính giả|liêm chính học thuật
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Nhận điểm số>Coi là manh mối>Thu thập bằng chứng>Trao đổi với người viết>Quyết định công bằng
glance: Điểm số là=ước đoán, không phải bằng chứng|Rủi ro chính=buộc oan người tự viết|Bằng chứng tốt hơn=bản nháp, nguồn, đối thoại
anchors: công cụ phát hiện văn bản AI|kiểm tra bài có phải AI viết|độ chính xác của AI detector|dương tính giả khi phát hiện AI
sources: OpenAI: bộ phân loại văn bản do AI viết|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: dành cho giáo viên|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff và cộng sự: thử nghiệm công cụ phát hiện|https://arxiv.org/abs/2306.15666;;Liang và cộng sự: công cụ phát hiện và người viết không bản ngữ|https://arxiv.org/abs/2304.02819;;Đại học Sydney: dùng AI có trách nhiệm|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Đại học Vanderbilt: tắt bộ phát hiện AI của Turnitin|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Người mới
value: Script tính tỷ lệ nền chạy được, cho thấy bao nhiêu cờ rơi vào người tự viết theo tỷ lệ lỗi giả định, kèm quy trình xem xét công bằng.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-03
publish_at: 2027-03-03T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

26% và 9%. Đó là số OpenAI công bố cho bộ phân loại của chính họ trên một tập thử tiếng Anh. Công cụ chỉ gắn nhãn "likely AI-written" (có khả năng do AI viết) cho 26% văn bản AI, và gắn nhầm nhãn đó cho 9% văn bản người viết. OpenAI đã rút công cụ này ngày 20/7/2023 vì độ chính xác thấp.

Đó là một công cụ cũ, nên các con số không mô tả mọi sản phẩm hiện nay. Bài học thì vẫn đúng: **công cụ phát hiện văn bản AI** đưa ra phỏng đoán về một đoạn văn. Nó không chứng kiến ai viết. Hãy coi điểm số là lý do để xem kỹ hơn, đừng coi là bằng chứng.

## Công cụ biết được gì và không biết gì

Công cụ đọc văn bản đã hoàn thành rồi so các đặc điểm của nó với những gì đã học từ ví dụ. Nó không có mặt lúc bài được viết. Nó không thấy bản nháp, ghi chú hay người viết.

| Kết quả có thể gợi ý | Kết quả không cho biết |
|---|---|
| Cách viết giống kiểu mà công cụ coi là máy tạo | Ai đã gõ những chữ đó |
| Đoạn này đáng xem lại | Có quy định nào bị vi phạm |
| Ước đoán của công cụ cho đúng phiên bản văn bản này | Bài đó có được phép nhờ AI hay không |
| Không có gì chắc chắn khi điểm thấp | Rằng một con người đã viết |

Hai dòng cuối hay bị quên. Sinh viên có thể đã dùng công cụ được phép và đã khai báo. Điểm thấp cũng không phải giấy chứng nhận.

## Các thử nghiệm đã công bố cho thấy gì

- **Thử nhiều công cụ.** Weber-Wulff và cộng sự thử 12 công cụ công khai và hai hệ thống thương mại với văn bản thời ChatGPT. Họ kết luận các công cụ "neither accurate nor reliable" (không chính xác cũng không đáng tin), và nghiêng về phía xếp văn bản vào loại do người viết.
- **Người viết không bản ngữ.** Liang và cộng sự thử một số công cụ được dùng rộng rãi. Bài của người viết tiếng Anh không bản ngữ liên tục bị phân loại nhầm là AI, trong khi bài của người bản ngữ được nhận đúng. Nhóm tác giả khuyên thận trọng khi dùng trong đánh giá, giáo dục.
- **Chính công ty làm ChatGPT.** Một bài trợ giúp của OpenAI dành cho giáo viên nói nghiên cứu của họ không cho thấy các bộ phát hiện đủ tin cậy để phán xét sinh viên. Bài đó cũng cảnh báo văn người viết đôi khi bị gắn nhãn AI.
- **Văn bản ngắn và lạ.** OpenAI cho biết bộ phân loại của họ không đáng tin với văn bản ngắn, kém hơn ngoài tiếng Anh và không dùng được cho mã nguồn.

Các nghiên cứu này là của năm 2023. Công cụ và mô hình đã thay đổi từ đó, theo cả hai hướng. Hãy coi kết quả là bằng chứng về những kiểu lỗi đã biết, không phải bảng xếp hạng hiện tại. Với công cụ bạn định dùng, hãy hỏi độ chính xác được thử trên ngôn ngữ nào, độ dài nào, nhóm người viết nào.

## Vì sao tỷ lệ lỗi nhỏ vẫn làm hại người

Có hai con số quan trọng. **Tỷ lệ dương tính giả** là phần bài người viết bị gắn cờ. **Tỷ lệ phát hiện** là phần bài AI bị gắn cờ. Không con số nào cho biết xác suất một bài cụ thể bị gắn cờ thật sự do AI viết. Điều đó còn tùy văn bản AI phổ biến đến đâu trong cả chồng bài.

Đại học Vanderbilt nêu ý này khi tắt bộ phát hiện AI của Turnitin năm 2023. Họ nhắc tới tỷ lệ dương tính giả 1% mà Turnitin công bố. Áp vào 75.000 bài trường đã nộp lên hệ thống trong năm 2022, tỷ lệ đó có thể nghĩa là khoảng 750 bài bị gắn nhầm.

Bạn có thể thử giả định của mình bằng script ngắn sau. Mọi số đầu vào đều là bịa ra để minh họa, không đo sản phẩm nào.

```python
def xem_xet(tong, ty_le_ai, ty_le_phat_hien, duong_tinh_gia):
    bai_ai = tong * ty_le_ai
    bai_nguoi = tong - bai_ai
    co_dung = bai_ai * ty_le_phat_hien
    co_nham = bai_nguoi * duong_tinh_gia
    tong_co = co_dung + co_nham
    phan_nham = co_nham / tong_co if tong_co else 0.0
    return round(tong_co), round(co_nham), phan_nham

# Chỉ là giá trị giả định, không phải số đo của công cụ thật
for ty_le_ai in (0.50, 0.10, 0.02):
    co, nham, phan = xem_xet(1000, ty_le_ai, 0.80, 0.02)
    print(f"Bài AI {ty_le_ai:>4.0%}: gắn cờ {co:>3}, "
          f"trong đó {nham:>2} là người viết ({phan:.0%} số cờ)")
```

Kết quả in ra:

```text
Bài AI  50%: gắn cờ 410, trong đó 10 là người viết (2% số cờ)
Bài AI  10%: gắn cờ  98, trong đó 18 là người viết (18% số cờ)
Bài AI   2%: gắn cờ  36, trong đó 20 là người viết (55% số cờ)
```

Công cụ ở cả ba dòng giống hệt nhau. Chỉ tỷ lệ bài AI thay đổi. Ở dòng cuối, hơn nửa số người bị gắn cờ không hề dùng AI để viết. Ngoài thực tế bạn hiếm khi biết tỷ lệ đó, nên không tính được xác suất cho một người cụ thể.

## Cách xử lý công bằng khi có cờ

Với giáo viên, biên tập viên và quản lý, một cờ cảnh báo chỉ nên mở đầu quy trình, không kết thúc nó.

1. Ghi lại tên công cụ, ngày, đoạn văn đã kiểm tra và đúng nội dung kết quả.
2. Xem quy định áp dụng. AI bị cấm, bị hạn chế hay được dùng kèm khai báo?
3. Mở các nguồn được trích. Tài liệu bịa là thứ kiểm chứng trực tiếp được. Xem [vì sao AI bịa thông tin](@guide:hallucination).
4. Đề nghị xem bản nháp, ghi chú hoặc lịch sử phiên bản, và nhớ rằng không phải ai cũng lưu.
5. Trao đổi với người viết về lập luận và cách họ xây dựng bài. Để họ trả lời trước khi quyết định.
6. Làm đúng quy trình đã công bố, gồm cả quyền khiếu nại. Không kết luận chỉ dựa vào điểm số.

Trang dành cho sinh viên của Đại học Sydney nói điểm từ bộ phát hiện AI không phải bằng chứng duy nhất trong các vụ việc liêm chính của trường. Nơi khác có quy trình riêng, hãy đọc quy trình của nơi bạn.

Cũng cần nghĩ tới quyền riêng tư. Dán bài của người khác vào một trang bên thứ ba là gửi bài cho công ty đó. Vanderbilt nêu việc xử lý dữ liệu không rõ ràng là một mối lo. Hãy kiểm tra công cụ được đơn vị chấp thuận và xem [checklist quyền riêng tư](@guide:ai-privacy-checklist) trước.

## Nếu chính bài của bạn bị gắn cờ

Đừng hoảng, và đừng bịa ra điều gì. Hỏi công cụ nào đã được dùng, kết quả ghi gì và còn bằng chứng nào khác. Gom bản nháp, ghi chú, nguồn và lịch sử tệp. Giải thích lập luận của bạn bằng lời. Nếu bạn có dùng AI theo bất kỳ cách nào, hãy nói đúng cách đó.

Đừng đem bài chạy qua hết công cụ này tới công cụ khác rồi sửa cho đến khi điểm giảm. Làm vậy là thay đổi bằng chứng và không cho biết gì về tác giả. Cho các bài sau, hãy nắm quy định môn học và giữ nhật ký, như bài [cách dùng AI viết tiểu luận đúng quy định](@guide:ai-essay-rules).

## Đi sâu hơn

**Độ chính xác không phải một con số.** Công cụ có thể được chỉnh để gắn cờ ít hơn. Khi đó nó buộc oan ít người hơn nhưng bỏ lọt nhiều văn bản AI hơn. Nhà cung cấp chỉ nêu một phía thì bạn mới biết nửa câu chuyện.

**Bài viết pha trộn.** Nhiều bài một phần của người, một phần của công cụ: chỗ này một gợi ý ngữ pháp, chỗ kia một câu dịch. Câu hỏi "AI có viết bài này không?" có khi không trả lời được bằng có hay không. Quy định rõ về hỗ trợ được phép hữu ích hơn một phán quyết về văn phong.

**Thiết kế bài đánh giá.** Nộp nháp theo giai đoạn, hỏi đáp ngắn và câu hỏi gắn với nội dung trên lớp cho bằng chứng trực tiếp về việc học. Nên báo trước cho sinh viên.

**Chatbot làm trọng tài.** Hỏi ChatGPT xem nó có viết đoạn văn đó không thì không phải là kiểm tra. OpenAI nói những câu trả lời như vậy không có cơ sở tin cậy và có thể bịa.

**Ảnh là chuyện khác.** Bộ phát hiện văn bản không nói gì về hình ảnh. Xem [cách nhận biết ảnh AI](@guide:spot-ai-images). Về thói quen hằng ngày, đọc [dùng AI an toàn](@guide:safety); về hỗ trợ học tập, xem [công cụ AI cho sinh viên](@guide:ai-tools-for-students).

## Câu hỏi thường gặp

### Công cụ phát hiện AI có chứng minh được ai đó dùng AI không?

Không. Nó chỉ ước đoán từ văn bản. Muốn kết luận công bằng cần bằng chứng khác, như lời giải trình, bản nháp hoặc lỗi kiểm chứng được, theo một quy trình đã công bố.

### Vì sao bài tôi tự viết lại bị gắn cờ?

Thường bạn không biết được, vì nhiều công cụ không giải thích kết quả. Nghiên cứu đã công bố cho thấy bài tiếng Anh của người không bản ngữ bị phân loại nhầm nhiều hơn. OpenAI cũng nhắc tới lối viết công thức hoặc rất cô đọng.

### Công cụ trả phí có chính xác hơn công cụ miễn phí không?

Giá không cho biết điều đó. Nghiên cứu nhiều công cụ năm 2023 có cả hai hệ thống thương mại mà kết luận chung vẫn là phê phán. Hãy yêu cầu thử nghiệm độc lập trên loại văn bản giống của bạn.

### Công cụ có dùng được cho tiếng Việt không?

Đừng mặc định là được. OpenAI cho biết bộ phân loại của họ hoạt động kém hơn ngoài tiếng Anh. Với công cụ khác, hãy tìm thử nghiệm bằng tiếng Việt trước khi dựa vào.
