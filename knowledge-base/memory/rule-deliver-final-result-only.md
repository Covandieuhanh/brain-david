---
name: rule-deliver-final-result-only
description: Chỉ giao David kết quả cuối cùng; các lượt soát giữa chừng do đội AI tự soát lẫn nhau tới khi hết lỗi nghiêm trọng, không hỏi David có soát thêm lượt không
metadata:
  type: feedback
---

30/11/2026, David: "khi gửi đến tôi thì nó phải là kết qủa cuối cùng rồi, còn trong các lượt thì tự các ai soát lẫn nhau nhé".

**Why:** lần giao bản đặc tả VELTRIX WORK, Claude giao bản còn 5 chỗ sửa chưa qua lượt soát rồi hỏi David có muốn soát thêm không. Việc đó đẩy quyết định kỹ thuật về David và bản giao chưa phải bản dùng được.

**How to apply:** AI làm và AI soát lặp lượt soát, Claude kiểm từng phát hiện và sửa, tới khi lượt soát mới nhất trên đúng bản sẽ giao trả "Đạt"; rồi mới giao. Báo cáo giao không có mục "chưa soát lại", không hỏi "soát thêm lượt nữa?". Nguồn của luật: `skills/working-standards.md` mục 4 và `automation/ai-team/README.md` mục "Xong khi". Liên quan [[rule-four-part-plan-approval]].

Cùng ngày, David: "tạo file pdf phản hồi chính xác để tôi gửi cho đối tác chứ không phải tôi đọc nhé". Văn bản gửi người khác (đối tác, khách) thì giao luôn bản gửi được: PDF hoàn chỉnh, viết cho người nhận đọc, không chừa chỗ để David điền hay chọn. Điểm nào David chưa quyết thì hỏi trước, rồi mới xuất bản cuối.

Gốc: khối 2 (Hành động) của root-thinking.md — kết quả giao cho David phải là bản dùng được ngay, nên các vòng soát nằm trong đội AI trước khi tới David.
