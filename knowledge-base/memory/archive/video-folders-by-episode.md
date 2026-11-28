---
name: video-folders-by-episode
description: "~/Movies của David xếp theo tập (gốc → bản dài → highlight chung một thư mục), skill dựng video đã sửa theo"
metadata:
  node_type: memory
  type: project
  originSessionId: f5d8cbca-e68e-4851-9ff5-2b8071eab6ce
  modified: 2026-11-07T03:11:43.928Z
---

> Đã gộp vào `video-transfer-via-drive` ở tự học tuần 15/11/2026. Bản dưới là lịch sử.

Ngày 07/11/2026 David chốt: video và tài liệu cùng nội dung phải nằm gần nhau. ~/Movies xếp theo tập:
`episode-<tên>/1-source`, `2-full-version`, `3-highlights/` (kế hoạch cắt) + `3-highlights/clip-<id>/`, `9-luu-cu`; vlog ở `~/Movies/vlog/<tên>/`; video tự quay cũ ở `self-filmed-video/`.
Sổ chuyển file: `~/Movies/_content-catalog/so-chuyen-file-2026-11-07.tsv`.

**Why:** trước đó gốc, bản dài, clip highlight của cùng một tập nằm ở 4–5 thư mục, David không tìm được.
**How to apply:** khi dựng, bản dài và highlight của một tập dùng CÙNG một `<tên>`; các script new_*.sh lấy chỗ lưu từ `skills/video-production/edit-video-by-style/scripts/storage-location.sh`. Còn `~/Movies/vlog/_cho-xac-nhan/` chờ David nói từng file thuộc vlog nào.
