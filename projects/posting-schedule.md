---
description: "Hệ thống lịch đăng bài Facebook cá nhân: 4 bài viết kèm ảnh mỗi tuần (Chủ nhật, thứ 3, thứ 5, thứ 6), luôn có sẵn 30 ngày trên trang localhost:8765/post (chép bài, tải ảnh, bài đã đăng tự ẩn), video nằm ở mục Video sẵn và không tính vào lịch; kho 8 bài nền, lọc trùng với bài David tự đăng, lịch tự soạn sáng thứ 6, ảnh tạo bằng ChatGPT, nhắc 19:45, David tự bấm đăng; kèm sổ lịch."
---

# Hệ thống lịch đăng bài — Facebook cá nhân

Hồ sơ hình ảnh (định vị, 4 trụ, 5 kiểu bài nền, luật ảnh): [personal-facebook-image.md](personal-facebook-image.md) · khung lịch: `channel.json` → `lich.facebook_ca_nhan`.
**Trang đăng bài: http://localhost:8765/post** (cùng máy chủ với trang Kết quả video `automation/results-viewer.py`; tự bật khi mở máy bằng launchd `com.david.results-viewer`, cài đặt bằng `bash automation/install-viewer-page.sh`): mỗi bài là một thẻ có giờ đăng, chữ đăng + nút **Chép bài**, ảnh hoặc video + nút **Tải**, nút **Đã đăng** (ghi `.posted` trong thư mục ngày).
**Bài và ảnh** (sản phẩm, không đưa lên GitHub): `~/Documents/1-career/posts/` — mỗi ngày đăng là một thư mục `YYYY-MM-DD/` (`post.md`, `image.png`, `.posted` khi đã đăng: trang sẽ ẩn bài đó), video sẵn ở `ready-video/<tên>/`, kho ở `base-post-bank/`, bản tóm tắt tuần `tuan-YYYY-MM-DD.md`.

## Mục tiêu
Không tuần nào trống: **4 bài viết kèm ảnh/tuần** (Chủ nhật · T3 · T5 · T6, 20:00 giờ Việt Nam), luôn có sẵn **30 ngày** phía trước. Video không chiếm ô trong lịch: video nằm ở mục **Video sẵn** cuối trang, David đăng thêm khi muốn. Chỉ số đo: số tuần đủ bài, số người kể câu chuyện của họ (bình luận, tin nhắn).

## Cách vận hành
| Khi | Ai | Làm gì |
|---|---|---|
| **Thứ 6 07:30** | lịch tự chạy `weekly-posting-schedule` (`automation/schedule/`) | bổ sung để **luôn đủ 30 ngày phía trước** (mọi ô Chủ nhật, thứ 3, thứ 5, thứ 6 trong 30 ngày tới đều là bài viết kèm ảnh; giữ bài đã có), làm ảnh, bổ sung kho đủ 8 bài, ghi sổ, báo Telegram một tin ngắn kèm link trang, đặt lời nhắc 19:45 |
| Bất kỳ lúc nào | David | xem trang đăng bài; muốn sửa thì nhắn "sửa bài <ngày>: …" |
| **19:45 ngày đăng** | bot Sổ nhớ (`task-reminder.md`) | nhắc David đăng, kèm link trang |
| 20:00 | David | mở trang, Chép bài, Tải ảnh, tự bấm đăng trên Facebook cá nhân (trang cá nhân không hẹn giờ được), bấm Đã đăng |
| Đóng gói tuần | skill `productize` | đếm người bình luận kể chuyện, nhắn tin riêng; ghi lại câu chuyện nào thu hút được người kể |

**Chọn bài cho từng ô:**
- **Video:** không chiếm ô. Video David đã duyệt mà chưa đăng lên Facebook cá nhân được đặt ở `post/ready-video/<tên>/post.md` (chữ nguyên văn lời David, luật video đúng nguyên văn lời David; dòng `Tệp:` trỏ tới video), hiển thị ở mục Video sẵn cuối trang; sau khi đăng và bấm Đã đăng thì video được ẩn.
- **Mọi ô (Chủ nhật, thứ 3, thứ 5, thứ 6) là bài viết kèm ảnh:** Claude soạn mới từ lời David trong tuần qua (`~/Documents/2-personal/notebook-bot/data-store/`, sổ nhớ) đúng trụ của ngày; nếu chưa đủ dữ liệu đầu vào thì dùng bài nền từ kho.
- **Kho bài nền:** luôn có **8 bài đã soạn**, đủ 5 kiểu (hồ sơ mục 4); lấy ra bao nhiêu bài thì soạn bổ sung bấy nhiêu bài. Bài nền đã dùng được chuyển sang thư mục ngày đăng.
- **Ảnh:** theo hồ sơ mục 5 (ưu tiên ảnh của David, dùng ChatGPT trong trình duyệt tách biệt của AI khi không có ảnh nào).

