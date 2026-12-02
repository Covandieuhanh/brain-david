---
description: "Kho khối dựng video: mỗi khối một việc, viết một lần, 4 công thức chọn dùng; danh sách khối."
---

# Kho khối — mỗi khối một việc, viết một lần, 4 công thức chọn dùng

Khi sửa một cách làm, người sửa chỉ sửa đúng một khối (README và code của khối đó). Khi đổi con số thì sửa `../brand-profiles/`, không sửa khối.

| Khối | Việc | Dùng trong |
|---|---|---|
| [00-content-screening](00-content-screening/README.md) | **Bộ lọc nội dung và phân phối kênh** (làm trước tiên): chấm theo hồ sơ David, 7 kết luận, phiếu lọc (không chờ duyệt), sổ danh mục | mọi tài nguyên |
| [01-transcription](01-transcription/README.md) | Chép lời (Whisper) + hiểu video | cả 4 |
| [02-cleanup](02-cleanup/README.md) | Làm sạch: cắt thừa đầu/cuối, câu nói lại, khoảng lặng + tiếng đệm, sửa chiều hình | làm video, highlight (cắt lặng trong câu) |
| [03-captions](03-captions/README.md) | Phụ đề: dài = hộp tối đầy câu; ngắn = cụm 5–8 chữ cỡ bằng chữ thẻ, mỗi lúc một chỗ chữ | cả 4 |
| [04-framing](04-framing/README.md) | Khung hình: đổi khung (ngang↔dọc), nâng khung khi người nằm thấp | làm video, ghép vlog, highlight người nói (podcast: khung xuất riêng) |
| [05-avoid-covering-subject](05-avoid-covering-subject/README.md) | Tránh che người: lớp phủ không chạm mặt + đầu + vai + ngực; không có chỗ → vẽ vào chỗ trống thật (code hiện vẫn tự chuyển toàn màn hình — khối tránh che người (khối 05) mục Luật), dài theo nội dung | làm video, ghép vlog, highlight người nói |
| [06-opening](06-opening/README.md) | Mở đầu 0–3 s: câu chạm, thẻ tiêu đề gọn, trọn ý, đúng lời (highlight), đoạn ghép mở vlog, teaser podcast dài | cả 4 |
| [07-illustration-scenes](07-illustration-scenes/README.md) | Bố cục tự cân, motion graphic kể chuyện, điểm nhấn trên người, minh hoạ, sơ đồ, chuyển động; ảnh thật Việt Nam | cả 4 |
| [08-ending](08-ending/README.md) | Kết: màn chốt (callToAction), không thẻ cuối · màn kết YouTube 15–20 s · lịch phát | cả 4 |
| [09-audio](09-audio/README.md) | Âm thanh: nhạc kênh cố định, tiếng ký hiệu, ting, vút; cân giọng −20 LUFS, bản cuối −14 LUFS | cả 4 |
| [10-brand-identity](10-brand-identity/README.md) | Bộ nhận diện David + phong cách (màu, font, dấu kênh, mẫu tiêu đề); rút phong cách từ video mẫu | cả 4 |
| [11-montage](11-montage/README.md) | Ghép cảnh từ nhiều clip: hiểu clip, giữ/bỏ, bản đồ liên kết, khung vlog, cut-list.js | ghép vlog, highlight người nói |
| [12-podcast-stage](12-podcast-stage/README.md) | Sân khấu podcast: tên tập, ý đang bàn (TOPICS + PHẦN n), sóng âm theo người nói, nền lắng | podcast, highlight từ podcast |
| [13-select-highlights](13-select-highlights/README.md) | Chọn khoảnh khắc highlight: lập bản đồ toàn bộ video, tự chọn ý theo 4 câu hỏi, chọn câu, bố trí lời kêu gọi, cắt và kiểm lời | highlight |
| [14-thumbnail](14-thumbnail/README.md) | Thumbnail YouTube 1280×720 (video ngang đăng YouTube) và ảnh bìa dọc 1080×1920 (mọi video dọc): quay hình = giữ đúng người trong video (mặc định người thật từ khung gốc; AI chỉ vẽ lại người khi mặt rõ và gần chính diện), Claude ghép cảnh nền và chữ; podcast = bìa không mặt | làm video, ghép vlog, podcast |
| [15-publishing](15-publishing/README.md) | Phát hành: 3 tiêu đề, mô tả, thumbnail ngang hoặc ảnh bìa dọc, chương YouTube, teaser, bình luận ghim | cả 4 |
| [16-metrics-analysis](16-metrics-analysis/README.md) | Số liệu sau đăng (báo lỗi, không quyết định): ảnh chụp số liệu 7 ngày → metrics.md | cả 4 |
| [17-quality-control](17-quality-control/README.md) | Dựng và kiểm tra: chụp thử từng cảnh, render, ghép bản cuối, rà soát khung / âm lượng / tiếng rè | cả 4 |
| [19-posting](19-posting/README.md) | Tạm ngưng: Claude không đăng, David tự đăng (gói đăng ở khối 15); giữ cách đăng, hẹn giờ để tham khảo | multichannel-distribution |
| [20-inbox-and-metrics](20-inbox-and-metrics/README.md) | Tổng hợp bình luận và tin nhắn (đếm "gỡ"), số liệu 24 giờ / 7 ngày — chỉ đọc | multichannel-distribution |

Đọc kèm: `../guidelines.md` (7 điểm chung), `../shared-rules.md` (luật nền), `../brand-profiles/` (tham số), `brand_profile.py` (đọc tham số).

Thành phần hình dùng chung: `../asset-library/` (một bản). Kiểm sau khi sửa: `python3 -I ../standard-samples/check-sample.py`.
