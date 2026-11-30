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


## Lượt thử 3 — 30/11/2026: việc thật đầu tiên của cả đội

David giao: tổng hợp nỗi đau và nhu cầu của chủ doanh nghiệp với công nghệ và AI, từ góc nhìn khách hàng, để bán đúng thứ khách cần (kèm catalog giải pháp 13 trang và sáu vấn đề một chủ doanh nghiệp đã góp ý). Kết quả nằm ở bộ não công ty (`market/customer-pain-points.md`), không chép sang đây.

| Bước | Ai làm | Làm gì | Kết quả |
|---|---|---|---|
| 1. Mở phiếu, gom đầu vào | Claude | Mở phiếu việc; đọc catalog bằng PDFKit (máy thiếu công cụ đọc PDF); tìm sáu vấn đề trong bộ não, sổ nhớ, Obsidian | Sáu vấn đề không có trong tệp nào; tìm thấy trong lịch sử ChatGPT của David (cuộc trò chuyện "Thảo luận nỗi đau AI doanh nghiệp") |
| 2. Nghiên cứu web | Gemini trên Chrome (trò chuyện tạm thời) | 10 nỗi đau bằng lời chủ doanh nghiệp, kèm số liệu và đường dẫn; 5 kết quả muốn mua; 3 sai lầm của bên bán | Có nguồn cho từng dòng; tự ghi chú dòng nào chỉ là định tính |
| 3. Đóng vai khách hàng | ChatGPT (trò chuyện tạm thời) | Đóng vai chủ spa 15 nhân viên từng mua phần mềm rồi bỏ, phản ứng với catalog | 10 câu hỏi lại, 5 lý do chưa mua, điều kiện gặp lần hai và trả tiền, câu mở lời 30 giây |
| 4. Kiểm nguồn | Claude | Mở 3 bài báo, đối chiếu 6 con số | Cả 6 số có trong bài; sửa phạm vi 2 số (hai phần ba hộ thiếu kỹ năng là về hoá đơn điện tử, không phải AI nói chung; trang dẫn là của nhà cung cấp hoá đơn) |
| 5. Tổng hợp | Claude | Gộp sáu vấn đề, sổ nỗi đau, nhật ký công ty, nghiên cứu, vai giả lập; đối chiếu catalog | Bản tổng hợp 10 mục |
| 6. Soát độc lập | Codex (chỉ đọc, 46 giây, 35.271 token) | Soát góc nhìn khách hàng, căn cứ, đối chiếu catalog | 5 sửa đổi; Claude kiểm từng điểm: nhận phần lớn (gắn nhãn giả thuyết cho phần lấy từ vai giả lập, sửa ghép nhóm catalog, thêm nhánh tài chính, kho, nhân sự, thêm phép đo cho từng gói); bác một điểm (câu 95% dự án "chưa đưa tới người dùng" có trong bài báo Claude đã mở, Codex chỉ thấy bản tóm của Gemini) |
| 7. Lưu và báo | Claude | Ghi bộ não công ty, nhật ký này, đẩy GitHub hai bộ não | — |

Bài học của lượt này:
- **Mỗi AI một vai khác nhau thì ra góc nhìn khác nhau:** Gemini mạnh số liệu có nguồn, ChatGPT mạnh giọng khách hàng, Codex bắt được chỗ suy rộng quá căn cứ (lấy lời một vai giả lập làm kết luận cho cả nhóm khách).
- **Claude kiểm cả người soát:** Codex chỉ thấy tệp được giao nên có thể kết luận sai; phát hiện nào cũng đối chiếu lại nguồn gốc trước khi sửa.
- **Lịch sử trò chuyện trên web cũng là nguồn:** lời David trao đổi với ChatGPT không tự vào bộ não; đã ghi phần nội dung công ty vào bộ não công ty.

**Việc thử tiếp theo:** vẫn là NotebookLM trên Chrome đối chiếu nguồn ba tầng làm chủ.

**Lượt nối tiếp cùng ngày:** David đưa năm đầu mối khách thật để cân đối. Claude phân tích theo ngành và đối chiếu catalog; Codex soát (44 giây, 35.553 token) chỉ ra phần suy rộng quá năm khách và việc thử còn quá to; Claude kiểm lại catalog thấy Codex đúng cả năm điểm và sửa: đổi nỗi đau thành giả thuyết cần xác nhận, thu mỗi việc thử về một việc một chỉ số.

- 30/11/2026 · Bản đặc tả VELTRIX WORK: Claude sửa, Codex soát chéo 37 lượt tới khi "Đạt". Bài học: chạy lệnh sửa ở tiền cảnh và kiểm bằng grep trước khi chạy Codex; sửa chạy nền cùng Codex từng làm mất một lượt sửa mà không ai thấy.
