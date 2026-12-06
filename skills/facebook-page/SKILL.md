---
name: facebook-page
description: Quản lý trang Facebook "David Trần Official" qua cổng lập trình chính thức của Meta (Graph API) — đăng hoặc hẹn giờ bài đã có trong gói đăng David duyệt, máy canh quét bình luận 30 phút một lần, AI trả lời bình luận thường theo giọng David, bình luận hỏi giá, hẹn lịch, khiếu nại, chạm lằn ranh thì chuyển David kèm câu soạn sẵn, báo cuối ngày qua bot Telegram. Không đọc, không gửi tin nhắn riêng, không sửa trang, không chạy quảng cáo. Dùng khi David nói "đăng bài này lên trang", "hẹn giờ bài lên fanpage", "trả lời bình luận trên trang", "trang Facebook hôm nay thế nào", "/facebook-page", và khi máy canh trang Facebook mở phiên trả lời bình luận.
---

# Quản lý trang Facebook qua Graph API (quy trình mã E4)

David duyệt kế hoạch ngày 03/12/2026. Luật nền: luật không tự động vào mạng xã hội và quyền riêng tư của David trong `AGENTS.md` (riêng trang Facebook của David, AI được tự đăng bài đã duyệt và tự trả lời bình luận công khai, chỉ qua Graph API).

## Thành phần

| Thành phần | Nơi | Việc |
|---|---|---|
| Mã truy cập của trang | `~/.config/facebook-page/page-token` (ngoài repo, quyền 600) | David tự lấy và lưu theo hướng dẫn `~/Documents/1-career/facebook-page-management/page-system/token-guide-for-david.md`. AI không mở, không in, không chép mã |
| Công cụ | `automation/facebook-page/facebook-page.py` | `check`, `post`, `test-post`, `comments`, `reply`, `comment`, `forward`, `delete`, `stats`, `evening-report` (chạy không tham số để xem cách dùng) |
| Máy canh | `automation/facebook-page/facebook-page-watch.sh`, do máy canh bot `automation/notebook-bot/bot-watchdog.sh` gọi 30 phút một lần khi Mac thức và có mạng (không dùng lịch hệ thống riêng: macOS chặn tiến trình lịch riêng đọc thư mục Documents) | quét bình luận; có bình luận chờ thì mở phiên Claude `facebook-page-comments`; từ 21:00 gửi báo cuối ngày |
| Lời giao phiên trả lời bình luận | `automation/schedule/assignment-prompts/facebook-page-comments.md` | phân loại và trả lời theo mục dưới |
| Dữ liệu và nhật ký | `~/Documents/1-career/facebook-page-management/data/` (ngoài repo) | `action-log.jsonl` (mọi thao tác), `state.json`, `pending-comments.json`, `watch.log` |

Trang hiện liên kết: mã trang 1395765480287688 (tên cũ "David Trần Official", David tự đổi thành "Giải pháp công nghệ cho doanh nhân" ngày 05/12/2026), ứng dụng Meta "claude quan ly". Bài ảnh và chữ hằng ngày của trang: `automation/image-tools/daily-post-card/README.md`.

## Đăng bài

1. Bài nằm trong một thư mục: `post.md` (chữ đăng nguyên văn trong gói đăng), có thể có `image.png` hoặc `image.jpg`. Bài video: `video.mp4` (liên kết cứng tới bản cuối trong `ready-to-post/`, không chép thêm bản), `thumbnail.jpg` (ảnh bìa dọc 1080×1920 `cover-vertical-N.jpg` trong gói đăng, kể cả khi video khung ngang, vì ảnh bìa video trên Facebook luôn hiện khung dọc; David nói ngày 05/12/2026), `title.txt` khi gói đăng có tiêu đề riêng cho trang; thư mục bài video đặt ở `~/Documents/1-career/facebook-page-management/video-posts/<ngày>-<tên>/`.
2. Trước khi đăng, kiểm chữ đăng và bình luận ghim theo [tiêu chuẩn nội dung trên nền tảng của người khác](../platform-policy-standard.md) mục 6: lời mời nhận quà đi qua tin nhắn của trang ("nhắn mình hai chữ 'số hoá'"), không mời bình luận một chữ để nhận, vì Meta xếp việc đổi tương tác công khai lấy quà vào chính sách chống thư rác. Lỗi thì sửa câu trong gói đăng và báo David trước khi đăng.
3. Chỉ đăng khi thư mục có `approved.txt`. Tệp này chỉ được tạo khi David nói duyệt đúng bài đó (trong phiên Claude hoặc nhắn bot), ghi ngày giờ và nguyên lời David vào tệp.
4. Chạy thử trước: `python3 -I automation/facebook-page/facebook-page.py post <thư mục> [--schedule "YYYY-MM-DD HH:MM"] --dry-run`, rồi chạy thật không có `--dry-run`. Hẹn giờ do Facebook giữ (cách bây giờ từ 10 phút tới 30 ngày), Mac không cần bật lúc bài lên.
5. Đăng xong công cụ ghi `posted.json` vào thư mục bài (chặn đăng trùng) và một dòng nhật ký. Video được tải từng phần qua máy chủ video của Graph API (tải một lần tệp lớn bị máy chủ ngắt); Facebook xử lý video vài phút rồi mới công khai.
6. Video đã công khai thì đăng bình luận ghim của gói đăng bằng `facebook-page.py comment <mã video> "<câu>"`. Graph API không ghim được bình luận: David tự bấm ghim trên trang.
7. Đổi ảnh bìa cho video đã đăng: `facebook-page.py thumbnail <mã video> <ảnh bìa dọc>` (đặt làm ảnh bìa ưu tiên).

