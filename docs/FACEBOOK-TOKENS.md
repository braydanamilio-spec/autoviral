# Facebook Page tokens (5 Pages, app "AutoViral")

Names only — values live in `.env` (chmod 600) and GitHub secrets.

| Name | What |
|---|---|
| `FB_APP_ID` | Meta app "AutoViral" id |
| `FB_APP_SECRET` | App secret (Settings → Basic). Needed for token exchange and `debug_token` |
| `FB_USER_TOKEN` | Short-lived user token pasted by the owner; the script deletes it after a successful refresh |
| `FB_PAGE_ID_<LANG>` | Page id, LANG = PT_BR, EN, DE, FR, VI |
| `FB_PAGE_TOKEN_<LANG>` | Page token derived from a **long-lived** user token → `expires_at == 0` (does not expire) |

Why tokens broke (2026-12-01): page tokens had been derived from a short-lived user token, so they expired after ~1 h.

## Refresh
1. Owner does the 2 steps below (pastes `FB_APP_SECRET` and `FB_USER_TOKEN` into `.env`).
2. `python3 scripts/fb_tokens_refresh.py` → exchanges to a long-lived token, writes the 5 `FB_PAGE_TOKEN_<LANG>`, sets GitHub secrets (page tokens, ids, `FB_APP_ID`, `FB_APP_SECRET`), verifies each with `debug_token` (prints only `is_valid` / `expires_at==0`), deletes `FB_USER_TOKEN`.
3. Check anytime: `python3 scripts/fb_tokens_refresh.py --check`. CI: `.github/workflows/fb-token-check.yml` runs weekly and fails if a token is invalid or expires within 14 days.

Tokens become invalid again only if the owner changes the Facebook password, removes the app, or loses the Page admin role → repeat the refresh.

## Việc của anh (2 bước, ~3 phút) — anh tự dán, không gửi giá trị cho ai

**Bước 1 — App Secret**
1. Mở https://developers.facebook.com/apps/1664281901769503/settings/basic/ (app **AutoViral**).
2. Ở ô **App secret** bấm **Show** (Facebook có thể hỏi mật khẩu — anh tự nhập).
3. Copy giá trị, mở file `autoviral/.env`, thêm một dòng: `FB_APP_SECRET=<dán vào đây>`.

**Bước 2 — User token**
1. Mở https://developers.facebook.com/tools/explorer/ → ô **Meta App** chọn **AutoViral**.
2. **User or Page** chọn **Get User Access Token**. Ở **Permissions** thêm: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts` (và `publish_video` nếu danh sách có).
3. Bấm **Generate Access Token** → trong hộp thoại Facebook chọn **tất cả 5 Page** (IA na Prática, AI Step by Step, KI Schritt für Schritt, L'IA pas à pas, AI Từng Bước) → Tiếp tục / Lưu.
4. Bấm nút copy cạnh ô **Access Token**, trong `autoviral/.env` thêm dòng: `FB_USER_TOKEN=<dán vào đây>`.
5. Lưu file, báo em "xong" — em chạy `scripts/fb_tokens_refresh.py` (token này chỉ sống ~1 giờ, nên làm bước 2 ngay trước khi báo).
