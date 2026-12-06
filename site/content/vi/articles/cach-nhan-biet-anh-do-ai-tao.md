---
id: spot-ai-images
title: Cách nhận biết ảnh AI và giới hạn của việc phát hiện
seo_title: Cách nhận biết ảnh do AI tạo ra
description: Cách nhận biết ảnh AI: tìm nguồn, đọc Content Credentials và nhãn IPTC, dò dấu chìm, soi lỗi hình, và vì sao không thấy gì chưa chứng minh ảnh thật.
order: 218
category: workflows
tags: ảnh AI|Content Credentials|xác minh
tagkeys: ai-images|content-provenance|verification
flow: Tìm nguồn>Đọc xuất xứ>Dò dấu chìm>Soi hình>Quyết định
glance: Việc đầu tiên=tìm nguồn|Không thấy dấu=chưa chứng minh gì|Chưa chắc=đừng chia sẻ
anchors: nhận biết ảnh AI|kiểm tra ảnh do AI tạo|ảnh này có phải AI không|Content Credentials là gì
sources: C2PA: explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verify AI-generated content in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: photo metadata user guide|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative AI and fraud|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Người mới
value: Bảng ý nghĩa khi thấy và không thấy tín hiệu cho từng cách kiểm tra, kèm mã quét dấu xuất xứ chạy ngoại tuyến và giới hạn của nó.
format: checklist
opening: direct-answer
date: 2027-02-08
publish_at: 2027-02-08T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Chỉ nhìn bằng mắt thì bạn không thể biết chắc một bức ảnh có phải do AI tạo ra hay không. Cách hữu ích nhất để **nhận biết ảnh AI** là kết hợp bốn bước theo thứ tự: **tìm nguồn gốc ảnh**, **đọc dữ liệu xuất xứ trong tệp**, **dùng công cụ dò dấu chìm đúng với loại công cụ có thể đã tạo ảnh**, rồi mới **soi lỗi hình**. Một tín hiệu đáng tin được tìm thấy có thể cho bạn biết điều gì đó. Không tìm thấy gì thì gần như không chứng minh ảnh là thật.

Vì vậy câu trả lời trung thực thường là "tôi chưa xác minh được". Câu đó vẫn có ích: nếu bức ảnh đang thúc bạn chuyển tiền, chia sẻ hay hoảng sợ, chưa xác minh được là đủ lý do để dừng lại.

## Mỗi cách kiểm tra nói được gì

| Cách kiểm tra | Tìm thấy nghĩa là | Không thấy nghĩa là |
| --- | --- | --- |
| Nguồn gốc | Có người chịu trách nhiệm đăng, kèm bối cảnh | Bạn chưa tìm ra |
| Content Credentials | Có hồ sơ được ký về xuất xứ và chỉnh sửa | Không nói gì: đây là tuỳ chọn và có thể bị gỡ |
| Nhãn nguồn IPTC | Tệp tự khai là do AI tạo | Không nói gì: nhãn có thể thiếu hoặc bị xoá |
| Công cụ dò dấu chìm | Thấy đúng loại dấu mà nó biết | Chỉ là không thấy loại dấu đó |
| Soi bằng mắt | Một lý do để nghi ngờ | Không nói gì: ảnh sạch lỗi vẫn có thể là ảnh tạo |

Hãy đọc kỹ cột bên phải. Phần lớn nhầm lẫn nằm ở đó.

## Bước 1: tìm nguồn trước khi phóng to

Hỏi xem ai đăng đầu tiên, khi nào, và họ nói ảnh chụp cái gì. Tìm kiếm ngược bằng hình ảnh trên công cụ tìm kiếm bạn vẫn dùng. Tìm bản đăng sớm hơn, bản lớn hơn, hoặc một cơ quan báo chí, tài khoản chính thức đứng tên cho bức ảnh.

Bước này còn bắt được thứ mà công cụ dò AI không bắt được: **ảnh thật nhưng chú thích sai**. Ảnh lũ cũ được gắn thành lũ hôm nay không hề là ảnh tổng hợp, nhưng vẫn gây hiểu lầm.

Nếu thông tin quan trọng, hãy kiểm tra kỹ như khi đọc câu trả lời của AI. [Checklist kiểm tra thông tin AI](@res:hallucination) là danh sách ngắn cho việc đó.

## Bước 2: đọc dữ liệu xuất xứ

Một số máy ảnh, phần mềm chỉnh sửa và công cụ tạo ảnh gắn **Content Credentials**, theo chuẩn C2PA. [Tài liệu giải thích của C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) mô tả đây là hồ sơ xuất xứ được ràng buộc bằng mật mã với tệp. Thay đổi làm đứt liên kết giữa hồ sơ và tệp thì có thể bị phát hiện.

Chính tài liệu đó cũng nói rõ giới hạn:

- Chỉ riêng dữ liệu xuất xứ không cho biết nội dung có đúng, chính xác hay không.
- Lịch sử có thể không đầy đủ, ví dụ khi chỉnh bằng công cụ không ghi lại.
- Đây là tính năng tuỳ chọn, nên ảnh không có nó không đương nhiên là ảnh đáng ngờ.

[Trang hỏi đáp của C2PA](https://c2pa.org/faqs/) cũng cho biết dữ liệu này có thể bị tách khỏi tệp. Dấu chìm hoặc dấu vân tay nội dung có thể giúp khôi phục, nhưng đừng trông đợi điều đó ở mọi bức ảnh.

Tín hiệu thứ hai, đơn giản hơn, là trường metadata tên Digital Source Type. [Hướng dẫn metadata ảnh của IPTC](https://www.iptc.org/std/photometadata/documentation/userguide/) ghi rằng nội dung do AI tạo nên dùng giá trị `trainedAlgorithmicMedia`. Đó là lời khai ghi trong tệp, không phải kết quả giám định.

## Kiểm tra nhanh trên máy bằng Python

Đoạn mã dưới tìm vài chuỗi đánh dấu nói trên trong tệp. Nó chạy ngoại tuyến, chỉ dùng thư viện chuẩn và không tải gì lên mạng, phù hợp với ảnh riêng tư.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "có nhắc c2pa",
    b"trainedalgorithmicmedia": "nhãn nguồn AI",
    b"compositewithtrainedalgorithmicmedia": "nhãn ảnh ghép có AI",
    b"compositesynthetic": "nhãn ảnh ghép tổng hợp",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "không thấy dấu nào (không chứng minh gì)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["nhãn nguồn AI"] and b == ["có nhắc c2pa"] and c == []
```

Lưu thành `quet_dau.py`. Chạy `python3 quet_dau.py anh.jpg` với tệp của bạn, hoặc chạy không tham số để tự thử, kết quả là:

```text
demo-labelled: nhãn nguồn AI
demo-credentials: có nhắc c2pa
demo-stripped: không thấy dấu nào (không chứng minh gì)
```

Cần hiểu đúng một lần "tìm thấy". Mã này **không xác minh chữ ký nào cả**. Nó chỉ thấy vài chữ cái xuất hiện đâu đó trong tệp. Ai cũng có thể gõ các chữ đó vào tệp, còn dữ liệu bị nén hoặc lưu ở nơi khác thì mã bỏ sót. Thấy dấu thì nên kiểm tra tiếp bằng công cụ xác minh đúng nghĩa.

Hãy dùng tệp gốc nếu được. Ảnh chụp màn hình là một ảnh mới của màn hình, đừng mong nó giữ metadata của tệp gốc. Xin người gửi chính tệp đó.

## Bước 3: dùng công cụ dò dấu chìm, biết rõ phạm vi

Google gắn một dấu chìm tên SynthID vào nội dung do mô hình AI của họ tạo, và ứng dụng Gemini có thể kiểm tra dấu này. Theo [trang trợ giúp của Google](https://support.google.com/gemini/answer/16722517):

- Phép dò dấu chìm chỉ nhận ra nội dung tạo bằng công cụ AI của Google.
- Không thấy SynthID thì hệ thống AI khác vẫn có thể đã tạo ra ảnh.
- Kết quả có thể không kết luận được, ví dụ khi ảnh quá ít chi tiết để mang dấu hoặc phần chỉnh sửa rất nhỏ.
- Gemini còn đọc được Content Credentials phiên bản 2.2 trở lên từ các sản phẩm trong danh sách; metadata lưu từ xa không được hỗ trợ.
- Có giới hạn dung lượng tệp và hạn mức mỗi ngày.

Vậy "Gemini không thấy SynthID" là một kết luận rất hẹp, không phải giấy chứng nhận ảnh thật. Tải ảnh lên cũng là gửi tệp cho bên thứ ba. Đừng tải giấy tờ tuỳ thân, ảnh y tế hay ảnh riêng của người khác khi chưa cân nhắc; xem [rà soát bảo mật dữ liệu khi dùng AI](@guide:ai-privacy-checklist).

Hãy thận trọng với trang web hứa cho ra một con số "xác suất là AI". Hỏi xem họ đã thử với công cụ tạo ảnh nào, xử lý ảnh bị thu nhỏ hay nén lại ra sao, bằng chứng công bố ở đâu. Không tìm được thì đừng coi con số đó là bằng chứng.

## Bước 4: soi hình, sau cùng

[Thông báo của FBI về gian lận dùng AI tạo sinh](https://www.ic3.gov/PSA/2024/PSA241203) gợi ý tìm các lỗi như bàn tay, bàn chân méo, răng hoặc mắt thiếu tự nhiên, khuôn mặt lạ, phụ kiện vô lý, bóng đổ sai, dấu mờ, và chuyển động kỳ quặc trong video.

Thứ tự nên soi với ảnh tĩnh:

1. Bàn tay, tai, răng và mắt.
2. Chữ trên biển hiệu, phù hiệu, bao bì.
3. Bóng đổ và phản chiếu: có cùng một hướng sáng không?
4. Đường viền nơi tóc, kính, trang sức giáp với nền.
5. Chi tiết lặp lại hoặc chảy nhoè trong đám đông, hoa văn.

Đây là manh mối, không phải phép thử. Ảnh thật cũng có thể trông lạ do nhoè chuyển động, bộ lọc, nén hay chế độ làm đẹp. Công cụ tạo ảnh liên tục thay đổi, nên lỗi từng phổ biến có thể không còn ở bức ảnh tiếp theo. Muốn hiểu ảnh kiểu này được làm ra thế nào, đọc bài về [công cụ AI tạo ảnh miễn phí](@guide:free-ai-image-generators).

## Một ví dụ ra quyết định

Giả sử bạn nhận ảnh chuyển tiếp chụp cây cầu sập ở địa phương, kèm lời "chia sẻ ngay".

- Bạn tìm mà không thấy chính quyền hay báo nào đưa tin.
- Tệp không có dữ liệu xuất xứ, điều này không nói lên gì.
- Phép dò dấu chìm không thấy gì, chỉ loại trừ phần mà nó nhìn được.
- Một đoạn lan can cong lạ, có thể do hư hỏng, do nén hoặc do AI.

Kết luận đúng là **chưa xác minh được**. Đừng chia sẻ. Bạn không cần chứng minh ảnh giả mới được quyền không chuyển tiếp.

## Khi có tiền bạc hoặc an toàn liên quan

Ảnh giả thường chỉ là một mảnh của vụ lừa: "người thân" nằm viện, "kiện hàng" kèm ảnh hư hỏng, hồ sơ của người bạn chưa từng gặp. Lúc đó, thôi soi điểm ảnh và xác minh con người qua kênh bạn đã tin từ trước. Bài [cuộc gọi lừa đảo giả giọng AI và deepfake](@guide:voice-clone-scams) hướng dẫn cách chuẩn bị cùng gia đình.

Về thói quen hằng ngày, xem [dùng AI an toàn](@guide:safety) và [checklist dùng AI an toàn](@res:safety). Nếu bạn là người đăng ảnh, hãy nói rõ khi AI tạo hoặc sửa ảnh; trang [công khai nội dung AI](@page:ai) là một ví dụ.

## Đi sâu hơn: xác minh chữ ký khác với phỏng đoán

Hai loại công cụ rất dễ bị lẫn. **Công cụ xác minh xuất xứ** kiểm tra chữ ký: hồ sơ này có được ký không, còn khớp với tệp không? **Công cụ dò** thì ước đoán từ nội dung hoặc tìm dấu ẩn. Loại đầu có thể chắc chắn về hồ sơ nhưng không nói gì về tệp không có hồ sơ. Loại sau xử lý được tệp không metadata, nhưng chỉ trong tầm phương pháp của nó.

Ngay cả chữ ký hợp lệ vẫn để lại câu hỏi: bạn có tin người ký không, và họ khẳng định chính xác điều gì? Tài liệu C2PA chỉ gán cho người ký những khẳng định được liệt kê cụ thể, và cho biết đặc tả lõi tự nó không giải quyết danh tính. Hãy đọc nội dung hồ sơ, đừng dừng ở cái huy hiệu.

## Điểm chính cần nhớ

- Bắt đầu từ nguồn, không phải từ điểm ảnh.
- Tìm thấy thì có thông tin; không thấy thì gần như chưa chứng minh gì.
- Biết công cụ dò bao phủ loại công cụ tạo ảnh nào.
- Khi ai đó đòi tiền hoặc hành động gấp, xác minh người, đừng chỉ xác minh ảnh.

## Câu hỏi thường gặp

### Có công cụ nào khẳng định chắc một ảnh là thật không?

Không thể dựa vào việc vắng tín hiệu. Hồ sơ xuất xứ hợp lệ từ người ký bạn tin có thể cho biết tệp từ đâu tới, nhưng không chứng minh cảnh trong ảnh đúng như chú thích nói.

### Ảnh mất metadata có phải ai đó đang giấu gì không?

Không nhất thiết. Metadata có thể mất qua sao chép, chụp màn hình hay xử lý thông thường. Thiếu dữ liệu chỉ là thiếu dữ liệu.

### Với khuôn mặt, tôi tin mắt mình được không?

Dùng mắt để đặt nghi vấn, không để kết luận. Kiểm tra nguồn, và nếu là lời nhờ vả của người quen thì gọi số đã lưu.

### Không quyết được thì nên nói gì?

Nói "tôi chưa xác minh được ảnh này" và kể những gì đã kiểm tra. Như vậy có ích hơn một phỏng đoán đầy tự tin.
