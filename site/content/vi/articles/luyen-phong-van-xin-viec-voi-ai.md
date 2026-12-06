---
id: ai-interview-practice
title: Luyện phỏng vấn xin việc với AI: dự án nhỏ một buổi
seo_title: Luyện phỏng vấn xin việc với AI trong một buổi tối
description: Tập phỏng vấn với AI: soạn kho câu chuyện thật, cho AI hỏi từng câu một, rồi kiểm tra câu trả lời bằng một script Python chạy không cần mạng.
order: 233
category: workflows
tags: phỏng vấn thử|luyện phỏng vấn với AI|tìm việc
tagkeys: interview-practice|mock-interview|job-search
flow: Đọc tin tuyển dụng>Viết chuyện thật>Phỏng vấn thử>Kiểm tra câu trả lời>Tập nói lại
glance: Thời gian=Khoảng một buổi tối|Cần có=Tin tuyển dụng và 4 câu chuyện thật|Rủi ro=Học thuộc hoặc bịa
anchors: luyện phỏng vấn với AI|phỏng vấn thử bằng AI|prompt tập phỏng vấn|phương pháp STAR
sources: National Careers Service: phương pháp STAR|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Người mới
value: Một prompt người phỏng vấn chép dùng được và một script kiểm tra chạy offline, chỉ ra phần STAR bị thiếu, câu chỉ nói "chúng tôi" và con số chưa chứng minh được.
format: mini-project
opening: generic-you-situation
date: 2027-03-02
publish_at: 2027-03-02T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Vài ngày nữa bạn có buổi phỏng vấn, không ai rảnh để tập cùng, và bạn sợ lúc trả lời sẽ nói lộn xộn. Bạn có thể **luyện phỏng vấn xin việc với AI** như sau: đưa cho nó tin tuyển dụng, bảo nó đóng vai người phỏng vấn và hỏi từng câu một, bạn trả lời thành tiếng, xong mới xin nhận xét. Chỉ dùng chuyện có thật. AI là bạn tập cùng, không phải giám khảo quyết định bạn có được nhận hay không.

Dự án nhỏ này mất khoảng một buổi tối. Cuối buổi bạn có một kho câu chuyện nhỏ, bản chép lời một buổi phỏng vấn thử và một script kiểm tra các câu trả lời bạn viết ra.

## Bạn sẽ làm ra gì

| Phần | Là gì | Xong khi |
| --- | --- | --- |
| Danh sách câu hỏi | Rút từ tin tuyển dụng | Mỗi câu gắn với một yêu cầu |
| Kho câu chuyện | Bốn ví dụ thật của bạn | Mỗi chuyện có bốn phần ngắn |
| Buổi tập | Cuộc chat hỏi từng câu | Bạn đã trả lời năm câu thành tiếng |
| Bộ kiểm tra | Script Python chạy offline | Mỗi cảnh báo đã sửa hoặc giải thích được |

CV là chuyện riêng. Nếu CV còn chưa ổn, hãy sửa trước theo bài [AI viết CV xin việc mà vẫn trung thực](@guide:ai-resume-builder). Ở đây bạn chỉ tập nói về những điều vốn đã đúng sự thật.

## Bước 1: biến tin tuyển dụng thành câu hỏi

Mở một cuộc chat mới, dán tin tuyển dụng kèm yêu cầu:

```text
Đây là tin tuyển dụng. Liệt kê năm kỹ năng được đòi hỏi rõ nhất.
Mỗi kỹ năng: trích nguyên văn từ tin, rồi nêu một câu hỏi phỏng vấn
để kiểm tra nó. Không tự thêm yêu cầu.
```

Tự đối chiếu các đoạn trích với tin gốc. Mô hình có thể thêm một yêu cầu nghe rất quen nhưng tin gốc không hề có, đó là một dạng [AI bịa thông tin](@guide:hallucination). Thêm cả những câu thường gặp: vì sao chọn vị trí này, vì sao bạn nghỉ việc cũ hoặc đang rảnh, và bạn muốn hỏi lại điều gì.

## Bước 2: viết kho câu chuyện trước khi chat

Nhiều câu hỏi phỏng vấn đòi một ví dụ. Một cấu trúc phổ biến là STAR. [National Careers Service của Anh](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) mô tả bốn phần:

- **Situation (bối cảnh):** tình huống bạn gặp.
- **Task (nhiệm vụ):** bạn chịu trách nhiệm việc gì.
- **Action (hành động):** các bước cụ thể bạn đã làm.
- **Result (kết quả):** chuyện gì xảy ra và bạn học được gì.

Trang đó cũng khuyên chọn ví dụ khớp với mô tả công việc, lấy từ công việc, gia đình hoặc hoạt động tình nguyện. [Văn phòng hướng nghiệp của MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) gợi ý chuẩn bị ba đến năm câu chuyện dùng linh hoạt. Phần lớn câu trả lời nên dành cho hành động, khoảng 60% là mức tham khảo, và nói "tôi" cho phần việc của chính bạn.

