---
id: llm-tokens-per-second
title: Tốc độ token mỗi giây của LLM: đo TTFT và tốc độ sinh chữ
seo_title: Token mỗi giây của LLM: tự đo bằng Python
description: Chỉ số token mỗi giây gộp hai con số: thời gian chờ chữ đầu tiên và tốc độ sau đó. Script Python thư viện chuẩn đo mọi endpoint LLM có streaming.
order: 250
category: agents-tools
tags: token mỗi giây|độ trễ LLM|streaming
tagkeys: tokens-per-second|latency|streaming
flow: Chọn một endpoint>Cố định prompt và max tokens>Đo token đầu tiên>Đo phần còn lại>Lấy trung vị 5 lần chạy
glance: Hai con số=TTFT và tốc độ sinh|Cách đếm tốt nhất=trường usage của máy chủ|Lần chạy của chúng tôi=chỉ kiểm tra bộ đo, không đo mô hình
anchors: token mỗi giây LLM|thời gian ra token đầu tiên|đo tốc độ LLM|script đo tokens per second
sources: Claude: giảm độ trễ (TTFT)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency;;Claude: streaming messages|https://platform.claude.com/docs/en/build-with-claude/streaming;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama: tương thích OpenAI|https://docs.ollama.com/api/openai-compatibility;;OpenAI API: create chat completion|https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create;;Bảng giá Claude API (fast mode)|https://platform.claude.com/docs/en/about-claude/pricing
related: local-llm, tokens, choosing-an-ai-model, llm-eval
level: Trung cấp
value: Một script thư viện chuẩn đo stream của API kiểu OpenAI, Claude và Ollama, tách thời gian ra token đầu tiên khỏi tốc độ sinh, ưu tiên số token máy chủ báo thay vì đếm mảnh.
format: explainer-deep
opening: question
date: 2027-03-22
publish_at: 2027-03-22T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Bạn hỏi hai mô hình cùng một câu. Mô hình A im lặng hai giây rồi tuôn chữ ào ào. Mô hình B trả lời ngay nhưng chữ hiện ra chậm như gõ phím một ngón. Vậy cái nào nhanh hơn? Câu trả lời tùy bạn cần gì, và một con số "token mỗi giây" duy nhất che mất điều đó.

Bài này tách con số ấy thành hai phần mà người dùng thật sự cảm nhận được. Sau đó là một script Python chỉ dùng thư viện chuẩn, đo cả hai phần trên bất kỳ endpoint nào có streaming: mô hình chạy trên máy bằng [Ollama](@guide:local-llm), một máy chủ kiểu OpenAI, hoặc Claude API. Bạn tự chạy trên máy của mình. Chúng tôi chỉ đưa phương pháp, không đưa bảng xếp hạng tốc độ.

## Hai con số nằm trong "token mỗi giây"

Mô hình viết câu trả lời từng [token](@guide:tokens) một. Khi bật streaming, có hai khoảng chờ cộng lại với nhau.

- **Thời gian ra token đầu tiên (TTFT).** [Hướng dẫn giảm độ trễ](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) của Anthropic định nghĩa đây là thời gian mô hình sinh ra token đầu tiên của câu trả lời, tính từ lúc gửi prompt. Nó gồm đường mạng, hàng đợi, việc nạp mô hình và việc đọc hết prompt của bạn.
- **Tốc độ sinh (decode).** Sau token đầu tiên, mỗi giây có thêm bao nhiêu token. Đây là thứ phần lớn mọi người nghĩ tới khi nghe "token mỗi giây".

Còn một con số dễ lấy nhưng dễ hiểu sai: **tốc độ trọn gói**, tức tổng token chia tổng thời gian. Nó trộn hai phần trên. Một câu trả lời ngắn mà khởi động chậm sẽ trông rất tệ theo con số này, dù sinh chữ nhanh.

Phần nào quan trọng tùy vào việc bạn làm:

| Việc của bạn | Nhìn vào | Vì sao |
| --- | --- | --- |
| Chatbot chăm sóc khách hàng, gợi ý khi gõ | TTFT | Người ta khó chịu với khoảng im lặng hơn là tốc độ gõ |
| Viết báo cáo dài, sinh file code, dịch tài liệu | Tốc độ sinh | Phần lớn thời gian chờ nằm sau token đầu tiên |
| Agent gọi mô hình nhiều lần | Tổng thời gian mỗi lần gọi | Mỗi bước phải chờ trả lời xong mới chạy công cụ tiếp |
| Việc chạy hàng loạt qua đêm | Gần như không cái nào | Chi phí và giới hạn tốc độ quan trọng hơn vài giây |

Prompt dài làm TTFT tăng, vì mô hình phải đọc xong mới viết. Thêm một lý do để giữ [cửa sổ ngữ cảnh](@guide:context) gọn gàng. Với tiếng Việt, cùng một đoạn văn thường tốn nhiều token hơn tiếng Anh; bài [tiếng Việt tốn bao nhiêu token](@guide:vietnamese-token-cost) có số liệu đo thật.

## Máy chủ cho bạn biết gì, và không cho biết gì

Bạn có thể đếm chữ hay đếm mảnh dữ liệu khi chúng về, nhưng một mảnh không phải một token. Máy chủ có thể gói vài token vào một mảnh, hoặc cắt một token ra hai mảnh. Vì vậy script hỏi chính máy chủ con số token khi có thể:

- **API kiểu OpenAI.** Khi gửi `stream_options: {"include_usage": true}`, [tài liệu API](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) cho biết sẽ có thêm một mảnh trước `data: [DONE]`. Mảnh đó có `choices` rỗng và trường `usage` tính cho cả yêu cầu. Cũng trang đó cảnh báo: nếu stream bị ngắt giữa chừng, bạn có thể không nhận được mảnh này.
- **Ollama.** Endpoint gốc `/api/generate` stream từng dòng JSON. Đối tượng cuối có `done: true` và các trường như `eval_count` (số token đầu ra) và `eval_duration` tính bằng nano giây, theo [trang generate API](https://docs.ollama.com/api/generate). [Trang tương thích OpenAI](https://docs.ollama.com/api/openai-compatibility) của Ollama ghi rằng `/v1/chat/completions` cũng hỗ trợ streaming và `include_usage`.
- **Claude API.** Stream dạng server-sent events. [Trang streaming](https://platform.claude.com/docs/en/build-with-claude/streaming) cho thấy chữ nằm trong sự kiện `content_block_delta` và số `output_tokens` nằm trong `message_delta`. Trang này nhắc rằng số trong `message_delta` là số cộng dồn, nên script giữ con số cuối cùng.

Nếu không có số token nào được gửi về, script chuyển sang đếm mảnh và in chữ "chunks" cạnh con số. Đừng bao giờ so tốc độ tính theo mảnh của máy chủ này với tốc độ tính theo token của máy chủ khác.

## Script đo

Lưu thành `tps.py`. Chỉ dùng thư viện chuẩn. Khóa API lấy từ biến môi trường, không gõ trên dòng lệnh, để nó không nằm lại trong lịch sử shell. Xem thêm bài [lưu API key an toàn](@guide:api-key-safety).

```python
import argparse, json, os, statistics, sys, time, urllib.request

def stream_lines(url, body, headers):
    """Send one streaming request and yield the raw response lines."""
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=300) as resp:
        yield from resp  # one line at a time, as the server sends them

def parse(raw):
    """One SSE or NDJSON line -> (visible text, output token count or None, done)."""
    line = raw.decode("utf-8", "replace").strip()
    if line.startswith("data:"):
        line = line[5:].strip()
    if line == "[DONE]":
        return "", None, True
    if not line.startswith("{"):
        return "", None, False  # blank line, "event: ..." or ": keep-alive"
    d = json.loads(line)
    if "choices" in d:  # OpenAI-compatible chat chunk
        text = "".join((c.get("delta") or {}).get("content") or "" for c in d["choices"])
        usage = d.get("usage") or {}
        return text, usage.get("completion_tokens"), False
    kind = d.get("type")
    if kind == "error":  # Claude sends errors inside a 200 stream
        raise RuntimeError(d["error"])
    if kind == "content_block_delta":  # Claude Messages API
        return d["delta"].get("text") or "", None, False
    if kind == "message_delta":  # cumulative output_tokens
        return "", (d.get("usage") or {}).get("output_tokens"), False
    if "done" in d:  # Ollama /api/generate or /api/chat
        text = d.get("response") or (d.get("message") or {}).get("content") or ""
        return text, d.get("eval_count") if d["done"] else None, bool(d["done"])
    return "", None, False

def measure(lines, clock=time.perf_counter):
    """Time one stream. The request starts when the first line is pulled."""
    start = clock()
    first = last = None
    chunks, tokens = 0, None
    for raw in lines:
        text, count, done = parse(raw)
        now = clock()
        if text:
            chunks += 1
            first = first or now
            last = now
        if count:
            tokens = count
        if done:
            break
    end = clock()
    if first is None:
        raise RuntimeError("no text arrived")
    n = tokens or chunks  # fall back to chunks when the server sends no count
    gap = last - first
    return {"ttft_s": first - start, "total_s": end - start, "tokens": n,
            "counted": "tokens" if tokens else "chunks",
            "decode_per_s": (n - 1) / gap if gap > 0 else float("nan"),
            "end_to_end_per_s": n / (end - start)}

def request_for(fmt, url, model, prompt, max_tokens):
    if fmt == "ollama":
        return {"model": model, "prompt": prompt, "stream": True,
                "options": {"num_predict": max_tokens}}, {}
    if fmt == "claude":
        return ({"model": model, "max_tokens": max_tokens, "stream": True,
                 "messages": [{"role": "user", "content": prompt}]},
                {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2026-10-21"})
    key = os.environ.get("OPENAI_API_KEY", "")  # empty is fine for local servers
    return ({"model": model, "max_tokens": max_tokens, "stream": True,
             "stream_options": {"include_usage": True},
             "messages": [{"role": "user", "content": prompt}]},
            {"Authorization": "Bearer " + key} if key else {})

def main(argv):
    ap = argparse.ArgumentParser(description="Time a streaming LLM endpoint.")
    ap.add_argument("--url", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--format", choices=["openai", "ollama", "claude"], default="openai")
    ap.add_argument("--prompt", default="Explain in about 200 words how a bicycle gear works.")
    ap.add_argument("--max-tokens", type=int, default=400)
    ap.add_argument("--runs", type=int, default=5)
    a = ap.parse_args(argv)
    body, headers = request_for(a.format, a.url, a.model, a.prompt, a.max_tokens)
    results = []
    for i in range(a.runs):
        r = measure(stream_lines(a.url, body, headers))
        results.append(r)
        print(f"run {i + 1}: TTFT {r['ttft_s']:.2f} s, {r['tokens']} {r['counted']}, "
              f"decode {r['decode_per_s']:.1f}/s, end-to-end {r['end_to_end_per_s']:.1f}/s")
    med = lambda k: statistics.median(r[k] for r in results)
    print(f"median: TTFT {med('ttft_s'):.2f} s, decode {med('decode_per_s'):.1f} "
          f"{results[0]['counted']}/s over {a.runs} runs")

if __name__ == "__main__" and sys.argv[1:]:
    main(sys.argv[1:])
```

Cách nó đo, nói đơn giản:

1. Đồng hồ bắt đầu ngay trước khi gửi yêu cầu. Generator chỉ gửi yêu cầu khi dòng đầu tiên được kéo về, nên thời gian kết nối được tính vào TTFT, đúng như người dùng phải chờ.
2. Dòng đầu tiên có chữ hiển thị sẽ dừng đồng hồ TTFT.
3. Tốc độ sinh là số token sau token đầu, chia cho khoảng thời gian từ chữ đầu đến chữ cuối. Vì thế mới có `n - 1`.
4. Mặc định chạy 5 lần và in trung vị. Một lần chạy nói lên rất ít.

## Lần kiểm tra bộ đo của chúng tôi (không phải đo mô hình)

Môi trường viết bài này không gọi được mô hình nào, và còn chặn việc mở cổng mạng cục bộ, nên chúng tôi không dựng được máy chủ HTTP giả. Thay vào đó, chúng tôi đưa cho `measure()` một stream giả ngay trong cùng tiến trình. Nó chờ đúng 0,30 giây, rồi gửi 21 mảnh, dự định cách nhau 20 ms, cho cả ba định dạng. Cách này kiểm tra bộ phân tích và đồng hồ. **Nó không nói gì về tốc độ của bất kỳ mô hình nào.**

```python
def fake_stream(fmt, first_delay=0.30, pieces=21, gap=0.02):
    """A pretend server: known wait before the first piece, then a fixed gap."""
    time.sleep(first_delay)
    for i in range(pieces):
        if i:
            time.sleep(gap)
        if fmt == "openai":
            yield b'data: {"choices": [{"delta": {"content": "word "}}]}\n'
        elif fmt == "claude":
            yield b'event: content_block_delta\n'
            yield b'data: {"type": "content_block_delta", "delta": {"type": "text_delta", "text": "word "}}\n'
        else:
            yield json.dumps({"response": "word ", "done": False}).encode() + b"\n"
    if fmt == "openai":
        yield b'data: {"choices": [], "usage": {"completion_tokens": 21}}\n'
        yield b"data: [DONE]\n"
    elif fmt == "claude":
        yield b'data: {"type": "message_delta", "usage": {"output_tokens": 21}}\n'
        yield b'data: {"type": "message_stop"}\n'
    else:
        yield b'{"response": "", "done": true, "eval_count": 21}\n'

# Expected: TTFT about 0.30 s; 21 tokens, 20 gaps of 0.02 s -> 20 / 0.40 = 50 per second
for fmt in ("openai", "claude", "ollama"):
    r = measure(fake_stream(fmt))
    ok = abs(r["ttft_s"] - 0.30) < 0.05 and 40 < r["decode_per_s"] <= 50.5
    print(f"{fmt:6}  TTFT {r['ttft_s']:.3f} s  {r['tokens']} {r['counted']}  "
          f"decode {r['decode_per_s']:.1f}/s  real gap {1000 / r['decode_per_s']:.1f} ms  "
          f"harness {'PASS' if ok else 'FAIL'}")
```

Kết quả của chúng tôi (macOS 26.5.2, Python 3.15.2, ngày 2026-12-06). Mỗi lần chạy, số của bạn sẽ lệch một chút:

```text
openai  TTFT 0.301 s  21 tokens  decode 43.1/s  real gap 23.2 ms  harness PASS
claude  TTFT 0.303 s  21 tokens  decode 42.0/s  real gap 23.8 ms  harness PASS
ollama  TTFT 0.305 s  21 tokens  decode 42.5/s  real gap 23.5 ms  harness PASS
```

TTFT khớp với 0,30 giây đã định. Tốc độ sinh ra khoảng 43 mỗi giây chứ không phải 50. Lý do nằm ở cột cuối: trên máy này `time.sleep(0.02)` thực tế ngủ khoảng 23 ms, tức máy chủ giả bị chậm, chứ đồng hồ không sai. Đây cũng là một bài học: khoảng thời gian càng nhỏ thì càng nhiễu, nên hãy đo câu trả lời vài trăm token, đừng đo hai chục token.

## Chạy với endpoint thật

Phần gọi mạng bên dưới chưa được chạy ở đây vì môi trường viết bài không có mô hình hay API key. Đây là lệnh để bạn chạy trên máy mình. Thay tên mô hình bằng mô hình bạn thật sự có.

```sh
# Local Ollama, native API
python3 tps.py --format ollama --url http://127.0.0.1:11434/api/generate --model YOUR_MODEL

# Any OpenAI-compatible server (Ollama's /v1 too); key read from OPENAI_API_KEY if set
python3 tps.py --format openai --url http://127.0.0.1:11434/v1/chat/completions --model YOUR_MODEL

# Claude API; key read from ANTHROPIC_API_KEY
python3 tps.py --format claude --url https://api.anthropic.com/v1/messages --model claude-haiku-5-5
```

Giá trị `anthropic-version` trong script là giá trị hiện trên các trang tài liệu của Anthropic ngày 2026-12-06. Nếu API từ chối, hãy chép giá trị mới nhất từ [trang streaming](https://platform.claude.com/docs/en/build-with-claude/streaming). Thêm một điểm cần để ý với dòng lệnh Claude: trang giảm độ trễ của Anthropic chạy Claude Haiku 5.5 với tham số `effort` và chừa chỗ trong `max_tokens` cho phần suy nghĩ, nên một phần ngân sách 400 token có thể bị phần suy nghĩ dùng mất. Đọc mục token ẩn bên dưới trước khi tin tốc độ sinh của nó.

Năm quy tắc cho một phép đo công bằng:

- Cùng prompt, cùng `--max-tokens` cho mọi mô hình bạn so.
- Với mô hình chạy trên máy, bỏ lần chạy đầu. Ollama báo riêng `load_duration`, tức thời gian nạp mô hình, và lần chạy "nguội" đầu tiên phải trả khoản này.
- Yêu cầu câu trả lời dài ít nhất 200 đến 400 token, để khoảng sinh chữ đủ dài mà đo.
- Nếu đo API trên mây, chạy vào cùng khung giờ, vì dịch vụ dùng chung có giờ cao điểm.
- Ghi ngày, mô hình, máy và thiết lập cạnh con số. Một con số tốc độ thiếu những thứ đó thì không ai kiểm tra lại được.

## Đi sâu hơn

**Vì sao TTFT tăng theo độ dài prompt.** Trước token đầu ra đầu tiên, mô hình phải xử lý mọi token đầu vào. Ollama còn báo riêng giai đoạn này là `prompt_eval_duration`, và ghi chú rằng nó chỉ tính các token prompt không đọc từ cache. Cache một phần đầu dài, lặp lại là một trong số ít cách giảm TTFT mà không đổi mô hình. Với Claude API, bài [prompt caching](@guide:caching) giải thích quy tắc.

**Token ẩn làm sai tốc độ sinh.** Có mô hình "suy nghĩ" trước khi trả lời. Nếu số token máy chủ báo có cả những token không bao giờ hiện thành chữ, script sẽ chia nhiều token hơn cho khoảng thời gian có chữ, và tốc độ sinh trông cao quá mức. TTFT cũng dài ra, vì phần suy nghĩ diễn ra trước chữ đầu tiên. Hãy xem tài liệu nhà cung cấp về cách đếm token suy nghĩ, hoặc so với số mảnh khi đã tắt chế độ suy nghĩ.

**Đo phía máy khách mới là con số thật với người dùng.** `eval_count / eval_duration` của Ollama được đo bên trong máy chủ, nên bỏ qua mạng và code của bạn. Nó hữu ích để so phần cứng. Con số phía máy khách từ script này mới là thứ người dùng ứng dụng của bạn phải chờ. Nếu được, hãy báo cả hai và ghi rõ cái nào là cái nào.

**Trả tiền để nhanh hơn.** Một số nhà cung cấp bán tốc độ cao hơn. [Bảng giá](https://platform.claude.com/docs/en/about-claude/pricing) của Anthropic, xem ngày 2026-12-06, mô tả fast mode với "up to 2.5x higher output tokens per second" (tối đa gấp 2,5 lần số token đầu ra mỗi giây) với giá cao hơn, cho một số mô hình. "Tối đa" là trần của nhà cung cấp, không phải lời hứa cho prompt của bạn. Đo bằng script này trước khi trả tiền.

**Ý kiến của chúng tôi.** Chọn mô hình theo chất lượng trước, rồi mới xét tốc độ. Một mô hình nhanh gấp đôi nhưng nửa số lần phải hỏi lại thì thực tế chậm hơn. Hãy làm một bộ câu hỏi nhỏ như trong bài [kiểm thử câu trả lời AI](@guide:llm-eval), rồi đo thời gian trên đúng những câu bạn chấm điểm. Khi phân vân giữa các mô hình, bài [chọn mô hình AI](@guide:choosing-an-ai-model) bàn các đánh đổi khác.

## Lỗi hay gặp, và khi nào cách này không áp dụng

- **Proxy và bộ đệm.** Một proxy hay gateway gom cả câu trả lời rồi mới gửi sẽ biến stream thành một khối. Khi đó TTFT bằng tổng thời gian. Nếu lần nào cũng chỉ có một mảnh, hãy kiểm tra bộ đệm trước khi trách mô hình.
- **Lỗi nằm trong stream trả mã 200.** Claude API có thể gửi sự kiện `error` sau khi stream đã bắt đầu. Script ném lỗi đó ra chứ không báo một tốc độ giả. Lỗi HTTP xảy ra trước stream, như 401 hay 429, sẽ dừng script kèm traceback; xem bài [lỗi 429](@guide:rate-limit-429) để thử lại đúng cách.
- **Giới hạn tốc độ và tải chung.** Tốc độ trên mây thay đổi theo tải mà bạn không thấy. Coi trung vị của một ngày là một mẫu, không phải đặc tính cố định của mô hình.
- **Không dùng cho lời gọi không streaming.** Không có streaming thì không có token đầu tiên để đo, chỉ có tổng thời gian.
- **Không áp dụng cho ứng dụng chat.** Trang web và app điện thọai có thêm các lớp riêng. Script này đo API, không đo app ChatGPT hay app Claude.

**Nguồn (kiểm tra ngày 2026-12-06)**

- Anthropic: [Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency), [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Ollama: [Generate API](https://docs.ollama.com/api/generate), [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- OpenAI: [Create chat completion](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## Câu hỏi thường gặp

### Bao nhiêu token mỗi giây là tốt?

Không có một con số chung, và chúng tôi không công bố tốc độ mô hình. Hãy xác định người dùng của bạn cần gì. Với chatbot, TTFT ngắn là quan trọng nhất. Với tài liệu dài, tốc độ sinh mới quan trọng. Tự đo các mô hình của bạn với cùng một prompt rồi so.

### Token mỗi giây có giống chữ mỗi giây không?

Không. Một token có thể là cả từ, một phần từ hoặc dấu câu, và tỉ lệ thay đổi theo ngôn ngữ. Bài [token là gì](@guide:tokens) giải thích vì sao. Hãy so token với token, và nếu được thì trên cùng một bộ tách token.

### Vì sao lần chạy đầu chậm hơn hẳn?

Với mô hình chạy trên máy, lần đầu thường gồm cả việc nạp mô hình vào bộ nhớ. Ollama báo phần này là `load_duration`. Bỏ lần đầu và lấy trung vị các lần còn lại.

### Có nên tin số liệu tốc độ đọc trên mạng?

Chỉ khi họ ghi rõ mô hình, phần cứng, độ dài prompt, độ dài câu trả lời, ngày đo và cách đo thời gian. Thiếu những thứ đó thì bạn không lặp lại được. Tốt hơn là chạy script này trên máy của bạn.

### Streaming có làm mô hình chạy nhanh hơn không?

Không. Streaming không làm việc sinh chữ nhanh hơn. Nó cho bạn thấy chữ đầu tiên sớm hơn, nên cảm giác chờ ngắn lại. Hướng dẫn giảm độ trễ của Anthropic xếp streaming vào nhóm cách cải thiện cảm giác phản hồi nhanh.
