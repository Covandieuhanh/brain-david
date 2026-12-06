---
description: "Ảnh bài hằng ngày cho trang Facebook giải pháp công nghệ của David: mỗi bài một nỗi đau ở phần ngọn của một ngành, khổ 1080x1350; kiểu chính là ảnh thật kèm câu hỏi nỗi đau trên dải cam, kiểu phụ là thẻ một câu trên khối nền trầm đặc với ảnh thật ở khối riêng (David xác nhận hai lần 06/12/2026); chữ đăng mở bằng câu hỏi nỗi đau, kể trường hợp thật, kết bằng câu hỏi."
---

# Ảnh thẻ bài hằng ngày cho trang Facebook

Định hướng trang: `knowledge-base/career-strategy.md`, đoạn về trang Facebook "Giải pháp công nghệ cho doanh nhân". Đăng bài: quy trình quản lý trang Facebook qua Graph API (mã E4, `skills/facebook-page/SKILL.md`). Khuôn ảnh và chữ đăng theo bộ nhận diện chung (`skills/brand-guide/README.md`) và tiêu chuẩn đóng gói (`skills/video-production/modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa", đoạn "Khuôn ảnh").

## Một bài gồm gì

Mỗi bài là một thư mục trong `~/Documents/1-career/facebook-page-management/daily-posts/week-<số tuần>/<số bài>-<tên ngắn>/` (ngoài repo):

| Tệp | Nội dung |
|---|---|
| `card.json` | `style` (`question` cho kiểu chính, `quote-card` cho kiểu phụ), `sentence` (câu trên ảnh), `photo_position` (ghi lại số đo đã dùng cho cờ `--photo-height`, `--photo-left`, `--photo-top` của lệnh dựng), `industry_label`, `series_number`, `catalog_post_numbers` (mục trong sổ chủ đề), `schedule` (giờ đăng, lệnh hẹn giờ `facebook-page.py schedule-due` đọc khoá này) |
| `post.md` | dòng đầu là câu hỏi nỗi đau → kể trường hợp thật bằng giọng người trong cuộc → kết bằng câu hỏi để chủ doanh nghiệp kể trường hợp của mình → 3 hashtag |
| `photo.png` hoặc `photo.jpg` | ảnh thật của bài: khung hình của chính David trong video, hoặc ảnh chụp thật cảnh làm việc tại Việt Nam |
| `image.png` | ảnh dựng bằng lệnh khuôn nhận diện theo mục "Làm ảnh" |
| `approved.txt` | chỉ tạo khi David duyệt; thiếu tệp này thì công cụ đăng chặn |

Sổ chủ đề `daily-posts/topic-catalog.json` (705 mục của 26 ngành, lấy từ tài liệu anh Cao Mạnh gửi, xếp ngành David giải quyết được trước) ghi trạng thái từng mục.

## Làm ảnh (khuôn ảnh bài, David xác nhận hai lần ngày 06/12/2026)

**Ảnh bài hằng ngày kiểu chính:** ảnh thật kèm câu hỏi nỗi đau tối đa khoảng 14 chữ, chữ đen than trên dải cam ở một phần ba dưới. Dấu nhận diện chữ nhỏ ở cạnh dưới, trên nền tối đặc.

**Ảnh bài hằng ngày kiểu phụ:** thẻ một câu trên khối nền màu trầm đặc, ảnh thật ở khối riêng với ranh giới cứng. Chỉ dùng khi câu đủ mạnh. Chữ cam, nếu có, nằm trên nền tối đặc.

**Luật tương phản cho mọi ảnh:** chữ cam chỉ trên nền tối đặc; trên khối cam chỉ chữ đen than; ảnh không có chuyển sắc, lớp phủ mờ dần hay làm mờ nền.

Ảnh thật là khung hình của chính David trong video, hoặc ảnh chụp thật cảnh làm việc tại Việt Nam. Ảnh thật của chính David không cần nhãn nội dung tạo bằng AI. Căn cứ: sáu trên sáu bài tiếng Việt nêu nỗi đau có kết quả cao đã đo dùng ảnh thật; tranh cảnh văn phòng đều có kết quả thấp (`knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ").

1. Chọn ảnh thật hợp nỗi đau của bài, đặt trong thư mục bài (khung video thì cắt bằng `ffmpeg -ss <giây> -i <video> -frames:v 1 <thư mục bài>/photo.png`).
2. Dựng ảnh bằng lệnh khuôn nhận diện:
   - Kiểu chính: `python3 -I automation/image-tools/identity-template/render-identity-image.py daily-post-question <thư mục bài>/photo.png "<câu hỏi nỗi đau>" <thư mục bài>/image.png`.
   - Kiểu phụ: `python3 -I automation/image-tools/identity-template/render-identity-image.py daily-post-quote-card <thư mục bài>/photo.png "<câu một ý, [chữ then chốt]>" <thư mục bài>/image.png`.
   - Chỉnh `--photo-height`, `--photo-left`, `--photo-top` tới khi mặt hoặc cảnh chính nằm trọn phía trên dải cam (kiểu chính) hoặc trong khối ảnh (kiểu phụ). Dấu nhận diện lấy từ tệp giá trị nhận diện chung (`skills/brand-guide/brand-tokens.json`).
3. Soát `image.png`: câu đọc riêng vẫn hiểu, không quá khoảng 14 chữ và tối đa ba dòng (dải cam cố định, dòng thứ tư đè dấu nhận diện; ảnh bài kiểu phụ tối đa bốn dòng, dòng thứ năm đè dấu nhận diện), dấu tiếng Việt không dính dòng trên, dải cam không che mặt.
4. Ghép ảnh của từng tuần thành `daily-posts/week-<số tuần>-contact-sheet.png` (mỗi bảng 21 bài, xếp theo ngày và khung giờ).

**Lịch đăng:** mỗi ngày ba bài ở ba khung giờ 07:30, 12:00 và 20:00, mỗi khung giờ một ngành khác nhau trong cùng ngày (David xác nhận hai lần ngày 05/12/2026). Bài được làm theo lô một tháng, khoảng 90 bài, và ghép thành bảng xem theo tuần, mỗi bảng 21 bài. David duyệt cả tháng trong một lần, rồi AI hẹn giờ đủ cả tháng. Mỗi bài ghi giờ đăng ở khoá `schedule` ("YYYY-MM-DD HH:MM") trong `card.json`; số bài trong tuần đánh theo thứ tự giờ đăng.

Lô 90 bài kiểu hai khung "Vấn đề" và "Có công nghệ" đã duyệt và hẹn giờ tới ngày 10/01/2027 giữ nguyên trên lịch; kiểu chính và kiểu phụ dùng cho các lô bài làm mới. Lệnh và khuôn của kiểu hai khung (`build-two-panel-post.py`, `two-panel-template.html`, `two-panel-prompt.md`) cùng `render-card.py` không còn dùng cho bài mới; chỉ giữ để sửa bài trong lô đã hẹn giờ.

## Viết bài

- Chọn trong mỗi ngành những mục có nỗi đau chủ doanh nghiệp nhận ra ngay, không đi theo thứ tự trong tài liệu.
- Kể trường hợp thật bằng giọng người trong cuộc; che thông tin nhận diện khách; nêu việc máy làm, không tên phần mềm.
- Không con số bịa, không báo giá, không hứa kết quả, không giọng bán hàng; giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`, mục "Bài giải pháp công nghệ").
- Tiêu chí khán giả: `knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ".
- Kiểm theo [tiêu chuẩn nội dung trên nền tảng của người khác](../../../skills/platform-policy-standard.md) mục 6 trước khi trình David duyệt lô bài: câu hỏi cuối bài mời chủ doanh nghiệp kể trường hợp của mình, không mời bình luận một chữ để nhận quà; lời mời nhận quà, nếu có, đi qua tin nhắn của trang; ảnh thật của David hoặc ảnh chụp thật không cần nhãn AI, ảnh có phần do AI vẽ giống ảnh chụp thật thì phải bật nhãn nội dung tạo bằng AI khi đăng.
