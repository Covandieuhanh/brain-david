---
description: "Lưu trữ khuôn ghép cũ: chỉ dùng để sửa dự án cũ tạo bằng khuôn ghép; video mới dùng khuôn dựng duy nhất."
---

# Lưu trữ khuôn ghép cũ

Mọi video mới đi qua một quy trình dựng và một khuôn dựng duy nhất (`../assets/remotion-template`, lệnh `../scripts/create-video.sh`, phiếu quy trình dựng video tự quay (mã B6)); luật ở `../../shared-rules.md` mục 8.

Thư mục này chỉ giữ khuôn ghép cũ để dựng lại dự án cũ đã tạo bằng nó (dự án có `motion/src/cut-list.js`), khi David nói "sửa" video đó (phiếu quy trình ghép nhiều video (mã MONTAGE)):

| Tệp | Việc cũ |
|---|---|
| `montage-template/` | khuôn ghép cũ (cut-list.js, show.jsx, export-show.mjs) |
| `create-montage.sh` | tạo dự án ghép cũ |
| `vlog-cut-list.py` | viết cut-list.js cho vlog từ plan.json |
| `highlight-cut-list.py` | viết cut-list.js cho clip nổi bật người nói |
| `link-table.py` | bảng liên kết người nói và khung trích dẫn |

Không dùng các tệp này cho dự án mới; không thêm hiệu ứng mới vào đây.
