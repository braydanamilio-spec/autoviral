# Đăng YouTube trực tiếp (không qua GrabCast)

Dùng YouTube Data API v3, miễn phí. Mỗi upload tốn ~1600/10000 đơn vị quota mỗi ngày → code chặn tối đa 5 video/ngày (log ở `out/yt-quota.json`).

## Đã làm sẵn
- Google Cloud project `autoviral-youtube` (id `autoviral-youtube-516501`), đã bật YouTube Data API v3.
- OAuth consent screen: External, chế độ Testing.
- OAuth client Desktop app đã tạo; `YT_CLIENT_ID` / `YT_CLIENT_SECRET` đã ghi vào `.env`. Test users đã thêm 2 email. (Trong Console có 2 client “Desktop client 1/2”; `.env` dùng client 2, client 1 có thể xóa.)

## Bạn cần tự bấm
1. Nếu tài khoản sở hữu kênh YouTube khác 2 email đã thêm: **Google Auth Platform → Audience → Test users → Add users**.
2. Với mỗi ngôn ngữ/kênh, chạy:
   ```bash
   npm run yt:auth PT_BR
   ```
   Mở link in ra, **tự đăng nhập**, chọn đúng tài khoản/kênh, bấm **Cho phép** (màn hình “Google hasn’t verified this app” → Advanced → Go to AutoViral). Dán dòng `YT_REFRESH_TOKEN_PT_BR=...` vào `.env`. Lặp lại với `ES_MX`, v.v.
3. Lưu ý: app ở chế độ Testing thì refresh token **hết hạn sau 7 ngày**. Muốn token sống lâu: Audience → **Publish app** (chuyển sang In production; không cần xác minh nếu chỉ bạn dùng, vẫn hiện cảnh báo “unverified”), rồi chạy lại bước 2.
4. Kênh mới/chưa xác minh số điện thoại: vào youtube.com/verify để upload được video >15 phút và dùng thumbnail; Shorts thì không cần.

## Cách dùng trong code
```ts
await uploadShort(mp4, script, token, { publishAt: '2026-12-05T13:00:00Z' }); // lên lịch (upload private, tự public đúng giờ)
await uploadShort(mp4, script, token, 'private');                             // mặc định private
```
- Luôn gắn nhãn AI (`containsSyntheticMedia: true`) và `#Shorts` vào tiêu đề/mô tả.
- Video upload từ project API chưa được audit có thể bị YouTube **khóa ở chế độ private**. Nếu xảy ra, gửi form audit: https://support.google.com/youtube/contact/yt_api_form

## Update 2026-12-02 — 1 project / kênh
Mỗi kênh có project + OAuth client riêng (`YT_CLIENT_ID_<KEY>` …) để có 10.000 units/ngày/kênh. Chi tiết, secrets cho Actions, guard quota, Publish app: **`docs/YT-QUOTA.md`**. Cấp token: `zsh scripts/yt_tokens.sh <KEY>` (KEY = PT_BR EN DE FR VI; script ghi URL consent vào `out/yt-auth-url.<KEY>.txt` cho Claude mở trong Chrome). Guard nay theo project: ≤6 upload & ≤10.000 units/ngày (thay cho “5 video/ngày”).
