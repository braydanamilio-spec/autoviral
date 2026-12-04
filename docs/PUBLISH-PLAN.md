# Kế hoạch đăng 9 kênh + 9 Trang (DRY-RUN, 2026-12-04)

Tạo lịch: `python3 scripts/schedule_plan.py --start 2026-12-07 --days 18 [--shorts 3]` -> `pipeline/data/schedule/plan.json`
(luật: `config/publish_schedule.json`). Không upload, không hẹn giờ, không TTS. Chủ đã chọn: **chia đều 9 kênh**.

## Mục tiêu và giờ
Mỗi kênh và mỗi Trang: 1 long + 2 Short/ngày (`--shorts 3` cho 3). Giờ địa phương: long 11:00; Short 15:00, 20:00, 07:30.
Múi giờ: vi +7, id +7, ja +9, hi +5:30, de/fr +1, pt-BR -3, en -5, es -6 (giờ mùa đông; xem lại tháng 3).
Hai lượt đăng bất kỳ (YouTube hoặc Facebook, mọi kênh) cách nhau >= 10 phút; Facebook sau YouTube >= 90 phút; một kịch bản chỉ xếp một lần.
Múi giờ là giả định theo thị trường chính, chưa dựa trên số liệu khán giả.

## Trần thật
- Nhu cầu: 9 x (1 + 2..3) = **27-36 upload/ngày**. Trần của dự án: **5/ngày qua API**, còn lại 22-31 chủ tự hẹn giờ trong Studio.
- Chia đều: mỗi chu kỳ 18 ngày, mỗi kênh có 10 lượt API (5 long + 5 Short), tức **mỗi tuần ~1,9 long + ~1,9 Short mỗi kênh**.
- Kênh chưa có kịch bản đạt PRE >= 92 thì bỏ lượt (`api_skipped`), không đăng bù.
- **Thực tế hôm nay:** `publish-approved` chỉ tự tải video LONG (Short chưa có đường giọng free), nên tự động được ~1,9 long/kênh/tuần; lượt Short của chủ đăng tay.
- Facebook tự động chỉ chạy cho video đã lên YouTube qua API; video đăng tay thì đăng Trang bằng tay.

## Hạn mức nền tảng (đọc tài liệu 2026-12-04)
- YouTube: [trang quota](https://developers.google.com/youtube/v3/determine_quota_cost) hiện ghi `videos.insert` có bucket riêng 100 lượt/ngày (1 đơn vị/lượt);
  [lịch sử thay đổi](https://developers.google.com/youtube/v3/revision_history) còn ghi mốc ~100 đơn vị (12/2025) và việc bỏ khoá private cho project chưa xác minh.
  Con số 5/ngày vì vậy là **luật của dự án**, không còn chắc là trần của Google. Việc cần làm: mở Google Cloud Console -> Quotas của project đang dùng để xem số thật,
  rồi chủ quyết định có nâng trần không. Chưa nâng. Thumbnail/phụ đề vẫn tính vào 10.000 đơn vị chung. Không tạo thêm project.
- Facebook Reels: [tài liệu Meta](https://developers.facebook.com/docs/video-api/guides/reels-publishing) ghi 30 Reels đăng qua API mỗi Trang/24 giờ;
  hẹn giờ từ 10 phút đến 29 ngày. 3 Reels/ngày nằm trong mức này. Giới hạn video dài của Trang: chưa kiểm.
- Xin tăng quota/audit: `docs/YT-QUOTA.md` (số trong đó có thể đã cũ).

## Ngân sách CI (ước tính, chưa đo cho bản giọng)
Repo public: runner chuẩn không tính tiền, ~20 job song song. Nháp long đo được 20-53 phút. Ước tính bản giọng + QC ~60-120 phút/long, Short ~10 phút:
9 long + 18 Short/ngày ~ **700-1300 phút-job/ngày**. Chạy được về số job, nhưng khối lượng này có thể bị GitHub coi là dùng quá mức cho Actions; nên tăng dần.

## Tồn kho kịch bản đạt PRE >= 92
| Kênh | Long | Short | Đủ cho (1 long + 2 Short/ngày) |
|---|---|---|---|
| vi | 5 | 4 | 2 ngày |
| es, id, hi, ja | 1 mẫu mỗi kênh (chưa người bản xứ kiểm, giọng chưa duyệt) | 0 | 0 ngày |
| en, pt-BR, de, fr | 0 | 0 | 0 ngày |

Cần mỗi ngày 9 long + 18 Short mới; giữ đệm 7 ngày = 63 long + 126 Short. Kho là nút thắt chính, cùng với thời gian duyệt của chủ.

## Đề xuất thứ tự
1. vi chạy trước (có kịch bản). 2. Chủ nghe mẫu giọng es/id/hi/ja, tìm người bản xứ xem 4 bài mẫu. 3. Viết thêm cho en rồi các kênh còn lại.
4. Kiểm quota thật trong Console trước khi bàn nâng trần.