Mỗi chuyện chỉ ghi bốn gạch đầu dòng, đừng viết thành bài để đọc. Chưa đi làm thì dùng đồ án, câu lạc bộ hoặc việc gia đình. Kết quả không có con số thì tả bằng lời điều đã thay đổi. Đừng bao giờ bịa ra số.

## Bước 3: phỏng vấn thử

Dán đoạn này vào một cuộc chat mới, rồi thêm tin tuyển dụng và ghi chú của bạn:

```text
Hãy đóng vai người phỏng vấn cho tin tuyển dụng bên dưới.
Luật:
1. Hỏi MỘT câu rồi dừng, chờ tôi trả lời.
2. Sau câu trả lời, hỏi thêm một câu xoáy vào chỗ yếu.
3. Không khen, không viết lại, không chấm cho tới khi tôi gõ NHẬN XÉT.
4. Không tự thêm chi tiết vào kinh nghiệm của tôi.
5. Sau năm câu, nhận xét: trích lời tôi, chỉ ra chỗ mơ hồ,
   và hỏi xem còn thiếu gì.
Tin tuyển dụng: [dán]
Ghi chú câu chuyện: [dán, đã xoá tên riêng]
```

Giao vai và nêu chỉ dẫn rõ ràng, cụ thể là đúng với [lời khuyên viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), và ý đó dùng được cho trợ lý khác. Trợ lý chat nào cũng thử được. Nếu nó vẫn hỏi ba câu một lúc, nhắc lại luật số 1. Muốn hiểu vì sao đổi lời lại đổi hành vi, xem [cách viết prompt tốt hơn](@guide:prompts).

Bấm giờ, trả lời thành tiếng, rồi gõ lại hoặc đọc cho máy chép lại đại ý những gì bạn nói. Đọc một câu trả lời trau chuốt trên màn hình là tập sai kỹ năng. Nếu công cụ có chế độ giọng nói thì càng tốt, nhưng nhớ xem riêng cài đặt quyền riêng tư của chế độ đó.

## Bước 4: kiểm tra câu trả lời, không cần mạng

Script không biết câu chuyện có thuyết phục hay không. Nó chỉ bắt được các lỗ hổng về hình thức, và không gửi gì đi đâu cả. Lưu thành `kiem_phong_van.py`, chạy `python3 kiem_phong_van.py`. Câu chuyện mẫu là **bịa ra để minh họa mã**. Hãy thay bằng chuyện của bạn.

```python
import re
from unicodedata import normalize

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"\w+", normalize("NFC", text).lower())


def check(story, facts, max_seconds=120, words_per_minute=170):
    """Trả về danh sách chỗ cần xem lại. Danh sách rỗng không phải là điểm đạt."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("thiếu " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))  # tiếng Việt: đếm theo âm tiết
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"quá dài: khoảng {seconds} giây")
    action = words(story.get("action", ""))
    if total and len(action) / total < 0.4:
        flags.append("phần hành động mỏng")
    joined = " ".join(action)
    if len(re.findall(r"\bchúng (?:tôi|em)\b|\bnhóm\b", joined)) > len(
            re.findall(r"(?<!chúng )\b(?:tôi|em)\b", joined)):
        flags.append("nói về nhóm nhiều hơn về bản thân")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("con số chưa xác nhận: " + number)
    return flags


draft = {
    "situation": "Câu lạc bộ ghi danh trên giấy nên hay thất lạc tên trước sự kiện.",
    "task": "Tôi được giao lo phần đăng ký.",
    "action": "Chúng tôi làm biểu mẫu. Nhóm báo mọi người.",
    "result": "Phàn nàn giảm 90 phần trăm.",
}
revised = {
    "situation": "Câu lạc bộ ghi danh trên giấy nên hay thất lạc tên.",
    "task": "Tôi cần sửa việc đăng ký trước sự kiện kế tiếp.",
    "action": ("Tôi hỏi hai người tổ chức xem họ cần thông tin gì. Tôi lập biểu mẫu trực tuyến, "
               "nhờ ba thành viên dùng thử, bỏ một câu hỏi gây nhầm, rồi tôi viết "
               "hướng dẫn ngắn cách điền."),
    "result": "Sự kiện sau, ban tổ chức có một danh sách chung. Tôi học được là phải thử trước khi thông báo.",
}
confirmed = set()  # các con số bạn chứng minh được, dạng chuỗi

for name, story in (("nháp", draft), ("đã sửa", revised)):
    print(name, check(story, confirmed))

assert "con số chưa xác nhận: 90" in check(draft, confirmed)
assert "nói về nhóm nhiều hơn về bản thân" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["thiếu " + p for p in PARTS]
```

Kết quả in ra:

```text
nháp ['phần hành động mỏng', 'nói về nhóm nhiều hơn về bản thân', 'con số chưa xác nhận: 90']
đã sửa []
```