## Phân loại bình luận

| Loại | Dấu hiệu | AI làm |
|---|---|---|
| Bình luận thường | khen, cảm ơn, đồng ý, hỏi thêm về ý trong bài, kể trải nghiệm của mình | trả lời bằng `reply`: giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`), 1–3 câu, gọi tên người bình luận, chỉ nói điều bài viết và bộ não đã có |
| Cần David quyết | hỏi giá, hỏi dịch vụ, muốn hẹn, khiếu nại, chê gay gắt, chính trị, tôn giáo, tài chính, đời tư, chạm lằn ranh nghề (`knowledge-base/career-strategy.md`), nghi lừa đảo | không trả lời; gửi David một tin ngắn gọn qua `automation/notebook-bot/report.sh --send-only` kèm câu soạn sẵn; ghi `forward` |
| Rác | quảng cáo, đường dẫn lạ | không trả lời, ghi `forward` lý do "rác"; không ẩn, không xoá |

Câu trả lời không hứa, không báo giá, không mời nhắn tin riêng, không nhắc hướng ẩn (tài chính, con người), không thêm quan điểm David chưa nói.

## Không làm

Không đọc, không gửi tin nhắn riêng của trang; không thích, ẩn, xoá bình luận của người khác; không đổi tên, ảnh, cài đặt trang; không chạy quảng cáo; không dùng trình duyệt để thao tác trang. Lệnh `delete` chỉ xoá thứ chính công cụ đã tạo (có trong nhật ký).

## Mã hỏng hoặc hết quyền

`check` báo thiếu quyền hay mã không hợp lệ (David đổi mật khẩu Facebook, gỡ ứng dụng, quá 90 ngày không dùng thì Meta có thể thu quyền đọc dữ liệu): máy canh ghi lỗi vào `watch.log`; AI báo David một tin và gửi lại đường dẫn hướng dẫn lấy mã. AI không tự lấy mã.

## Đọc số liệu từng bài

Cổng lập trình của Meta đã bỏ các chỉ số cũ `post_impressions`, `post_impressions_unique`: gọi sẽ báo lỗi mã 100 "not a valid insights metric". Ngày 06/12/2026 các chỉ số còn chạy là `post_media_view` (lượt hiển thị nội dung của bài), `post_total_media_view_unique` (số người xem), `post_clicks` (lượt nhấp), đọc qua `<mã bài>/insights?metric=...` bằng hàm gọi cổng lập trình của `facebook-page.py`. Lượt bày tỏ cảm xúc, bình luận, chia sẻ đọc ở trường `reactions.summary(true)`, `comments.summary(true)`, `shares` của bài.

## Tiêu chí nghiệm thu

- `facebook-page.py check` báo đúng trang, loại mã PAGE, không thiếu quyền.
- Bài có `approved.txt` đăng hoặc hẹn giờ được, bài không có `approved.txt` bị chặn.
- Bình luận thường được trả lời trong khoảng 30 phút; bình luận cần David quyết tới bot Telegram kèm câu soạn sẵn, không bị trả lời.
- `~/Documents/1-career/facebook-page-management/data/watch.log` có dòng chạy máy canh mỗi 30 phút; báo cuối ngày tới bot sau 21:00.
- Mã truy cập không nằm trong repo (`automation/scan-secrets.py` đạt), mọi thao tác có dòng trong `action-log.jsonl`.
