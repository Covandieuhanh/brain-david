---
description: "Bộ định tuyến loại video: bước lọc, nhận diện loại (nói trước camera, vlog, podcast, highlight) và chọn skill tương ứng."
---

# Nhận diện loại video (bộ định tuyến — một chỗ duy nhất)

**Bước 0: BỘ LỌC NỘI DUNG** — `modules/00-content-screening`. David chỉ đưa tài nguyên, không kèm yêu cầu: Claude chép lời rồi chấm theo hồ sơ `knowledge-base/david.md`, lập phiếu lọc (kết luận, kênh, dạng, độ dài), ghi phiếu lọc vào báo cáo rồi dựng luôn (`multichannel-distribution` bước 0, không chờ duyệt), rồi dựng liên tục theo loại dưới đây.
Khi kết luận là ⛔ / 👤 / 🗂, Claude không dựng video (để tiết kiệm thời gian; lãng phí thời gian là điều David tránh nhất).

| Đầu vào David đưa | Loại | Công thức (skill) | Hồ sơ |
|---|---|---|---|
| 1 video có người nói trước camera | **Làm video** | `edit-video-by-style` (chế độ 1 video) | `brand-profiles/talking-video` |
| ít nhất 2 clip, hoặc 1 clip sự kiện / đi lại (không phải nói trước camera) | **Ghép vlog** | `edit-video-by-style` (chế độ ghép — `references/multi-segment-video.md`) | `brand-profiles/vlog-montage` |
| File tiếng, hoặc video podcast David không muốn dùng hình | **Podcast** | `edit-podcast` | `brand-profiles/podcast` |
| 1 video dài / thư mục dự án cũ + "cắt highlight / clip ngắn / Reels" | **Highlight** | `cut-highlights` | `brand-profiles/highlights` |

Điểm Claude tự chọn theo mặc định, ghi trong báo cáo: video dài hơn 3 phút thì có đăng YouTube hay không (bật màn kết, chương, teaser, thumbnail nếu khung ngang; video dọc luôn có ảnh bìa dọc) · podcast thì dùng tên chương trình / ảnh người nói · highlight thì dùng tên tập gốc nếu không có.
Khi không rõ loại (ví dụ: 1 clip vừa nói vừa đi), Claude chọn theo nội dung người xem thấy nhiều nhất: người nói vào camera thì chọn Làm video; cảnh đi lại thì chọn Ghép vlog.
