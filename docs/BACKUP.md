# Sao lưu (miễn phí, tự động)

| Lớp | Workflow | Lịch | Nơi lưu |
|---|---|---|---|
| Code + nội dung trong git (kể cả ảnh `site/static/guides`) | `backup-mirror.yml` | mỗi push + mỗi giờ | GitLab (repo private) |
| Release assets (listen-audio), video cuối (artifact `videos-*`, `long-*`), Firestore, Supabase | `backup-media.yml` | 02:17 UTC mỗi đêm | Hugging Face dataset **private** |
| Diễn tập khôi phục | `backup-drill.yml` | Chủ nhật 05:52 UTC | clone mirror + build site; kiểm sha256 |

Thiếu secret: workflow **xanh nhưng chỉ cảnh báo "skipped"**, tức là CHƯA sao lưu.
Không bao giờ xoá gì ở nơi sao lưu. Thêm kho dữ liệu hay loại file mới thì thêm vào `scripts/backup_media.py` trong cùng thay đổi.

## Việc chủ dự án làm (một lần, không cần thẻ)

Thêm secret tại GitHub repo → Settings → Secrets and variables → Actions → New repository secret. Không dán token vào chat.

### 1. Mirror (GitLab)
1. Tạo/đăng nhập tài khoản gitlab.com.
2. New project → Create blank project, **Private**, **bỏ chọn** "Initialize repository with a README".
3. Trong project: Settings → Access tokens (nếu gói free không có: avatar → Preferences → Access tokens). Scope `write_repository`; role Maintainer nếu được hỏi.
4. Secrets: `BACKUP_MIRROR_URL` = `https://gitlab.com/<user>/<project>.git`; `BACKUP_MIRROR_TOKEN` = token.
5. Sau lần chạy đầu: GitLab → Settings → Repository → Protected branches: giữ `main` được bảo vệ, không bật force push.

### 2. Media (Hugging Face)
1. Tạo/đăng nhập huggingface.co.
2. New → Dataset, **Private** (script từ chối chạy nếu dataset public).
3. Settings → Access Tokens → Fine-grained: chỉ quyền read + write cho đúng dataset đó.
4. Secrets: `BACKUP_HF_TOKEN`; `BACKUP_HF_REPO` = `<user>/<dataset>`.
5. Theo dõi dung lượng ở huggingface.co/settings/billing (hạn mức private miễn phí có giới hạn).

### 3. Firestore
1. console.cloud.google.com → project Firebase → IAM & Admin → Service Accounts → Create; role **Cloud Datastore Viewer** (chỉ đọc).
2. Keys → Add key → JSON. Secret `BACKUP_FIREBASE_SA` = toàn bộ nội dung file; sau đó xoá file trên máy.
3. Mỗi đêm đọc mỗi document một lần, tính vào hạn mức 50k reads/ngày.

### 4. Supabase (chỉ khi đang dùng)
Secret `BACKUP_SUPABASE_KEY` = service_role key (`SUPABASE_URL` đã được workflow khác dùng).

### 5. Ghi sổ và kiểm tra
- Ghi tài khoản sở hữu từng token vào `docs/PRIVATE-ACCOUNTS.md` (file local).
- Actions → chạy tay lần lượt `backup-mirror`, `backup-media`, `backup-drill`; log không được còn chữ "skipped".

## Chưa được sao lưu
- Tài khoản Firebase Authentication (người dùng đăng nhập).
- GitHub Actions secrets và `.env` local: chủ dự án tự giữ trong trình quản lý mật khẩu.
- `firestore.rules` (gitignored).
- Video chỉ nằm trên Google Drive / YouTube, hoặc artifact đã hết hạn trước lần backup đầu.

## Khôi phục
- Code: `git clone <BACKUP_MIRROR_URL>`, rồi push sang repo mới.
- Media/DB: `huggingface-cli download <BACKUP_HF_REPO> --repo-type dataset --local-dir restore`; checksum ở `manifest.json`; bản cũ nằm trong lịch sử commit của dataset.
- DB: `db/*.jsonl.gz` mỗi dòng một document/row (Firestore giữ nguyên định dạng REST).
- Nếu mirror báo `rewritten/<time>/`: lịch sử trên GitHub đã bị viết lại; bản cũ trên mirror vẫn còn, kiểm tra trước khi xử lý.
