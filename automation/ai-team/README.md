---
description: "Quy trình đội AI (mã A14): dùng ba gói Claude Max, ChatGPT Plus có Codex, Google AI Plus có Gemini và NotebookLM như một đội; Claude Code là đầu mối giao việc, kiểm và tổng hợp; giao Codex soát chỉ đọc qua codex-review.sh, giao Gemini CLI nghiên cứu chỉ đọc qua gemini-research.sh, ChatGPT, Gemini, NotebookLM trên web qua Claude in Chrome; bàn giao khi đổi tài khoản Claude."
---

# Đội AI: một đầu mối, nhiều gói (quy trình đội AI, mã A14)

David duyệt ngày 29/11/2026 ("Duyệt" cho kế hoạch dùng ba gói AI như một đội và chuẩn bị đổi tài khoản Claude).

## Khi nào dùng

- Một việc cần năng lực mà gói khác làm tốt hơn hoặc cần một lượt kiểm độc lập.
- David nói "giao Codex soát", "nhờ Gemini tìm", "đối chiếu bằng NotebookLM", "dùng đội AI", "tối ưu các gói AI".
- Đổi tài khoản Claude, ChatGPT hoặc Google trên Mac chính.

## Đầu vào

- Việc đã có mục tiêu và tiêu chí đạt (phiếu việc đã mở theo quy trình phiếu việc, mã A10).
- Gói đang có: Claude Max (Claude Code, app Claude), ChatGPT Plus (app ChatGPT có Codex, ChatGPT trên Chrome), Google AI Plus (Gemini CLI trong Terminal; Gemini, NotebookLM và Drive trên Chrome).
- Cài trên Mac chính: Codex đi kèm app ChatGPT; Gemini CLI cài bằng `npm install -g @google/gemini-cli` (gói chính chủ Google); tiện ích Claude in Chrome nối với Chrome đã đăng nhập ChatGPT, Gemini, NotebookLM.

## Phân vai

| Công cụ | Gọi khi | Cách gọi |
|---|---|---|
| Claude Code | Việc nhiều bước, cần đọc bộ não, phối hợp đầu ra, nghiệm thu | Đầu mối mặc định: nhận việc, giao phần cần hỗ trợ, kiểm, tổng hợp |
| Codex | Soát kỹ thuật độc lập; sau này sửa mã, chạy kiểm thử | `bash automation/ai-team/codex-review.sh` (chỉ đọc). Giao quyền ghi chỉ khi David duyệt riêng |
| Gemini CLI (Terminal) | Nghiên cứu bên ngoài có tìm Google, khảo sát phương án, đọc tệp dài trong một thư mục | `bash automation/ai-team/gemini-research.sh` (chỉ đọc, `--approval-mode plan`); kết quả về thì Claude kiểm nguồn trước khi dùng. Từ 30/11/2026 Google không cho tài khoản cá nhân dùng Gemini CLI (mã thoát 8): chỉ chạy được khi David tự đặt khoá API của Google AI Studio vào biến `GEMINI_API_KEY`; không có khoá thì giao nghiên cứu cho Gemini trên Chrome |
| ChatGPT (Chrome) | Tạo ảnh, thử phương án trình bày, đọc thử như người dùng | Claude in Chrome mở chatgpt.com trong một thẻ riêng, dán yêu cầu đủ ngữ cảnh, đọc kết quả về; tiện ích chưa nối thì David dán |
| Gemini (Chrome) | Việc cần giao diện web: Deep Research, tạo ảnh, Gem đã lưu | Như ChatGPT, ở gemini.google.com |
| NotebookLM (Chrome) | Đối chiếu sách, tài liệu, biên bản, truy lại đoạn gốc | Claude in Chrome mở notebooklm.google.com (chuyển sang notebook.google.com), mở đúng sổ nguồn của việc; yêu cầu trả nhận định kèm đoạn dẫn và vị trí. Không có dòng lệnh chính chủ nên không dùng công cụ ngoài để gọi |
| Drive, Google Docs | Lấy và lưu tệp của việc | Kết nối Drive sẵn có của Claude; không có thì Chrome |

Việc đơn giản chỉ cần một công cụ: Claude tự làm, không giao cho có.

## Các bước

1. **Chọn công cụ theo phần khó nhất của việc** (bảng phân vai). Claude đủ năng lực thì tự làm.
2. **Giao một phần việc rõ:** mục tiêu, dữ liệu được dùng, phạm vi thao tác, đầu ra cần trả, tiêu chí đạt. Với Codex: chép [mẫu yêu cầu soát](review-request-template.md) vào thư mục phiếu việc, điền, rồi chạy:
   `bash automation/ai-team/codex-review.sh <thư mục cần soát> <tệp yêu cầu> <thư mục kết quả>`
   Script tự tìm Codex (đường dẫn lệnh, hoặc đi kèm app ChatGPT trên macOS), dùng phiên đăng nhập sẵn có, chạy `codex exec --sandbox read-only`, ghi thời gian, token và trạng thái vào `codex-runs.tsv`.
