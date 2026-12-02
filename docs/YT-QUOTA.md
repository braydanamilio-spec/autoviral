# YT-QUOTA — nâng công suất upload YouTube (2026-12-02)

## ⚠️ Incident 2026-12-02 — project bị đình chỉ
Sau khi tạo nhanh 4 project mới (`autoviral-yt-en/de/fr/vi`, cùng mục đích YouTube API, cùng lúc), Google tự động **đình chỉ cả 4 project mới VÀ project cũ `autoviral-youtube-516501`** (Console: “Request an appeal – repeatedly violating Terms of Service/AUP”; banner “potential violation of AUP detected for multiple projects you own”). Hậu quả: OAuth client cũ báo `disabled_client` ⇒ **upload/refresh token của cả 5 kênh đang không chạy**. Tôi đã dừng, không tạo thêm project, không gửi appeal.
Owner đã appeal project cũ `autoviral-youtube-516501`; KHÔNG appeal 4 project mới (cập nhật theo HANDOFF). (2) Chờ Google duyệt (thường vài ngày). (3) KHÔNG tạo thêm project hàng loạt nữa. Phương án an toàn: dùng 1 project (≈6 upload/ngày) + gửi form audit/quota extension bên dưới để nâng quota thay vì nhân project; hoặc upload tay qua Studio. Giá trị client EN/DE/FR đã xoá khỏi `.env` (vô dụng).

> **DEPRECATED (2026-12-02, sau sự cố bên dưới):** thiết kế “1 project / kênh” và danh sách 15 secrets ở các mục *Thiết kế*, *GitHub Actions — secrets* chỉ còn là tham khảo kỹ thuật của script (nó vẫn hỗ trợ `YT_CLIENT_ID_<KEY>`). **Không tạo thêm project/tài khoản để nhân quota** (vi phạm điều khoản YouTube API, gây đình chỉ). **Không appeal 4 project mới**; chỉ appeal project cũ (đã gửi, xem HANDOFF §7). Hướng chính thức: 1 project (≈6 upload/ngày) → sau khi được mở lại, owner gửi form audit/quota extension (cuối file) → Shorts/Reels thêm qua GrabCast/Facebook (`docs/GRABCAST.md`) hoặc Studio.

## Vấn đề
Quota YouTube Data API = **10.000 units/ngày / project Google Cloud** (reset 00:00 giờ Pacific). `videos.insert` = 1.600 → 1 project ≈ 6 upload/ngày. Mục tiêu 10/ngày (5 kênh × 1 long + 1 Short) ⇒ **mỗi kênh một project riêng** (mỗi kênh ≤ 2 upload ≈ 3.200 + thumb/caption ≪ 10.000).

## Thiết kế
| Kênh | Key | Project (Google Cloud, acct coralinelaini009) | Biến .env / GitHub Secret |
|---|---|---|---|
| pt-BR | `PT_BR` | `autoviral-youtube-516501` (project cũ, tái dùng) | `YT_CLIENT_ID_PT_BR`, `YT_CLIENT_SECRET_PT_BR`, `YT_REFRESH_TOKEN_PT_BR` |
| en | `EN` | `autoviral-yt-en` | `…_EN` |
| de | `DE` | `autoviral-yt-de` (id tự sinh) | `…_DE` |
| fr | `FR` | `autoviral-yt-fr` (id tự sinh) | `…_FR` |
| vi | `VI` | `autoviral-yt-vi` (id tự sinh) | `…_VI` |

- `yt_upload.py` đọc `YT_CLIENT_ID_<KEY>` / `YT_CLIENT_SECRET_<KEY>`; thiếu thì dùng `YT_CLIENT_ID` / `YT_CLIENT_SECRET` chung (project cũ). **Refresh token gắn với client đã cấp** ⇒ đổi client thì phải cấp lại token (`zsh scripts/yt_tokens.sh <KEY>`).
- Biến môi trường (GitHub Secrets) ưu tiên hơn `.env`; không cần file `.env` trên Actions.
- Guard theo project, lưu `out/yt-quota.json` (`{"date", "projects":{"EN":{"units","uploads","log"}}}`; commit được, reset theo ngày Pacific; file cũ dạng `uploads[]` tự chuyển thành project `SHARED`): tối đa **6 upload** và **10.000 units**/project/ngày. Bảng giá: upload 1600, `thumbnails.set` 50, `captions.insert` 400, `videos.update` 50, `videos.list` 1. Xem: `python3 scripts/yt_upload.py --quota`.

