---
description: "Lịch việc tự chạy trên Mac: giờ chạy, tên việc, lời giao; máy canh bot đọc mỗi phút."
---

# Lịch việc tự chạy (giờ Mac)

Máy canh bot (`automation/notebook-bot/bot-watchdog.sh`) đọc file này mỗi phút. Tới giờ thì chạy `automation/schedule/run-schedule.sh <tên>`: mở **một phiên Claude Code hiện trong app Claude** (Remote Control, tên "Lịch · <tên> · dd/mm", có Claude in Chrome), giao lời ở `assignment-prompts/<tên>.md`. Anh mở app là thấy phiên đang chạy, xem và gõ tiếp được.
Tài khoản nào đang đăng nhập Claude cũng chạy (đổi tài khoản thì máy canh bot mở sẵn Terminal để đăng nhập lại). Không dùng lịch trong app (Scheduled tasks): app chỉ đọc lịch lúc khởi động, lại gắn theo tài khoản.
Phiên lần trước của cùng việc được đóng khi lần mới bắt đầu. Sổ chạy: `~/Documents/2-personal/notebook-bot/.status/bot-watchdog.log` (dòng `chay lich`).

**Chạy bù khi lỡ giờ** (Mac gập máy ngủ, mất mạng; gặp 15–16/11): đuôi `· bù <N>h` cho việc lỡ còn chạy tới N giờ sau giờ hẹn (tổng hợp tin tới 23:00 cùng ngày, gom đêm tới 12:00 hôm sau, đóng gói tuần 48 giờ). Máy chỉ mở phiên lịch khi **có mạng và Mac đã thức hẳn** (hai vòng kiểm liền nhau), chưa đủ thì chờ, không đánh dấu đã chạy. Phiên chạy bù nhận thêm câu báo giờ gốc để làm cho đúng ngày của lịch. Có mạng lại sau ≥ 10 phút thì máy nhắn David một tin 📶 kể việc đã chạy bù và tin đã gửi lại.

**Khung đầu lời giao** (`assignment-prompts/<tên>.md`, giữa hai dòng `---`) bịt các chỗ hở (17/11):
- `chrome: required` — chỉ mở phiên khi tiện ích Claude in Chrome đã nối (có tiến trình `chrome-native-host`); chưa nối thì mở ngầm Chrome nếu đang tắt, chờ, 10 phút chưa nối thì nhắn David, còn dưới 15 phút hạn bù thì chạy luôn.
- `check: <file>` (`{date}` = ngày của lịch) — 90 phút sau khi mở phiên, file chưa có, chưa mới, hay còn dòng `UNREADABLE` thì tự chạy lại một lần (cần Chrome thì chờ Chrome nối); lần 2 vẫn chưa được thì nhắn David. Màn hình phiên báo **hết hạn mức Claude** (`You've hit your ... limit`; gặp 25–27/11 và 29/11, mất bốn bản tổng hợp tin) thì không tính là lần hỏng: mỗi 60 phút mở lại phiên mới tới khi hạn mức mở lại, trong hạn chạy bù, và nhắn David một lần mỗi 6 giờ.
- `compact-load: yes` — phiên không nạp mục lục bộ nhớ và kết nối claude.ai (Claude Docs), đỡ token; chỉ dùng cho việc không cần luật trong bộ nhớ.

**Không để phiên lịch kẹt** (19/11: từ khi thêm `--add-dir brain-veltrix`, mọi phiên lịch kẹt ở hộp hỏi "tin cậy thư mục", tổng hợp tin 19/11 và gom đêm 18/11 không chạy):
- **Đổi tên thư mục bộ não thì phải tin cậy lại** (29–30/11: đổi `bo-nao-david` thành `brain-david`, mọi phiên lịch kẹt ở hộp hỏi tin cậy thư mục). David tự mở `claude` trong thư mục mới một lần và chọn "Yes, I trust this folder"; AI không tự sửa cài đặt tin cậy. <!-- keep-old-name -->
- Thư mục thêm vào phiên lịch phải được đánh dấu tin cậy sẵn (`~/.claude.json` → `projects["<thư mục>"].hasTrustDialogAccepted: true`).
- **Canh sớm:** 3 phút sau khi mở phiên lịch, máy canh bot chụp màn hình phiên. Gặp hộp hỏi tin cậy thư mục của chính bộ não (`brain-david`, `brain-veltrix`) thì tự chọn "Yes"; hộp lạ thì nhắn David ngay kèm màn hình.
- **Tự thử khi sửa:** `run-schedule.sh` đổi thì máy canh bot tự chạy `test-open-session.sh` (mở một phiên y hệt với lời giao vô hại `assignment-prompts/test-open-session.md`, chờ trả lời). Hỏng thì nhắn David ngay, không đợi tới giờ lịch. Chạy tay: `bash automation/schedule/test-open-session.sh`.
- **Mac tự thức 06:55 mỗi ngày** (`sudo pmset repeat wakeorpoweron MTWRFSU 06:55:00`, đặt một lần trên máy; xem `pmset -g sched`). Gập máy chạy pin thì Mac có thể không giữ mạng: cắm sạc để lịch 07:00 chạy đúng giờ.

Dạng dòng giống `task-reminder.md`: `- mỗi ngày HH:MM · <tên>` · `- mỗi thứ 6 HH:MM · <tên>` · `- chỉ ngày YYYY-MM-DD HH:MM · <tên>` (một lần). Dừng: `(đã dừng) ` ngay sau `· `.

- mỗi ngày 07:20 · daily-standards-check · bù 16h
- mỗi ngày 07:00 · message-digest · bù 16h
- mỗi ngày 23:00 · nightly-collect-and-classify · bù 13h
- mỗi thứ 6 06:30 · weekly-packaging · bù 48h
- mỗi thứ 6 07:00 · weekly-self-learning · bù 36h
- chỉ ngày 2026-11-15 06:30 · weekly-packaging
- chỉ ngày 2026-12-07 07:40 · funnel-setup-materials · bù 24h
- mỗi chủ nhật 20:00 · funnel-weekly-shot-list · bù 12h
- mỗi ngày 11:30 · funnel-reply-draft · bù 2h
- mỗi thứ 6 08:00 · funnel-weekly-metrics · bù 12h
- chỉ ngày 2026-12-16 07:40 · funnel-session-plan · bù 24h
- chỉ ngày 2026-12-30 07:40 · funnel-session-plan · bù 24h
