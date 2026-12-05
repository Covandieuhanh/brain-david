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
- `check: <file>` (`{date}` = ngày của lịch) — 90 phút sau khi mở phiên, file chưa có hay chưa mới thì tự chạy lại một lần (cần Chrome thì chờ Chrome nối); lần 2 vẫn chưa được thì nhắn David. File còn dòng `UNREADABLE` thì làm theo bảng giải pháp chuẩn bị sẵn bên dưới: báo David đăng nhập ngay, một giờ sau mới chạy lại. Màn hình phiên báo **hết hạn mức Claude** (`You've hit your ... limit`; gặp 25–27/11 và 29/11, mất bốn bản tổng hợp tin) thì không tính là lần hỏng: mỗi 60 phút mở lại phiên mới tới khi hạn mức mở lại, trong hạn chạy bù, và ghi một dòng vào tóm tắt sáng mỗi ngày.
- `compact-load: yes` — phiên không nạp mục lục bộ nhớ và kết nối claude.ai (Claude Docs), đỡ token; chỉ dùng cho việc không cần luật trong bộ nhớ.

**Không để phiên lịch kẹt** (19/11: từ khi thêm `--add-dir brain-veltrix`, mọi phiên lịch kẹt ở hộp hỏi "tin cậy thư mục", tổng hợp tin 19/11 và gom đêm 18/11 không chạy):
- **Đổi tên thư mục bộ não thì phải tin cậy lại** (29–30/11: đổi `bo-nao-david` thành `brain-david`, mọi phiên lịch kẹt ở hộp hỏi tin cậy thư mục). David tự mở `claude` trong thư mục mới một lần và chọn "Yes, I trust this folder"; AI không tự sửa cài đặt tin cậy. <!-- keep-old-name -->
- Thư mục thêm vào phiên lịch phải được đánh dấu tin cậy sẵn (`~/.claude.json` → `projects["<thư mục>"].hasTrustDialogAccepted: true`).
- **Canh sớm:** 3 phút sau khi mở phiên lịch, máy canh bot chụp màn hình phiên. Gặp hộp hỏi tin cậy thư mục của chính bộ não (`brain-david`, `brain-veltrix`) thì tự chọn "Yes"; hộp lạ thì nhắn David ngay kèm màn hình.
- **Tự thử khi sửa:** `run-schedule.sh` đổi thì máy canh bot tự chạy `test-open-session.sh` (mở một phiên y hệt với lời giao vô hại `assignment-prompts/test-open-session.md`, chờ trả lời). Hỏng thì nhắn David ngay, không đợi tới giờ lịch. Chạy tay: `bash automation/schedule/test-open-session.sh`.
- **Mac tự thức 06:55 mỗi ngày** (`sudo pmset repeat wakeorpoweron MTWRFSU 06:55:00`, đặt một lần trên máy; xem `pmset -g sched`). Gập máy chạy pin thì Mac có thể không giữ mạng: cắm sạc để lịch 07:00 chạy đúng giờ.

**Bảng giải pháp chuẩn bị sẵn** (David xác nhận hai lần 05/12/2026: "Đồng ý đổi", "Xác nhận, làm đi"): mỗi việc tự chạy hằng ngày có một bảng giải pháp chuẩn bị sẵn, và máy canh làm theo bảng đó. Bảng này là phần "vấn đề có thể xảy ra và giải pháp chuẩn bị sẵn" của bước Kế hoạch (`knowledge-base/root-thinking.md`, khối Hành động) cho các việc tự chạy. Vấn đề phát sinh ngoài bảng thì sau khi xử lý xong được thêm một dòng vào bảng, kèm phần máy canh nếu tự xử lý được.

| Vấn đề có thể xảy ra | Dấu hiệu nhận ra | Máy tự xử lý thế nào | Khi nào mới cần David | David làm đúng một việc |
|---|---|---|---|---|
| Trang tin nhắn đòi đăng nhập lại (Zalo Web, Messenger, Telegram Web; gặp 05/12/2026 với Zalo) | Tệp kết quả có dòng `UNREADABLE: <nền tảng>`; tin sáng có dòng "⚠️ <nền tảng> cần David đăng nhập lại" | Phiên lịch đọc tiếp nền tảng khác và ghi cảnh báo lên đầu tin sáng. Lần kiểm 90 phút báo ngay đúng nền tảng, không chạy lại vô ích; một giờ sau tự chạy lại một lần để lấy phần còn thiếu, nếu lúc báo còn hơn 70 phút tới hạn chạy bù; không đủ thì chỉ báo, không chạy lại | Ngay khi thấy dấu hiệu | Mở nền tảng đó trên Chrome và đăng nhập lại (Zalo thì quét mã QR ở chat.zalo.me) |
| Tiện ích Claude in Chrome chưa nối | Không có tiến trình `chrome-native-host` | Mở ngầm Chrome, chờ nối rồi mới mở phiên hoặc chạy lại; còn dưới 15 phút hạn chạy bù thì vẫn mở phiên, phiên tự chờ thêm và ghi dòng `UNREADABLE-CHROME` | Chờ 10 phút lúc mở phiên vẫn chưa nối, hoặc tới lần kiểm 90 phút mà Chrome vẫn chưa nối | Mở Chrome, bấm vào biểu tượng tiện ích Claude |
| Hết hạn mức Claude | Màn hình phiên lịch báo hết hạn mức | Tự chạy lại mỗi giờ tới hạn chạy bù | Không cần; máy ghi một dòng vào tóm tắt sáng mỗi ngày | Không có |
| Claude trên Mac bị đăng xuất | `claude auth status` báo chưa đăng nhập | Mở sẵn Terminal chạy `claude auth login` | Ngay khi thấy dấu hiệu | Bấm cho phép đăng nhập trên trình duyệt |
| Mac ngủ hoặc mất mạng lúc tới giờ | Lỡ giờ hẹn của dòng lịch | Chạy bù khi Mac thức, còn trong hạn `bù <N>h`; Mac tự thức 06:55 | Máy chưa có tin báo riêng khi lỡ quá hạn chạy bù; tin sáng thiếu bản tổng hợp là dấu hiệu | Phòng trước: cắm sạc để Mac giữ mạng qua đêm |
| Phiên lịch kẹt ở hộp hỏi | Ảnh chụp phiên 3 phút sau khi mở | Hộp tin cậy thư mục của bộ não thì tự chọn "Yes" | Hộp lạ | Mở phiên đó trong app Claude và trả lời hộp hỏi |
| Phiên chạy xong mà không ra kết quả, không rõ lý do | Tệp kết quả chưa có hoặc chưa mới sau 90 phút | Tự chạy lại một lần | Lần chạy lại vẫn chưa ra | Mở phiên "Lịch · <tên>" trong app Claude xem lỗi |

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