Tốc độ 170 âm tiết mỗi phút và giới hạn hai phút là giả định cho bài tập, không phải chuẩn. Hãy tự bấm giờ một lần rồi chỉnh. Ngưỡng 40% cố ý nới hơn mức tham khảo của MIT, để chỉ báo khi phần hành động sơ sài rõ rệt. Phép đếm đại từ cũng thô, vì tiếng Việt có nhiều cách xưng hô.

## Bước 5: xin nhận xét dùng được

Gõ NHẬN XÉT, rồi yêu cầu nhận xét thật cụ thể:

```text
Với từng câu trả lời: trích một câu còn mơ hồ, nói phần nào của
câu hỏi tôi chưa trả lời, và hỏi tôi một câu mà đáp án của nó
sẽ làm câu trả lời mạnh hơn. Không viết câu trả lời mẫu.
```

Xin câu hỏi gợi mở thay vì bài mẫu sẽ giúp lời lẽ vẫn là của bạn. Nếu trợ lý cứ viết lại, so từng dòng và xóa mọi khẳng định bạn không đưa ra.

Hãy dè dặt với nhận xét về giọng điệu hay sự tự tin, vì cuộc chat bằng chữ chưa hề nghe bạn nói. Hãy ghi âm bằng điện thoại rồi nghe lại một lượt, để ý tốc độ, các tiếng đệm như "ờ", "à" và những câu bỏ lửng.

## Bước 6: tập lại ở mức khó hơn

Chạy vòng hai với vài thay đổi:

1. Cất ghi chú đi.
2. Bảo AI đảo thứ tự câu hỏi.
3. Xin một câu về sai lầm bạn từng mắc.
4. Xin một câu bạn không trả lời được, và tập nói thật điều đó.
5. Kết thúc bằng hai câu bạn hỏi lại về công việc.

Khi không biết, một khuôn đơn giản là đủ: nói điều mình chưa biết, điều gần đó mình biết, và cách mình sẽ tìm hiểu.

## Giữ riêng tư

Xóa địa chỉ, số điện thoại, số giấy tờ và tên người khác trước khi dán. Không đưa vào những gì công ty cũ hoặc hiện tại coi là bí mật. Với ChatGPT, [trang kiểm soát dữ liệu của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) mô tả tùy chọn không dùng cuộc chat mới để huấn luyện, và chế độ chat tạm thời. Công cụ khác có quy định khác, hãy xem từng nơi. Bài [rà soát quyền riêng tư](@guide:ai-privacy-checklist) và [checklist dùng AI an toàn](@res:safety) nói phần còn lại.

## Đi sâu hơn

**Yêu cầu một người phỏng vấn khó tính.** Mô hình dễ dãi có thể bỏ qua những câu trả lời chung chung. Bảo nó hỏi "cụ thể bạn đã làm gì?" mỗi khi phần hành động mơ hồ.

**So hai buổi tập.** Dùng lại năm câu hỏi sau một ngày. Ghi lại những câu hỏi vặn nào vẫn làm bạn lúng túng.

**Tập đúng ngôn ngữ phỏng vấn.** Nếu phỏng vấn bằng tiếng Anh, trả lời bằng tiếng Anh và xin sửa lỗi sau cả vòng, không sửa giữa chừng.

**Biết giới hạn.** AI không biết thang điểm của nhà tuyển dụng, và thông tin nó nói về công ty có thể cũ hoặc sai. Hãy kiểm tra trên trang của chính công ty. Bạn bè, người đi trước hay tư vấn viên hướng nghiệp thấy được những điều cuộc chat không thấy.

## Những điều cần nhớ
- Viết chuyện thật trước, rồi mới để AI chất vấn.
- Mỗi lần một câu, trả lời thành tiếng, nhận xét để sau cùng.
- Bỏ những con số không chứng minh được.
- Dừng lại trước khi câu trả lời nghe như học thuộc.

Nếu buổi tập lộ ra kỹ năng còn thiếu, lên kế hoạch bù bằng [lộ trình học 30 ngày](@guide:ai-learning-roadmap). Cần thêm khuôn prompt dùng lại, xem [bảng mẫu prompt](@res:prompts).

## Câu hỏi thường gặp

### AI có đoán được bạn sẽ đậu phỏng vấn không?

Không. Nó không biết các ứng viên khác hay cách nhà tuyển dụng quyết định. Hãy dùng nó để tìm ra những câu trả lời còn mơ hồ.

### Tập với AI có phải gian lận không?

Tập trước là chuẩn bị. Dùng trợ giúp lén trong buổi phỏng vấn thật là chuyện khác, hãy theo quy định của nhà tuyển dụng.

### Có nên học thuộc câu trả lời hay nhất?

Không. National Careers Service khuyên nói tự nhiên, còn MIT khuyên đừng học thuộc kịch bản. Nhớ ý chính, đừng nhớ từng câu.

### Chưa có nhiều kinh nghiệm thì sao?

Dùng ví dụ thật từ việc học, tình nguyện hoặc gia đình, và nói rõ nguồn gốc của nó.
