# Kế hoạch đăng và sản xuất cuốn chiếu (DRY-RUN, 2026-12-04)

Lịch: `python3 scripts/schedule_plan.py` -> `pipeline/data/schedule/plan.json` (luật: `config/publish_schedule.json`).
Đăng thật: **TẮT** (`grabcast.enabled=false`, `config/upload.json` cũng tắt).

## Lịch
- Trần mỗi kênh và mỗi Trang: 1 long + 3 Short/ngày; tổng **36 video YouTube/ngày** (chủ chọn 2026-12-04). 36 là trần, không phải chỉ tiêu.
- Giờ địa phương: Short 07:00, long 11:30, Short 16:00, 20:30 (cách nhau >= 4,5 giờ). Mọi lượt đăng cách nhau >= 10 phút; Facebook sau YouTube >= 90 phút.
- Chỉ xếp video **chủ đã duyệt** (QC giọng >= 92, kịch bản không đổi). Thiếu thì ô để trống.
- Tăng dần theo kho: mỗi kênh/ngày đăng tối đa ceil(tồn/3) video mỗi loại.
- `plan.json.inventory`: số ngày tồn kho từng ngôn ngữ.

## Hai đường YouTube
| Đường | Script / workflow | Trần | Trạng thái |
|---|---|---|---|
| GrabCast | `gc_release.py` / `publish-grabcast-plan` (3 giờ/lần) | 36/ngày, 4/kênh | TẮT |
| Project Google riêng | `release_gate.py upload` / `publish-approved` (lượt `own_api_turn`) | 5/ngày, chia đều 9 kênh | TẮT |

Cùng khoá `item.upload` nên một video không đi cả hai đường. Chỉ nên bật một đường.

## Chưa kiểm chứng
- GrabCast 100 video/ngày cho cả dự án: **lời chủ**, không có trong tài liệu; quota dùng chung với Lexkite. `docs/GRABCAST.md` (02/12) còn ghi ước tính quota thấp hơn nhiều. Trần đo được: 10 upload/24h/tài khoản.
- Dạng trả lời `GET posts/{id}` (post id nền tảng) chưa thử thật; nếu khác, video sẽ thành `overdue` để người kiểm, không tự đăng lại.
- YouTube có thể khoá private video đăng qua GrabCast ("Private until review"): chưa kiểm.
- Facebook Reels: Meta ghi 30 Reels/Trang/24h; video dài chưa kiểm.

## Sản xuất cuốn chiếu
- `auto-draft` chạy 2 lần/ngày (02:17, 14:17 VN), mỗi lần <= 4 nháp câm, **kênh ít tồn kho làm trước**, kênh đủ 7 bài thì chờ.
- `voice-approved` (3 giờ/lần) dựng giọng bài đã duyệt; `publish-grabcast-plan` xếp lịch. `concurrency` không huỷ run đang chạy.
- Đo thật (run 03-04/12): nháp câm long 20-28 phút (một lần 53) + QC ~4 phút; bản giọng mới có 1 mẫu: TTS 2 + render 17 + QC 4 phút.
- Công suất theo cấu hình: **8 long nháp/ngày** (~4 giờ-job, xa giới hạn 20 job). Đủ kho 3-7 ngày (27-63 long) cần ~4-8 ngày dựng, **nếu có kịch bản**.
- Thực tế: chỉ 9 long đạt PRE (vi 5, es/id/hi/ja mỗi kênh 1), en/pt-BR/de/fr 0 ⇒ **kho không đầy được** nếu không viết thêm kịch bản.
- Short: chưa có đường giọng free nên chưa Short nào duyệt được; ô Short để trống. CI không tự viết kịch bản.
- Khối lượng lớn trên Actions miễn phí có thể bị GitHub coi là dùng quá mức; tăng dần.
