# Kế hoạch đăng: mỗi kênh mỗi ngày 1 LONG + 1–2 SHORT (dry-run, 2026-12-04)

Tạo lịch: `python3 scripts/schedule_plan.py --start 2026-12-07 --days 14 [--shorts 2]` → `pipeline/data/schedule/plan.json`
(luật: `config/publish_schedule.json`). Không upload, không hẹn giờ, không TTS.

## Nhịp đăng (giờ địa phương của từng kênh)
11:00 long · 15:00 short 1 · 20:00 short 2. Short cùng slug với long trong ngày, ra sau long, mô tả có link về long
(thêm khi long đã có video id). Giờ UTC của long: vi 04:00 · de/fr 10:00 · pt-BR 14:00 · en 16:00 (tự xen kẽ).

## Trần thật
- **Nhu cầu:** 5 kênh × (1 long + 1–2 short) = **10–15 video/ngày**.
- **YouTube API:** luật dự án ≤ 5 upload/ngày, 1 project (KHÔNG tạo thêm: đã từng bị đình chỉ). 5 × 1600 = 8000 units
  + 5 thumbnail = 8250; phụ đề 400/video chỉ đủ 4/5 video trong 10.000. → API chỉ đủ **1 long/kênh/ngày**.
- **Chưa kiểm:** project đã được Google mở lại chưa; video upload qua API từ project chưa audit có thể bị khoá private.
- **CI free:** repo public, không tính phút; tối đa ~20 job song song. Render nháp long đo được 20–53 phút/video →
  5 long/ngày vừa sức. Bản giọng lâu hơn. CI không phải nút thắt.
- **Giọng:** ElevenLabs free ~10k ký tự/tháng không đủ cho long hằng ngày → dùng giọng free (edge/VieNeu/Kokoro).
- **Người duyệt:** 10–15 video/ngày đều cần chủ duyệt trước khi công khai.
- `config/channels.json` đang đặt `maxPerDayPerChannel: 2`; lịch 2 short/ngày (3 video) cần chủ đồng ý nâng.

## Kho kịch bản đạt PRE ≥ 92
| Ngôn ngữ | Long | Short | Đủ (1 long + 1 short) | Đủ nếu 2 short |
|---|---|---|---|---|
| vi | 5 | 4 | 4 ngày (ngày 5 thiếu short) | 2 ngày |
| en, pt-BR, de, fr | 0 | 0 | 0 ngày | 0 ngày |

`context-windows.en` (long) đang 64.5; các short en/pt-BR/de/fr bản cũ đạt ~48–53. Cả 4 kênh này phải viết lại.

## Đề xuất xếp trong trần
1. **Giai đoạn 1 (ngay):** chỉ chạy kênh vi: 1 long (API) + 1 short (API) mỗi ngày, 4 ngày có sẵn; viết tiếp để giữ đệm 7 ngày.
2. **Giai đoạn 2:** thêm en, rồi pt-BR/de/fr khi mỗi kênh có đệm ≥ 7 ngày. Khi đủ 5 kênh: API = 5 long;
   short = **đăng tay qua Studio** (hẹn giờ theo lô 1 lần/tuần, ~35–70 short/tuần). Facebook Reels không tốn quota YouTube.
3. **Song song:** chủ gửi form audit/quota extension (`docs/YT-QUOTA.md`, `docs/YT-PUBLISH.md`). Cần ~25.000 units/ngày
   cho 15 upload (15 × 1650). Không tạo thêm project hay tài khoản để nhân quota.

## Việc còn lại
- Viết short thứ 2 cho mỗi long và short cho `context-windows` (dẫn lại ý của long, không sao chép nguyên văn).
- Kịch bản long + short cho en, pt-BR, de, fr (chủ duyệt trước khi TTS).
