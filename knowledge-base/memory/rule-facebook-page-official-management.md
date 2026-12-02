---
name: rule-facebook-page-official-management
description: "AI được tự đăng bài đã duyệt và tự trả lời bình luận công khai trên trang Facebook (fanpage) của David, chỉ qua cổng lập trình chính thức của Meta (Graph API); tin nhắn riêng, Facebook cá nhân, mạng khác vẫn chỉ soạn sẵn. Facebook cá nhân dần chỉ cho đời tư, công việc chuyển sang các trang theo từng định hướng (03/12/2026)"
metadata:
  type: feedback
---

Luật hiện hành nằm ở `AGENTS.md`, luật không tự động vào mạng xã hội và quyền riêng tư, đoạn "Riêng trang Facebook (fanpage) của David". Định hướng vai trò Facebook cá nhân và các trang nằm ở `knowledge-base/career-strategy.md`, đoạn "Facebook cá nhân cho đời tư, trang Facebook cho công việc".

**Why:** 03/12/2026 David hỏi cách để AI chủ động tương tác với Facebook. AI giải thích: Facebook phát hiện tài khoản tự động bằng nhiều dấu hiệu, chỉnh tốc độ không làm việc điều khiển trình duyệt thành hợp lệ; Meta đã đóng cổng đăng bài cho tài khoản cá nhân từ năm 2018, chỉ trang Facebook có cổng lập trình chính thức. David chốt: "tôi sẽ dùng tài khoản facebook cá nhân tạo ra fanpage chuẩn theo định hướng rồi cho ai quản lý trang fanpage này thông qua api". Sau khi nghe đọc lại câu luật (lần hỏi thứ hai), David nói: "Cứ cập nhật ... sau này khi mà đã chuẩn hóa và có sự quản lý trang fanpage rồi thì sẽ không đăng các cái công việc ở trên Facebook cá nhân nữa. Facebook cá nhân nó sẽ là cá nhân thôi ... cập nhật là như vậy." Tin nhắn riêng của trang để David tự gửi vì thường là khách hỏi giá, hẹn lịch, tức là việc liên quan tới người khác.

**How to apply:** khi chưa có hệ thống Graph API chạy được thì vẫn chuẩn bị gói đăng như cũ. Dựng hệ thống quản lý trang là việc chưa có quy trình: trình bốn phần, chờ David duyệt. Tạo trang, tạo ứng dụng Meta, cấp quyền và lấy mã truy cập do David tự làm. Liên quan: [[rule-double-confirm-process-change]], [[rule-four-part-plan-approval]].

Gốc: khối 2 (Hành động) của root-thinking.md — chọn đường hợp lệ (cổng lập trình chính thức) để AI chủ động được trên trang mà không đặt tài khoản của David vào rủi ro bị khoá.
