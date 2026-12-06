---
description: "Quy trình đóng một cách làm việc đang vận hành thành sản phẩm bán (mã A18): kiểm thị trường trước khi viết phần mềm, lõi quy trình chung bỏ chi tiết riêng, hình mẫu ghi nguồn và chưa xác minh, bộ câu phỏng vấn chủ doanh nghiệp, trang bán và bảng giá theo bước bán của công ty, thước đo trước và sau có quy tắc mốc chốt viết từ đầu."
---

# Đóng một cách làm việc thành sản phẩm bán (quy trình đóng gói sản phẩm bán, mã A18)

Viết thành quy trình ngày 06/12/2026 từ lần làm có phiếu chấm đạt ngày 05/12/2026: đóng quy trình bốn bước thành sản phẩm bán cho chủ doanh nghiệp nhỏ (bộ não Veltrix `projects/four-steps-operating-system/`: `general-four-steps-process.md`, `role-models.md`, `owner-interviews.md`, `trial-version-sales-page.md`). Lần đó cần 39 lượt Codex soát rồi lượt 40 do tác tử Claude độc lập trả "Đạt", phần lớn vì thước đo sinh nhiều trường hợp biên; các bước dưới đưa sẵn phần đó vào từ đầu.

## Khi nào dùng

- David nói "đóng cái này thành sản phẩm để bán", "tạo nền tảng chuẩn theo quy trình X để mang đi bán", "làm gói bán cho chủ doanh nghiệp".
- Đã có một cách làm việc đang chạy thật (của David hay của đội), cần biến thành thứ khách trả tiền.
- Không dùng cho gói năng lực để giảng dạy: việc đó theo quy trình đóng năng lực thành gói (mã A15).
- Không dùng để dựng phần mềm: mục đích là mang đi bán thì làm quy trình này trước; quy trình xây ứng dụng web theo đúng lõi David yêu cầu (mã C5) chỉ làm sau khi có khách đồng ý giờ giữ chỗ, hoặc khi David nói rõ dựng phần mềm luôn.
- Không dùng cho việc gom và đóng gói nguyên liệu nội dung hằng tuần: việc đó theo skill productize (mã E2).

## Đầu vào

- Cách làm việc gốc đang vận hành (quy trình, bảng, công cụ) và nơi nó đã chạy thật.
- Bước bán hiện hành của công ty và bảng giá (ví dụ bộ não Veltrix `finance/price-list.md`).
- Khách đích David nhắm tới (ngành, quy mô).

## Các bước

