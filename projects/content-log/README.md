---
description: "Nhật ký nội dung theo ba hướng nghề: mỗi tập (video, ghi âm) ghi đủ ý tưởng và nội dung vào file của từng hướng, để David tổng hợp lại về sau."
---

# Nhật ký nội dung theo hướng

**Mục tiêu:** không ý nào trong lời David bị bỏ sót. Mỗi tập, sau khi phân hướng (khối 00 mục 0b,
[README](../../skills/video-production/modules/00-content-screening/README.md)), mọi ý có giá trị được ghi vào file đúng hướng.
Về sau David chỉ cần mở một file là thấy toàn bộ ý của hướng đó qua mọi tập, để gom thành bài, gói, khoá học.

| Hướng | File |
|---|---|
| 1. Tài chính | [direction-1-finance.md](direction-1-finance.md) |
| 2. Trainer con người | [direction-2-people-trainer.md](direction-2-people-trainer.md) |
| 3. Giải pháp công nghệ AI | [direction-3-ai-technology-solutions.md](direction-3-ai-technology-solutions.md) |

## Luật ghi
- **Luôn ghi**: Claude ghi kể cả tập không dựng (⛔ / 🗂) và hướng không ra bản, vì ý vẫn là nguyên liệu.
- **Chỉ thêm, không sửa mục cũ**; mục mới nhất nằm ở cuối file. Một tập liên quan tới nhiều hướng thì có một mục ở mỗi file hướng đó.
- **Đủ ý, không bịa đặt**: mỗi ý một dòng, có lời gốc ngắn (nguyên văn, tối đa 1 câu) và mốc để tìm lại trong tập.
- **Ẩn danh**: khách và người được nhắc tên được viết theo vai ("chủ quán", "bạn hướng dẫn viên"). Claude không ghi giá khách trả, số điện thoại,
  chuyện riêng. Được nêu tên Veltrix và tên phần mềm; chỉ che thông tin nhạy cảm (`knowledge-base/career-strategy.md`, 03/12/2026).
- Ý thuộc **đội đối tác công nghệ** (khách của công ty, giải pháp cụ thể đang làm) được ghi bên bộ não Veltrix; các file nhật ký nội dung chỉ ghi ý của David.
- Công cụ gom `productize` đọc các file này làm nguồn "lời trong video" (không phân loại lại).

## Khung một mục
```markdown
## <dd/mm/yyyy> · <episode-…> · <bối cảnh một dòng, ẩn danh>
Bản theo hướng: <dạng, ~phút / không ra bản — lý do> · Trạng thái: <chờ dựng / đã dựng / đã đăng + link>
| Ý | Lời gốc | Mốc | Nỗi đau / mục tiêu | Bán được gì | Dùng cho việc |
|---|---|---|---|---|---|
```
Mốc được ghi theo trục ghi trong `direction-split.md` của tập.
