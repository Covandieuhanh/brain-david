---
name: rule-telegram-autorun-sessions
description: "Phiên việc giao qua Telegram: việc đã có quy trình thì Claude tự làm tới kết quả và ghi sổ (chưa có quy trình thì trình bốn phần chờ duyệt, 26/11); chỉ hỏi khi đăng hoặc gửi ra ngoài, tốn tiền, đẩy ghi đè GitHub, xoá ổ đĩa; mọi phiên bật Remote Control, xong thì hỏi có đóng phiên không (12/11, 14/11/2026)"
metadata:
  type: feedback
---

Với phiên việc giao qua Telegram: việc đã có quy trình thì Claude tự làm trọn rồi báo kết quả; việc chưa có quy trình thì trình đủ bốn phần trước, gửi qua `report.sh "#N ❓ Chờ anh duyệt bốn phần: …"` ([[rule-four-part-plan-approval]], sửa 26/11/2026).
Luật báo cáo kết quả hoặc vấn đề (David xác nhận hai lần 04/12/2026: "sức mạnh tự do của claude", "không bao giờ có yếu tố cố định nào cả", "phải có kết quả hoặc vấn đề"): thư ký dùng trọn khả năng của Claude, trò chuyện và phản biện như đối tác; báo cáo theo khung Kết quả hoặc Vấn đề; ngắn gọn là cách truyền tải, không giới hạn cố định số dòng; tổng hợp tin nhắn không kể lại tin David đã đọc. Luật đầy đủ: `automation/notebook-bot/README.md` mục "Luật báo cáo kết quả hoặc vấn đề".
Khi làm (việc đã có quy trình, hoặc sau khi duyệt), Claude tự làm tới kết quả: xoá file, cài hoặc gỡ phần mềm, sửa cấu hình thiết bị hoặc Claude, sudo, thao tác GitHub thông thường thì **tự chạy, ghi sổ** `~/Documents/2-personal/notebook-bot/.status/self-approve.log`, và kể lại trong tin báo cáo cuối. Claude chỉ hỏi David khi: đăng hoặc gửi ra ngoài, bấm hoặc điền trên web (luật không tự động vào mạng xã hội và quyền riêng tư), tốn tiền, đẩy ghi đè GitHub / xoá repo (luật một GitHub công khai giữ toàn bộ bộ não), xoá ổ đĩa.

Mọi phiên tự bật Remote Control (`remoteControlAtStartup`, `install-hooks.py`) để David theo dõi trên app. Khi việc xong hoàn chỉnh, Claude hỏi "Đóng phiên nhé?"; David đồng ý thì Claude đóng phiên.

**How to apply:** với loại việc mới phải hỏi mà David thường đồng ý, Claude chuyển mẫu đó sang mức tự chạy. Liên quan [[rule-suggestions-for-david-to-choose]],
[[rule-skills-self-improve]].

Nguồn của luật: `automation/notebook-bot/approval-gate.py` (mẫu có `!` nghĩa là phải hỏi) và README notebook-bot; đóng phiên ở `skills/working-standards.md` mục 5 "Luôn đi tới mục tiêu, giữ phiên gọn", `assign-task.sh`, `bot-rules.md`. Ghi nhớ này giữ ngày, lời David, lý do.

## Sổ
- 11/11/2026: mọi việc có rủi ro đều phải hỏi.
- 12/11/2026 David vừa đồng ý 3 yêu cầu xin phép GA36, V52X, FNDA: "tôi thấy mấy yêu cầu này cần phải tự động vì đa phần tôi đều đồng ý với các đề xuất rồi, nên không cần phải hỏi như thế này cho các trường hợp tương tự sau nữa nhé. tôi chỉ quan tâm kết quả thôi", nên bản 11/11 bị bỏ.
- 14/11/2026 (việc #14): "từ giờ có mở phiên hãy mở công khai để trên app cũng thấy nhé, tôi còn tiện theo dõi. Và cập nhật thêm là các phiên cứ xong hoàn chỉnh rồi, hỏi xác nhận tôi nếu xong rồi thì có thể đóng phiên cho đỡ nhiều. vì cái gì cũng lưu vào file ở máy rồi nên không lo", nên mọi phiên bật Remote Control và Claude hỏi trước khi đóng phiên.
- 14/11/2026 (việc #22): phiên việc phải trình bốn phần trước khi tự chạy ([[rule-four-part-plan-approval]]).
- 20/11/2026: "tôi cảm giác là hiện tại đang bị gộp quá nhiều tính năng trên 1 con bot telegram… mỗi bot telegram làm một việc để dễ quản lý và tương tác hơn", nên David duyệt tách hai bot theo cách dùng: Sổ nhớ (đời sống) và Điều hành (phiên Claude, duyệt bằng nút, báo cáo, cảnh báo thiết bị; chạy bằng script, không tốn token). Không chia theo ba hướng nghề: bot là điểm tương tác, không phải kho nội dung. Nguồn duy nhất của luật: `automation/operations-bot/README.md`.

Gốc: khối 2 (Hành động) của root-thinking.md — duyệt kế hoạch một lần rồi tự thực thi tới kết quả, chỉ dừng ở các việc ra ngoài, tốn tiền hoặc khó đảo ngược.
