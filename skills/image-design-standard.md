---
description: "Chuẩn thiết kế ảnh bằng AI (thiệp mời, poster, ảnh chủ đạo sự kiện, ảnh bìa): phân cấp một điểm nhấn, ba cấp chữ, màu 60-30-10, lớp như tệp thiết kế chuyên nghiệp, chi tiết thật, khung yêu cầu gửi ChatGPT."
---

# Chuẩn thiết kế ảnh bằng AI

Dùng cho mọi ảnh tạo theo quy trình tạo ảnh (mã C3) ở [bảng phân vai đội AI, mục "Tạo ảnh"](../automation/ai-team/README.md#tạo-ảnh). Thumbnail và ảnh bìa video có chuẩn riêng ở `skills/video-production/modules/15-publishing/packaging-standard.md`; nguyên lý phân cấp dưới đây vẫn áp dụng.

Nguồn: hình mẫu ở [bản đồ hình mẫu, mục 1.6 "Thiệp mời, ảnh chủ đạo sự kiện"](../knowledge-base/role-models/1-personal-image.md), nghiên cứu phân cấp thị giác của Nielsen Norman Group và hướng dẫn viết yêu cầu tạo ảnh chính thức của OpenAI (02/12/2026).

## 1. Vì sao cần chuẩn này

Viết một câu lệnh đơn giản thì AI cho ra ảnh "chỗ nào cũng sáng, chỗ nào cũng là điểm nhấn": mọi khung phát sáng, mọi biểu tượng mạ vàng, hình AI quen thuộc (robot, bộ não, máy tính có chữ AI). Ảnh như vậy na ná mọi ảnh AI khác. Nhà thiết kế chuyên nghiệp làm ngược lại: quyết định trước đâu là điểm nhấn, đâu là phần phụ, đâu là hoạ tiết lùi xuống, rồi mới vẽ.

## 2. Ba tầng của một ảnh

| Tầng | Vai trò | Cách làm |
|---|---|---|
| Điểm nhấn chính | thứ mắt thấy đầu tiên, trong 1 giây | chỉ một cụm (tiêu đề lớn kèm một hình chính); lớn nhất, tương phản cao nhất; không quá hai yếu tố lớn trên cả ảnh |
| Yếu tố phụ | thông tin người xem đọc khi đã dừng lại | chữ trắng ngà hoặc xám nhạt, cỡ vừa, không phát sáng, không khung riêng cho từng ý; nhóm bằng khoảng trống thay cho khung |
| Hoạ tiết nền | tạo chiều sâu và chất liệu, không ai cần đọc | tương phản thấp, mờ, đặt ở rìa, không chạm vào chữ |

Thử nheo mắt (làm mờ ảnh): vẫn phải thấy đúng thứ tự điểm nhấn chính, rồi yếu tố phụ. Nheo mắt mà mọi vùng sáng như nhau thì ảnh chưa đạt.

## 3. Luật cụ thể

1. **Ba cấp chữ**, không hơn: cấp 1 tiêu đề, cấp 2 câu phụ và ngày giờ, cấp 3 mọi thông tin còn lại.
2. **Màu 60-30-10:** khoảng 60% màu nền, khoảng 30% màu phụ (chữ, đường kẻ), khoảng 10% màu nhấn. Với tông đen vàng: vàng chỉ ở tiêu đề chính, một đường kẻ mảnh và vài con số quan trọng; không mạ vàng khung, biểu tượng, mọi đề mục.
3. **Khoảng trống là một yếu tố thiết kế:** quanh điểm nhấn chính để trống; lề an toàn khoảng 5% mỗi cạnh.
4. **Một hình chính có chi tiết thật:** ảnh chụp chân thực, nêu ống kính, ánh sáng, chất liệu (vải len của bộ vest, phản chiếu trên kính, hạt sáng của thành phố mờ hậu cảnh). Chi tiết thật nằm ở hình chính, không rải khắp ảnh.
5. **Tránh hình AI đại trà:** robot, tay robot, bộ não, mạch điện, máy tính có chữ AI phát sáng, khối hình trôi nổi.
6. **Thông tin nhiều thì nén, không nhồi:** giữ nguyên lời của khách hay của David, nhưng chuyển chi tiết sang dạng gọn (một dải mảnh, một cột chữ nhỏ); không thêm biểu tượng cho từng dòng.
7. **Giữ phong cách sự kiện:** cùng sự kiện thì cùng bảng màu, cùng hình chính với ảnh cũ (bước 1 của quy trình tạo ảnh); chỉ sửa phần phân cấp.

## 4. Lớp như tệp thiết kế chuyên nghiệp

Tệp chuyên nghiệp (PSD, Figma) chia nhóm lớp theo vai trò. Yêu cầu gửi AI mô tả đúng các lớp này theo thứ tự từ sau ra trước:

`background` (nền) → `light` (ánh sáng, mờ) → `hero` (hình chính) → `title` (chữ cấp 1) → `subtitle` (chữ cấp 2) → `details` (chữ cấp 3) → `call-to-action` (ô mã QR, số liên hệ) → `safe-margin` (lề an toàn, không hiện).

## 5. Khung yêu cầu gửi ChatGPT

Viết theo nhãn, mỗi nhãn một đoạn (cách OpenAI khuyên):

```text
MỤC ĐÍCH: {loại ảnh, nơi dùng, khung hình và tỉ lệ}.
PHONG CÁCH: giữ phong cách ảnh mẫu đính kèm ({mô tả bảng màu, hình chính}); sửa lỗi của ảnh mẫu: {lỗi cụ thể}.
PHÂN CẤP: điểm nhấn chính duy nhất là {…}. Yếu tố phụ: {…}, không phát sáng, không khung. Hoạ tiết nền: {…}, tương phản thấp, chỉ ở rìa.
BỐ CỤC THEO VÙNG: {vùng trái, vùng phải, dải dưới; tỉ lệ phần trăm; chỗ để trống}.
HÌNH CHÍNH: ảnh chụp chân thực, {chủ thể, ống kính, ánh sáng, chất liệu}.
MÀU: nền {màu} khoảng 60%, chữ {màu} khoảng 30%, nhấn {màu} khoảng 10% chỉ ở {vị trí}.
CHỮ (tiếng Việt có dấu, đúng từng chữ, không thêm chữ nào khác): cấp 1 "{…}"; cấp 2 "{…}"; cấp 3 "{…}".
CẤM: {robot, bộ não, mạch điện, biểu tượng mạ vàng, khung phát sáng, chữ thừa, logo giả, watermark}.
```

Sửa ảnh: mỗi lượt chỉ đổi một thứ, ghi rõ "chỉ đổi … giữ nguyên …". AI vẽ lại cả ảnh mỗi lượt, nên soát lại toàn bộ chữ sau mỗi lượt.

## 6. Nghiệm thu

- Thử nheo mắt thấy đúng một điểm nhấn chính.
- Đếm màu nhấn: chỉ ở các vị trí đã định.
- Đủ ba cấp chữ, không cấp thứ tư.
- Không có hình trong danh sách cấm.
- Mọi chữ tiếng Việt đúng từng dấu ở độ phóng to 100%.
- Ghi 2–3 dòng "so với hình mẫu" khi giao.
