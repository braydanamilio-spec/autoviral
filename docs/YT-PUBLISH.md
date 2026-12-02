# YT-PUBLISH — lên lịch / công khai video API-upload (2026-12-02)

## Lệnh (scripts/yt_upload.py, stdlib)
```bash
# upload private + hẹn giờ (giờ naive = múi giờ Mac; luôn đổi sang UTC; privacy giữ private, YouTube tự chuyển public lúc publishAt)
python3 scripts/yt_upload.py <slug> private [lang..] --publish-at 2026-12-10T18:00:00-03:00
# xem trạng thái video có sẵn (read-only, 1 unit/video)
python3 scripts/yt_upload.py --status <lang|channel-id> <videoId>...
# đổi / xoá lịch video có sẵn (videos.update part=status; vẫn private; giữ containsSyntheticMedia=true)
python3 scripts/yt_upload.py --reschedule <lang> <videoId> --publish-at <ISO>
python3 scripts/yt_upload.py --reschedule <lang> <videoId> --clear
```
Giữ nguyên: guard 5 upload/ngày, `containsSyntheticMedia`, disclosure AI trong mô tả. `--publish-at` phải >15 phút tương lai (đã test lỗi ngày quá khứ).
Cần allowed_domains: oauth2.googleapis.com, www.googleapis.com (+ upload nếu upload).

## Kết quả kiểm tra "bị khoá private?" (4 video ep-1)
- `videos.list` (status,processingDetails) cho smBZgyVGCmk/B0PMIC2Q5Fc/RbPouzV1xzY/i2JWTKHZBYE: cả 4 `uploadStatus=processed`, `privacyStatus=private`, `madeForKids=false`, `processing=succeeded`, **không có `rejectionReason`, `failureReason`, `publishAt`**. API không có trường "locked" riêng — khoá (nếu có) chỉ hiện trong Studio.
- Studio (kênh fr, video i2JWTKHZBYE): trang chi tiết **không có banner khoá/hạn chế**; dropdown Chế độ hiển thị cho chọn Riêng tư / Không công khai / Công khai / Lên lịch (không bị mờ). (Danh sách Nội dung của kênh fr hiển thị rỗng lúc kiểm tra — có thể do tải chậm/Shorts tab; mở trực tiếp /video/<id>/edit vẫn được.) Chưa bấm Lưu gì, không đổi gì.
- **Chưa chạy**: thử `--reschedule` lên lịch xa + revert (bị chặn bởi auto-mode classifier, không lách). Còn có thể lệch: dự án chưa audit nên YouTube có thể khoá *lúc công khai/lúc lịch tới* chứ không khoá ngay lúc upload. Cách chắc nhất: owner chạy tay lệnh `--reschedule fr i2JWTKHZBYE --publish-at 2027-12-31T12:00:00-03:00`, xem Studio ghi "Đã lên lịch", rồi `--clear`.

## Nếu video bị khoá (Studio báo "Video bị khoá ở chế độ riêng tư vì tải qua dịch vụ API chưa xác minh")
Dự án API chưa qua audit (tạo sau 28/07/2020) → mọi video API-upload là private-locked.
1. Mở form **YouTube API Services – Audit and Quota Extension Form**: https://support.google.com/youtube/contact/yt_api_form (mục "Audit Request").
2. Đăng nhập tài khoản chủ project `autoviral-youtube-516501` (coralinelaini009), điền: tên/URL dịch vụ, mô tả (tool tự động tạo & đăng video explainer AI cho kênh của chính chủ), xác nhận tuân thủ API Services ToS + Developer Policies, yêu cầu compliance audit (không cần tăng quota, đủ 10.000 units/ngày).
3. Chờ Google phản hồi (thường vài ngày–vài tuần); sau khi pass, video upload mới (và có thể video cũ sau "Compliance Audit passed") mở khoá.
4. Trong lúc chờ — cách chắc ăn không phụ thuộc audit: **upload tay qua Studio** hoặc với video đã có trên Studio, đổi visibility/lịch tay (nếu Studio vẫn cho — như quan sát ở trên, hiện cho).
(Owner phải tự gửi form; Claude không điền/đồng ý điều khoản thay.)

## Quy trình publish an toàn
1. Owner duyệt video (re-render giọng mới, thay video cũ). 2. `--reschedule`/upload với `--publish-at`. 3. Kiểm Studio: "Đã lên lịch". 4. Không bao giờ `privacyStatus=public` từ API khi chưa duyệt.
