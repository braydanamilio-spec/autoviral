---
id: n8n-docker
title: Cài n8n bằng Docker: tự lưu trữ mà không để hở cửa
seo_title: Cài n8n bằng Docker: checklist tự lưu trữ an toàn
description: Cài n8n bằng Docker an toàn: chỉ mở cổng nội bộ, volume lưu dữ liệu, khóa mã hóa, sao lưu, cập nhật và việc cần làm trước khi đưa lên Internet.
order: 240
category: workflows
tags: n8n|Docker|tự lưu trữ
tagkeys: n8n|docker|self-hosting
flow: Cài Docker>Mở cổng nội bộ>Tạo tài khoản chủ>Sao lưu>Cập nhật
glance: Địa chỉ nội bộ=localhost:5678|Dữ liệu nằm ở=volume n8n_data|Trước cập nhật=sao lưu đầy đủ
anchors: cài n8n bằng Docker|tự lưu trữ n8n|n8n docker|sao lưu n8n
sources: n8n: Install with Docker|https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker;;n8n: Docker Compose on a server|https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose;;n8n: Back up and restore|https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore;;n8n: Update n8n|https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/update-n8n;;n8n: Security checklist|https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/security-checklist;;n8n: Set a custom encryption key|https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key;;n8n: Security audits|https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/run-security-audits;;Docker: Port publishing|https://docs.docker.com/engine/network/port-publishing/;;Docker: Volumes|https://docs.docker.com/engine/storage/volumes/;;Docker: Packet filtering and firewalls|https://docs.docker.com/engine/network/packet-filtering-firewalls/
related: n8n-tutorial-beginners, n8n-vs-zapier-make, api-key-safety, webhook
level: Người mới
value: Các bước Docker chính thức, đọc theo hướng an toàn: chỉ mở cổng trên localhost, sao lưu volume, giữ khóa, và ghi rõ chỗ nào đã sửa so với lệnh gốc.
format: checklist
opening: answer-first
date: 2026-12-05
publish_at: 2099-01-01T00:00
verified: 2026-12-05
---

Muốn cài n8n bằng Docker một cách an toàn trên máy của bạn, hãy làm bốn việc: lưu dữ liệu trong một volume có tên, chỉ mở cổng trên `127.0.0.1`, tạo tài khoản chủ ngay, và sao lưu trước mỗi lần cập nhật. Nếu cần đưa lên Internet, hãy dùng bộ Docker Compose chính thức có HTTPS, đừng chỉ chạy một lệnh `docker run`.

Chúng tôi chưa chạy lệnh nào trong bài này. Các lệnh lấy từ tài liệu của n8n và Docker, chỗ nào chúng tôi sửa đều có ghi rõ. Hãy mở trang gốc trước khi làm, vì cả hai sản phẩm đều thay đổi thường xuyên.

## Bạn có nên tự lưu trữ không?

[Hướng dẫn Docker Compose](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose) của n8n nói tự lưu trữ đòi hỏi hiểu biết về máy chủ, container, bảo mật và cấu hình n8n. n8n chỉ khuyến nghị cách này cho người dùng có chuyên môn, và cảnh báo sai sót có thể gây mất dữ liệu, lỗ hổng bảo mật và gián đoạn dịch vụ. Nếu thấy quá sức, họ gợi ý dùng dịch vụ đám mây của n8n.

Cách dung hòa là học trên máy của bạn trước. Bên ngoài không ai truy cập được, và hỏng thì xóa hết làm lại. Nếu chưa từng dựng workflow nào, khi n8n đã chạy hãy thử [dựng workflow đầu tiên](@guide:n8n-tutorial-beginners). Nếu còn phân vân nên chọn công cụ nào, xem [n8n hay Zapier hay Make](@guide:n8n-vs-zapier-make).

| Nơi chạy | Bạn phải lo | Hợp với |
| --- | --- | --- |
| Máy cá nhân, chỉ mở cổng nội bộ | Docker, sao lưu, cập nhật | Học, chạy thử bằng tay |
| Máy chủ Linux có tên miền và HTTPS | Tất cả mục trên, cộng DNS, tường lửa, chứng chỉ | Webhook, lịch chạy liên tục |
| n8n dịch vụ đám mây | Workflow và tài khoản | Người không muốn quản máy chủ |

