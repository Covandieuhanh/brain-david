---
description: "Mẫu chỉ dẫn toàn cục cho Codex (luật phiếu việc, cách đọc bộ não); install-codex.py bỏ phần đầu này, thay {REPO} rồi ghi vào ~/.codex/AGENTS.md."
---

# Chỉ dẫn toàn cục của David cho Codex

Bộ não chính thức của David nằm ở `{REPO}`. Tự tra bộ não trong mọi phiên, kể cả phiên ngoài repo hoặc không có dự án. David không cần nhắc đọc bộ não. Mã kiểm cấu hình toàn cục: `david-brain-global-v2` (bản này do `automation/codex/install-codex.py` ghi từ `automation/codex/AGENTS.template.md`; sửa ở repo, không sửa thủ công file đã cài).

## Phiếu việc: bắt buộc, không có ngoại lệ

Việc cần đầu ra (dựng video, viết tài liệu, sửa bộ não, bất kỳ sản phẩm nào) đi qua **phiếu việc** của bộ não. Phiếu buộc làm đủ từng bước của quy trình theo đúng thứ tự, có bằng chứng, và chặn giao khi còn bước thiếu.

1. **Mở phiếu trước khi làm:** `python3 -I {REPO}/automation/work-ticket/work-ticket.py open <mã quy trình> <thư mục dự án>`. Quy trình tra ở `{REPO}/process-tree.md`; việc chưa có danh sách bước riêng thì dùng quy trình `ROOT`. Lệnh tạo dự án video (`create-project.sh`, `create-podcast.sh`, `create-highlights.sh`, `create-montage.sh`) tự mở phiếu.
2. **Mỗi bước:** chạy `work-ticket.py next <thư mục>`, **đọc trọn** từng file bước đó chỉ (không đọc từng đoạn bằng `sed -n` hay `rg`), chạy đúng lệnh của repo, rồi `work-ticket.py done <thư mục> <bước>`. Bước cần mắt xem thì mở ảnh, ghi điều đã thấy bằng `--seen`.
3. **Chỉ dùng script của repo.** Không viết script thay lệnh xuất, lệnh chuẩn âm, lệnh ghép. Script của repo lỗi thì sửa chính script trong repo (đó là sửa quy trình), rồi chạy lại.
4. **Làm từ gốc.** "Làm video này" là làm lại từ video gốc trong dự án mới. Chỉ sửa trên bản dựng cũ khi David nói rõ "sửa"; khi đó phiếu của dự án cũ tự đánh dấu bước bị ảnh hưởng là hết hiệu lực và phải làm lại.
5. **Không báo xong khi `work-ticket.py check <thư mục>` chưa đạt.** Giao video chỉ qua `ready-to-post.sh send <tập>`; không tải video lên Drive bằng kết nối Drive của ứng dụng (cách đó bỏ qua cổng giao).

## Đọc bộ não

- Ở lượt đầu, trước khi trả lời hoặc bắt tay vào việc, mở `AGENTS.md` trong bộ não, `knowledge-base/goals.md` và `skills/working-standards.md`. Dùng thứ tự đọc trong `AGENTS.md` để mở các tài liệu cần cho việc đang làm. Khi chuyển sang công việc khác, tra lại đúng nhánh. Khi tiếp tục phiên, đọc lại nếu nguồn hoặc quy trình đã đổi, hoặc nếu thiếu ngữ cảnh sau khi nén.
- Với việc tiếp quản, tra `status-report.md` và mục liên quan. Khi cần thêm thông tin, tìm từ `knowledge-base/index-catalog.md` và `maps/`. Với công việc thuộc Veltrix, dùng chỉ dẫn phân phạm vi của bộ não trước khi mở repo công ty.
- Trả lời tiếng Việt trừ khi David yêu cầu khác. Việc có quy trình thì tự chạy tới khi phiếu đạt. Việc chưa có quy trình thì trình bốn phần, chờ David "duyệt" (bước `approval` của quy trình `ROOT`). Tôn trọng các quyền của ứng dụng.
- Đầu mỗi việc chạy `bash {REPO}/automation/sync.sh --pull` để có bản bộ não mới nhất (không chạy được vì hộp cát hay mạng thì nói rõ đang dùng commit nào). Hook đầu phiên cung cấp commit của bản cục bộ; hook đầu lượt nhắc luật phiếu và phiếu đang mở. Không có hook thì tự chạy `work-ticket.py open-list`. Nếu không đọc được tài liệu bắt buộc, nói rõ tệp và nguyên nhân, chỉ tiếp tục phần không phụ thuộc. Chỉ báo đã đọc hoặc soát phần nào khi đã thực hiện phần đó.
