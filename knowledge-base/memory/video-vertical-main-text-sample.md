---
name: video-vertical-main-text-sample
description: Mẫu podcast đồ hoạ dọc David chốt — chữ chính thay phụ đề, nhạc thấp hơn giọng ~23 dB nhưng vẫn nghe được, không ép người xem hành động, kết thúc ở câu then chốt, không có màn hình cuối; 3 clip "Đi trainer" là mẫu (2026-11-06, sửa 10/11)
metadata:
  type: feedback
---

Podcast đồ hoạ dọc trích từ video dài dùng mẫu của bản `clip1-nhac-22dB`: cả câu đang nói hiện bằng cỡ chữ lớn làm đồ hoạ, không có dải phụ đề; nhạc
thấp hơn giọng khoảng 23 dB ([[video-music-by-track]]); không ghép câu kêu gọi hành động, kết thúc ở câu then chốt. Không có màn hình cuối, không có thanh
thời gian ([[video-shared-identity]], video dọc ngắn). Câu hỏi "Vấn đề" / "Kết quả" và lời dẫn về bản đầy đủ được đặt ở mô tả và bình luận ghim.

**Mẫu David duyệt 06/11/2026:** cả 3 clip "Đi trainer" (`videos/dji-16-0511/2026-11-05-becoming-a-trainer/3-highlights/clip-A|B|C`, Drive
Drive `videos/dji-16-0511/2026-11-05-becoming-a-trainer/ready-to-post/highlight/clip-a|b|c.mp4`). Các video dọc dựng sau này phải giống 3 clip này (trừ màn hình cuối đã bị bỏ).

**Why:** David thấy phụ đề chồng lên đồ hoạ gây rối trên màn hình dọc; nhạc phải nghe được để dẫn dắt cảm xúc nhưng không che lời nói (ở mức 30 dB thì nhạc mất
hẳn, ở mức gần giọng thì nhạc che từ); câu kêu gọi hành động ghép vào thì tạo cảm giác ép buộc, làm mất tính trọn vẹn. Bản 06/11 có màn hình cuối 3 giây "Bản đầy đủ trên kênh
Trainer David Trần" (không có logo nền tảng, vì nút trên Reels/TikTok không bấm được và video có thể bị hạn chế phân phối); ngày 10/11/2026 màn hình cuối bị bỏ hẳn để
video tự phát lặp lại.

**How to apply:** cách làm nằm ở `skills/video-production/cut-highlights/SKILL.md` mục "Kịch bản highlight podcast (7B)", mức nhạc nằm ở `skills/video-production/brand-profiles/highlights.json`.
Quy tắc chỉ áp dụng cho video dọc đồ hoạ; video ngang và video có người nói giữ nguyên cách làm. Mẫu được lưu trong `skills/video-production/standard-samples/samples.json`; `check-sample.py` báo lỗi nếu
mẫu bị đổi. Liên quan [[video-short-clip-standalone]], [[video-skill-architecture]].

Gốc: khối 2 (Hành động) của root-thinking.md — ba clip David đã duyệt là mẫu chuẩn để đo kết quả, nên video dọc sau phải so với mẫu đó.
