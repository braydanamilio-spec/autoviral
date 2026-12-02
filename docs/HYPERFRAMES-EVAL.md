# HyperFrames evaluation (2026-12-02)

**Verdict tạm: license PASS, render mẫu OK (3,3 s/s video); chờ A/B qc_post. Đề xuất "adopt for some scenes" (kinetic title / chart / karaoke), giữ PIL cho phần còn lại, sau khi có số đo thật.**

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

**Số đo thật (run 46903880014, ubuntu-latest):** render 15 s 9:16 1080x1920 30 fps = **50 s** (≈3,3 s render / 1 s video, gồm khởi động Chrome); cả job 1m53s gồm cài Node/Chrome; mp4 h264 895 KB. Xem frame: tiêu đề/bullet/karaoke rõ, dấu tiếng Việt (ê ầ ặ ắ ọ ả) đúng, màu neon khớp; karaoke highlight từng từ đúng nhịp ước lượng. Lỗi nhỏ: vùng giữa (y≈700–1150) trống, font là Inter bundled (chưa thử de/fr/pt), chưa test safe area nền tảng (sub nằm y≈1190–1490 — cần ≥220 px đáy trống như renderer cũ).

## 3b. Hybrid đã dựng (mặc định TẮT)
- `render/hf_scenes/build.py`: scene JSON render_long → 1 composition HTML cho mọi scene hero (title, flow, points), cùng palette/layout 1920x1080.
- `render/hf_scenes/extract.py`: cắt mp4 thành frame theo scene. `render_long.py` đọc `HF_FRAMES` (env) để dùng frame HF làm nền, vẫn vẽ HUD/phụ đề/progress bằng PIL; không đặt env ⇒ đường PIL y nguyên.
- `render-long.yml`: input `hf` (mặc định `false`). A/B = dispatch 2 lần cùng slug/lang (`hf=false` rồi `hf=true`, `draft=true` để khỏi tốn voice) và so điểm `qc_post` + thời gian job. Chưa chạy (cần dispatch từ session điều phối).

## 4. Quyết định sau khi có số
- Nếu render ≤ ~2× thời gian PIL và hình rõ đẹp hơn → dùng cho scene mới (title, chart, karaoke) qua đường riêng, không đụng render.py.
- Nếu > 5× hoặc lỗi font/Chrome trên runner → skip.