3. **Kiểm lại trước khi báo David:** Claude mở đúng `tệp:dòng` của từng phát hiện, giữ phát hiện có bằng chứng, bỏ phát hiện sai và ghi lý do. Kết quả là bằng chứng cho bước liên quan trên phiếu việc.
   Với Gemini CLI: chép cùng mẫu, đổi phần đầu ra thành nhận định kèm đường dẫn nguồn, rồi chạy:
   `bash automation/ai-team/gemini-research.sh <thư mục làm việc> <tệp yêu cầu> <thư mục kết quả>`
   Script dùng phiên đăng nhập Google đã lưu, chạy `gemini --approval-mode plan -o json`, ghi `gemini-answer.md` và dòng vào `gemini-runs.tsv`.
   Với ChatGPT, Gemini, NotebookLM trên web: mỗi lượt một thẻ Chrome riêng, chỉ gõ yêu cầu và đọc kết quả; với Gemini bật "Cuộc trò chuyện tạm thời" để lượt thử không vào lịch sử; không đổi cài đặt tài khoản, không xoá cuộc trò chuyện hay sổ nguồn có sẵn, đóng thẻ khi xong.
4. **Trạng thái gián đoạn** (mã thoát của hai script): không tìm thấy công cụ (3) · chưa đăng nhập (4, David tự đăng nhập) · hết hạn mức (5, Claude tự làm tiếp) · quá giờ (6, chia nhỏ yêu cầu) · lỗi khác (7, đọc `codex-log.txt` hoặc `gemini-log.txt`) · Google không cho tài khoản dùng Gemini CLI (8, chỉ `gemini-research.sh`; chuyển sang Gemini trên Chrome). Phần đã làm giữ nguyên.
5. **Ghi số đo** vào [nhật ký thử đội AI](../../projects/ai-team/trial-log.md) khi thử cách vận hành mới: phát hiện có bằng chứng, thời gian, số lần David can thiệp, token hoặc hạn mức hiển thị.

## Đổi tài khoản Claude

Nguồn duy nhất của các bước: [setup-guide.md](../../setup-guide.md), mục đổi tài khoản. Sau khi đăng nhập tài khoản mới, chạy `bash automation/check-accounts.sh` (đã gồm dòng kiểm Codex). Codex, ChatGPT, Gemini, NotebookLM dùng tài khoản riêng của OpenAI và Google, không bị ảnh hưởng khi đổi tài khoản Claude.

## Điểm duyệt

- Điểm duyệt gửi tin, tài khoản và xoá: đăng nhập, đổi gói, bật quyền tài khoản cho bất kỳ AI nào thì David tự làm; đề xuất phát sinh phí thì David chốt.
- Giao Codex quyền ghi tệp (`--sandbox workspace-write`) lần đầu: David duyệt riêng.
- Không có điểm duyệt kế hoạch bốn phần cho lượt soát chỉ đọc.

## Xong khi

- Script của công cụ đã giao trả trạng thái "đạt" (`codex-answer.md` hoặc `gemini-answer.md`), hoặc lượt trên Chrome có kết quả chép về thư mục phiếu việc.
- Claude đã kiểm từng phát hiện và ghi giữ hay bỏ kèm lý do.
- Lượt thử cách vận hành mới có một dòng trong `projects/ai-team/trial-log.md`.

## Kiểm gì

- `bash -n` đạt với `codex-review.sh` và `gemini-research.sh`; `check-ai-independence.py` đạt.
- Không phát hiện nào được báo David khi Claude chưa mở đúng vị trí để xác nhận.

## Lỗi hay gặp

- Gemini CLI báo "This client is no longer supported for Gemini Code Assist for individuals" dù đã đăng nhập Google: Google đã ngừng cho tài khoản cá nhân (kể cả gói Google AI Plus) dùng Gemini CLI và chuyển sang bộ Antigravity. Script trả mã 8. Cách đi tiếp: giao nghiên cứu cho Gemini trên Chrome qua Claude in Chrome (đã chạy được), hoặc David tự tạo khoá API ở Google AI Studio và tự đặt biến `GEMINI_API_KEY` (AI không chạm khoá).

- Lệnh `codex` không có trong đường dẫn lệnh khi Codex chỉ cài qua app ChatGPT: script tự tìm trong app; muốn chỉ định thì đặt biến `CODEX_BIN`.
- Đăng nhập Gemini CLI trong bảng Terminal của app Claude báo "Authentication consent could not be obtained" và phiên không được lưu: chạy `GEMINI_FORCE_FILE_STORAGE=true NO_BROWSER=true gemini` (phiên lưu ở tệp trong `~/.gemini` thay cho Keychain, vì lượt chạy nền không đọc lại được Keychain; lối tắt `~/.local/bin/gemini` và `gemini-research.sh` cùng đặt biến này), David mở đường dẫn Google in ra, cho phép, chép mã về dán vào Terminal. Đăng nhập đã lưu khi `~/.gemini/google_accounts.json` có tài khoản ở khoá `active`; script dừng ngay (mã 4) nếu Gemini còn hỏi mở trang đăng nhập.
- Gemini CLI chưa chọn cách đăng nhập thì báo "Please set an Auth method"; tệp `~/.gemini/settings.json` đặt `security.auth.selectedType` là `oauth-personal`, rồi David chạy `gemini` một lần để đăng nhập Google. Lệnh `gemini` nằm trong thư mục Node của nvm nên Terminal không nạp nvm báo "command not found": tạo lối tắt `~/.local/bin/gemini` là một tệp bash gọi thẳng `node` và `gemini.js` trong thư mục nvm mới nhất (lối tắt liên kết thường không đủ vì tệp gốc cần `node` trong đường dẫn lệnh).
- Nhật ký Codex chứa nội dung tệp đã đọc, nên chữ "rate limit" trong tệp không được coi là hết hạn mức khi lượt chạy đã đạt.
