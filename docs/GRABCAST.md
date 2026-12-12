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

## Trạng thái (2026-12-02, cập nhật)
- Khóa riêng "AutoViral publisher" (Social read + upload/schedule) đã có trong `.env`; `GRABCAST_API_BASE` + `GRABCAST_WORKSPACE=4` (workspace của Lexkite, không bí mật) đã ghi. `--list` chạy được (GET, 200).
- **Workspace 4 có 34 tài khoản, toàn bộ là Lexkite/Grabcast (18 FB/IG, 15 YouTube, 1 TikTok). Chưa có kênh YouTube/Page nào của AutoViral** ⇒ chưa thể đăng. Mỗi kênh YouTube hiện 0/10 upload/24h.
- **Đã nối 5 kênh YouTube AutoViral vào workspace 4** (id: vi=41, de=42, en=43, fr=44, pt-BR=45; `GRABCAST_ACC_YT_*` đã ghi `.env`; dry-run OK). **5 Page Facebook: chưa nối** (luồng Facebook đang chờ owner cấp quyền ở cửa sổ Facebook).
- (Ghi chú cũ) nối 5 kênh + 5 Page cần owner cấp quyền OAuth ở https://grabcast.click/scheduler.html#accounts → Connect accounts. Chưa nối vì sẽ trộn kênh AutoViral vào workspace sản xuất của Lexkite (chung 3000 req/ngày, chung bảng tài khoản); chưa thấy cách tạo workspace riêng trên dashboard ⇒ cần owner quyết định.
- Trang tài khoản ghi nhãn YouTube **"Private until review"** ⇒ cần xác nhận video YouTube qua GrabCast có bị khoá private hay không (Lexkite ghi GrabCast đã qua audit 10/11).
- Bộ lập lịch (kiểm GET 04:11Z 02/12): 7 bài `scheduled` đều ở tương lai (từ 04:20Z), bài Lexkite đã đăng 5 phút/1 giờ trước ⇒ có vẻ đã hoạt động lại sau sự cố 01/12; vẫn đối soát bằng `published`. Dashboard báo "Publishing is paused for 2 accounts" (Grabcast.click, không liên quan AutoViral).

## Kinh nghiệm thực tế (phiên video-social, LexKite → GrabCast, 2026-12-02)
- YouTube trần **10 upload/24h/tài khoản** (422 `rate_cap` = hoãn, không phải lỗi); 503 `db_budget_guard` (hết ngân sách DB, hồi 00:00Z) = dừng cả lượt; 429 `too-fast`; 5xx/timeout retry có backoff.
- Với khoá API: `validate` và `storage` trả **403 `api_key_not_allowed`** (script bỏ qua validate khi gặp 403). Giữ ≥4 giờ giữa hai bài cùng kênh; Idempotency-Key cố định theo (clip, kênh); tạo nháp rồi mới lên lịch; GET `posts/{id}` trước khi retry.
- ⚠️ Sau khi GrabCast chuyển DB sang Supabase (01/12): bài ghi được `scheduled` nhưng **bộ lập lịch không đăng** (≥11 bài quá giờ, published=0). Đừng tin `scheduled` = sẽ đăng; đối soát bằng `published` + post ID và có đường dự phòng (Studio/Meta trực tiếp).
- ⚠️ 2026-12-12 ~06:10–07:07Z: Cloud Run `grabcast-api-342720596878.us-central1.run.app` trả HTML 404 cho MỌI đường dẫn (kể cả `/api/health`) = service không còn → `media/upload-url` 404 HTML, đối soát đọc bài cũng 404. Backend Render (`/api/health` 200) vẫn sống. `gc_release.py` giờ dừng lô khi gặp HTML 404 và không đánh `overdue` khi không đọc được bài. Chủ: khôi phục Cloud Run hoặc đổi secret `GRABCAST_API_BASE`.
- Chưa kiểm chứng qua API: consent, thumbnail, `contains_synthetic_media`, media hết hạn 24h; quota YouTube dùng chung còn lại: chưa ai đo được.

## Quota YouTube dùng chung
GrabCast dùng project Google đã duyệt của họ: quota 10.000 units/ngày chia cho mọi người dùng GrabCast; `videos.insert` = 1.600 units ⇒ tối đa ~6 upload/ngày toàn hệ thống nếu chưa được nâng (trần thực tế GrabCast: 10 upload/24h/tài khoản, đã chạm thật). Nhu cầu của ta: 5 kênh × (1 long + 1 Short) = **10 upload/ngày ≈ 16.000 units** ⇒ **có thể không đủ**. Chưa có số liệu thật từ GrabCast ⇒ gửi email dưới đây (CHƯA gửi, chủ duyệt rồi mới gửi).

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

