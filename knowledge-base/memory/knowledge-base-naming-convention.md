---
name: knowledge-base-naming-convention
description: Mọi tên file, thư mục, skill, ghi nhớ được đặt từ thuật ngữ kinh doanh tiếng Anh chuẩn, dịch đúng nghĩa sang tiếng Việt không dấu; người đặt tên tra bảng thuật ngữ
metadata:
  type: feedback
---

14/11/2026, David: "chuẩn hoá toàn bộ theo các ngôn ngữ kinh doanh chuẩn để đồng nhất… kết quả cuối cùng vẫn là tiếng việt chuẩn không dấu nhưng phải được dịch chuẩn nghĩa từ ngôn ngữ kinh doanh của tiếng anh chuẩn. ví dụ projects rõ ràng không phải dịch ra là 'đang làm'". Claude đã đổi toàn bộ trong một đợt ngày 14/11 (mốc GitHub `truoc-chuan-hoa-ten`, bản đồ `projects/standardize-names.md`).

**Why:** quy ước ngày 07/11 đặt tên tiếng Việt không dấu theo khẩu ngữ; tên đặt theo bối cảnh lúc đó thì càng về sau càng khó hiểu, khó dịch, khó tìm; tên lấy từ thuật ngữ chuẩn thì bất kỳ ai mở cũng hiểu ngay.
14/11/2026 lần 2, David: "đã chuẩn hoá thì bắt buộc chuẩn hoá toàn bộ không có bất kì ngoại lệ nào nhé", nên Claude đổi cả tên file mã nguồn, skill cài từ bên ngoài, tên giấy tờ cá nhân, thư mục bộ não (`bo-nao-david`, repo GitHub cùng tên), chữ hoa thành chữ thường; chỉ giữ tên mà công cụ bắt buộc, kèm lối tắt tên chuẩn.

**How to apply:** khi đặt tên mới, người đặt tìm thuật ngữ tiếng Anh chuẩn, tra `knowledge-base/glossary.md`, rồi dùng đúng tên ở đó (chưa có thì thêm một dòng vào bảng trước). Tên viết tiếng Việt không dấu, chữ thường, gạch nối, số đứng trước khi cần thứ tự; module Python được `import` dùng gạch dưới (Python cấm gạch nối). Mỗi thuật ngữ chỉ có một bản dịch. Không có ngoại lệ tuỳ ý: chỉ giữ **tên bắt buộc của công cụ** (bảng cuối `glossary.md`), kèm lối tắt tên chuẩn khi có thể. Ghi nhớ chỉ áp dụng cho đúng một thiết bị thì đặt tiền tố `device-`. Liên quan [[knowledge-base-github-source-of-truth]].

Nguồn của luật: `AGENTS.md` mục "Giữ bộ não luôn mới" và `knowledge-base/glossary.md`. Ghi nhớ này giữ ngày, lời David, lý do.

Gốc: khối 1 (Bóc tách) của root-thinking.md — tên đi từ thuật ngữ chuẩn chỉ ra được thứ đó thuộc gốc nào, nên người mở file nào cũng hiểu và tìm được ngay.
