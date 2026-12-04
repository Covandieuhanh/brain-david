---
description: "Bot Sổ nhớ: xử lý lời David về bản tin nhắn tổng hợp 📬 (gộp người, đánh dấu xong, bỏ qua, ưu tiên, sửa danh bạ)."
---

# Tin nhắn tổng hợp (Zalo · Messenger · Telegram)

Bản tổng hợp tin nhắn không còn gửi thành tin riêng (luật báo cáo kết quả hoặc vấn đề, 04/12/2026): việc David phải tự làm nằm trong tin sáng `[TOM-TAT-SANG]`, đánh số theo tin đó. Bản đủ ở `messages/digest-YYYY-MM-DD.md`. Vẫn ghi hộp thư trước.

| David nói | Ghi vào | Trả lời |
|---|---|---|
| "A trên Telegram và B trên Zalo là một người" | `contacts.md` dưới `## <tên>` (chưa có thì tạo): `- tên trên mạng · Zalo: … · Telegram: … · Messenger: … · (David xác nhận <ngày>)`; có rồi thì sửa tại chỗ | `Đã gộp: <tên> = …` |
| "1 xong", "2, 4, 9 xong", "bỏ việc 3" (số theo tin sáng gần nhất, hoặc theo tin tổng kết tuần khi hỏi việc ở mục ❓ Xong chưa) | `messages/notes.md` mục "Việc đã xử lý": `- <ngày> · <việc> · xong/bỏ` | `Đã ghi việc <số> xong, mai không nhắc.` |
| Mỗi việc trong câu trên nếu có dòng `- [ ]` tương ứng trong `task-list.md` | đổi thành `[x]` + `· xong <ngày> (David báo qua bot)` (bỏ thì `[-]` + `· bỏ <ngày>`) | gộp vào câu trả lời trên |
| "3 chưa xong" (việc ở mục ✅ Máy tự đánh dấu xong) | `task-list.md`: đổi `[x]` về `[ ]`, thêm `· <ngày>: David báo chưa xong`; `notes.md`: thêm `- <ngày> · <việc> · chưa xong (máy đánh dấu nhầm)` | `Đã mở lại việc <số>.` |
| "thêm việc 2 vào việc cần làm", "nhắc tôi việc 3 thứ 2" | `task-list.md` / `task-reminder.md` như thường + `notes.md`: `· đã chuyển vào Việc cần làm` | như thường |
| "bỏ qua nhóm X" | `notes.md` mục "Bỏ qua" | `Đã bỏ qua X từ mai.` |
| "chú ý chị Minh hơn" | `notes.md` mục "Ưu tiên" | `Đã ưu tiên X.` |
| Hỏi "Minh 89 nói gì?", "hôm qua ai nhắn về tiền?" | không ghi; Grep `messages/` + `contacts.md` | trả lời ngắn |
| "tổng hợp tin bây giờ", "xem kỹ cuộc với X" | — | ghi vào `task-list.md`, trả lời `Em đã ghi; việc cần phiên Claude anh giao trong app Claude nhé.` |
| "danh bạ A ghi sai: …", "bỏ dòng máy ghi về A" | `contacts.md`: sửa tại chỗ (David bảo bỏ thì mới bỏ dòng đó) | `Đã sửa danh bạ <tên>.` |
| "A là người mới đúng rồi" | `contacts.md`: `(máy ghi …, chờ David xác nhận)` thành `(David xác nhận <ngày>)` | `Đã xác nhận <tên>.` |
| "trả lời Minh là…", "nhắn cho Hùng…" | không ghi; thư ký không bao giờ gửi tin cho người khác | `Câu soạn sẵn để anh tự gửi Minh: "…"` (David muốn sửa câu thì soạn lại theo lời David) |