1. **Mở phiếu việc** ở đúng bộ não: sản phẩm của công ty ghi vào bộ não Veltrix, sản phẩm cá nhân của David ghi vào bộ não này.
2. **Chốt hướng kiểm thị trường trước:** bản thử chạy trên công cụ có sẵn, bán thử cho 1–3 khách, đo 4 tuần, rồi mới quyết có viết phần mềm riêng không. Không viết phần mềm ở bước này.
3. **Viết lõi sản phẩm:** quy trình chung bỏ hết chi tiết riêng của David và tên người, ghi nguồn gốc của từng phần và tên ba thước đo của bản thử; cách đo của từng thước đo chỉ viết sau khi có quy tắc đo duy nhất ở bước kế tiếp.
4. **Viết ngay một quy tắc đo duy nhất** trước khi viết cách đo của từng thước đo: mốc chốt của mỗi phiếu, đơn vị đếm, bảng phân loại hành động, thời điểm khoá số liệu, cách tính mốc thời gian (ngày nhận phí → tuần ghi mốc → các tuần của gói). Thiếu phần này thì lượt soát sẽ tìm ra trường hợp biên mới ở mỗi lượt.
5. **Nghiên cứu hình mẫu** theo quy trình nghiên cứu hình mẫu (mã A8), tới khi sản phẩm mới không còn thêm điểm chung mới, việc lớn không ít hơn 10 sản phẩm (lần mẫu dùng 15): giá, lời phàn nàn của khách, điều học được; mỗi dòng ghi nguồn và nhãn "chưa xác minh" khi chưa mở được nguồn gốc; kết luận chỉ ghi là giả thuyết.
6. **Viết bộ câu phỏng vấn chủ doanh nghiệp** để kiểm nỗi đau trước khi bán: hỏi chuyện đã xảy ra, không hỏi ý kiến; câu chốt là giờ giữ chỗ cho buổi chẩn đoán miễn phí; kèm phiếu ghi sau mỗi buổi và điều kiện đi tiếp (ví dụ ít nhất 3 người cùng kể một nỗi đau, ít nhất 1 người đồng ý giờ giữ chỗ). Dùng thêm quy trình tổng hợp nỗi đau khách hàng (mã A17) nếu đã có lời khách.
7. **Viết trang bán và bảng giá theo bước bán của công ty:** buổi chẩn đoán, bản minh hoạ cho đúng nỗi đau của khách, buổi thứ hai mới báo giá. Bảng giá ghi "chưa định giá" kèm công thức giờ công tới khi David chốt.
8. **Trang theo dõi** (khi cần) chạy trên máy, chỉ nghe 127.0.0.1, theo quy trình xây ứng dụng web theo đúng lõi David yêu cầu (mã C5).
9. **Soát độc lập:** giao Codex (`bash automation/ai-team/codex-review.sh`, chỉ đọc) hoặc tác tử Claude độc lập khi Codex hết hạn mức. Yêu cầu soát từ lượt đầu đã ghi sẵn định nghĩa lỗi nghiêm trọng và danh sách "điểm chờ David quyết", để lượt soát không bắt AI tự quyết thay David. Sửa và lặp tới khi lượt mới nhất trả "Đạt".
10. **Ghi `README.md` của dự án:** bảng tệp, việc tiếp theo theo thứ tự, việc của David (chốt công cụ, đơn giá, tự phỏng vấn khách), rồi giao kèm phiếu chấm ba phạm trù. `README.md` viết sau lượt soát độc lập và chỉ tóm lại tệp và việc đã có trong bản đã soát, không thêm nội dung bán mới, nên không cần soát lại; cần thêm nội dung bán mới thì quay lại lượt soát độc lập.

## Điểm duyệt

- Không có điểm duyệt kế hoạch bốn phần khi David đã giao việc đóng gói.
- Giá báo khách, tên sản phẩm, công cụ chạy bản thử: David chốt; AI chỉ đưa công thức và phương án.
- Điểm chặn gửi tin, tài khoản và xoá: AI không liên hệ hay phỏng vấn khách, chỉ soạn câu; David tự hỏi.

## Tiêu chí nghiệm thu

- Lõi sản phẩm không còn chi tiết riêng của David hay tên người; có ba thước đo và một quy tắc đo duy nhất (mốc chốt, đơn vị đếm, phân loại hành động, thời điểm khoá số liệu).
- Hình mẫu đủ số lượng, mỗi dòng có nguồn; kết luận ghi là giả thuyết.
- Bộ câu phỏng vấn hỏi chuyện đã xảy ra, có câu chốt giờ giữ chỗ và điều kiện đi tiếp đo được.
- Trang bán và bảng giá đi đúng bước bán của công ty, giá chưa chốt ghi "chưa định giá".
- Lượt soát độc lập mới nhất trên bản giao trả "Đạt".

## Kiểm gì

- `grep -n "David" <tệp lõi>` không còn tên riêng ngoài dòng nguồn gốc.
- `grep -n "chưa xác minh\|giả thuyết" <tệp hình mẫu>` thấy nhãn ở mọi dòng chưa mở được nguồn.

## Lỗi hay gặp

- Viết thước đo trước khi có quy tắc mốc chốt: mỗi lượt soát lại tìm ra một trường hợp biên mới (lần mẫu: 39 lượt).
- Báo giá ngay trong trang bán: trái bước bán của công ty, khách chưa thấy bản minh hoạ cho nỗi đau của chính họ.
- Viết phần mềm trước khi có khách đồng ý giờ giữ chỗ.
