# HyperFrames evaluation (2026-12-02)

**Verdict: CHƯA KẾT LUẬN số đo — license PASS; đề xuất "adopt for some scenes" (kinetic title / chart / karaoke), giữ PIL cho phần còn lại, sau khi có số đo thật.**

## 1. License / cost (read from official repo `heygen-com/hyperframes`)
- LICENSE = Apache-2.0 (đã đọc file gốc). Không phí mỗi lần render, không ngưỡng doanh thu. Tự chạy được trên GitHub Actions (Node ≥ 22.19 + FFmpeg + headless Chrome).
- Phần trả phí (Studio Pro $25/tháng, cloud render, model video/voice của HeyGen) là **tuỳ chọn, không dùng**. Không tạo tài khoản, không đồng ý điều khoản nào.
- Lưu ý: skill của họ có "usage note" gửi telemetry; workflow đặt `DO_NOT_TRACK=1`. CLI tải qua `npx` lúc chạy (cần npm registry — chỉ chạy được trên CI, không chạy local sandbox).

## 2. So sánh (số HyperFrames = chưa đo, ước tính từ kiến trúc)
| | Hiện tại (PIL+ffmpeg) | HyperFrames (HTML+GSAP, Chrome seek từng frame) |
|---|---|---|
| Animation | easing tự viết, vẽ lại mỗi frame, blur/glow thủ công | GSAP/CSS đầy đủ: spring, stagger, SVG, shader transition, 3D, Lottie |
| Tính xác định | có (code thuần) | có (seek timeline, cùng input → cùng frame) |
| Thời gian render | chưa có số mới; xem log render.yml | ước tính chậm hơn PIL: Chrome screenshot ~0.1–0.3 s/frame ⇒ khoảng 3–9 phút CPU / phút video @30fps (cần đo) |
| Phút CI | đã dùng | cao hơn; repo public ⇒ phút Actions miễn phí, nhưng giới hạn job 6h/2 vCPU |
| Karaoke | tự viết, đã chạy | làm bằng GSAP per-word tween rất gọn; có sẵn "captions" catalog |
| Safe area | tự code zones | khuyến nghị 90% action-safe / 80% title-safe, Studio vẽ guide |
| Font vi/de/fr/pt | font Linux fallback DejaVu/Liberation (đã có kiểm tra) | Chrome shaping tốt hơn PIL (dấu chồng tiếng Việt, ligature); phải `@font-face` file font trong repo |
| Công sức tích hợp | — | scene JSON → HTML template cho từng loại scene: lớn (≈ viết lại 1.7k dòng); chấp nhận được nếu chỉ làm vài scene |

## 3. Mẫu thử
`experiments/hyperframes/index.html` (9:16 1080×1920, 15 s, tiêu đề + 3 bullet animate + karaoke 28 từ, màu neon từ renderer). Workflow `.github/workflows/hyperframes-test.yml` (workflow_dispatch, không secret) in thời gian render + ffprobe vào Job Summary và upload artifact `hyperframes-sample`.

**Trạng thái:** đã push, nhưng phiên này không dispatch được (`gh` trong sandbox lỗi TLS/keyring) ⇒ **chưa có mp4, chưa có số đo render**. Chủ chạy: Actions → hyperframes-test → Run workflow (hoặc `gh workflow run hyperframes-test.yml`). Sau đó điền số `RENDER_SECONDS` vào đây và xem frame.

## 4. Quyết định sau khi có số
- Nếu render ≤ ~2× thời gian PIL và hình rõ đẹp hơn → dùng cho scene mới (title, chart, karaoke) qua đường riêng, không đụng render.py.
- Nếu > 5× hoặc lỗi font/Chrome trên runner → skip.
