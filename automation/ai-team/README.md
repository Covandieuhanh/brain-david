---
description: "Quy trình đội AI (mã A14): dùng ba gói Claude Max, ChatGPT Plus có Codex, Google AI Plus có Gemini và NotebookLM như một đội; Claude Code là đầu mối giao việc, kiểm và tổng hợp; giao Codex soát chỉ đọc qua codex-review.sh; bàn giao khi đổi tài khoản Claude."
---

# Đội AI: một đầu mối, nhiều gói (quy trình đội AI, mã A14)

David duyệt ngày 29/11/2026 ("Duyệt" cho kế hoạch dùng ba gói AI như một đội và chuẩn bị đổi tài khoản Claude).

## Khi nào dùng

- Một việc cần năng lực mà gói khác làm tốt hơn hoặc cần một lượt kiểm độc lập.
- David nói "giao Codex soát", "nhờ Gemini tìm", "đối chiếu bằng NotebookLM", "dùng đội AI", "tối ưu các gói AI".
- Đổi tài khoản Claude, ChatGPT hoặc Google trên Mac chính.

## Đầu vào

- Việc đã có mục tiêu và tiêu chí đạt (phiếu việc đã mở theo quy trình phiếu việc, mã A10).
- Gói đang có: Claude Max (Claude Code, app Claude), ChatGPT Plus (app ChatGPT có Codex, ChatGPT trên Chrome), Google AI Plus (Gemini và NotebookLM trên Chrome).

## Phân vai

| Công cụ | Gọi khi | Cách gọi |
|---|---|---|
| Claude Code | Việc nhiều bước, cần đọc bộ não, phối hợp đầu ra, nghiệm thu | Đầu mối mặc định: nhận việc, giao phần cần hỗ trợ, kiểm, tổng hợp |
| Codex | Soát kỹ thuật độc lập; sau này sửa mã, chạy kiểm thử | `bash automation/ai-team/codex-review.sh` (chỉ đọc). Giao quyền ghi chỉ khi David duyệt riêng |
| ChatGPT (Chrome) | Tạo ảnh, thử phương án trình bày, đọc thử như người dùng | Claude viết yêu cầu đủ ngữ cảnh và nêu đầu ra cần lấy về; David dán, hoặc Claude in Chrome làm khi David bật |
| Gemini (Chrome) | Nghiên cứu bên ngoài, tìm nguồn mới, khảo sát phương án | Như trên; kết quả về thì Claude kiểm nguồn trước khi dùng |
| NotebookLM (Chrome) | Đối chiếu sách, tài liệu, biên bản, truy lại đoạn gốc | Mở đúng bộ nguồn của việc; yêu cầu trả nhận định kèm đoạn dẫn và vị trí |

Việc đơn giản chỉ cần một công cụ: Claude tự làm, không giao cho có.

## Các bước

1. **Chọn công cụ theo phần khó nhất của việc** (bảng phân vai). Claude đủ năng lực thì tự làm.
2. **Giao một phần việc rõ:** mục tiêu, dữ liệu được dùng, phạm vi thao tác, đầu ra cần trả, tiêu chí đạt. Với Codex: chép [mẫu yêu cầu soát](review-request-template.md) vào thư mục phiếu việc, điền, rồi chạy:
   `bash automation/ai-team/codex-review.sh <thư mục cần soát> <tệp yêu cầu> <thư mục kết quả>`
   Script tự tìm Codex (đường dẫn lệnh, hoặc đi kèm app ChatGPT trên macOS), dùng phiên đăng nhập sẵn có, chạy `codex exec --sandbox read-only`, ghi thời gian, token và trạng thái vào `codex-runs.tsv`.
3. **Kiểm lại trước khi báo David:** Claude mở đúng `tệp:dòng` của từng phát hiện, giữ phát hiện có bằng chứng, bỏ phát hiện sai và ghi lý do. Kết quả là bằng chứng cho bước liên quan trên phiếu việc.
4. **Trạng thái gián đoạn** (mã thoát của script): không tìm thấy Codex (3) · chưa đăng nhập (4, David tự đăng nhập) · hết hạn mức (5, Claude tự làm tiếp) · quá giờ (6, chia nhỏ yêu cầu) · lỗi khác (7, đọc `codex-log.txt`). Phần đã làm giữ nguyên.
5. **Ghi số đo** vào [nhật ký thử đội AI](../../projects/ai-team/trial-log.md) khi thử cách vận hành mới: phát hiện có bằng chứng, thời gian, số lần David can thiệp, token hoặc hạn mức hiển thị.

## Đổi tài khoản Claude

Nguồn duy nhất của các bước: [setup-guide.md](../../setup-guide.md), mục đổi tài khoản. Sau khi đăng nhập tài khoản mới, chạy `bash automation/check-accounts.sh` (đã gồm dòng kiểm Codex). Codex, ChatGPT, Gemini, NotebookLM dùng tài khoản riêng của OpenAI và Google, không bị ảnh hưởng khi đổi tài khoản Claude.

## Điểm duyệt

- Điểm duyệt gửi tin, tài khoản và xoá: đăng nhập, đổi gói, bật quyền tài khoản cho bất kỳ AI nào thì David tự làm; đề xuất phát sinh phí thì David chốt.
- Giao Codex quyền ghi tệp (`--sandbox workspace-write`) lần đầu: David duyệt riêng.
- Không có điểm duyệt kế hoạch bốn phần cho lượt soát chỉ đọc.

## Xong khi

- `codex-review.sh` trả trạng thái "đạt" và có `codex-answer.md`.
- Claude đã kiểm từng phát hiện và ghi giữ hay bỏ kèm lý do.
- Lượt thử cách vận hành mới có một dòng trong `projects/ai-team/trial-log.md`.

## Kiểm gì

- `bash -n automation/ai-team/codex-review.sh` đạt; `check-ai-independence.py` đạt.
- Không phát hiện nào được báo David khi Claude chưa mở đúng vị trí để xác nhận.

## Lỗi hay gặp

- Lệnh `codex` không có trong đường dẫn lệnh khi Codex chỉ cài qua app ChatGPT: script tự tìm trong app; muốn chỉ định thì đặt biến `CODEX_BIN`.
- Nhật ký Codex chứa nội dung tệp đã đọc, nên chữ "rate limit" trong tệp không được coi là hết hạn mức khi lượt chạy đã đạt.
