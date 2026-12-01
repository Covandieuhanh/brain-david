---
description: "Bộ mẫu chuẩn video: dựng lại 5 dự án mẫu bằng check-sample.py để kiểm tra sau mỗi lần sửa skill."
---

# Bộ mẫu chuẩn (kiểm tra sau mỗi lần sửa)

Lệnh `python3 -I check-sample.py` dựng lại 5 dự án mẫu (`samples.json`: 3 clip podcast đồ hoạ dọc `podcast-vertical-clip-1/2/3` và 2 video dài `podcast-long-trainer`, `podcast-long-goals`, David chốt làm bản chuẩn 2026-11-06) bằng khung dựng, thư viện hình và hồ sơ HIỆN TẠI, chụp khung hình cố định ra `<tên>/new.jpg`, rồi so với `<tên>/standard.jpg`.
- `✓ giữ nguyên` nghĩa là lần sửa không làm hỏng chỗ khác. `⚠ hình đổi` thì người làm mở 2 ảnh để so: nếu đúng ý thay đổi thì chạy `python3 -I check-sample.py <tên> --approve`.
- Công cụ chỉ đọc dự án gốc (dữ liệu lời, kịch bản, mốc) và làm trong thư mục tạm. Muốn thêm mẫu thì thêm một mục vào `samples.json`.
- **Chỉ chạy ở Mac chính**: cần các dự án gốc trong `~/Movies/videos` của Mac (gom theo video gốc; tải về từ Drive `videos/` cùng đường dẫn khi cần; danh sách ở `samples.json`). Thiết bị khác (Windows qua WSL, Mac phụ) kiểm tra bằng `automation/other-devices/check-device.sh`; nếu sửa skill trên thiết bị khác thì báo David chạy `check-sample.py` ở Mac chính trước khi dùng tiếp.


Mẫu ảnh bìa podcast không có mặt người, David duyệt 2026-11-06: `thumbnail-podcast/standard.jpg`. `check-sample.py` chưa kiểm tra ảnh bìa; khi sửa mẫu ảnh bìa, người làm dựng lại bằng lệnh ở khối thumbnail (khối 14) và so với file này.

Từ 2026-11-06 không còn mẫu đang chạy cho loại làm video có người nói, ghép vlog và highlight có người nói: dự án gốc đã dọn theo yêu cầu của David. Ảnh `standard.jpg` cũ của các loại đó vẫn giữ để tham khảo. Khi có video mới loại đó được duyệt, người làm thêm lại vào `samples.json`.