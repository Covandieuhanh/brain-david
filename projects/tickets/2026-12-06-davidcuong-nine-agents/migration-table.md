# Bảng chuyển từ bộ não cũ sang bộ não davidcuong

Bảng này gộp sáu bảng kiểm kê trong `research/`. Từng dòng chi tiết (mục, nguồn, ông chủ, giữ hay gộp hay bỏ, lý do, có xác nhận hai lần không) nằm ở bảng kiểm kê gốc; bảng này chỉ chốt nơi đến và các quyết định cần David Cường.

## Nơi đến theo nhóm

| Nhóm của bộ cũ | Bảng kiểm kê | Nơi đến trong bộ mới |
|---|---|---|
| Sáu luật, cây quy trình, chuẩn mực làm việc | `research/1-core-rules.md` | Luật chung vào `AGENTS.md` (điều lệ trưởng phòng); mỗi quy trình vào `team/<ông>/processes/` theo `research/official-role-assignment-nine-agents.md` |
| Hồ sơ David, mô hình kinh doanh, ghi nhớ | `research/2-profile-and-memory.md` | `profile/davidcuong.md`, `profile/business-model.md`; ghi nhớ thành bài học của đúng ông (`team/<ông>/lessons.md`) |
| Skill video, kho hiệu ứng, bộ nhận diện | `research/3-video-skills.md` | `team/03-marketing/` (quy trình dựng, bộ nhận diện, kho hiệu ứng); script render vào `team/06-operations/` |
| Skill khác (giao diện, trình duyệt, tin nhắn, tự học, đóng gói) | `research/4-other-skills.md` | Thư mục của ông chủ theo bảng phân vai chính thức |
| Script, phiếu việc, bot, lịch | `research/5-automation.md` | `team/06-operations/` |
| Hình mẫu | `research/6-role-models.md` | `team/05-research-and-development/role-models/` |
| Hình mẫu đội tác tử | `research/7-multi-agent-role-models.md` | Tám chỉnh trong `research/official-role-assignment-nine-agents.md` |

## Bỏ không cần hỏi (không có xác nhận hai lần giữ, hoặc là rác, hoặc sinh lại được)

Tên "sáu luật" đánh số; script chuyển máy cũ (`migrate-*.py`, `migrate-device.sh`); dòng chờ quyết quá hạn trong báo cáo trạng thái; lưu trữ bot Điều hành cũ (lịch `com.david.operations-bot` trỏ tệp không còn); lưu trữ và bản nháp của bot Sổ nhớ; bản nén mã nguồn 1,9 MB; công cụ đo truy xuất; bảng đổi tên, chỉ mục, bản đồ chủ đề (sinh lại); ghi nhớ đã lưu trữ; sổ quyết định của từng skill (còn trong lịch sử git); tệp biên dịch Python, `package-lock.json` trùng; khuôn ghép cũ; phần đăng qua Meta Business Suite (đã thay bằng Graph API); tên cũ "David Trần Official"; chữ "Sang Huỳnh" và cụm "hai lĩnh vực" còn sót.

## Viết lại khi chuyển (không bỏ luật)

- Câu "Claude không đăng" ở luật chung của video, quy trình phân phối nhiều kênh, khối phát hành 19 và khối hộp thư 20: viết lại khớp ba ngoại lệ đăng.
- Câu "chỉ dùng tác tử phụ khi David cho phép" ở cách làm từng bước: thay bằng luật giao việc của trưởng phòng cho chín ông.
- Cụm "lời mới nhất thắng" ở trục tri thức và ghi nhớ tự cải tiến: thay bằng luật xác nhận hai lần.
- Luật chép nhiều nơi (ba ngoại lệ đăng bài, bốn phần, ba hướng, khoảng cách dòng, tương phản, hoạ tiết dân gian, không thẻ cuối, nhịp chữ): mỗi luật chỉ còn một nơi.

## Cần David Cường quyết trước khi viết

Danh sách nằm ở câu trả lời gửi David Cường ngày 06/12/2026 (bước dừng của kế hoạch). Luật đã xác nhận hai lần không bỏ khi David Cường chưa trả lời.

## David Cường đã trả lời (06/12/2026)

1. Ngoại lệ video AI cho trang Facebook: bỏ; lần cuối David Cường trả lời "Theo đề xuất của bạn" cho câu hỏi gồm cả hai câu luật mới (06/12/2026).
2. Luật không dùng mod giao diện: bỏ, giữ câu "Không cài mod giao diện cho Claude Code."; lần cuối David Cường trả lời "Theo đề xuất của bạn" (06/12/2026).
3. Intro thương hiệu: chuyển sang bộ mới để tiện làm việc.
4. Chữ trên intro: chỉ "David Cường", bỏ "TRAINER".
5. `channel.json`: viết lại theo tên David Cường và hướng giải pháp công nghệ.
6. Hoa hồng đối tác: thoả thuận riêng từng người bên ngoài, không ghi vào tệp.
7. Lời mời bình luận một chữ: bỏ, xử lý sau.
8–10. Trang xem tài liệu, trang Từ trường số, bot nhận tin Sổ nhớ: các dự án nền tảng để nguyên, chỉnh sau.
11. Chín sổ, ba tác tử (Làm ra, Tìm và học, Nghiệm thu): David Cường "Theo đề xuất của bạn" (06/12/2026).
