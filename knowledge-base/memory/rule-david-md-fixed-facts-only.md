---
name: rule-david-md-fixed-facts-only
description: knowledge-base/david.md chỉ ghi điều cố định đã chốt; ý tưởng, dự định chưa được khẳng định (như sang Đức) không được tính vào việc đang làm, mà ghi ở projects/idea-list.md
metadata:
  type: feedback
---

12/11/2026, David: "đương nhiên không ghi vào đó, đó là những thứ cố định mà" (về việc ghi ý tưởng của anh Phú Ông vào knowledge-base/david.md).

17/11/2026, David: "bỏ qua các thông tin về làm việc tại đức nhé, chưa có khẳng định của tôi thì nó chỉ là dự định, đừng tính vào những việc đang làm hiện tại", nên Claude đã gỡ chuyện sang Đức (nơi ở, giờ Đức, thủ tục, nội dung hành trình ở Đức) khỏi việc đang làm.

**Why:** david.md là hồ sơ nền mà mọi AI đọc trước; nếu ghi ý chưa chốt vào đó thì AI đọc sau sẽ hiểu nhầm rằng đó đã là định hướng.
**How to apply:** dự định David chưa khẳng định không được tính vào lịch, nội dung, thủ tục, nhắc việc. Ý tưởng, góp ý, việc đang cân nhắc thì Claude ghi vào `projects/idea-list.md` (hoặc file projects phù hợp), không ghi kể cả một dòng trỏ trong david.md. Chỉ khi David chốt thì Claude mới đưa vào david.md (hỏi trước, luật bốn bước làm việc). Liên quan [[knowledge-base-profile-and-filter]].

Nguồn của luật: gần nhất là `knowledge-base/link-conventions.md` mục "Ghi chú kiến thức" (ý tưởng chưa chốt ở `projects/idea-list.md`); câu "david.md chỉ ghi điều cố định" chưa có trong bản luật, đã được ghi ở Chéo bộ tái bản 3 ([republish-3-memory.md](../../projects/upgrades/republish-3-memory.md)).

Gốc: khối 4 (R&D) của root-thinking.md — hồ sơ nền chỉ ghi điều đã chốt để AI đọc sau không hiểu sai một dự định thành định hướng.