**Lọc trùng với bài David tự đăng** (chạy đầu lịch thứ 6, và khi David nhắn "lọc lại"):
- Claude chỉ đọc trang https://www.facebook.com/davidsuckhoe108 trên Chrome mà David đã đăng nhập: cuộn, bấm "Xem thêm" để đọc trọn bài, đọc các bài trong 30 ngày gần nhất. Claude không thích, bình luận, chia sẻ, sửa, đăng; nếu chưa đăng nhập thì báo David, không đăng nhập thay.
- So sánh mỗi bài chưa đăng trong `post/` (và kho bài nền):
  - **Trùng hoàn toàn** (cùng video, hoặc cùng câu chuyện / cảnh mở bài): với bài video thì ghi `.posted` nội dung "David tự đăng <ngày>"; với bài viết thì không trả về kho cũ được, nên Claude bỏ thư mục ngày đó và lấy bài khác cùng trụ từ kho vào thay (kho được soạn bổ sung).
  - **Trùng ý** (cùng nỗi đau, khác cách kể): viết lại theo góc nhìn khác, hoặc dời lịch cách bài David đã đăng ít nhất 2 tuần.
  - **Không trùng:** giữ nguyên.
- Ghi kết quả vào `posts/duplicate-check.md` (lần lọc, bài David đã đăng: ngày · tóm tắt một dòng · trùng với bài nào · đã xử lý gì) và vào dòng `Lọc:` đầu `post.md` của bài liên quan; trang đăng bài hiển thị nhãn lọc. Bài David tự đăng được ghi vào Sổ lịch (nguồn "David tự đăng") và là dữ liệu đầu vào cho bài sau.
- Giới hạn: chỉ so sánh bằng chữ trong bài và nội dung chính của video, không so sánh từng khung hình.

## Sổ lịch
Trạng thái: nháp · đã gửi duyệt · duyệt · đã đăng · thay (ghi lý do).

