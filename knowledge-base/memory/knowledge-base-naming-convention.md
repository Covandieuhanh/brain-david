---
name: knowledge-base-naming-convention
description: Hai lớp ngôn ngữ ở mọi nơi làm việc: mọi tên máy đọc (file, thư mục, skill, ghi nhớ, tên trên Drive, tên tập) là tiếng Anh chuẩn viết đủ chữ; chữ bên trong tiếng Việt có dấu, đủ chữ; người đặt tên tra từ vựng tên máy đọc
metadata:
  type: feedback
---

29/11/2026, David: "phần nào có thể sẽ tương tác với máy đều là tiếng anh đầy đủ, nội dung bên trong mới là tiếng việt đầy đủ và không viết tắt bất kì nội dung nào … Tôi muốn mọi nơi làm việc đều phải chuẩn như vậy"; tên tài liệu trên Drive và ghi chú Obsidian: "Đổi tiếng Anh hết". Claude đã đổi trong một đợt ngày 29/11: repo, `~/Documents` (`1-career`, `2-personal`, sổ nhớ `notebook-bot`, Obsidian), `~/Movies` (cả tên tập), Drive, bộ não Veltrix (`brain-veltrix`).

**Why:** quy ước trước (07/11 rồi 14/11) đặt tên tiếng Việt không dấu; mọi AI (Claude, Codex, Gemini, Antigravity) đọc tên tiếng Việt không dấu dễ sai nghĩa và viết tắt thêm, còn tên tiếng Anh đủ chữ thì bất kỳ ai, máy nào mở cũng hiểu ngay. Nội dung giữ tiếng Việt có dấu vì người đọc là David và khách người Việt.

**How to apply:** khi đặt tên mới, chọn từ tiếng Anh chuẩn, viết đủ chữ, chữ thường, gạch nối; mỗi từ phải có trong `knowledge-base/machine-vocabulary.md` (thiếu thì thêm cùng lần đặt). Module Python được `import` dùng gạch dưới. Ngoại lệ chỉ theo danh sách ở `automation/rename/README.md` mục 1 (tên riêng, mã cảnh dự án cũ, thư mục khoá bot, ứng dụng ngoài, Làng Taiga, tên bắt buộc của công cụ ở bảng cuối `glossary.md`). Ghi nhớ chỉ áp dụng cho đúng một thiết bị thì đặt tiền tố `device-`. Tên cũ cần đổi: theo quy trình đặt tên và đổi tên (mã A11) (`rename.py`, `rename-by-map.py`, `find-old-names.py`). Liên quan [[knowledge-base-github-source-of-truth]].

Nguồn của luật: `AGENTS.md` mục "Giữ bộ não luôn mới" (hai lớp ngôn ngữ) và `automation/rename/README.md`. Ghi nhớ này giữ ngày, lời David, lý do.

Gốc: khối 1 (Bóc tách) của root-thinking.md — tên đi từ thuật ngữ chuẩn chỉ ra được thứ đó thuộc gốc nào, nên người mở file nào cũng hiểu và tìm được ngay.
