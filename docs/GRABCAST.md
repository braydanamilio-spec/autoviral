# GRABCAST — đăng YouTube/Facebook qua API GrabCast (2026-12-02)

Vì project Google của ta đang bị đình chỉ (xem `docs/YT-QUOTA.md`), đăng bài đi qua **GrabCast** (dịch vụ đăng bài của chủ, đã qua audit YouTube API; Meta app "GrabCast Publisher"). Không tạo project Google mới, không nhân quota bằng nhiều project.

## API (học từ Lexkite `functions/api/_grabcast.js`, `_social_mgr.js`; chỉ đọc)
- Base: `GRABCAST_API_BASE` (mặc định Cloud Run của GrabCast, không bí mật), header `X-API-Key` + `X-Workspace`. Giới hạn **60 req/phút, 3000/ngày/khóa** (120/phút mọi khóa của tài khoản); quá hạn → 429 + `Retry-After`.
- `GET /api/social/accounts` → tài khoản nối (id, platform `youtube`/`facebook`, tên, `limits`, `capabilities`).
- `POST media/upload-url` {filename,mime,bytes,width,height,duration_ms} → `{media:{id}, upload:{url,method,headers}}` → PUT bytes → `POST media/{id}/complete`. File media bị GrabCast xoá ~24 giờ sau khi bài xong.
- `POST posts` {title, caption, media_ids, timezone, targets:[{account_id, kind, options}]} (header `Idempotency-Key`) → draft. YouTube `options`: `privacy_status`, `made_for_kids`, **`contains_synthetic_media`**, `category_id`. `POST validate` {post_id, scheduled_at} → `POST posts/{id}/schedule` {scheduled_at, consent:true}. `unschedule`/`cancel` để rút lại.
- Thumbnail: API chưa thấy tài liệu → script thử `options.thumbnail_media_id` (chỉ khi truyền `--thumb`); nếu `validate` báo lỗi thì đặt thumbnail trong Studio.
- Quyền khóa: `Social: read accounts & posts` + `Social: upload, schedule & publish`.

## Script `scripts/grabcast_post.py` (stdlib)
```bash
python3 scripts/grabcast_post.py --list
python3 scripts/grabcast_post.py --story s-… --lang en --kind short --video out/x.en.mp4 --title "…" --description "…" --tags ai,tools   # DRY-RUN
… --send                                   # tạo DRAFT (private, không public)
… --send --schedule-at 2026-12-05T15:00:00Z   # chỉ khi artifact `approved`
```
- Mặc định dry-run; `--send` chỉ tạo draft (YouTube `privacy_status=private`). Lên lịch **chỉ** khi `pipeline/data/items/<story>/state.json` có `<lang>.<kind>` = `approved` (hoặc `--approved-id story:lang.kind`), nếu không script từ chối.
- Mô tả tự thêm câu công bố AI (5 ngôn ngữ) + `contains_synthetic_media=true`; Shorts tự thêm `#Shorts`.
- Idempotency key theo `story|lang|kind`; guard mỗi tài khoản/ngày UTC (YouTube 2, Page 3) lưu `out/grabcast-quota.json`.
- Env (`.env`, GitHub Secrets): `GRABCAST_API_KEY`, `GRABCAST_WORKSPACE`, `GRABCAST_API_BASE` (tuỳ chọn) và ánh xạ kênh → account id GrabCast: `GRABCAST_ACC_YT_<KEY>`, `GRABCAST_ACC_FB_<KEY>` với KEY ∈ PT_BR, EN, DE, FR, VI (lấy id từ `--list`).
- Workflow: `.github/workflows/publish-grabcast.yml` (`workflow_dispatch` + `workflow_call`, secrets GRABCAST_*). Cần thêm các secret này vào repo (`scripts/set-secrets.sh`).

## Trạng thái (2026-12-02)
- Khóa: **chưa có khóa riêng cho AutoViral**. Trang https://grabcast.click/account.html#api (chủ đã đăng nhập) có 2 khóa của Lexkite (còn 1 chỗ trống trên tối đa 3). Tạo khóa mới "AutoViral publisher" (tick 2 quyền Social) bị bộ lọc quyền của phiên chặn; **không dùng lại khóa production của Lexkite**. Cần chủ: bấm tạo khóa trên trang đó, dán vào `.env` (`GRABCAST_API_KEY`), workspace Lexkite = `4` (không bí mật) hoặc workspace riêng nếu tạo.
- Chưa kiểm tra danh sách tài khoản đã nối (chưa có khóa). Việc nối 5 kênh YouTube + 5 Page ở dashboard GrabCast cần consent của chủ.
- Lưu ý: GrabCast vừa chuyển DB sang Supabase (2026-12-01); chạy `--list` (GET) trước khi ghi bất cứ gì.

## Quota YouTube dùng chung
GrabCast dùng project Google đã duyệt của họ: quota 10.000 units/ngày chia cho mọi người dùng GrabCast; `videos.insert` = 1.600 units ⇒ tối đa ~6 upload/ngày toàn hệ thống nếu chưa được nâng (Lexkite đặt trần 6/tài khoản/ngày). Nhu cầu của ta: 5 kênh × (1 long + 1 Short) = **10 upload/ngày ≈ 16.000 units** ⇒ **có thể không đủ**. Chưa có số liệu thật từ GrabCast ⇒ gửi email dưới đây (CHƯA gửi, chủ duyệt rồi mới gửi).

### Email nháp (EN)
> Subject: Question about YouTube posting capacity for my workspace
>
> Hi GrabCast team,
>
> I use GrabCast to publish to five YouTube channels and five Facebook Pages that I own (original educational explainer videos, AI narration disclosed, each reviewed by a person before scheduling). Our own YouTube API project is currently suspended, so I would like to rely on GrabCast's approved integration.
>
> Could you please tell me: (1) the YouTube Data API quota available to the GrabCast project and how it is shared between users; (2) the per-channel and per-workspace daily upload limits; (3) whether a higher allocation is possible for my workspace. My planned volume is 5 channels × (1 long video + 1 Short) per day = 10 uploads/day (~16,000 units at 1,600 units per upload).
>
> Also, is there an option to set a thumbnail and the "altered or synthetic content" flag per post through the API? I currently send `options.contains_synthetic_media=true`.
>
> Thank you,
> (owner name)

## Quy tắc
Không đăng public nếu chưa `approved` trong admin; nháp → duyệt → lịch. Không in khóa; repo công khai nên không ghi email/khóa vào file tracked.
