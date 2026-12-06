---
name: rule-every-task-has-a-process
description: "Mọi việc đều có quy trình, đi từ gốc lên (cây quy trình process-tree.md); GitHub luôn dựng lại được kết quả của lần trao đổi mới nhất trên mọi phiên, mọi thiết bị"
metadata:
  type: feedback
---

Mọi việc đều đi theo **cây quy trình** `process-tree.md`: quy trình gốc 7 bước cho mọi việc, rồi nhánh, rồi quy trình cụ thể (câu David thường nói, file quy trình, tiêu chí nghiệm thu). Việc chưa có quy trình thì Claude làm theo quy trình gốc, ra kết quả mà phiếu chấm đạt thì viết ngay cách làm thành quy trình giải pháp và báo David, chưa đạt thì ghi vào sổ việc phát sinh để lần sau làm tiếp (từ 06/12/2026). Mọi luật, cách làm, script vừa dùng để tạo ra kết quả phải nằm trong GitHub (không chỉ ở thư mục tạm, bộ nhớ riêng của AI, lịch sử chat); script không ghi cố định công cụ mà chỉ một thiết bị có.

**Why:** 22/11/2026 — David: *"luôn luôn ở các phiên mới hoặc ai mới hay thiết bị mới hoàn toàn khi đọc được github là có thể làm ra ngay được kết quả như những trao đổi mới nhất. Luôn luôn như vậy"*; rồi *"Sắp xếp tất cả mọi thứ, điều gì cũng cần phải có quy trình để thực hiện. Như vậy thì mới đảm bảo sự giống nhau ở tất cả các kết quả"*; duyệt: *"Tất cả phần chung phải có quy trình. Quy trình từ gốc rồi đến các phần khác đều phải có. Luôn đi từ gốc phát triển lên"*. Tình trạng lúc đó: script tách video chỉ nằm ở thư mục tạm, 6 script ghi cố định bộ mã hoá của
Mac, thiết bị mới chưa được cài công cụ tải link, hai bảng chọn skill bị chép trùng, vài việc thường giao (nhận link, đoạn thử) chưa có quy trình.

Cùng ngày, David chốt điểm duyệt: *"Phần nào đến bước duyệt thì vẫn phải chờ duyệt… những yêu cầu đặc biệt giống như là tự động làm video cho đến khi ra kết quả luôn và bỏ qua các bước duyệt thì mới bỏ qua thôi, chứ còn không có trường hợp nào mà chạy lệch quy trình cả"*, từ đó có bốn điểm duyệt: điểm duyệt kế hoạch bốn phần · điểm chặn gửi tin, tài khoản và xoá (đăng, gửi, xoá, tài khoản — không bao giờ bỏ) · điểm duyệt thông tin về David (thông tin về David) · điểm xác nhận hai lần khi yêu cầu khác quy trình (yêu cầu khác quy trình: hỏi xác nhận hai lần); chế độ tự chạy chỉ bỏ điểm duyệt kế hoạch bốn phần khi lời
David nói rõ; mỗi quy trình ghi điểm duyệt (`process-tree.md` mục 1 "Điểm duyệt, chế độ tự chạy, không lệch quy trình", 3). Từ 26/11/2026: việc đã có quy trình thì tự chạy là mặc định, không có điểm duyệt kế hoạch bốn phần; Claude không đăng bài (điểm chặn gửi tin, tài khoản và xoá còn gửi tin, tài khoản); cần đổi thì sửa quy trình ([[rule-four-part-plan-approval]]).

**How to apply:** khi bắt đầu việc, Claude tra `process-tree.md`; khi kết thúc việc, Claude tự rà soát bằng câu "một phiên mới chỉ đọc GitHub có làm ra đúng kết quả này không?" (`working-standards.md` mục 4 "Cuối việc"). Công cụ kiểm tra `automation/check-process-tree.py` chặn việc đẩy lên GitHub khi quy trình thiếu file / "Tiêu chí nghiệm thu" hoặc skill không có quy trình. Nguồn của luật: `process-tree.md`, `AGENTS.md` luật một GitHub công khai giữ toàn bộ bộ não, `working-standards.md` mục 1 "Đầu việc" và 4. Liên quan
[[rule-four-part-plan-approval]], [[knowledge-base-github-source-of-truth]].

Gốc: khối 2 (Hành động) của root-thinking.md — cùng một quy trình gốc thì mọi phiên, mọi máy, mọi người ra cùng một kết quả.
