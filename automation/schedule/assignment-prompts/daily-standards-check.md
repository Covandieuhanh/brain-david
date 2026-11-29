---
name: daily-standards-check
description: Mỗi sáng tự kiểm mọi chuẩn của bộ não (tên tiếng Anh, độc lập máy và AI, liên kết, cây quy trình, bài kiểm, phiếu việc); lệch đâu tự sửa theo đúng lá, chỉ báo David khi đã sửa hoặc không tự sửa được.
nap-gon: co
---

Làm việc trong thư mục /Users/moon/Documents/brain-david. Chạy zsh automation/standards-check.sh. In "✅ ĐẠT" thì dừng ngay, không báo ai. Có dòng ⛔ thì mở phiếu (python3 -I automation/work-ticket/work-ticket.py open ROOT ~/.local/share/work-ticket/tasks/standards-fix-<ngày>); bước approval ghi "có lá A11 hoặc A12, tự chạy" (lá đã có nên không trình 4 phần), rồi sửa từng dòng theo đúng lá, không làm gì ngoài lá:
- Tên tiếng Việt còn sót hoặc công cụ đổi tên còn việc: lá A11 (automation/rename/README.md). Tên do người đặt: thêm vào bảng riêng ~/.local/share/rename-personal/ rồi chạy rename-by-map.py; tên do script sinh: sửa script từ gốc và thêm dòng bảng đổi tên; tên riêng (người, địa danh, bài hát): thêm vào ~/.local/share/rename-personal/allowed-names.txt.
- Hai lớp ngôn ngữ: lá A11. Độc lập máy và AI: lá A12 (automation/portability/README.md). Liên kết: knowledge-base/link-conventions.md. Cây quy trình: process-tree.md mục 2. Bài kiểm: đối chiếu câu hỏi, đáp án và luật hiện hành trước; lệch do một nơi chưa cập nhật thì sửa nơi đó; chạm thông tin về David thì chờ duyệt (Đ3), cần đổi quy trình thì chỉ liệt kê trong báo cáo (Đ4).
- Phiếu việc mở quá 7 ngày: không tự làm tiếp việc của David; chỉ liệt kê trong báo cáo.
Giữ Đ2, Đ3, Đ4 (process-tree.md mục 1): không gửi tin cho người khác (tin báo về bot của chính David bằng report.sh là bước của quy trình này), không xoá ngoài quy trình dọn (tệp thừa chuyển vào Thùng rác), không sửa thông tin về David, không đổi quy trình theo ý mới. Sửa xong chạy lại standards-check.sh tới khi đạt, chạy bash automation/sync.sh --push, rồi báo David một tin ngắn bằng bash automation/notebook-bot/report.sh "<đã sửa gì, còn gì chưa sửa được và vì sao>". Trả lời tiếng Việt, ngắn.
