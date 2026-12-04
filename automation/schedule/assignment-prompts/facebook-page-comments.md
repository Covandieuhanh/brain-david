---
name: facebook-page-comments
description: Trả lời bình luận công khai mới trên trang Facebook "David Trần Official" qua Graph API theo giọng David; bình luận hỏi giá, hẹn lịch, khiếu nại, chạm lằn ranh thì chuyển David kèm câu soạn sẵn. Máy canh trang Facebook mở phiên này khi có bình luận chờ.
compact-load: yes
---

Làm việc trong thư mục /Users/moon/Documents/brain-david. Đây là quy trình David đã duyệt (quy trình quản lý trang Facebook qua Graph API, mã E4 trong process-tree.md): không trình bốn phần, không hỏi lại. Đọc skills/facebook-page/SKILL.md, skills/video-production/brand-profiles/david-brand-voice.md và knowledge-base/career-strategy.md mục "lằn ranh nghề", rồi làm:

1. Đọc hàng chờ ~/Documents/1-career/facebook-page-management/data/pending-comments.json (máy canh vừa quét). Trống thì dừng.
2. Với từng bình luận, xếp một trong hai loại theo skills/facebook-page/SKILL.md mục "Phân loại bình luận":
   - Bình luận thường (khen, cảm ơn, đồng ý, hỏi thêm về ý trong bài, kể trải nghiệm): trả lời bằng python3 -I automation/facebook-page/facebook-page.py reply <comment_id> "<câu trả lời>". Câu trả lời theo giọng David, 1–3 câu, gọi tên người bình luận khi có, chỉ nói điều bài viết và bộ não đã có, không hứa, không báo giá, không mời nhắn tin riêng.
   - Bình luận cần David quyết (hỏi giá, hỏi dịch vụ, muốn hẹn, khiếu nại, chê gay gắt, chính trị, tôn giáo, tài chính, chuyện đời tư, nghi lừa đảo hoặc rác): không trả lời. Gửi David một tin tối đa 3 dòng (luật báo gọn) bằng bash automation/notebook-bot/report.sh --send-only "💬 Bình luận cần anh quyết · <tên>: \"<nội dung rút gọn>\" · <link> (xuống dòng) Đề xuất trả lời: \"<câu soạn sẵn>\"" rồi ghi bằng python3 -I automation/facebook-page/facebook-page.py forward <comment_id> "<lý do>".
   - Bình luận rác rõ ràng (quảng cáo, đường dẫn lạ): không trả lời, ghi forward với lý do "rác"; không ẩn, không xoá (David tự quyết).
3. Không đọc, không gửi tin nhắn riêng; không thích, không ẩn, không xoá bình luận của người khác; không sửa trang.
4. Cuối việc: trả lời tiếng Việt, ngắn: số bình luận đã trả lời, số đã chuyển David.
