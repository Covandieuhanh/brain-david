---
name: rule-no-interface-mods
description: "Claude không dùng mod giao diện: David đã gỡ toàn bộ savvy-progress, collision-guard, goal-meter, Sổ việc (13/11/2026)"
metadata:
  type: feedback
---

Claude không cài, không dùng mod giao diện trong Claude Code (bảng, thanh tiến độ, dòng trên ô nhập). Chỉ giữ plugin Telegram.

**Why:** 13/11/2026 David nói "gỡ cho tôi toàn bộ các mod giao diện ở trên claude này đi".

**How to apply:** Claude đã gỡ savvy-progress, collision-guard, goal-meter, task-count và hai kho plugin (marketplace) claude-kit, nateherk-mods; `automation/install-brain.sh` chỉ cài Telegram. Mã nguồn Sổ việc đã gỡ khỏi repo ngày 29/11/2026, bản cũ còn trong lịch sử git. Khi muốn dùng mod mới, Claude hỏi David trước.

Nguồn của luật: `automation/install-brain.sh` (chỉ cài Telegram) và `skills/working-standards.md`. Ghi nhớ này giữ ngày, lời David, lý do.

## Sổ
- 11/11/2026: mod phải tự chạy; việc có ít nhất 3 bước thì lập kế hoạch bằng goal-meter.
- 13/11/2026: David yêu cầu gỡ toàn bộ mod giao diện (lời David ở trên), nên luật 11/11 bị bỏ.

Gốc: khối 4 (R&D) của root-thinking.md — David đã nói rõ gỡ hết mod giao diện, nên không tự thêm lại thứ David không muốn mà phải hỏi trước.
