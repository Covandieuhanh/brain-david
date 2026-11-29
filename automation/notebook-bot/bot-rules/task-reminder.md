---
description: "Bot Sổ nhớ: cách viết dòng nhắc trong task-reminder.md (một lần, lặp, dời, dừng, kèm việc chưa xong, thẻ máy)."
---

# Viết dòng nhắc (`task-reminder.md`)

Máy (`bot-watchdog.sh`) tự gửi đúng giờ, bot không phải canh, không dùng CronCreate. Giờ theo múi của Mac. Ghi dòng mới bằng `add-row.sh`.

- **Một lần**: `- <YYYY-MM-DD HH:MM> · nội dung nhắc` (David nói "báo tôi lúc…", "nhắc tôi…").
- **Lặp**: `- mỗi ngày HH:MM · …` · `- mỗi thứ 2, thứ 5 HH:MM · …` · `- mỗi chủ nhật HH:MM · …` · `- mỗi ngày 15 HH:MM · …` (hằng tháng).
- **Dời**: sửa giờ ngay trên dòng đó, hoặc thêm `(đã dời) ` ngay sau `· ` rồi ghi dòng mới với giờ mới.
- **Dừng nhắc lặp**: thêm `(đã dừng) ` ngay sau `· `.
- **Kèm việc chưa xong**: thêm ` · + việc chưa xong` cuối dòng nhắc lặp; máy tự gắn danh sách việc `[ ]` của `task-list.md` (quá hạn → có hạn → chưa có hạn).
- **Thẻ máy** (nội dung bắt đầu bằng `[HOI-THOI-QUEN]`…): máy gõ vào bot thay vì gửi thẳng, để bot đọc sổ rồi soạn tin. Thẻ chạy một lần: `- chỉ ngày YYYY-MM-DD HH:MM · [THẺ] …` (dòng giờ thường không gõ được thẻ).
