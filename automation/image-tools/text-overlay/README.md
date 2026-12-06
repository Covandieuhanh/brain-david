---
description: "Mẫu ghép chữ, logo và mã QR bằng font thật lên ảnh nền ChatGPT vẽ (quy trình tạo ảnh hai lớp): overlay.html và render-overlay.sh xuất ảnh bằng Chrome chạy ẩn."
---

# Mẫu ghép chữ lên ảnh nền (quy trình tạo ảnh hai lớp)

Dùng cho ảnh có chữ (thiệp mời, poster, banner, backdrop, ảnh bài đăng có chữ; trừ ảnh bài hằng ngày của trang Facebook, làm theo `automation/image-tools/daily-post-card/README.md`) theo [bảng phân vai đội AI, mục "Tạo ảnh"](../../ai-team/README.md#tạo-ảnh): ChatGPT vẽ ảnh nền và hình chính không có chữ; Claude ghép chữ, logo và mã QR bằng font thật có hỗ trợ tiếng Việt.

1. Chép `overlay.html` vào thư mục dự án; đặt ảnh nền do ChatGPT vẽ là `background.png`. Thumbnail và ảnh bìa video: `background.png` là khung gốc của chính video, hoặc cảnh nền AI vẽ đã ghép người thật tách nền từ khung gốc (giữ đúng người trong video; tiêu chuẩn đóng gói `skills/video-production/modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video").
2. Sửa chữ trong `overlay.html` theo bố cục đã định (ba cấp chữ, nội dung đủ theo bản đã chốt); đổi màu ở phần `:root`; dời vùng chữ cho khớp vùng trống của ảnh nền.
3. Mã QR: ghi nội dung vào `qr-content.txt` (tệp này và ảnh xuất ra phải bị `.gitignore` chặn nếu có số điện thoại).
4. Xuất: `bash automation/image-tools/text-overlay/render-overlay.sh <thư mục dự án> [chiều rộng] [chiều cao]`.
5. Soát `text-only.png` (chỉ chữ) và ảnh nét gấp đôi ở độ phóng to 100%; quét thử mã QR.
6. Ảnh có khối lặp lại (thẻ, ô, cột): đo bằng `python3 automation/image-tools/text-overlay/measure-repeated-cells.py <overlay.html> "<bộ chọn của khối>" [rộng] [cao]`; phải báo ĐẠT (cùng rộng, cùng cao, thẳng hàng, chữ căn giữa).

Kiểu chữ mặc định: Playfair Display cho tiêu đề (chữ có chân), Be Vietnam Pro cho chi tiết (chữ không chân); cả hai có đủ dấu tiếng Việt và tải từ Google Fonts nên máy cần mạng khi xuất. Chuẩn thẩm mỹ: [chuẩn thiết kế ảnh bằng AI](../../../skills/image-design-standard.md).
