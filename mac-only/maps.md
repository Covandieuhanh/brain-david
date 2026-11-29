---
description: "Bản đồ phần riêng Mac chính (repo riêng tư bo-nao-david-mac): bot Telegram, lịch tự chạy, trang xem kết quả, công cụ chỉ Mac, lưu trữ cũ."
---

# Phần riêng Mac chính

Chỉ có trên Mac chính, lưu ở repo riêng tư `bo-nao-david-mac` (David 20/11/2026). Danh sách đường dẫn: `automation/mac-only-list.txt`. Máy khác (chỉ dựng video) không có các file này.

## Từ maps/video-production.md

- [video-skill-proposal-2026-11-04](../archive/video-skill-proposal-2026-11-04.md) — Lưu trữ: đề xuất sửa skill video sau khi học 80 video Việt (04/11), đã áp toàn bộ.

## Từ maps/brain-and-automation.md

- [notebook-bot](../automation/notebook-bot/README.md) — Bot Sổ nhớ trên Telegram: David nhắn điều cần nhớ, phiên Claude trên Mac ghi vào sổ tay; cài đặt, cách chạy.
- [bot-rules](../automation/notebook-bot/bot-rules.md) — Luật bot Sổ nhớ (chép thành CLAUDE.md của bot).
- [operations-bot](../automation/operations-bot/README.md) — Bot Điều hành trên Telegram: giao việc, nhắn tiếp #N, đóng phiên, duyệt 🔐 ❓ bằng nút, báo cáo và cảnh báo máy; script, không tốn token (tách khỏi Sổ nhớ 20/11).
- [run-schedule-table](../automation/schedule/run-schedule-table.md) — Lịch việc tự chạy trên Mac: giờ chạy, tên việc, lời giao; máy canh bot đọc mỗi phút.
- [message-digest](../automation/schedule/assignment-prompts/message-digest.md) — Đọc Zalo, Messenger, Telegram của David, tổng hợp việc cần làm và gửi về bot Telegram Sổ nhớ.
- [document-viewer](../automation/document-viewer/README.md) — App Mở Tài Liệu trên macOS: xem docx, xlsx, pptx, pdf… không cần Office.
- [handover-to-hermes](../hermes/handover-to-hermes.md) — Lời giao cho Hermes Agent làm trợ lý của David (12/11), bản Hermes đọc; Hermes đang tắt.
- [message-digest](../skills/message-digest/SKILL.md) — Tổng hợp tin nhắn hằng ngày của David từ Zalo, Messenger, Telegram — chỉ đọc, ra bảng việc cần làm / thoả thuận / đời thường, lưu trong sổ nhớ…
- [archive](../archive/README.md) — Lưu trữ: bản cũ đã thay hoặc bỏ, giữ để tra, không làm theo.
- [video-content-bank-2026-10-31](../archive/video-content-bank-2026-10-31.md) — Lưu trữ: kho nội dung video bản cũ (31/10), đã thay bằng kế hoạch 100 video.
- [interface-mods](../archive/interface-mods/README.md) — Lưu trữ: các mod giao diện Claude Code đã gỡ hết 13/11.
- [task-count](../archive/interface-mods/task-count/README.md) — Lưu trữ: mod Sổ việc (báo cáo việc lớn) đã gỡ.
- [notion-three-tier-architecture](../archive/notion-app-memory/notion-three-tier-architecture.md) — The App notion project is a 3-tier Notion-like task manager split into notion-db, notion-backend, notion-frontend
- [notion-feature-status](../archive/notion-app-memory/notion-feature-status.md) — Trạng thái tính năng App notion — ĐÃ PIVOT sang V2 (3 trục); model cũ đã xoá sạch. Nguồn sự thật: notion-v2-specification-plan
- [notion-lean-north-star](../archive/notion-app-memory/notion-lean-north-star.md) — Kim chỉ nam thường trực cho App notion — luôn giữ nền tảng tinh gọn/đơn giản nhất cho việc quản trị
- [notion-local-development-environment](../archive/notion-app-memory/notion-local-development-environment.md) — How to run the App notion tiers locally on this macOS machine (nvm, embedded-postgres, npm allow-scripts)
- [notion-v2-specification-plan](../archive/notion-app-memory/notion-v2-specification-plan.md) — App notion đang pivot sang "V2 — 3 trục Người/Thị trường/Tiền" theo spec file; các quyết định đã chốt + lộ trình pha

## Từ maps/products-and-training.md

- [skill productize](../skills/productize/SKILL.md) — quy trình gom đêm, đóng gói thứ 6.

## Script chỉ Mac

- [results-viewer.py](../automation/results-viewer.py) — trang xem kết quả localhost:8765, `install-viewer-page.sh` cài launchd.
- [check-mac-videos.py](../automation/check-mac-videos.py) — kiểm video trên Mac, chỉ đọc.
- [check-accounts.sh](../automation/check-accounts.sh) — kiểm việc tự chạy sau khi đổi tài khoản Claude.
- [find-session.py](../automation/find-session.py) — tìm lại cuộc trò chuyện cũ trên Mac.
- [productize](../skills/productize/SKILL.md) — skill gom đêm, đóng gói thứ 6.
- [collect.py](../automation/data-collection/collect.py) — máy gom phần mới mỗi đêm.
