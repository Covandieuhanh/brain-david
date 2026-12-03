---
description: "Khuôn ảnh bìa trang Facebook theo ngành (khuôn họ trang của David Cường): cùng khung, phông, màu đồng với ảnh bìa trang chính, chỉ đổi tên ngành, cảnh nền ChatGPT vẽ và màu nhãn ngành; dòng \"do David Cường tổ chức\" nối trang ngành về trang chính."
---

# Ảnh bìa trang theo ngành

Luật của họ trang và cách mở trang theo nấc: [hướng dẫn nhận diện thương hiệu](../../../skills/brand-guide/README.md) mục 6 "Khuôn họ trang và cách mở trang theo ngành". Danh sách ngành, nhãn và màu nhãn: khoá `industry_pages` trong [brand-tokens.json](../../../skills/brand-guide/brand-tokens.json); thêm ngành mới thì thêm một khoá ở đó.

## Cách dựng (quy trình tạo ảnh hai lớp)

1. Nhờ ChatGPT vẽ nền theo khung yêu cầu ở `skills/image-design-standard.md` mục 5 "Khung yêu cầu gửi ChatGPT": khung ngang 3:2, cảnh đặc trưng của ngành (quầy lễ tân spa, quầy pha cà phê, bàn làm việc văn phòng, mô hình nhà) nằm trong 45% bên trái và dải giữa theo chiều dọc, 55% bên phải tối trơn gần đen, đồng hồng chỉ ở ánh đèn, không chữ, không người, không mạng nút phát sáng.
2. Lưu ảnh bằng `automation/image-tools/save-browser-image.py`, đổi sang PNG: `sips -s format png chatgpt-background-1.jpg --out background.png`.
3. Chạy `python3 automation/image-tools/industry-page/build-industry-cover.py <thư mục dự án> <mã ngành> [tên ngắn]`. Tiêu đề có ba dòng "Giải pháp / công nghệ cho / <tên ngắn>"; nhãn ngành đầy đủ nằm ở dòng nhỏ phía trên, nên tên ngắn chỉ cần một hai chữ ("spa", "quán cà phê").
4. Soát `preview-desktop.png` và `preview-mobile.png`: mép phải của chữ không quá 1360, chữ không chạm vòng ảnh đại diện.

Mẫu đã dựng: ngành spa và sức khoẻ ở `~/Documents/1-career/brand-identity/industry-cover-spa-sample/` (ngoài repo).
