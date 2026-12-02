# Ngân sách free-tier (số liệu theo hiểu biết, cần đối chiếu lại bảng giá hiện hành)

| Dịch vụ | Hạn mức free | Dùng của AutoViral | Cách tránh vượt |
|---|---|---|---|
| **ElevenLabs** (không free 100%) | ~10.000 ký tự/tháng | ~900 ký tự/video/ngôn ngữ | Chỉ tạo giọng cho script **đã duyệt**; cache mp3 theo hash nội dung (`out/audio`); ra giọng ngôn ngữ chủ lực trước; script ≤ 900 ký tự |
| **GitHub Actions** | 2.000 phút/tháng (repo private); repo public không giới hạn | ~1,5 phút/video | 1 job/ngày, `concurrency` hủy job trùng, cache npm, không render khi chưa duyệt |
| **Cloudflare Pages** | 500 build/tháng, băng thông không giới hạn | dashboard tĩnh | Chỉ build khi đổi `dashboard/**` |
| **Supabase Free** | DB 500MB, file 1GB, egress 5GB, **tự tạm dừng sau 7 ngày không hoạt động** | vài KB/video | Cron keep-alive 1 lần/ngày; video lưu Drive, DB chỉ giữ metadata |
| **Google Drive** | 15GB | ~1,5MB/video | Xóa bản nháp sau khi đăng; chỉ giữ bản cuối |
| **YouTube Data API** | 10.000 đơn vị/ngày, 1 upload ≈ 1.600 → **~6 upload/ngày/dự án GCP** | 4-8 upload/ngày | Đăng qua GrabCast dùng chung quota → tối đa 2 video/kênh/ngày; kiểm tra trước khi lên lịch |
| **Anthropic API** | trả phí theo token | ~1 script Opus + 3 bản dịch Sonnet/video | Opus chỉ viết script; dịch = Sonnet; metadata = Haiku; prompt caching cho style guide |
| **Firebase Hosting** | 10GB lưu / 360MB/ngày | 1 file HTML | giữ làm bản xem thử |

## Ngân sách ElevenLabs/tháng (Free 10k ký tự)
~3.600 ký tự cho bộ 4 ngôn ngữ/tập → **~2-3 tập/tháng** ở gói Free. Muốn nhiều hơn: gói Starter, hoặc chỉ làm 1-2 ngôn ngữ trước (pt-BR + en).

## Luồng tiết kiệm
1. Ý tưởng + script (Opus, 1 lần) → 2. dịch (Sonnet) → 3. **dừng ở "chờ duyệt"** → 4. duyệt xong mới TTS + render → 5. lưu Drive → 6. nháp GrabCast → 7. chủ duyệt → lên lịch.
