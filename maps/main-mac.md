---
description: "Bản đồ phần chỉ chạy trên Mac chính: bot Sổ nhớ và bot Điều hành trên Telegram, lịch tự chạy và lời giao từng lịch, trang xem kết quả, app Mở Tài Liệu, công cụ chỉ macOS."
---

# Mac chính: bot, lịch tự chạy, trang xem kết quả

Mọi tệp dưới đây nằm trong repo công khai brain-david như các phần khác (David 29/11/2026: một GitHub duy nhất). Chỉ Mac chính chạy chúng; thiết bị khác có tệp nhưng không cài. Danh sách đường dẫn: `automation/mac-only-list.txt`. Quy trình trong cây quy trình: quy trình tổng hợp tin nhắn (mã E1)–quy trình vận hành bot và lịch tự chạy (mã E3) ([process-tree.md](../process-tree.md)).

## Bot Telegram

- [notebook-bot](../automation/notebook-bot/README.md) — Bot Sổ nhớ: David nhắn điều cần nhớ, phiên Claude trên Mac ghi vào sổ tay; cài đặt, máy canh bot, nhắc giờ, duyệt từ xa.
- [bot-rules](../automation/notebook-bot/bot-rules.md) — Luật bot Sổ nhớ (chép thành CLAUDE.md của bot).
- [secretary-summary](../automation/notebook-bot/secretary-summary.py) — Phần của bot Thư ký ở đầu mỗi phiên Claude Code và Codex: hàng chờ bộ não `brain-queue.md` và tin David nhắn thư ký 24 giờ qua (một bộ não chung).
- [bot-rules.draft](../automation/notebook-bot/bot-rules.draft.md) — Bản nháp luật bot cho bộ nhận tin mới (`receive-messages.py`), chưa dùng.
- [operations-bot](../automation/archive/operations-bot/README.md) — Bot Điều hành (đã chuyển vào lưu trữ, việc gộp về một bot thư ký đang làm): giao việc, nhắn tiếp #N, đóng phiên, duyệt 🔐 ❓ bằng nút, báo cáo và cảnh báo máy; script, không tốn token.

## Lịch tự chạy

- [run-schedule-table](../automation/schedule/run-schedule-table.md) — Bảng lịch: giờ chạy, tên việc, lời giao; máy canh bot đọc mỗi phút.
- [daily-standards-check](../automation/schedule/assignment-prompts/daily-standards-check.md) — Lời giao 07:20: tự kiểm mọi chuẩn của bộ não (`automation/standards-check.sh`), lệch đâu tự sửa theo đúng quy trình
- [message-digest](../automation/schedule/assignment-prompts/message-digest.md) — Lời giao 7:00 sáng: tổng hợp tin Zalo, Messenger, Telegram (skill [message-digest](../skills/message-digest/SKILL.md), quy trình tổng hợp tin nhắn (mã E1)).
- [nightly-collect-and-classify](../automation/schedule/assignment-prompts/nightly-collect-and-classify.md) — Lời giao 23:00: gom và phân loại nguyên liệu (skill [productize](../skills/productize/SKILL.md) Việc 1 (phân loại mỗi đêm), quy trình gom và đóng gói sản phẩm (mã E2)).
- [weekly-packaging](../automation/schedule/assignment-prompts/weekly-packaging.md) — Lời giao 06:30 thứ 6: đóng gói sản phẩm (productize Việc 2 (đóng gói sáng thứ 6)).
- [weekly-self-learning](../automation/schedule/assignment-prompts/weekly-self-learning.md) — Lời giao vòng tự học hằng tuần (continuous-learning).
- [test-open-session](../automation/schedule/assignment-prompts/test-open-session.md) — Lời giao thử mở phiên lịch.

## Trang xem và công cụ chỉ macOS

- [document-viewer](../automation/document-viewer/README.md) — App Mở Tài Liệu trên macOS: xem docx, xlsx, pptx, pdf… không cần Office.
- `automation/results-viewer.py` — trang xem kết quả localhost:8765; `automation/install-viewer-page.sh` cài lịch chạy.
- `automation/three-category-viewer/three-category-viewer.py` — trang tổng ba phạm trù Tài chính, Thị trường, Con người ở 127.0.0.1:8780: chỉ đọc sổ nhớ của bot Thư ký, phán định Kết quả hoặc Vấn đề cho từng phạm trù; `install-three-category-viewer.sh` cài tự bật khi mở máy.
- `automation/check-mac-videos.py` — kiểm video trên Mac, chỉ đọc. `automation/check-accounts.sh` — kiểm tài khoản Claude và plugin của bot. `automation/find-session.py` — tìm phiên Claude cũ.
- `automation/data-collection/collect.py` — gom nguồn mới mỗi đêm cho productize, không tốn token.
