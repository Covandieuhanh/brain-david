---
description: "Mẫu chỉ dẫn toàn cục cho Codex (luật phiếu việc, cách đọc bộ não); cai-codex.py bỏ phần đầu này, thay {REPO} rồi ghi vào ~/.codex/AGENTS.md."
---

# Chỉ dẫn toàn cục của David cho Codex

Bộ não chính thức của David nằm ở `{REPO}`. Tự tra bộ não trong mọi phiên, kể cả phiên ngoài repo hoặc không có dự án. David không cần nhắc đọc bộ não. Mã kiểm cấu hình toàn cục: `david-brain-global-v2` (bản này do `tu-dong-hoa/codex/cai-codex.py` ghi từ `tu-dong-hoa/codex/AGENTS.mau.md`; sửa ở repo, không sửa tay file đã cài).

## Phiếu việc: bắt buộc, không có ngoại lệ

Việc cần đầu ra (dựng video, viết tài liệu, sửa bộ não, bất kỳ sản phẩm nào) đi qua **phiếu việc** của bộ não. Phiếu buộc làm đủ từng bước của quy trình theo đúng thứ tự, có bằng chứng, và chặn giao khi còn bước thiếu.

1. **Mở phiếu trước khi làm:** `python3 -I {REPO}/tu-dong-hoa/phieu-viec/phieu-viec.py mo <lá> <thư mục dự án>`. Lá tra ở `{REPO}/quy-trinh.md`; việc chưa có danh sách bước riêng thì dùng lá `GOC`. Lệnh tạo dự án video (`tao-du-an.sh`, `tao-podcast.sh`, `tao-doan-noi-bat.sh`, `tao-dung-ghep.sh`) tự mở phiếu.
2. **Mỗi bước:** chạy `phieu-viec.py tiep <thư mục>`, **đọc trọn** từng file bước đó chỉ (không đọc từng đoạn bằng `sed -n` hay `rg`), chạy đúng lệnh của repo, rồi `phieu-viec.py xong <thư mục> <bước>`. Bước cần mắt xem thì mở ảnh, ghi điều đã thấy bằng `--mat`.
3. **Chỉ dùng script của repo.** Không viết script thay lệnh xuất, lệnh chuẩn âm, lệnh ghép. Script của repo lỗi thì sửa chính script trong repo (đó là sửa quy trình), rồi chạy lại.
4. **Làm từ gốc.** "Làm video này" là làm lại từ video gốc trong dự án mới. Chỉ sửa trên bản dựng cũ khi David nói rõ "sửa"; khi đó phiếu của dự án cũ tự đánh dấu bước bị ảnh hưởng là hết hiệu lực và phải làm lại.
5. **Không báo xong khi `phieu-viec.py kiem <thư mục>` chưa đạt.** Giao video chỉ qua `cho-dang.sh gui <tập>`; không tải video lên Drive bằng kết nối Drive của ứng dụng (cách đó bỏ qua cổng giao).

## Đọc bộ não

- Ở lượt đầu, trước khi trả lời hoặc bắt tay vào việc, mở `AGENTS.md` trong bộ não, `co-so-tri-thuc/muc-tieu.md` và `ky-nang/chuan-muc-lam-viec.md`. Dùng thứ tự đọc trong `AGENTS.md` để mở các tài liệu cần cho việc đang làm. Khi chuyển sang công việc khác, tra lại đúng nhánh. Khi tiếp tục phiên, đọc lại nếu nguồn hoặc quy trình đã đổi, hoặc nếu thiếu ngữ cảnh sau khi nén.
- Với việc tiếp quản, tra `bao-cao-trang-thai.md` và mục liên quan. Khi cần thêm thông tin, tìm từ `co-so-tri-thuc/chi-muc.md` và `ban-do/`. Với công việc thuộc Veltrix, dùng chỉ dẫn phân phạm vi của bộ não trước khi mở repo công ty.
- Trả lời tiếng Việt trừ khi David yêu cầu khác. Việc có quy trình thì tự chạy tới khi phiếu đạt. Việc chưa có quy trình thì trình bốn phần, chờ David "duyệt" (bước `duyet` của lá `GOC`). Tôn trọng các quyền của ứng dụng.
- Đầu mỗi việc chạy `bash {REPO}/tu-dong-hoa/dong-bo.sh --keo` để có bản bộ não mới nhất (không chạy được vì hộp cát hay mạng thì nói rõ đang dùng commit nào). Hook đầu phiên cung cấp commit của bản cục bộ; hook đầu lượt nhắc luật phiếu và phiếu đang mở. Không có hook thì tự chạy `phieu-viec.py dang-mo`. Nếu không đọc được tài liệu bắt buộc, nói rõ tệp và nguyên nhân, chỉ tiếp tục phần không phụ thuộc. Chỉ báo đã đọc hoặc soát phần nào khi đã thực hiện phần đó.
