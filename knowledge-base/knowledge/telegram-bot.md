---
description: Bot Telegram — điểm mạnh (điều khiển từ xa miễn phí, đẩy tin, nhận lệnh, nút bấm), các tính năng Telegram có thể khai thác thêm (group topics, channel, kênh trả phí Stars, poll/quiz, Business), cách áp dụng vào cộng đồng học viên.
---

# Bot Telegram và các tính năng Telegram

> Ghi 14/11/2026 từ trao đổi với David. Kiến thức chung, không phải quyết định.

## Bản chất

Bot là **công cụ điều khiển từ xa miễn phí, luôn sẵn trên điện thoại**, kết nối David ↔ máy ↔ AI. API của Telegram mở gần như không giới hạn, không cần xin duyệt (trong khi Zalo, Messenger khoá chặt), nên bot là cầu nối có chi phí thấp nhất.

- **Đẩy tin**: khi máy làm xong việc, bot báo ngay vào điện thoại.
- **Nhận lệnh**: David gửi chữ, giọng nói, ảnh, file, rồi máy ở nhà thực hiện việc.
- **Nút bấm trong tin nhắn** (inline keyboard): Duyệt / Làm lại / Bỏ qua chỉ với một lần chạm.

## Tính năng khai thác thêm

| Tính năng | Dùng cho trainer |
|---|---|
| Group có Topics | Cộng đồng học viên, mỗi topic dành cho một bài hoặc một khoá; bot chào người mới, nhắc bài tập, điểm danh |
| Channel | Phát nội dung một chiều, bot đăng theo lịch |
| Kênh trả phí bằng Stars | Gói thành viên theo tháng; Telegram tự thu tiền, tự loại người hết hạn khỏi kênh |
| Poll / Quiz | Kiểm tra sau buổi học, khảo sát nỗi đau |
| Telegram Business (Premium) | Kết nối bot với tài khoản cá nhân để trả lời khách khi bận: lời chào, trả lời mẫu, giờ làm việc |
| Giọng nói → chữ | Ý tưởng bộc phát → phân loại vào công cụ thu thập ý tưởng |

## Áp vào việc của David

David thấy Telegram phù hợp và có chi phí thấp cho thành viên; khi bot đủ thấu hiểu, rõ ràng và đã tự cải tiến qua nhiều đợt thì bot có thể thay mặt David trong nhóm học (ý tưởng số 3, chưa thực hiện).

## Liên quan
- [telegram-mini-app.md](telegram-mini-app.md) — trang web chạy trong Telegram, bước tiếp theo của bot.
- [idea-list.md](../../projects/idea-list.md) mục 3 "Telegram làm nền tảng chính cho thành viên" — ý tưởng Telegram cho thành viên và điều kiện bắt đầu.
- `automation/notebook-bot/README.md` (chỉ Mac chính) — bot Sổ nhớ đang chạy.
- skill message-digest (`skills/message-digest/SKILL.md`, chỉ Mac chính) — gửi bản tổng hợp tin nhắn qua bot mỗi sáng.