## Cài trên máy cá nhân

Trước tiên cài Docker. [Trang cài đặt](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker) của n8n nêu Docker Desktop cho Mac, Windows, Linux, hoặc Docker Engine kèm Compose trên Linux. Hiện trang này bị gắn nhãn đã lỗi thời và chỉ sang Docker Compose là cách được khuyến nghị, nên hãy coi lệnh đơn dưới đây là bản cài để học.

Các lệnh trong bài dùng cú pháp bash hoặc zsh; PowerShell xuống dòng theo cách khác. Thay `<YOUR_TIMEZONE>` bằng tên múi giờ, ví dụ `Asia/Ho_Chi_Minh`:

```bash
docker volume create n8n_data

docker run -d --restart unless-stopped \
 --name n8n \
 -p 127.0.0.1:5678:5678 \
 -e GENERIC_TIMEZONE="<YOUR_TIMEZONE>" \
 -e TZ="<YOUR_TIMEZONE>" \
 -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true \
 -v n8n_data:/home/node/.n8n \
 n8nio/n8n
```

Sau đó mở `http://localhost:5678` và hoàn tất màn hình tạo tài khoản chủ.

Có hai chỗ khác với lệnh chính thức. Bản gốc dùng `-it --rm`, tức là chạy ngay trong cửa sổ terminal và xóa container khi dừng. Chúng tôi thay bằng `-d --restart unless-stopped` để n8n chạy nền. Chúng tôi cũng thêm `127.0.0.1:` trước số cổng.

