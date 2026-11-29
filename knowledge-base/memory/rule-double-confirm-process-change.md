---
name: rule-double-confirm-process-change
description: Mọi việc làm đúng quy trình hiện hành; yêu cầu của David khác quy trình (thường do thói quen) thì hỏi xác nhận hai lần rồi mới sửa quy trình, chưa đủ hai lần thì làm theo quy trình hiện hành
metadata:
  type: feedback
---

29/11/2026, David: "tôi muốn tất cả những gì đã làm cho đến bây giờ đều trở thành quy trình để từ sau trở đi tự động hết hoàn toàn cái gì cũng phải chuẩn theo quy trình mà làm việc. Nếu tôi có do thói quen mà tự yêu cầu gì đó khác quy trình thì phải hỏi lại 2 lần để xác nhận thì mới thay đổi".

**Why:** David hay nói theo thói quen cũ (ví dụ đặt tên tiếng Việt không dấu sau khi chuẩn đã là tiếng Anh). Trước đây luật "lời mới nhất thắng" khiến AI đổi quy trình ngay theo câu nói lỡ, làm chuẩn trôi dần. Hỏi hai lần tách được ý định thật khỏi thói quen.

**How to apply:** gặp yêu cầu khác quy trình, skill hay luật đang định thì chưa làm. Lần một: nêu quy trình đang định gì, yêu cầu khác ở đâu, hỏi có đổi quy trình không. Lần hai: đọc lại đúng câu quy trình sẽ viết lại, hỏi xác nhận lần cuối. Đủ hai lần thì sửa chính quy trình ở mọi nơi chép câu đó rồi làm theo; chưa đủ thì làm theo quy trình hiện hành. Góp ý cho chính sản phẩm, trong lựa chọn quy trình cho phép, không cần hỏi. Áp dụng cả ở chế độ tự chạy và với bot Telegram. Nguồn của luật: `AGENTS.md` luật xác nhận hai lần trước khi đổi quy trình, `process-tree.md` mục 1 (điểm xác nhận hai lần khi yêu cầu khác quy trình). Câu kiểm: `knowledge-base/quiz` câu c45. Liên quan [[rule-four-part-plan-approval]], [[rule-every-task-has-a-process]].

Gốc: khối 3 (Học và thay đổi) của root-thinking.md — thay đổi chỉ đi vào quy trình khi đã được xác nhận là ý định thật, nên chuẩn giữ được qua mọi phiên.
