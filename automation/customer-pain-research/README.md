---
description: "Quy trình tổng hợp nỗi đau khách hàng từ nhiều nguồn và nhiều AI (mã A17): gom lời khách thật và sổ nỗi đau, Gemini tìm số liệu có nguồn, ChatGPT đóng vai khách hàng, Claude tổng hợp và đối chiếu tài liệu sản phẩm, Codex soát nhận định thiếu căn cứ; tách điều đã chắc khỏi giả thuyết cần hỏi lại khách thật."
---

# Tổng hợp nỗi đau khách hàng từ nhiều nguồn và nhiều AI (quy trình tổng hợp nỗi đau khách hàng, mã A17)

Viết thành quy trình ngày 06/12/2026 từ lần làm có phiếu chấm đạt ngày 30/11/2026 (phiếu `veltrix-customer-pain-points`, kết quả ở bộ não Veltrix `market/customer-pain-points.md`). Luật gốc: bán cái khách cần, nghiên cứu thị trường bắt đầu từ vấn đề và nỗi đau của khách rồi mới ghép giải pháp công nghệ (ghi nhớ `rule-sell-what-customer-needs`).

## Khi nào dùng

- Cần biết khách hàng của một giải pháp, một gói hay một hội thảo thật sự đau ở đâu trước khi viết tài liệu bán, thư mời, trang bán hay bảng giá.
- David nói "tổng hợp nỗi đau khách hàng", "khách thật sự cần gì", "đối chiếu catalog với nỗi đau".
- Không dùng để thay buổi hỏi khách thật: kết quả của quy trình này là bản tổng hợp kèm giả thuyết cần hỏi lại, không phải lời khách đã xác nhận.

## Đầu vào

- Lời khách thật David đã nghe hoặc ghi lại (trao đổi, ghi âm, sổ nỗi đau, danh sách đầu mối đã gặp).
- Tài liệu sản phẩm đang bán (catalog, bảng giá, trang giới thiệu) để đối chiếu.
- Nhật ký công việc của đội nếu có câu khách hỏi lặp lại.

## Các bước

1. **Mở phiếu việc và xếp đúng bộ não:** nỗi đau của khách công ty Veltrix ghi vào bộ não Veltrix (`~/Documents/brain-veltrix/market/`); nỗi đau của khách cá nhân David ghi vào bộ não này. Dữ liệu khách (tên người, số điện thoại, lời nhắn thô) không đưa vào repo công khai.
2. **Gom lời khách thật trước:** chép nguyên văn từng câu khách nói vào bảng bốn cột: lời khách · nỗi đau thật · điều họ cần mua · câu trả lời nên có sẵn. Lời khách thật là nguồn mạnh nhất; mọi nguồn sau chỉ bổ sung.
3. **Giao Gemini tìm số liệu thị trường có nguồn** (Gemini trên Chrome, hoặc `bash automation/ai-team/gemini-research.sh` khi có khoá): mỗi số liệu kèm đường dẫn bài gốc. Claude mở bài gốc kiểm lại từng số trước khi dùng; số không mở được bài gốc thì bỏ.
4. **Giao ChatGPT đóng vai khách hàng** (trang ChatGPT trong trình duyệt tách biệt, cuộc trò chuyện mới): cho vai một chủ doanh nghiệp cùng ngành với khách thật, hỏi về lần gần nhất gặp vấn đề, nỗi sợ khi mua, lý do chưa mua. Câu của vai giả lập chỉ được ghi là giả thuyết, kèm chữ "vai giả lập".
5. **Claude tổng hợp:** kết luận chính; nỗi đau chia theo nhóm; nỗi đau có số liệu; điều khách thật sự muốn mua; lý do chưa mua dù thấy hay; đối chiếu từng mục của tài liệu sản phẩm với nỗi đau (mục nào trả lời được, mục nào còn thiếu giá, ví dụ khách, con số kết quả); câu hỏi chẩn đoán cho buổi đầu, hỏi về việc đã xảy ra, không hỏi ý kiến; đề xuất đổi tài liệu và cách bán.
6. **Cân đối với khách thật David đã gặp:** mỗi đầu mối một dòng: giả thuyết nỗi đau theo ngành, năng lực có sẵn, việc thử nhỏ đầu tiên, một chỉ số chính, câu hỏi để xác nhận. Ghi rõ điểm nào đã chắc, điểm nào còn là giả thuyết.
7. **Giao Codex soát** (`bash automation/ai-team/codex-review.sh`, chỉ đọc; Codex hết hạn mức thì giao một tác tử Claude độc lập): yêu cầu chỉ ra nhận định thiếu căn cứ, số liệu không có nguồn, câu của vai giả lập bị viết như lời khách thật. Claude kiểm từng phát hiện, sửa, lặp tới khi lượt soát mới nhất trả "Đạt".
8. **Ghi mục "Việc chờ David quyết"** ở cuối bản tổng hợp (đổi tài liệu bán, đổi giá, chọn khách thử), rồi giao David kèm phiếu chấm ba phạm trù. Mục này viết sau lượt soát độc lập và chỉ liệt kê điểm cần David quyết từ bản đã soát, không thêm nhận định hay số liệu mới, nên không cần soát lại; cần thêm nhận định mới thì quay lại lượt soát độc lập.

## Điểm duyệt

- Không có điểm duyệt kế hoạch bốn phần.
- Điểm chặn gửi tin, tài khoản và xoá: AI không nhắn hỏi khách thay David; câu hỏi xác nhận chỉ soạn sẵn để David tự hỏi.
- Đổi tài liệu bán, giá, tên gói theo đề xuất: David quyết.

## Tiêu chí nghiệm thu

- Mỗi số liệu thị trường có đường dẫn bài gốc đã được Claude mở kiểm.
- Mọi câu lấy từ vai giả lập hoặc suy luận của AI đều ghi là giả thuyết; lời khách thật ghi nguyên văn kèm nguồn.
- Có bảng đối chiếu tài liệu sản phẩm với nỗi đau và bảng cân đối với từng đầu mối thật, mỗi đầu mối có câu hỏi xác nhận.
- Lượt soát độc lập mới nhất (Codex, hoặc tác tử Claude độc lập khi Codex hết hạn mức) trên bản giao trả "Đạt"; bản tổng hợp nằm đúng bộ não, không có dữ liệu khách trong repo công khai.

## Kiểm gì

- `grep -n "vai giả lập\|giả thuyết" <tệp tổng hợp>` thấy nhãn ở mọi đoạn lấy từ ChatGPT.
- Mở ngẫu nhiên ba đường dẫn số liệu, số trong bài gốc khớp số trong bản tổng hợp.

## Lỗi hay gặp

- Khách mẫu khác khách thật: vai giả lập và khảo sát công khai thường là bán lẻ, spa; khách David gặp lại là doanh nghiệp dịch vụ và người xây hệ thống con người. Luôn làm bước cân đối với khách thật trước khi đề xuất.
- Tài liệu sản phẩm trả lời câu "bên bán làm được gì" trong khi khách hỏi "tôi tốt hơn thế nào, tốn bao nhiêu, ai lo": đối chiếu theo câu hỏi của khách, không theo danh sách tính năng.