Chỗ thứ hai rất quan trọng. [Trang về publish cổng](https://docs.docker.com/engine/network/port-publishing/) của Docker nói việc publish cổng mặc định là không an toàn, vì máy khác bên ngoài cũng truy cập được. Khi ghi kèm địa chỉ localhost, chỉ chính máy đó vào được. Trang này cũng lưu ý các bản Docker cũ hơn 28.0.0 có điểm yếu khiến máy trong cùng đoạn mạng vẫn kết nối được, nên hãy cập nhật Docker.

Đừng trông chờ tường lửa của máy sẽ bảo vệ bạn. [Tài liệu tường lửa](https://docs.docker.com/engine/network/packet-filtering-firewalls/) của Docker giải thích rằng cổng đã publish sẽ đi vòng qua luật `ufw` trên Linux.

## Mỗi tùy chọn làm gì

- `-v n8n_data:/home/node/.n8n` giữ dữ liệu bên ngoài container. Với cơ sở dữ liệu SQLite mặc định, thư mục này chứa cả dữ liệu lẫn khóa mã hóa.
- `TZ` đặt múi giờ hệ thống trong container.
- `GENERIC_TIMEZONE` đặt múi giờ cho các node chạy theo lịch như Schedule Trigger.
- `N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true` buộc tệp cấu hình của n8n có quyền truy cập an toàn.
- `-p 127.0.0.1:5678:5678` chỉ cho phép chính máy này mở trình soạn thảo.

## Giữ khóa mã hóa

Lần chạy đầu, n8n tạo một [khóa mã hóa](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key) ngẫu nhiên để mã hóa các thông tin đăng nhập bạn lưu. Mất khóa thì các thông tin đó không giải mã được nữa, và bạn phải tạo lại từ đầu.

Bạn có thể tự đặt khóa qua biến `N8N_ENCRYPTION_KEY`. Với môi trường thật, n8n gợi ý tạo khóa mạnh, ví dụ bằng `openssl rand -hex 32`, và cất một bản ở nơi khác máy chủ. Đừng đổi khóa trên cơ sở dữ liệu đang có: n8n sẽ không khởi động với khóa khác. Nếu tự đặt khóa, hãy đặt trước lần chạy đầu tiên và truyền đúng `-e N8N_ENCRYPTION_KEY=...` đó mỗi khi tạo lại container, kể cả lúc cập nhật.

Không bao giờ dán khóa vào khung chat, ảnh chụp màn hình hay kho Git. Các thói quen trong bài [cách lưu API key an toàn](@guide:api-key-safety) cũng áp dụng ở đây.

## Sao lưu trước khi cần

[Trang sao lưu](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore) nói một bản sao lưu đầy đủ gồm thư mục `.n8n`, cộng cơ sở dữ liệu bên ngoài nếu bạn dùng PostgreSQL. Trang này khuyên dừng n8n trước khi sao chép tệp SQLite. Lệnh dưới đây được chúng tôi điều chỉnh từ [ví dụ sao lưu volume](https://docs.docker.com/engine/storage/volumes/) của Docker:

```bash
docker stop n8n
docker run --rm --volumes-from n8n -v "$(pwd)":/backup ubuntu \
 tar cvf /backup/n8n-data-$(date +%Y%m%d-%H%M).tar /home/node/.n8n
docker start n8n
```

Ngày giờ trong tên tệp giúp bản sao lưu mới không ghi đè bản cũ. Chỉ làm tiếp khi lệnh chạy xong mà không báo lỗi và tệp đã nằm đó. Tệp nén chứa các thông tin đăng nhập bạn đã lưu. Trừ khi bạn tự truyền khóa qua biến môi trường, tệp còn chứa cả khóa để mở chúng, nên hãy cất tệp cẩn thận như một tệp mật khẩu. Bản sao lưu chưa từng được khôi phục thử thì mới chỉ là hy vọng.

Khi khôi phục, hãy giải nén vào một volume **mới** để volume hiện tại còn nguyên. Thay `<BACKUP_FILE>` bằng tên tệp, và chọn tên volume chưa dùng bao giờ:

```bash
docker volume create n8n_data_restore
docker run --rm -v n8n_data_restore:/home/node/.n8n -v "$(pwd)":/backup ubuntu \
 tar xvf /backup/<BACKUP_FILE> -C /
```

Sau đó dừng và xóa container `n8n`, rồi chạy lại toàn bộ lệnh `docker run` với `-v n8n_data_restore:/home/node/.n8n` và image gắn tag đúng phiên bản đã tạo bản sao lưu, dạng `n8nio/n8n:<OLD_VERSION>`. Đây là cách chúng tôi điều chỉnh từ ví dụ khôi phục của Docker. Hãy tập trước trên một máy phụ, trước khi phải làm thật.

Bạn cũng có thể xuất workflow và thông tin đăng nhập ra tệp, rồi chạy [công cụ kiểm tra bảo mật](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/run-security-audits):

```bash
docker exec -u node -it n8n n8n export:workflow --backup --output=/home/node/.n8n/backups/workflows/
docker exec -u node -it n8n n8n export:credentials --backup --output=/home/node/.n8n/backups/credentials/
docker cp n8n:/home/node/.n8n/backups ./n8n-export
docker exec -u node -it n8n n8n audit
```

Các tệp xuất này không phải bản sao lưu đầy đủ. Chúng thiếu người dùng, lịch sử chạy, biến và thiết lập của hệ thống, trong đó có khóa mã hóa.

## Cập nhật cho khỏi bất ngờ

[Lời khuyên cập nhật](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/update-n8n) của n8n: cập nhật thường xuyên, ít nhất mỗi tháng một lần, đọc ghi chú phát hành để biết thay đổi nào có thể gây lỗi, và chạy thử trước nếu được. Ghi lại phiên bản đang chạy bằng `docker exec n8n n8n --version`, vì bạn sẽ cần nó khi muốn quay lại. Lệnh pull không kèm tag phiên bản sẽ tải bản ổn định mới nhất, có thể là một phiên bản lớn mới. Sao lưu xong rồi mới làm:

```bash
docker pull n8nio/n8n
docker stop n8n
docker rm n8n
# rồi chạy lại nguyên lệnh "docker run" ở trên
# (chỉ phần "docker run", không phải "docker volume create")
```

Xóa container không xóa volume có tên. Đừng xóa `n8n_data`. Cũng lưu ý: quay về image cũ không hoàn tác được thay đổi trong cơ sở dữ liệu, nên bản sao lưu trước khi cập nhật mới là đường lùi của bạn.

## Khi đưa lên máy chủ

Webhook từ dịch vụ khác cần một địa chỉ mà họ gọi tới được. Trên máy chủ, hãy theo [bộ Docker Compose chính thức](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose). Bộ này thêm reverse proxy Traefik để xin chứng chỉ TLS và chuyển HTTP sang HTTPS, đồng thời chỉ mở cổng của chính n8n trên localhost. Bạn cần một tên miền phụ có bản ghi DNS trỏ về máy chủ, và một tệp `.env` ghi tên miền, múi giờ và email dùng để xin chứng chỉ.

Hãy đọc tệp Compose trước khi dùng. Lúc chúng tôi kiểm tra, tệp này chạy Traefik với `--api.insecure=true` và gắn Docker socket vào Traefik. Tệp không mở cổng bảng điều khiển (dashboard) của Traefik, nên đừng tự mở thêm, và nên cân nhắc bỏ cờ đó nếu không cần.

Hãy tạo tài khoản chủ ngay. Trên một bản cài mới, ai hoàn tất màn hình đó đầu tiên sẽ trở thành chủ.

Tiếp theo, rà lần lượt [checklist bảo mật cho môi trường thật](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/security-checklist), trong đó có:

- không để n8n lộ trực tiếp ra Internet, chỉ mở những cổng cần dùng;
- bắt buộc xác thực với webhook nhận dữ liệu từ bên ngoài;
- chặn các node chạy lệnh hoặc chạm vào máy chủ nếu không cần;
- tắt public API nếu không ai dùng.

Nên đọc thêm cách [xác minh chữ ký webhook](@guide:webhook).

Trang cài đặt có nói tới chế độ tunnel để thử trên máy cá nhân, và ghi rõ chế độ này không an toàn cho môi trường thật. Đừng dùng nó làm đường tắt để có địa chỉ công khai.

## Lỗi thường gặp

| Triệu chứng | Kiểm tra trước |
| --- | --- |
| Trình duyệt không kết nối được | Container có chạy không? Xem `docker ps -a` và `docker logs n8n` |
| Báo trùng tên | Container cũ tên `n8n` còn tồn tại |
| Tưởng như mất dữ liệu | Có chạy với tên volume khác không? |
| Lịch chạy sai giờ | `GENERIC_TIMEZONE` |
| Không vào được bản trên máy chủ | Bản ghi DNS và tường lửa |

## Đi sâu hơn

Bạn có thể thay SQLite bằng PostgreSQL, các biến cần thiết có trong trang cài đặt. Khi đó vẫn phải giữ volume `.n8n`, vì khóa mã hóa vẫn nằm ở đó. Khi bản cài đã chạy ổn định, một dự án đầu tiên phù hợp là [tự động hóa email bằng AI với n8n](@guide:automate-email-with-n8n), luôn để một người duyệt trước khi gửi bất cứ thứ gì. Nếu việc của bạn chỉ là một script, [chạy script theo lịch](@guide:schedule-scripts) có thể gọn hơn dựng cả một máy chủ.

## Câu hỏi thường gặp

### Cài trên laptop Windows hay Mac được không?

Trang cài đặt nêu Docker Desktop cho cả hai. Workflow theo lịch chỉ chạy khi máy và Docker đang bật.

### Dùng thông tin đăng nhập thật trên máy cá nhân có ổn không?

Máy cá nhân ít bị lộ hơn máy chủ công khai, nhưng ai dùng được máy hoặc đọc được tệp sao lưu vẫn có thể lấy dữ liệu của bạn. Hãy dùng thông tin đăng nhập chỉ có quyền hạn chế.

### Có bắt buộc dùng PostgreSQL không?

Không cần khi mới bắt đầu. Mặc định n8n dùng SQLite.

### Xóa container thì dữ liệu còn không?

Còn, nếu bạn đã gắn volume có tên: dữ liệu vẫn nằm trong volume. Xóa volume thì dữ liệu mất.
