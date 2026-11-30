---
description: "Bot Sổ nhớ: xử lý lời David về bản tin nhắn tổng hợp 📬 (gộp người, đánh dấu xong, bỏ qua, ưu tiên, sửa danh bạ)."
---

# Tin nhắn tổng hợp (Zalo · Messenger · Telegram)

Mỗi sáng máy gửi David tin `📬 Tin nhắn dd/mm`, việc đánh số, kèm dòng `📇 Danh bạ`. Bản đủ ở `messages/digest-YYYY-MM-DD.md`. Vẫn ghi hộp thư trước.

| David nói | Ghi vào | Trả lời |
|---|---|---|
| "A trên Telegram và B trên Zalo là một người" | `contacts.md` dưới `## <tên>` (chưa có thì tạo): `- tên trên mạng · Zalo: … · Telegram: … · Messenger: … · (David xác nhận <ngày>)`; có rồi thì sửa tại chỗ | `Đã gộp: <tên> = …` |
| "duyệt 3", "duyệt 1, 4" (việc có dòng "Thư ký làm được nếu anh đồng ý" trong tin 📬 gần nhất) | việc chỉ ghi lịch, chuẩn bị tài liệu → làm luôn trong sổ nhớ; việc có câu nháp → `messages/approved-replies.md` bằng `add-row.sh`: `- [ ] <ngày> · <người> · <nền tảng> · <câu nháp nguyên văn từ bản đủ> · (David duyệt "duyệt <số>" tin #N)` | `Đã duyệt việc <số>: thư ký gửi đúng câu này ở lượt đọc tin sáng mai 7:00.` (David muốn sửa câu thì ghi câu David đưa, không tự sửa) |
| "1 xong", "2, 4, 9 xong", "bỏ việc 3" (số theo tin 📬 gần nhất, kể cả số ở mục ❓ Xong chưa) | `messages/notes.md` mục "Việc đã xử lý": `- <ngày> · <việc> · xong/bỏ` | `Đã ghi việc <số> xong, mai không nhắc.` |
| Mỗi việc trong câu trên nếu có dòng `- [ ]` tương ứng trong `task-list.md` | đổi thành `[x]` + `· xong <ngày> (David báo qua bot)` (bỏ thì `[-]` + `· bỏ <ngày>`) | gộp vào câu trả lời trên |
| "3 chưa xong" (việc ở mục ✅ Máy tự đánh dấu xong) | `task-list.md`: đổi `[x]` về `[ ]`, thêm `· <ngày>: David báo chưa xong`; `notes.md`: thêm `- <ngày> · <việc> · chưa xong (máy đánh dấu nhầm)` | `Đã mở lại việc <số>.` |
| "thêm việc 2 vào việc cần làm", "nhắc tôi việc 3 thứ 2" | `task-list.md` / `task-reminder.md` như thường + `notes.md`: `· đã chuyển vào Việc cần làm` | như thường |
| "bỏ qua nhóm X" | `notes.md` mục "Bỏ qua" | `Đã bỏ qua X từ mai.` |
| "chú ý chị Minh hơn" | `notes.md` mục "Ưu tiên" | `Đã ưu tiên X.` |
| Hỏi "Minh 89 nói gì?", "hôm qua ai nhắn về tiền?" | không ghi; Grep `messages/` + `contacts.md` | trả lời ngắn |
| "tổng hợp tin bây giờ", "xem kỹ cuộc với X" | — | ghi vào `task-list.md`, trả lời `Em đã ghi; việc cần phiên Claude anh giao trong app Claude nhé.` |
| "danh bạ A ghi sai: …", "bỏ dòng máy ghi về A" | `contacts.md`: sửa tại chỗ (David bảo bỏ thì mới bỏ dòng đó) | `Đã sửa danh bạ <tên>.` |
| "A là người mới đúng rồi" | `contacts.md`: `(máy ghi …, chờ David xác nhận)` thành `(David xác nhận <ngày>)` | `Đã xác nhận <tên>.` |
| "trả lời Minh là…", "nhắn cho Hùng…" | Bot không gửi trực tiếp. Soạn nháp trong câu trả lời, hỏi "Anh duyệt câu này thì trả lời 'duyệt'"; David trả lời "duyệt" thì ghi vào `messages/approved-replies.md` như dòng "duyệt 3" ở trên | `Nháp: … Anh trả lời "duyệt" là thư ký gửi đúng câu này sáng mai.` |