| Ngày | Ô | Trụ | Bài | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| Chủ nhật 08/11 | video | 3 | "Đi bộ hằng ngày" bản đầy đủ | David tự đăng | đã đăng (phát hiện khi lọc 17/11) |
| thứ 3 17/11 | bài viết | 1 | 8 giờ tối, tin nhắn ở nhiều nơi → tập hợp về một bảng (bản David sửa của bài nền #1) | David tự đăng | đã đăng (phát hiện khi lọc 20/11) |
| thứ 4 18/11 | video | 1 | "Marketing là gì trên góc nhìn của David" (1:34) | David tự đăng | đã đăng (phát hiện khi lọc 20/11) |
| thứ 5 19/11 | bài viết | 1 | 10 giờ tối vẫn trả lời tin nhắn khách hàng → tập hợp về một bảng mỗi sáng | bài nền #1 | đã đăng (lọc 20/11: trùng hoàn toàn bài David tự đăng 17/11) |
| thứ 6 20/11 | bài viết | 2 | "Làm sao để đội nghe mình?" → ba tầng làm chủ | bài nền #7 | sẵn trên trang |
| Chủ nhật 22/11 | bài viết | 2 | Tháng đầu lên quản lý: làm thay cả đội | soạn mới | sẵn trên trang |
| thứ 3 24/11 | bài viết | 1 | Những việc nhỏ lặp lại chiếm mất một buổi mỗi tuần | bài nền #10 | sẵn trên trang |
| thứ 5 26/11 | bài viết | 4 | Bận cả tuần không rõ tiến triển tới đâu → báo cáo tuần tự tổng hợp | bài nền #9 (lọc 17/11: thay #2) | sẵn trên trang |
| thứ 6 27/11 | bài viết | 2 | "Sao em này làm mãi không được?" → mảnh ghép | bài nền #12 | sẵn trên trang |
| Chủ nhật 29/11 | bài viết | 3 | Ngồi lâu mới là chăm chỉ → làm theo đợt năng lượng | bài nền #6 | sẵn trên trang |
| thứ 3 01/12 | bài viết | 4 | Nói hay nhưng ngại lên hình → podcast chỉ có giọng thành video | bài nền #14 | sẵn trên trang |
| thứ 5 03/12 | bài viết | 1 | Phần mềm mua về không được sử dụng → kèm đào tạo tới khi đội dùng được | bài nền #5 | sẵn trên trang |
| thứ 6 04/12 | bài viết | 3 | Các tuần trôi qua không đọng lại gì → buổi nhìn lại cuối tuần | bài nền #13 | sẵn trên trang |
| Chủ nhật 06/12 | bài viết | 2 | Cả ngày trả lời câu hỏi của đội → trao quyền | bài nền #4 | sẵn trên trang |
| thứ 3 08/12 | bài viết | 1 | Hay quên việc đã hứa → trợ lý Telegram ghi và nhắc | bài nền #8 | sẵn trên trang |
| thứ 5 10/12 | bài viết | 4 | Thư mục video quay rồi mà chưa đăng → người làm nội dung chỉ quay và nói ý | bài nền #2 (lọc 17/11: dời từ 26/11) | sẵn trên trang |
| thứ 6 11/12 | bài viết | 2 | Giữ lại lời góp ý vì sợ mất lòng → nói thật một cách nhẹ nhàng | bài nền #15 | sẵn trên trang |
| Chủ nhật 13/12 | bài viết | 3 | Mất nhịp ba tuần → nghỉ, gặp người thật, việc nhỏ nhất | bài nền #16 | sẵn trên trang |
| thứ 3 15/12 | bài viết | 4 | "Hôm nay đăng gì?" → bài soạn sẵn, buổi tối chỉ chép và đăng | bài nền #11 | sẵn trên trang |
| thứ 5 17/12 | bài viết | 1 | Họp xong không ai rõ làm gì → bốn bước trước mọi việc | bài nền #3 | sẵn trên trang |
| thứ 6 18/12 | bài viết | 3 | Tìm hướng mới cả tháng không ra (Covid 2020) → đúng sai không bằng phù hợp | soạn mới (lời David, video "Bận cả ngày") | sẵn trên trang |
| Chủ nhật 20/12 | bài viết | 2 | Nhắc mãi một điều → chuyển cảm nhận cá nhân thành quy chuẩn | soạn mới (buổi 1:1 quán cà phê 18/11) | sẵn trên trang |

Video sẵn (`post/ready-video/`, không thuộc lịch): Bận cả ngày · Mục tiêu và sứ mệnh (clip 76 s) · Đi trainer clip A, B, C · vlog The View Vũng Tàu · May đo giải pháp AI (bản dài 15:24) · May đo clip D "Người nghe không nhớ bạn nói gì".

## Kho bài nền (8)
| # | Kiểu | Trụ | Bài |
|---|---|---|---|
| 17 | Vấn đề → cách giải | 1 | Khách hàng nhắc chuyện cũ mà mình lúng túng → sổ từng người tự ghi |
| 18 | Kết quả thực tế | 4 | Video dài không được sử dụng → công cụ tìm đoạn trọn ý thành clip ngắn |
| 19 | Vấn đề → cách giải | 1 | Nghĩ ra việc lúc đang lái xe → tin thoại thành chữ, vào đúng vị trí |
| 20 | Bài học dẫn dắt người khác | 2 | Người giỏi nhất đội lại khó dẫn dắt nhất → hiểu họ muốn gì |
| 21 | Câu hỏi cho người xem | 2 | Họp riêng chỉ hỏi tiến độ → dành một câu hỏi về con người |
| 22 | Cách mình làm việc | 3 | Quyết định lớn chốt trong một tối → chờ vài ngày |
| 23 | Kết quả thực tế | 4 | Đi tìm lại video của chính mình → mọi video trên một trang |
| 24 | Câu hỏi cho người xem | 1 | Nếu có người làm thay đúng một việc, bạn chọn việc gì? |

## Nhật ký
- 17/11/2026: David duyệt hệ thống (kho 8 bài nền, lịch thứ 6 07:30, duyệt cả tuần qua Telegram, nhắc 19:45, David tự bấm đăng, làm Facebook cá nhân trước) và giao Claude dùng ChatGPT trên Chrome tạo ảnh khi David không chuẩn bị nội dung.
- 17/11/2026: David: "tạo riêng 1 trang trên localhost:8765 đang có với đầy đủ mọi thứ trong 1 bài đăng để tôi lên copy nội dung và tự tải ảnh khi cần… chuẩn bị sẵn 1 số lượng đủ cho hàng tuần luôn" nên Claude làm trang `/post`, luôn có sẵn 2 tuần (David duyệt đề xuất 2 tuần); Telegram chỉ còn tin ngắn kèm link. Cùng ngày David không chọn phương án để Claude tự đăng Facebook.
- 17/11/2026: David: "cần chức năng tự lên trang facebook cá nhân của tôi để đọc và lọc lại các nội dung… nội dung nào trùng thì bỏ qua khỏi bài đăng chuẩn bị hoặc chỉnh lại" nên Claude thêm bước lọc trùng chỉ đọc, chạy mỗi thứ 6 và khi David nhắn "lọc lại" (David duyệt đề xuất).
- 17/11/2026: David: "đã đăng rồi thì không hiển thị trong /post nữa cho gọn. làm thêm cho đủ bài đăng cho 1 tháng" và "không tính các bài video nhé, tính hết bằng các bài đăng thôi, theo đúng lịch thì đăng 4 bài / tuần" nên trang ẩn bài đã đăng; 4 ô/tuần đều là bài viết kèm ảnh, luôn có sẵn 30 ngày; video chuyển sang mục Video sẵn.
