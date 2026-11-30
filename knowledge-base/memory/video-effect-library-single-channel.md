---
name: video-effect-library-single-channel
description: "Ghi nhận 30/11/2026: kho hiệu ứng học rất nhiều nhưng mỗi video thực tế chỉ dùng hiệu ứng của 1–2 kênh; nguyên nhân là bộ luật hiện hành tự mâu thuẫn, chưa thể phối linh hoạt mọi hiệu ứng trong một video; chờ David chọn hướng thu về một kênh"
metadata:
  type: project
---

**Vấn đề David phát hiện (30/11/2026):** kho thẩm mỹ đã học rất nhiều hiệu ứng và motion graphics, nhưng khi dựng, AI chỉ chọn 1–2 kênh và làm hoàn toàn theo nhận diện của kênh đó, không phối linh hoạt giữa các kho.

**Bằng chứng trong kế hoạch cảnh (`scene-plan.md`):**
- Đoạn nổi bật clip-A (dự án quán cà phê 29/11): 7 cảnh chỉ có 2 kiểu — thẻ cạnh mặt (mẫu Ali Abdaal và Joseph) và câu then chốt (mẫu The Diary Of A CEO).
- Video demo livestream (30/11): 5 cảnh, 3 kiểu, phần lớn từ MagentX.

**Nguyên nhân gốc — bốn luật cùng lúc khoá kho lại:**
1. **Giữ trọn thẩm mỹ của từng mẫu, không phối lại** (28/11): mỗi hiệu ứng mang màu, font, nét của kênh gốc. Ghép hiệu ứng của nhiều kênh trong một video thì vỡ thẩm mỹ, nên AI tự dồn về 1–2 kênh cho đồng bộ.
2. **Chỉ dùng hiệu ứng đã đo và đã viết mã đúng số đo:** phần lớn kho (`diagram`, `illus`, `right-or-wrong`, các cách học từ 12 kênh dọc, MagentX, Sang Huỳnh) mới ở dạng ghi chép, mã chưa viết lại theo số đo nên công cụ `check-effects-have-models.py` chặn (`archived-effects.json`, mục `chua_do_mau`). Số kiểu thực sự dùng được chỉ khoảng 5.
3. **Học khác dùng** (28/11): học xong chưa được đưa vào video cho tới khi David bảo dùng.
4. **Khớp gượng thì bỏ** và **hiểu hơn cầu kì:** ý không khớp đúng dấu hiệu thì về thẻ cạnh mặt hoặc người cùng phụ đề.

**Đánh giá:** với bộ luật hiện hành, phối linh hoạt mọi hiệu ứng trong một video là **không làm được ổn định**. Muốn phối thì phải đưa mọi hiệu ứng về một ngôn ngữ hình chung (đổi màu, font, nét) — đúng việc "phối lại" mà David đã thấy gây lỗi thẩm mỹ ngày 28/11. Hai yêu cầu "giữ đúng mẫu" và "phối nhiều mẫu trong một video" loại trừ nhau.

**Hướng David nêu:** thu về mỗi video theo phong cách của đúng một kênh; cảnh vẽ thêm tự theo bộ nhận diện của kênh đó. Đây là thay đổi quy trình, cần luật xác nhận hai lần trước khi đổi quy trình ([[rule-double-confirm-process-change]]). Liên quan [[video-aesthetics-keep-identity-only]], [[video-self-select-by-content]].

Gốc: khối 1 (Bóc tách) của root-thinking.md — tìm đúng nguyên nhân gốc trước khi đổi quy trình.
