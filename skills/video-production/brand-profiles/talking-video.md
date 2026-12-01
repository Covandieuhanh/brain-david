---
description: "Hồ sơ tham số loại một người nói trước camera: hình mẫu chính, nhịp, bố cục."
---

# Hồ sơ: Làm video (1 người nói trước camera)

**Hình mẫu chính:** video dài — Dr. Wynn Tran, Nguyễn Hữu Trí (nói thẳng vào máy quay, gần như không phủ chữ, uy tín bối cảnh, thumbnail mặt + 3 tầng chữ); video ngắn — Huỳnh Duy Khương, bác sĩ Tùng (thẻ tiêu đề 0–2 s, đếm ý, phụ đề nhịp chữ).
Báo cáo: `edit-video-by-style/references/learn-from-20-vietnamese-talking-head-videos.md`.

| Khoá | Ý nghĩa |
|---|---|
| `silence_cut.long_threshold_seconds` | > giá trị này là video dài |
| `silence_cut.short` | cắt khoảng lặng ít nhất `min_seconds`, chừa `keep_seconds` mỗi bên; `cut_filler_words` = cắt "ờ/ừm" đứng riêng |
| `silence_cut.long` | chỉ để liệt kê: video dài không cắt (shared-rules mục 2 "Nhịp"), `propose-cleanup.py` để mọi cut `apply: false` |
| `opening_title_card_seconds` | độ dài thẻ tiêu đề mở đầu khi David yêu cầu (khối 06) |
