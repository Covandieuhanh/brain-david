---
description: "Khối 11 dựng ghép nhiều clip: hiểu clip, giữ / bỏ, bản đồ cảnh."
---

# Khối 11-montage: Ghép cảnh từ nhiều clip: hiểu clip, giữ/bỏ, bản đồ liên kết, khung vlog, cut-list.js

**Dùng trong:** ghép vlog nhiều cảnh khác nhau, highlight người nói (clip ngắn). **Không dùng** cho bản dài của người nói ghép từ nhiều file của cùng một buổi: Claude nối file rồi dựng theo mẫu 1 video (có đủ kho bố cục, bảng ghi chú, chương — `layout-design/selection-guide.md` bước 0).
**Bắt buộc trước kịch bản:** `diagnosis.py <dự án>` + `scene-plan.md` mục Chẩn đoán (render bị chặn nếu thiếu).
**Đầu vào:** nhiều clip
**Đầu ra:** cut-list.js / plan.json + montage-plan.md + links.jpg
**Tham số hồ sơ:** vlog-montage: *
**Sửa khối này thì chạy lại:** 04 (lift-frame.py), 05 (protect-overlay.py), 17

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/references/multi-segment-video.md (chi tiết)`
- `edit-video-by-style/scripts/{create-montage.sh,vlog-cut-list.py,speech-frame.py,link-table.py}`
- `edit-video-by-style/assets/montage-template/`
