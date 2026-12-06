---
description: "Quy trình đổi một câu quy trình sau khi David xác nhận hai lần (mã A16): hỏi hai lần theo luật xác nhận hai lần, tìm mọi nơi chép câu, viết lại đúng nguyên văn câu đã đọc ở lần xác nhận thứ hai, sửa mã và máy canh cho khớp, thử bằng dữ liệu giả lập đủ trường hợp sát biên, Codex soát tới Đạt (Codex hết hạn mức thì tác tử phụ mới thay), đẩy GitHub."
---

# Đổi một câu quy trình sau khi David xác nhận hai lần (quy trình đổi câu quy trình, mã A16)

Viết thành quy trình ngày 05/12/2026 sau hai lần làm cùng loại việc có phiếu chấm đạt: thêm phần giải pháp chuẩn bị sẵn vào quy trình bốn bước (phiếu `~/Documents/1-career/process-changes/prepared-solutions-2026-12-05`) và đổi trang tổng ba phạm trù sang ba thẻ Thị trường, Tài chính, Đối tác (phiếu `~/Documents/1-career/three-category-dashboard/partner-tab-2026-12-05`). Luật gốc: luật xác nhận hai lần trước khi đổi quy trình trong [AGENTS.md](../../AGENTS.md).

## Khi nào dùng

- David yêu cầu một điều khác quy trình hiện hành (ví dụ: "tab con người chuyển thành Đối tác", "thêm giải pháp chuẩn bị sẵn vào quy trình").
- Câu quy trình đổi kéo theo đổi mã, trang, bot hay máy canh đang chạy theo câu cũ.

## Đầu vào

- Lời yêu cầu nguyên văn của David.
- Câu quy trình hiện hành và nơi gốc của câu đó (thường là `knowledge-base/business-model.md`, `skills/working-standards.md`, `process-tree.md` hoặc tệp quy trình của nhánh).

## Các bước

1. **Tìm câu hiện hành và mọi nơi chép:** `grep -rn "<cụm từ đặc trưng>" --include=*.md --include=*.py --include=*.html .` trong repo, thêm luật của bot (`automation/notebook-bot/bot-rules.md`, `bot-rules.draft.md`), ghi nhớ trong `knowledge-base/memory/`, `status-report.md` và sổ xử lý sự cố của công cụ liên quan. Ghi danh sách tệp vào phiếu việc.
2. **Lần hỏi thứ nhất:** chỉ ra quy trình đang định gì, yêu cầu khác ở đâu, hỏi David có muốn đổi quy trình không. Điểm nào David chưa nói (ngưỡng, tên gọi, ai ghi dữ liệu) thì đưa đề xuất đứng đầu kèm lý do, theo cách hỏi ở [skills/requirements-gathering/SKILL.md](../../skills/requirements-gathering/SKILL.md).
3. **Lần hỏi thứ hai:** đọc lại đúng câu quy trình sẽ được viết, kèm các đề xuất ở bước 2, hỏi xác nhận lần cuối. Chưa đủ hai lần xác nhận thì làm theo quy trình hiện hành.
4. **Viết lại câu ở mọi nơi chép:** dùng đúng nguyên văn câu đã đọc ở lần hỏi thứ hai; sửa thẳng câu cũ, không để hai bản cùng tồn tại; ghi nhớ của luật đó thêm một dòng ngày và lời David.
5. **Sửa mã và máy canh cho khớp:** mã, trang, luật của bot, bản tóm tắt sáng, bộ kiểm; giữ nguyên phần cũ mà câu mới không nhắc tới (luật thêm việc không phá việc cũ).
6. **Thử bằng dữ liệu giả lập:** dựng sổ giả trong thư mục tạm của phiên, đặt biến môi trường trỏ tới sổ giả (ví dụ `NOTEBOOK_DIRECTORY=<thư mục> PORT=8791`), thêm sẵn các trường hợp sát biên ngay từ đầu: ngày không có thật, năm nhuận, dòng sửa ghi sau dòng cũ, hai mục cùng tên khác ngày, câu kể chuyện có ngày, sát hạn và chạy bù. Chạy cả dữ liệu thật để chắc trang không lỗi.
7. **Codex soát chỉ đọc:** `bash automation/ai-team/codex-review.sh automation <tệp yêu cầu> <thư mục kết quả> 900`; tệp yêu cầu ghi câu quy trình mới, tiêu chí nghiệm thu, phạm vi dữ liệu đúng dạng. Mỗi lượt Claude kiểm lại từng phát hiện: lỗi thật thì sửa và thêm vào sổ giả; điều đúng thiết kế thì ghi rõ vào tệp yêu cầu ở lượt sau. Lặp tới khi Codex trả đúng "Đạt". Codex hết hạn mức thì giao một tác tử phụ mới, không mang kết luận của phiên chính, soát cùng tệp yêu cầu, theo bảng phân vai đội AI; lặp tới khi tác tử đó trả đúng "Đạt".
8. **Khởi động lại dịch vụ đang chạy** (ví dụ `launchctl kickstart -k gui/$(id -u)/<nhãn>`), kiểm trang trả mã 200, đợi một phút rồi kiểm bản luật của bot đã chép đúng.
9. **Đẩy GitHub:** commit đúng các tệp của việc này (không gom tệp của phiên khác), `bash automation/sync.sh --push`.

## Điểm duyệt

- Chính là điểm xác nhận hai lần khi yêu cầu khác quy trình (bước 2 và bước 3); không có điểm duyệt kế hoạch bốn phần riêng.
- Câu đụng tới thông tin về David, màu chủ đạo, chữ ký nhận diện thì thêm điểm duyệt thông tin về David.

## Tiêu chí nghiệm thu

- Lời xác nhận hai lần của David được ghi nguyên văn trong phiếu việc.
- `grep` câu cũ trong repo trả 0 chỗ (trừ sổ quyết định và ghi nhớ ghi lịch sử).
- Sổ giả lập cho ra đúng kết quả ở mọi trường hợp sát biên đã liệt kê.
- Codex lượt cuối trả đúng "Đạt" (Codex hết hạn mức thì tác tử phụ mới thay Codex, theo bảng phân vai đội AI, lượt cuối trả đúng "Đạt"); `bash automation/post-task-review.sh` đạt.
- Dịch vụ đang chạy dùng mã mới (trang trả mã 200, dữ liệu thật hiện đúng).

## Lỗi hay gặp

- Không đưa sẵn trường hợp sát biên vào sổ giả ở lượt đầu thì Codex cần nhiều lượt (lần đổi trang tổng ngày 05/12/2026 cần sáu lượt cho phần thẻ Đối tác: dòng ghi thông tin bị tính là lần liên lạc, ngày sinh cũ không bị thay, tên dịp chứa chữ sinh nhật).
- Trang đọc dữ liệu tự do nên phải quy định dạng dòng trong luật của bot và chỉ đọc dòng đúng trọn dạng; câu tự do sai dạng thì bỏ qua, không đoán.
- Gán dữ liệu cho người qua tên viết tự do (tên ngắn như "An", hai người cùng tên khác nhóm, tên nằm trong ngoặc) làm Codex cần nhiều lượt (lần thêm danh sách mọi đối tác ngày 05/12/2026 cần mười một lượt): đưa sẵn các dạng này vào sổ giả ở lượt đầu, và so kết quả trên dữ liệu thật trước và sau mỗi lần sửa để không làm hỏng trường hợp đang đúng.
- Đặt lệnh vào biến của zsh rồi gọi biến sẽ lỗi "no such file or directory": viết đủ lệnh.