## Facebook: đăng trực tiếp qua Graph API (quyết định 2026-12-02)
GrabCast không nối được 5 Page AutoViral (cần popup consent), nên Facebook đi **trực tiếp**, không tốn quota YouTube; YouTube đi qua GrabCast.
- `python3 scripts/fb_reel_post.py --check` → `GET /{page-id}?fields=name` cho 5 Page (đã chạy: đủ 5 Page OK, token đọc từ `.env`, không in).
- Reels 3 bước (`video_reels` start → upload tới `rupload.facebook.com` → finish). Mặc định dry-run; `--send` = **DRAFT** (không công khai); `--schedule-at` (10 phút..75 ngày) chỉ khi `approved`; **không có đường "đăng ngay"**. Guard 3 reel/Page/ngày (`out/grabcast-quota.json`).
- Workflow `.github/workflows/publish-facebook.yml` (secrets `FB_PAGE_ID_<KEY>`, `FB_PAGE_TOKEN_<KEY>`).
- ⚠️ Meta app ở chế độ **Development**: bài đăng bằng Page token có thể chỉ hiện với người có vai trò trong app (Admin/Dev/Tester) — chưa kiểm chứng. Cách test an toàn (CHƯA làm): `--send` một reel DRAFT, xem trong Meta Business Suite → Reels → Bản nháp; nếu cần kiểm tra hiển thị: lên lịch 1 reel xa nhất có thể (vd +60 ngày) rồi xoá trong Business Suite. Cần Page token có `pages_manage_posts` + `pages_read_engagement`; cần app Live (App Review) để mọi người xem được.

## Đăng thử riêng tư (chủ tự chạy)
Nháp GrabCast (`--send`) **không** lên YouTube. Muốn thử trên YouTube: `--private-test` = lên lịch ~20 phút sau, `privacy_status=private`, chỉ YouTube, video dài; vẫn cần `approved` (hoặc chủ gõ `--approved-id`). Workflow: `private_test=true`, `approved_id=long-<slug>:<lang>.long`. Metadata lấy từ `render/long` + words.json (không có link blog). Chưa kiểm chứng: GrabCast có giữ private thật không, thumbnail qua API.

## Quy tắc
Không đăng public nếu chưa `approved` trong admin; nháp → duyệt → lịch. Không in khóa; repo công khai nên không ghi email/khóa vào file tracked.

## Lịch tự động 9 kênh (2026-12-04, TẮT mặc định)
`scripts/gc_release.py schedule|reconcile`, workflow `publish-grabcast-plan.yml`. Bật: `config/publish_schedule.json` `grabcast.enabled=true` + `owner_ok`.
- Trần: 36/24h tổng, 4/24h mỗi kênh, >= 4h giữa hai bài cùng kênh; `grabcast_post.py` đọc trần mỗi tài khoản từ cùng file. 36 do chủ chọn; "100/ngày cho dự án" là lời chủ, **chưa kiểm chứng**, dùng chung với Lexkite.
- 422 `rate_cap` -> hoãn 24h; 503 `db_budget_guard` -> dừng cả lượt; lỗi không rõ -> `check_grabcast`, không tự thử lại.
- `scheduled` không được coi là đã đăng: chỉ `uploaded` khi có trạng thái published + post id; quá 2 giờ -> `overdue`.
- Video dài VÀ Shorts (2026-12-11: Shorts lấy artifact `videos-<slug>` của render.yml, cùng cổng QC/duyệt, cùng khoá claim, tối đa 1 dài + 3 Shorts/kênh/ngày theo giờ địa phương). Facebook Page qua GrabCast khi `grabcast.facebook` + `facebook_owner_ok` có ngày (bỏ qua ngôn ngữ mà `GRABCAST_ACC_FB_<K>` không phải Page đang nối). Trước đây: chỉ YouTube. Facebook đi trực tiếp Graph API (`release_gate.py facebook`, công tắc riêng). Thumbnail/phụ đề chưa gửi qua GrabCast: đặt trong Studio.

### Chủ cần làm
1. Nối OAuth 4 kênh mới trong GrabCast (Connect accounts): `@iapasoapaso-tech` (es), `@aibertahap-tech` (id), `@aikadam-tech` (hi), `@aiippo-tech` (ja); `grabcast_post.py --list` để lấy id.
2. GitHub Secrets: `GRABCAST_API_KEY`, `GRABCAST_WORKSPACE`, `GRABCAST_API_BASE` (tuỳ chọn), `GRABCAST_ACC_YT_<K>` với K = VI, EN, PT_BR, DE, FR, ES, ID, HI, JA; `REVIEW_FIREBASE_SA`. Facebook: `FB_PAGE_ID_<K>`, `FB_PAGE_TOKEN_<K>`.
3. Hỏi GrabCast xác nhận trần ngày và thử một bài private để kiểm dạng trả lời.
- `private_test` always sets `schedule_at` (+20 min), so it has no dry-run: `send=false` stops with `--schedule-at needs --send`. A failed `validate` prints the whole response body in the log (`response body: ...`); the draft post stays and the fixed Idempotency-Key (`-p`) makes a re-run reuse it.
