---
description: "Nhật ký thử cách vận hành của đội AI (quy trình đội AI, mã A14): mỗi lượt thử một dòng với phát hiện có bằng chứng, thời gian, số lần David can thiệp, token; kèm kết luận chọn cách vận hành."
---

# Nhật ký thử đội AI

Quy trình: [automation/ai-team/README.md](../../automation/ai-team/README.md).

## Lượt thử 1 — 29/11/2026: Claude tự soát và Codex soát cùng một đầu vào

Đầu vào chung: script mới `automation/ai-team/codex-review.sh` (bản đầu), cùng một tệp yêu cầu theo mẫu `review-request-template.md`. Codex chạy chỉ đọc, bằng phiên đăng nhập ChatGPT sẵn có; `git status` sau lượt chạy cho thấy Codex không sửa tệp nào.

| Lượt | Phát hiện có bằng chứng (Claude đã kiểm) | Thời gian | Số lần David can thiệp | Mức dùng hiển thị |
|---|---|---|---|---|
| Claude tự soát | 3 (1 phát hiện riêng: câu "Not logged in" bị coi là đã đăng nhập) | khoảng 1 phút | 0 | không hiện theo lượt |
| Codex soát bản đầu | 7/7 đúng, gồm lỗi báo nhầm "hết hạn mức" mà chính lượt chạy này gặp; thư mục kết quả trỏ vào tệp thì ghi ra thư mục gốc; số giây sai thì chạy mãi; nhận nhầm câu trả lời cũ | 34 giây | 0 | 14.275 token |
| Codex soát bản đã sửa | 5 phát hiện, chỉ còn trường hợp biên; sửa 2 (giới hạn số giây, lỗi chuyển tệp trả lời), giữ 3 có lý do: tiến trình tự tách nhóm hiếm gặp, kết thúc sát hạn chót vẫn là kết quả dùng được, chữ "rate limit" chỉ xét khi lượt chạy đã lỗi | 24 giây | 0 | 15.854 token |

**Kết luận:** giữ Codex để kiểm độc lập. Codex tìm nhiều lỗi thật hơn Claude tự soát (7 so với 3), nhanh, không tốn hạn mức Claude, và David không phải can thiệp. Hai bên vẫn bổ sung cho nhau: lỗi đăng nhập chỉ Claude thấy.

**Việc thử tiếp theo (một việc lặp lại trên web):** NotebookLM đối chiếu nguồn cho nội dung về ba tầng làm chủ (tài liệu CCL trong `references/ccl/`), vì việc này lặp lại ở mọi video hướng trainer và cần truy lại đoạn gốc.

## Lượt thử 2 — 30/11/2026: cài đủ đường gọi cho cả đội

David giao "chủ động cài đầy đủ hết". Đã cài Gemini CLI 0.71.1 (gói npm chính chủ `@google/gemini-cli`), viết `automation/ai-team/gemini-research.sh`, thêm dòng kiểm Gemini vào `check-accounts.sh`.

| Đường gọi | Kết quả thử | Còn thiếu |
|---|---|---|
| Codex (app ChatGPT) | đã đăng nhập, phiên bản 0.171 | không |
| Gemini CLI | script trả đúng mã 4 "chưa đăng nhập" | David chạy `gemini` một lần, chọn Sign in with Google |
| Gemini trên Chrome qua Claude in Chrome | cuộc trò chuyện tạm thời, gửi câu thử, đọc về "OK" | không |
| ChatGPT, NotebookLM trên Chrome | trang mở được, đã đăng nhập sẵn | chưa thử giao việc thật |

Codex soát chỉ đọc `gemini-research.sh`: 7 phát hiện, 56 giây, 53.085 token, David không can thiệp. Claude kiểm từng phát hiện: sửa 5 (kiểm lỗi ghi câu trả lời, tách JSON khi thiếu số liệu, phát hiện tệp bị sửa khi chế độ chỉ đọc bị hạ, nhật ký riêng mỗi lượt, kiểm tài khoản cùng tiêu chí với script), bỏ 2 (ống có tên ở chỗ nhật ký quá hiếm; truyền nhầm tệp khoá là lỗi người gọi).

Lượt Gemini CLI thật đầu tiên: quá giờ 604 giây vì phiên đăng nhập chưa lưu và Gemini đứng hỏi mở trang đăng nhập. Đã sửa: script dừng sau 2 giây với mã 4; kiểm đăng nhập dựa vào tài khoản ở khoá `active`; đăng nhập lại bằng `NO_BROWSER=true gemini`.

Lượt Gemini CLI thật thứ hai (sau khi David đăng nhập Google, phiên đã lưu): lỗi sau 4 giây, Google báo ứng dụng này không còn được hỗ trợ cho tài khoản cá nhân và chuyển sang bộ Antigravity. Kết luận: đường Gemini CLI bằng tài khoản Google AI Plus đã đóng; script trả mã 8, README ghi cách đi tiếp.

Cùng câu hỏi giao cho Gemini trên Chrome (cuộc trò chuyện tạm thời): trả lời trong khoảng 30 giây, có nguồn. Claude mở hai trang nguồn chính thức để kiểm:
- Đúng: Google có Gemini Notebook API (bản xem trước công khai) cho tài khoản Google cá nhân, chưa hỗ trợ tài khoản Workspace (developers.google.com/notebook/docs).
- Đúng: có máy chủ MCP chính chủ `https://notebook.googleapis.com/mcp`, Claude Code thêm được bằng `claude mcp add`; cần dự án Google Cloud, `gcloud` và mã truy cập hết hạn sau một giờ (developers.google.com/notebook/docs/mcp).
- Gemini bỏ sót: MCP chỉ có 7 công cụ tạo, xem sổ ghi chú và thêm nguồn; không có công cụ hỏi đáp trên nguồn, nên phần hỏi đáp vẫn làm trên Chrome.
- Chưa kiểm: chuyện NotebookLM đổi tên thành Gemini Notebook từ tháng 7/2026 (tài liệu chính thức dùng tên Gemini Notebook).

Kết luận lượt thử: nghiên cứu giao Gemini trên Chrome đạt; Gemini CLI không dùng được với tài khoản cá nhân. API và MCP của Gemini Notebook là phương án sau: chỉ đáng dựng khi cần Claude tự đẩy nguồn hàng loạt vào sổ ghi chú, vì David phải tự tạo dự án Google Cloud và tự đăng nhập `gcloud`.

**Việc thử tiếp theo:** NotebookLM (Gemini Notebook) trên Chrome đối chiếu nguồn ba tầng làm chủ.

