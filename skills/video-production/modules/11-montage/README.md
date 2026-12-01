---
description: "Khối ghép cảnh (khối 11) dựng ghép nhiều clip: hiểu clip, giữ / bỏ, bản đồ cảnh."
---

# Khối 11-montage: Ghép cảnh từ nhiều clip: hiểu clip, giữ/bỏ, bản đồ liên kết, khung vlog, danh sách đoạn `.tsv`

**Dùng trong:** ghép vlog nhiều cảnh khác nhau, highlight người nói (clip ngắn). **Không dùng** cho bản dài của người nói ghép từ nhiều file của cùng một buổi: Claude nối file rồi dựng theo mẫu 1 video (có đủ kho bố cục, bảng ghi chú, chương — `layout-design/selection-guide.md` bước 0).
**Bắt buộc trước kịch bản:** `diagnosis.py <dự án>` + `scene-plan.md` mục Chẩn đoán (render bị chặn nếu thiếu).
**Đầu vào:** nhiều clip
**Đầu ra:** danh sách đoạn `segments.tsv` + montage-plan.md, rồi dự án dựng bằng khuôn duy nhất (`create-video.sh`, phiếu mã B6)
**Tham số hồ sơ:** vlog-montage: *
**Sửa khối này thì chạy lại:** 04 (lift-frame.py), 05 (protect-overlay.py), 17

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/references/multi-segment-video.md (chi tiết)`
- `edit-video-by-style/scripts/{create-video.sh,speech-frame.py}`
- khuôn ghép cũ chỉ để dựng lại dự án cũ: `edit-video-by-style/archive/`