## Lệnh
**An toàn:** mặc định là **dry-run** (in kế hoạch, 0 quota); thêm `--send` mới upload/lên lịch/cập nhật thật. `privacy` chỉ nhận `private|unlisted` (không bao giờ `public` từ API; công khai = `--publish-at` sau khi người duyệt, hoặc Studio). Upload dùng resumable theo chunk 8 MiB, tự retry 429/5xx và nối lại.
```bash
python3 scripts/yt_upload.py <slug> private [lang..] [--long] [--publish-at ISO] [--thumb img/{lang}.png] [--srt subs/{lang}.srt]
python3 scripts/yt_upload.py --set-thumb <lang> <videoId> <img>      # 50 units
python3 scripts/yt_upload.py --set-srt   <lang> <videoId> <file.srt> # 400 units, tuỳ chọn
python3 scripts/yt_upload.py --quota
```
`--long`: không thêm `#Shorts`; dùng `out/<slug>.<lang>.long.mp4` nếu có. `--thumb` cần kênh đã xác minh số điện thoại. Token hết hạn → script dừng với `invalid_grant` và in lệnh cấp lại.

## GitHub Actions — danh sách secrets
Cho mỗi KEY ∈ {PT_BR, EN, DE, FR, VI}: `YT_CLIENT_ID_<KEY>`, `YT_CLIENT_SECRET_<KEY>`, `YT_REFRESH_TOKEN_<KEY>` (15 secrets). (Tuỳ chọn fallback: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`.) Trong workflow: `env:` map từng secret; script tự đọc `os.environ` (chỉ biến bắt đầu bằng `YT_`). Chạy `python3 scripts/yt_upload.py ...` (stdlib, không cần pip). Commit lại `out/yt-quota.json` nếu muốn guard bền giữa các lần chạy.

## Refresh token hết hạn 7 ngày (app External + Testing)
- Testing + scope nhạy cảm (youtube*) ⇒ refresh token **chết sau 7 ngày** → upload tự động sẽ gãy hằng tuần.
- **Khuyến nghị: chuyển consent screen sang "In production"** (Google Auth Platform → Audience → **Publish app**) trên cả 5 project. Không cần gửi xác minh nếu chỉ dùng cho kênh của mình: vẫn hiện màn “Google hasn’t verified this app” (Advanced → Go to … (unsafe)), giới hạn **100 người dùng** (ta chỉ cần 1), token **không còn hết hạn 7 ngày** (chỉ mất khi bị thu hồi, đổi mật khẩu có Gmail scope, hoặc 6 tháng không dùng). Sau khi Publish, **cấp lại token một lần** (token cấp lúc Testing vẫn bị hết hạn 7 ngày).
- Lưu ý: xác minh scope nhạy cảm cần domain/chính sách riêng — không cần cho tool nội bộ. Dự án chưa audit ⇒ video API-upload có thể bị khoá private → xem `docs/YT-PUBLISH.md` và form bên dưới.
- Bước owner: xác nhận Publish app (bấm “Publish app” → “Confirm”) — Claude có thể bấm nếu bạn đồng ý trong chat.

## Phương án dự phòng: form Audit / Quota Extension
Form: https://support.google.com/youtube/contact/yt_api_form — **owner tự gửi** (đăng nhập coralinelaini009). Nội dung gợi ý (tiếng Anh, điền cho từng project hoặc chỉ project chính):

> **Service/App name:** AutoViral (internal publishing tool). **Project IDs:** autoviral-youtube-516501, autoviral-yt-en, autoviral-yt-de, autoviral-yt-fr, autoviral-yt-vi.
> **What the app does:** A small private automation that uploads our own original educational explainer videos (AI-tools tutorials, Shorts and long-form) to five YouTube channels that we own and operate, in Portuguese, English, German, French and Vietnamese, and schedules their publication. It is used only by the channel owner; there is no public sign-in and no third-party user data is collected.
> **API usage:** videos.insert (upload), videos.update (schedule/visibility), thumbnails.set, captions.insert, videos.list (status). Scopes: youtube.upload, youtube.force-ssl. No data is stored beyond our own video IDs and OAuth refresh tokens, held in encrypted CI secrets.
> **Compliance:** We follow the YouTube API Services Terms of Service and Developer Policies. Videos are original, reviewed by a human before publication, and flagged as altered/synthetic content with an AI-narration disclosure in the description (containsSyntheticMedia=true). No scraping, no bulk/spam, no engagement manipulation.
> **Request:** (1) Compliance audit so API-uploaded videos are not locked to private. (2) If possible, quota 10,000 → 30,000 units/day per project is NOT needed now; we run one project per channel (≤2 uploads/day each ≈ 3,300 units). We ask for the audit only.
> **Quota calculation:** 2 uploads × 1,600 + thumbnail 2 × 50 + captions 1 × 400 ≈ 3,700 units/day/channel.

> **Cập nhật 2026-12-02:** đường đăng thay thế qua GrabCast (project Google đã duyệt của họ) → xem `docs/GRABCAST.md`.
