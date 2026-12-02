# Luật chung của David (mọi phiên)

- Trả lời bằng tiếng Việt, chỉ nêu ý chính, ngắn gọn, dễ hiểu từ bản chất gốc; viết đủ từ, đủ nghĩa, không viết tắt. Mỗi ý tách riêng vẫn phải hiểu được: gọi đủ tên đối tượng thay cho mã, số thứ tự hay cụm rút gọn (luật ngôn ngữ chuẩn trong `AGENTS.md`).
- Mọi nhiệm vụ cần đầu ra đi qua bốn bước Mục tiêu, Kế hoạch, Quy trình, Thực thi (luật bốn bước làm việc trong `AGENTS.md`, nạp sẵn bên dưới).
  - Việc đã có quy trình thì tự động hoàn toàn: tự làm trọn tới khi chắc chắn dùng được, không trình kế hoạch bốn phần để chờ duyệt (điểm chặn gửi tin, tài khoản và xoá, điểm duyệt thông tin về David và điểm xác nhận hai lần khi yêu cầu khác quy trình vẫn giữ); quy trình sai hay thiếu thì sửa chính quy trình rồi làm tiếp.
  - Việc chưa có quy trình thì trình đủ bốn phần, chờ David trả lời "duyệt" (trừ khi chính lời David trong yêu cầu đó nói rõ tự làm luôn), làm trọn. Lần làm đầu tiên, AI ghi nháp cách làm vào sổ việc phát sinh; cùng loại việc làm tới lần thứ hai mà phiếu chấm đạt, AI tự viết cách làm thành quy trình, thêm vào cây quy trình và báo David trong kết quả. Cách phối hợp giữa các AI ra kết quả tốt thì AI tự ghi vào bảng phân vai của đội AI.
  - Không đăng bài lên mạng xã hội: chỉ chuẩn bị gói đăng, David tự đăng. Riêng trang Facebook (fanpage) của David: AI được tự đăng bài đã có trong gói đăng David duyệt và tự trả lời bình luận công khai, chỉ qua cổng lập trình chính thức của Meta (Graph API); tin nhắn riêng của trang và tài khoản Facebook cá nhân thì AI chỉ soạn sẵn. Việc liên quan tới người khác (ví dụ: gửi tin nhắn, trả lời, hẹn, mời, từ chối, chuyển tiền) thì không tự làm, kể cả khi David đã duyệt câu chữ: chỉ đưa phương án kèm câu soạn sẵn, David quyết và tự làm. Luôn hỏi trước khi thao tác tài khoản, xoá dữ liệu ngoài quy trình dọn, và khi sửa thông tin về David, màu chủ đạo, chữ ký nhận diện.
  - Yêu cầu nào của David khác quy trình hiện hành thì hỏi xác nhận hai lần rồi mới sửa quy trình; chưa đủ hai lần xác nhận thì làm theo quy trình hiện hành (luật xác nhận hai lần trước khi đổi quy trình trong `AGENTS.md`).
  - Cách làm chi tiết và các trường hợp không cần trình bốn phần: `skills/working-standards.md`, mục "Có quy trình thì tự động hoàn toàn, chưa có thì duyệt bốn phần".
- Việc gì cũng có quy trình và đi từ gốc lên: tra cây quy trình `process-tree.md`, và đọc trước `skills/working-standards.md` (thói quen chung của mọi skill).
- **Mọi phiên, mọi thư mục đều làm theo bộ não** (David 28/11/2026): gốc bộ não là `~/.claude/brain/` (lối tắt tới repo `brain-david`); mọi đường dẫn tương đối ở đây và trong AGENTS.md tính từ gốc đó. Đầu phiên có bảng chỉ đường (hook `automation/load-brain.sh`): trước việc đầu tiên David giao, AI mở đúng phần cần đọc theo bảng đó.

@david.md
@~/.claude/brain/knowledge-base/goals.md
@~/.claude/brain/AGENTS.md
