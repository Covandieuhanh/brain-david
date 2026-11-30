---
name: rule-standalone-wording
description: Lời văn tiếng Việt trong bộ não phải tự đủ nghĩa: từng câu, từng dòng, từng ô bảng đứng riêng vẫn hiểu; gọi đủ tên thay cho mã điểm duyệt, mã quy trình, số luật, số tầng, cụm rút gọn
metadata:
  type: feedback
---

29/11/2026, David: "trong nội dung tiếng việt của tôi vẫn có những chữ viết tắt như Đ4 à ? lời văn tôi cũng muốn chỉnh lại , cần lời văn quy chuẩn để không cần ngữ cảnh cũng hiểu được … dùng từ ngữ tiếng việc cũng phải chuẩn để nếu từng ý nhỏ trong đó đứng riêng thì cũng phải hiểu được vấn đề đang truyền tải, đó là những điều mà tiếng anh làm rất là tốt". David duyệt kế hoạch: "oke theo đề xuất" (mã máy đọc giữ trong ngoặc sau tên đầy đủ; phạm vi là luật, quy trình, skill, ghi nhớ đang dùng; viết lại cả hai gói bài giảng). <!-- keep-old-name -->

**Why:** mã và số thứ tự (điểm duyệt thứ tư, quy trình mã A11, luật số 5) chỉ hiểu được khi người đọc đã nhớ bảng tra; người mới, AI khác hay chính David đọc một dòng tách riêng thì không hiểu. Văn bản tiếng Anh chuẩn luôn gọi đủ tên đối tượng nên từng điều khoản đứng riêng vẫn rõ.

**How to apply:** viết theo quy trình viết lời văn tự đủ nghĩa (mã A13, `automation/wording/README.md`): gọi đủ tên, mã chỉ đứng trong ngoặc sau tên, câu luật có chủ ngữ rõ. Công cụ `automation/wording/standalone-wording.py` chặn khi đẩy GitHub. Nguồn của luật: luật ngôn ngữ chuẩn trong `AGENTS.md`. Câu kiểm: `knowledge-base/quiz` câu c46. Liên quan [[rule-write-full-words]], [[rule-double-confirm-process-change]].

01/12/2026, David nhắc lại khi AI viết trong lúc trao đổi "ghi rõ thêm thành một câu kiểm cụ thể": "tôi nhắn thế nào là việc của tôi, còn ai trả lời là phải đầy đủ rõ ràng không viết tắt ý hay từ ngữ trong bất kì trường hợp nào". Luật áp dụng cho mọi câu trả lời gửi David, kể cả tin báo tiến độ ngắn giữa chừng, không chỉ văn bản trong bộ não: không dùng cụm rút gọn tự đặt ("câu kiểm", "bước nền", "lớp phủ") mà nói đủ điều đang làm, ví dụ "ghi thành một câu luật để AI tự kiểm tra ảnh thử trước khi render". David viết tắt hay viết gọn trong tin nhắn là quyền của David; AI không bắt chước cách viết đó.

Gốc: khối 1 (Bóc tách) của root-thinking.md — gọi đủ tên là chỉ ra đúng thứ đang nói tới, nên mỗi ý tự đứng được.
