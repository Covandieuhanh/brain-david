---
name: weekly-packaging
description: Đóng nguyên liệu tuần thành sản phẩm bán được và gói đào tạo (skill productize, Việc 2 (đóng gói sáng thứ 6)).
compact-load: yes
---

Làm việc trong thư mục /Users/moon/Documents/brain-david. Chạy skill productize, Việc 2 (đóng gói sáng thứ 6): đọc skills/working-standards.md và skills/productize/SKILL.md rồi làm đúng từng bước. Trước khi đóng gói, chạy Việc 1 (phân loại mỗi đêm) một lượt nếu đêm qua chưa chạy (python3 -I automation/data-collection/collect.py rồi phân loại). Bài phễu chỉ là nháp, không đăng, không gửi tin cho ai ; báo cáo chỉ ghi vào sổ báo cáo bằng bash automation/notebook-bot/report.sh --log-only (luật báo gọn, việc cần David quyết ghi sau "Chờ anh:" để tin tổng kết tuần tối thứ 6 đọc). Phiếu tuần lên GitHub phải ẩn danh. Cuối việc đẩy GitHub bằng bash automation/sync.sh --push. Trả lời tiếng Việt, ngắn. Cuối cùng cập nhật Claude Code (máy đã tắt tự cập nhật, David 17/11): chạy claude update; có bản mới thì thêm vào tin báo cáo một dòng "Claude Code lên bản <số>: lần mở tới macOS hỏi quyền thư mục Tài liệu một lần, anh bấm Cho phép".
