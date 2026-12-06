---
id: local-llm
title: Chạy mô hình AI offline trên máy tính với Ollama
description: Chạy AI offline bằng Ollama: cài đặt, tải mô hình, tắt tính năng cloud, kiểm tra bộ nhớ và gọi API cục bộ bằng Python chỉ dùng thư viện chuẩn.
order: 210
category: basics
tags: Ollama|mô hình cục bộ|AI offline
tagkeys: local-llm|beginners
flow: Cài Ollama>Tải mô hình>Tắt cloud>Ngắt mạng thử>Gọi API cục bộ
glance: Địa chỉ cục bộ=127.0.0.1:11434|Cần mạng=khi tải về|Xem bộ nhớ=ollama ps
anchors: chạy AI offline|mô hình AI trên máy tính|Ollama|LLM cục bộ
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Người mới
value: Script Python chỉ dùng thư viện chuẩn, chặn mô hình từ xa và đo tốc độ, kèm cách ước lượng bộ nhớ và phép thử chứng minh máy chạy được khi không có mạng.
format: mini-project
opening: direct-answer
date: 2027-01-27
publish_at: 2027-01-27T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn chạy mô hình AI offline, bạn **cài Ollama, tải một mô hình khi còn mạng, tắt các tính năng cloud, rồi trò chuyện với mô hình đó ngay trên máy mình**. Lúc tải thì cần Internet. Theo [FAQ của Ollama](https://docs.ollama.com/faq), chạy một mô hình đã tải về máy thì prompt của bạn không được gửi tới Ollama. Phần dưới hướng dẫn từng bước, cách tự chứng minh máy chạy được khi ngắt mạng, và những chỗ mô hình cục bộ sẽ làm bạn thất vọng.

Nếu chưa rõ mô hình là gì, hãy đọc [LLM là gì](@guide:llm-explained) trước. Bài đó giải thích vì sao một tệp trên đĩa lại trả lời được câu hỏi.

## Khi nào nên dùng mô hình cục bộ

Dùng mô hình cục bộ là một sự đánh đổi. Bạn được quyền kiểm soát văn bản của mình đi đâu. Đổi lại, bạn mất sự tiện lợi và thường mất một phần chất lượng câu trả lời.

| Hoàn cảnh | Mô hình cục bộ | Trợ lý trực tuyến |
| --- | --- | --- |
| Mạng chập chờn hoặc không có | Dùng được sau khi cài | Không dùng được |
| Văn bản phải ở lại trong máy | Phù hợp, nếu đã tắt cloud | Cần có thỏa thuận đã được duyệt |
| Cần câu trả lời tốt nhất | Thường kém hơn | Thường là lựa chọn tốt hơn |
| Máy cũ hoặc yếu | Có thể chậm hoặc không nạp nổi | Vẫn chạy bình thường |
| Cần tin tức mới | Tự nó không biết gì mới | Tùy sản phẩm |

Những việc nên thử đầu tiên là viết lại một đoạn văn, tóm tắt ghi chú ngắn, soạn nội dung commit hoặc giải thích một đoạn mã. Với những việc này, bạn tự kiểm tra được kết quả. Muốn so sánh rộng hơn, xem [nên chọn mô hình AI nào](@guide:choosing-an-ai-model).

## Cài Ollama và tải một mô hình

1. Tải ứng dụng cho macOS, Windows hoặc Linux theo [hướng dẫn bắt đầu](https://docs.ollama.com/quickstart). [Kho GitHub](https://github.com/ollama/ollama) cũng ghi lệnh cài từ terminal. Hãy đọc script cài đặt trước khi đưa nó vào shell.
2. Mở ứng dụng, hoặc khởi chạy từ terminal.
3. Chọn mô hình trong thư viện của Ollama. Bắt đầu bằng mô hình nhỏ.
4. Tải và chạy. Thay `MODEL_NAME` bằng đúng tên trong thư viện.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Gõ `/bye` để thoát khỏi cuộc trò chuyện. Các lệnh sau giúp bạn quản lý mô hình:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` liệt kê mô hình đã cài. `ps` cho biết mô hình nào đang nằm trong bộ nhớ. `stop` gỡ một mô hình khỏi bộ nhớ, còn `rm` xóa nó khỏi ổ đĩa. Danh sách đầy đủ ở [tài liệu dòng lệnh](https://docs.ollama.com/cli).

Mỗi mô hình có giấy phép riêng. Ollama là mã nguồn mở, nhưng điều đó không quyết định bạn được làm gì với đầu ra của một mô hình. Hãy đọc giấy phép của mô hình trước khi dùng cho công việc.

## Máy của bạn có chứa nổi không?

Muốn ước lượng thô chỉ cần hai con số: mô hình có bao nhiêu tham số, và mỗi tham số lưu bằng bao nhiêu bit. Phần trọng số chiếm khoảng `số tham số × số bit ÷ 8` byte.

Ví dụ, một mô hình 7 tỷ tham số, mỗi tham số lưu bằng 4 bit. Phép tính là 7.000.000.000 × 4 ÷ 8, tức khoảng 3,5 GB. Cũng mô hình đó ở 8 bit cần khoảng 7 GB. Đây là phép tính, không phải số đo. Thực tế sẽ tốn hơn, vì chương trình đang chạy và nội dung cuộc trò chuyện cũng cần bộ nhớ.

Giảm số bit gọi là lượng tử hóa (quantization). Cách này làm tệp nhỏ đi, nhưng độ chính xác có thể giảm. Hãy so câu trả lời trên chính công việc của bạn rồi mới chọn.

Sau khi nạp mô hình, chạy `ollama ps` và nhìn cột bộ xử lý. FAQ giải thích: toàn GPU nghĩa là mô hình nằm trọn trong bộ nhớ đồ họa, toàn CPU là nằm trong RAM, còn chia tỷ lệ là dùng cả hai. Chạy bằng CPU hoặc chia giữa CPU và GPU thường chậm hơn.

## Tắt cloud rồi tự kiểm chứng

Ollama còn chạy được cả mô hình trên cloud. Loại này không offline, và prompt của bạn sẽ rời khỏi máy. Để chỉ chạy cục bộ, FAQ đưa ra hai cách. Đặt `OLLAMA_NO_CLOUD=1`, hoặc ghi nội dung sau vào `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Nếu tệp đã có cấu hình khác, hãy thêm dòng này vào, đừng ghi đè cả tệp. Sau đó khởi động lại Ollama. Bạn sẽ không còn dùng được mô hình cloud và tìm kiếm web.

Biến đặt trong một cửa sổ terminal không phải lúc nào cũng tới được ứng dụng mở từ menu hay chạy dạng dịch vụ. Hãy làm theo hướng dẫn trong FAQ cho đúng hệ điều hành.

Giờ hãy tự kiểm tra:

- Tải mô hình khi còn mạng và chạy thử một lần.
- Thoát hẳn Ollama, rồi tắt Wi-Fi và rút dây mạng.
- Mở lại Ollama, chạy `ollama ls`. Mô hình của bạn phải còn trong danh sách.
- Đặt một câu hỏi bằng `ollama run`. Có câu trả lời nghĩa là cấu hình này chạy được không cần mạng.
- Chỉ nối mạng lại sau khi đã thử mọi tính năng bạn định dùng.

Chạy cục bộ không đồng nghĩa với bí mật tuyệt đối. Phần mềm khác trên máy, bản sao lưu và lịch sử shell vẫn có thể giữ văn bản của bạn. Các thói quen trong bài [dùng AI an toàn](@guide:safety) và [checklist dùng AI an toàn](@res:safety) vẫn cần thiết.

## Gọi mô hình cục bộ bằng Python

Ollama mở một API HTTP ngay trên máy bạn. Mặc định, API lắng nghe ở `127.0.0.1` cổng `11434`. Script dưới đây chỉ dùng thư viện chuẩn. Script liệt kê mô hình cục bộ, bỏ qua mục trỏ tới máy chủ từ xa, gửi một câu hỏi và báo tốc độ. Chú thích trong mã viết bằng tiếng Anh.

Lưu thành `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Trước hết hãy chạy không kèm tham số. Chế độ này dùng câu trả lời giả, nên không cần Ollama và không cần mạng:

```bash
python3 local_llm.py
```

Đây là kết quả khi chúng tôi chạy:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

Con số 25 đến từ dữ liệu giả trong script, không nói gì về phần cứng của bạn. Khi Ollama đang chạy, hãy dùng các lệnh thật:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Viết lại cho lịch sự: gửi tệp cho tôi ngay."
```

Tốc độ bằng `eval_count` chia cho `eval_duration`. [API generate](https://docs.ollama.com/api/generate) báo thời gian bằng nano giây, nên script chia cho một tỷ. Mặc định, API trả kết quả dạng luồng (stream). Script đặt `stream` là false để nhận về một khối JSON duy nhất. Việc chặn mô hình từ xa dựa vào trường `remote_host` và `remote_model` của [danh sách mô hình](https://docs.ollama.com/api/tags). Đó chỉ là một lớp bảo vệ thêm, không thay cho chế độ chỉ chạy cục bộ.

## Đi sâu hơn

**Độ dài ngữ cảnh.** Đây là lượng văn bản mô hình xét được trong một lần, tính bằng [token](@guide:tokens). [Trang độ dài ngữ cảnh](https://docs.ollama.com/context-length) của Ollama cho biết mức mặc định phụ thuộc vào bộ nhớ đồ họa còn trống, và cửa sổ lớn hơn cần thêm bộ nhớ. Nếu một tài liệu dài có vẻ bị bỏ qua, đây là nguyên nhân hay gặp. Hãy xem mức mặc định hiện hành trên trang đó, vì nó có thể thay đổi. Bài [cửa sổ ngữ cảnh](@guide:context) mô tả các dấu hiệu.

Bạn có thể đặt giá trị này khi khởi động máy chủ Ollama:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Bộ nhớ sau khi trả lời.** FAQ cho biết mặc định mô hình còn được giữ trong bộ nhớ thêm vài phút. Thiết lập `keep_alive` thay đổi khoảng thời gian này, còn `ollama stop` gỡ mô hình ngay lập tức.

**Ai gọi được API.** [Trang xác thực](https://docs.ollama.com/api/authentication) ghi rõ API cục bộ không yêu cầu xác thực. Địa chỉ mặc định chỉ nhận kết nối từ chính máy bạn. Đổi `OLLAMA_HOST` thành `0.0.0.0` sẽ mở API ra cả mạng của bạn. Đừng làm vậy nếu chưa đặt lớp kiểm soát truy cập phía trước.

**Dung lượng ổ đĩa.** Mô hình rất nặng. FAQ liệt kê thư mục mặc định của từng hệ điều hành và biến `OLLAMA_MODELS` để chuyển chỗ lưu.

**Đánh giá bằng ví dụ của bạn.** Viết mười đầu vào thật và mô tả thế nào là câu trả lời tốt. Chạy chúng trên hai mô hình. Bài [kiểm thử câu trả lời AI](@guide:llm-eval) chỉ cách so sánh công bằng.

## Xử lý sự cố

- **Không có phản hồi ở cổng 11434.** Ollama chưa chạy. Mở ứng dụng hoặc chạy `ollama serve`.
- **Không tìm thấy mô hình.** Chạy `ollama ls` và chép đúng tên, kể cả phần sau dấu hai chấm.
- **Trả lời rất chậm.** Xem `ollama ps`. Thử mô hình nhỏ hơn hoặc ngữ cảnh ngắn hơn.
- **Tải lỗi khi dùng mạng công ty.** Có thể cần proxy. Xem FAQ và hỏi bộ phận CNTT trước.
- **Trả lời tự tin nhưng sai.** Mô hình nhỏ có thể bịa thông tin. Điều gì quan trọng thì phải đối chiếu với nguồn gốc.

## Khi nào lời khuyên này không áp dụng

Bài này dành cho một người dùng trên một máy. Máy chủ dùng chung cho cả nhóm cần xác thực, ghi nhật ký, cập nhật và một người chịu trách nhiệm. Nơi làm việc chịu quy định chặt có thể cấm phần mềm chưa duyệt, dù nó chạy offline. Chúng tôi chỉ chạy thử chế độ không mạng của script. Chúng tôi không đo mô hình hay phần cứng cho bài này, nên không đưa ra con số tốc độ nào.

## Câu hỏi thường gặp

### Dùng Ollama có cần internet không?

Cần, để tải Ollama và mô hình. Sau đó mô hình cục bộ chạy ngay trên máy bạn. Hãy thử khi đã ngắt mạng như hướng dẫn ở trên.

### Có bắt buộc phải có card đồ họa không?

Không. FAQ có mô tả trường hợp mô hình chạy hoàn toàn trên CPU. Chạy như vậy thường chậm hơn GPU.

### Có cần tài khoản hay API key không?

API cục bộ thì không. Đăng nhập dành cho mô hình cloud và một số tính năng đăng tải, tải về.

### Mô hình cục bộ có đọc được tệp của tôi không?

Tự nó thì không. Mô hình chỉ thấy văn bản bạn gửi vào. Công cụ hoặc agent bạn nối với mô hình thì có thể đọc tệp, nên hãy kiểm tra quyền của chúng.

### Cập nhật và gỡ thế nào?

Theo FAQ, ứng dụng trên macOS và Windows tự tải bản cập nhật, còn Linux thì chạy lại script cài đặt. Xóa mô hình bằng `ollama rm`.
