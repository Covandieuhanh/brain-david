---
name: video-effect-library-single-channel
description: "Kho hiệu ứng học nhiều nhưng mỗi video chỉ dùng hiệu ứng của 1–2 kênh vì luật giữ thẩm mỹ riêng từng mẫu; đã giải bằng một bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh cho cả kho, xoá bộ nhận diện và hiệu ứng thừa (David duyệt 30/11/2026)"
metadata:
  type: project
---

**Vấn đề David phát hiện:** kho đã học rất nhiều hiệu ứng và motion graphics, nhưng khi dựng, AI chỉ chọn 1–2 kênh và làm hoàn toàn theo nhận diện của kênh đó, không phối linh hoạt giữa các kho. Bằng chứng: đoạn nổi bật clip-A (dự án quán cà phê) có 7 cảnh chỉ 2 kiểu; video demo livestream có 5 cảnh, 3 kiểu, phần lớn từ MagentX.

**Nguyên nhân gốc:** luật cũ bắt mỗi hiệu ứng giữ màu, font, nét của kênh gốc, nên ghép hiệu ứng nhiều kênh trong một video thì vỡ thẩm mỹ; thêm vào đó nhiều hiệu ứng bị chặn vì "chưa đo màu" của mẫu. Hai yêu cầu "giữ đúng thẩm mỹ từng mẫu" và "phối nhiều mẫu trong một video" loại trừ nhau.

**Đã giải:** David duyệt (xác nhận hai lần): mọi hiệu ứng trong kho dùng chung một bộ nhận diện lấy từ hình mẫu Sang Huỳnh (màu, font, nét, bo góc, bóng, nền); học từ hình mẫu khác chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp, viết lại một lần trong kho, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng; khi dựng chỉ chọn trong kho đã duyệt. Lời David: "quy chuẩn phối lại hết theo bộ nhận diện của sang huỳnh, rồi xoá những bộ nhận diện, thẩm mỹ, hiệu ứng, motion thừa đi".

**How to apply:**
- Luật ở `skills/video-production/asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"; mã ở `asset-library/design-tokens.js` (chỉ còn ba biến thể `kenh`, `sang-huynh-sang`, `sang-huynh-the`).
- `check-effects-have-models.py` chỉ chặn hiệu ứng tự chế không có mẫu (`layout-design/archived-effects.json`) và `giao_dien` ngoài ba biến thể; `diagram`, `illus`, `card`, `bocuc right-or-wrong` dùng được vì bố cục có hình mẫu, thẩm mỹ theo bộ chung.
- Phối nhiều hiệu ứng trong một video giờ là bình thường, miễn hợp nội dung ([[video-self-select-by-content]]). Liên quan [[video-aesthetics-keep-identity-only]], [[rule-double-confirm-process-change]].

Gốc: khối 1 (Bóc tách) của root-thinking.md — tìm đúng nguyên nhân gốc (thẩm mỹ gắn theo từng mẫu) rồi mới đổi quy trình.
