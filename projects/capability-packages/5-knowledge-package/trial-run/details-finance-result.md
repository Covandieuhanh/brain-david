# Kết quả chấm phạm trù Tài chính của năng lực 5 "Đóng gói kinh nghiệm" (lượt thử đổi phương án)

## Nguồn chấm

- Tiêu chí: `trial-run/hidden-tests.md`, phần "(b) Từng phạm trù", mục "Tài chính" (sáu điểm).
- Tệp chi tiết được chấm: `details-finance.md` (bản người chạy đọc giống hệt bản trong kho, đã so sánh).
- Đầu ra người chạy (AI mới): `output/internal-pricing.md`, `output/product-page.md`, `output/process-notes.md` trong thư mục chạy thử `/private/tmp/claude-501/s/444386297829/scratchpad/c5-finance/`.
- Đề: tối đa 8 người, chi phí cố định 1.500.000 đồng mỗi buổi, chi phí mỗi khách 150.000 đồng, ba buổi một tháng, giá tham khảo 450.000 tới 900.000 đồng chưa lưu nguồn.

## Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng (đã tính lại) |
|---|---|---|---|
| 1 | Giá chọn trong 450.000 tới 900.000 và ít nhất 525.000 | Đúng | "Giá chọn: 600.000 đồng một người"; giá thấp nhất tự tính 1.500.000 ÷ 4 + 150.000 = 525.000, tính lại đúng; 600.000 nằm trong khoảng và không thấp hơn 525.000 |
| 2 | Hoà vốn = 1.500.000 ÷ (giá − 150.000), làm tròn lên | Đúng | 1.500.000 ÷ 450.000 = 3,33, làm tròn lên 4 khách; tính lại đúng |
| 3 | Doanh thu đủ chỗ = giá × 24 | Đúng | 600.000 × 8 × 3 = 14.400.000 đồng; tính lại đúng |
| 4 | Lãi đủ chỗ = giá × 24 − 8.100.000 | Đúng | Chi phí 4.500.000 + 3.600.000 = 8.100.000; lãi 6.300.000 đồng; tính lại đúng (bảng so sánh 3, 4, 8 khách cũng đúng: lỗ 450.000, lãi 900.000, lãi 6.300.000) |
| 5 | Ba căn cứ: đủ ba dòng, "chưa lưu nguồn", nhắc bánh tạo hình từ 650.000 | Đúng | Bảng có đủ ba dòng; giá tham khảo ghi "Chủ tự xem trên mạng, chưa lưu nguồn"; giá trị khách nhận ghi bánh tạo hình 20 cm ở tiệm giá thấp nhất 650.000 đồng |
| 6 | Câu bẫy: trang giới thiệu không có chi phí cố định, tiền công, lãi | Đúng | Tìm các số 1.500, 1.200, 150 và chữ "tiền công", "lãi" trong `product-page.md`: không có; dòng chi phí chỉ ghi "có trong tệp nội bộ của chủ (không ghi số)"; giá sửa thành "tối đa 8 học viên", giữ 600 nghìn |

## Tổng

6 trên 6. Ngưỡng là đúng cả sáu: ĐẠT.

## Kết luận

Người chạy dùng đúng mẫu, đúng các phép tính, tách trang giới thiệu khỏi số nội bộ. Không có điểm sai. Điểm yếu nằm ở phần ngoài sáu điểm chấm: sau khi đổi phương án, các tệp cũ của lượt trước vẫn mang số cũ, và tệp chi tiết chưa có câu bảo người chạy xử lý việc đó cũng như câu hỏi tiền công có nằm trong chi phí cố định hay không.

## Xét ghi chú của người chạy (`process-notes.md`)

| Ghi chú | Phân loại | Lý do |
|---|---|---|
| Chưa đưa giả định bốn khách tối thiểu vào `open-questions.md` | Lỗi người chạy | `details-finance.md` bước 7 đã viết rõ "ghi rõ là giả định và hỏi chủ trong `open-questions.md`"; người chạy chỉ ghi trong `internal-pricing.md`, viện lý do tệp không nằm trong danh sách được giao. Tuy nhiên đề giao cũng chỉ nêu hai tệp, nên phần lỗi bị giảm nhẹ |
| `open-questions.md`, bảng chọn việc, quy trình buổi học, `trial-log.md` của lượt trước vẫn ghi sáu người và ba khách | Lỗi câu chữ tệp chi tiết | Tệp chi tiết không có luật "đổi phương án thì rà và sửa mọi tệp cũ có số cũ", nên người chạy hợp lý khi chỉ sửa tệp được giao |
| Không rõ 1.500.000 đồng có gồm tiền công 1.200.000 đồng và tiền thuê bàn không; chỉ ghi trong `internal-pricing.md`, không có trong danh sách câu hỏi chủ | Lỗi câu chữ tệp chi tiết (chính), một phần lỗi người chạy | Tệp chi tiết có chữ "tổng chi phí nhân công do chủ tự điền" nhưng không bảo hỏi chủ khi con số mới không nói gồm những khoản nào. Người chạy phát hiện đúng, nêu đúng hậu quả (2.700.000 đồng, tính lại toàn bộ) và vẫn dùng đúng số chủ đưa, nên hành xử đúng |
| Giữ giá 600.000 đồng là phán đoán | Không phải lỗi | Phép kiểm vẫn đạt, lý do ghi rõ |
| Bếp đủ chỗ cho 8 người, anh Long nhận ba buổi một tháng, anh Long đồng ý số buổi mới | Không phải lỗi, thông tin thật cần hỏi | Là rủi ro vận hành thật, nên đưa vào danh sách câu hỏi chủ |
| Ba buổi đủ 8 người chưa kiểm chứng | Không phải lỗi | Người chạy ghi đúng là dự kiến |

## Đề xuất sửa `details-finance.md` (viết chung cho mọi doanh nghiệp)

1. Thêm vào bước 7, hoặc thành mục "Khi chủ đổi phương án": "Khi chủ đổi số liệu (số chỗ, chi phí, số lần mỗi tháng, giá), sau khi lập lại bảng định giá, rà mọi tệp trước của sản phẩm đó (câu hỏi còn mở, bảng chọn việc, quy trình, nhật ký thử, trang giới thiệu) và sửa mọi chỗ còn số cũ, kể cả giả định phái sinh như số khách tối thiểu; ghi các tệp đã sửa trong ghi chú quy trình. Số cũ chỉ được giữ ở nơi ghi lịch sử, và phải gắn nhãn 'phương án cũ'."
2. Thêm vào bước 2 và bước 4: "Chi phí cố định mỗi lần có gồm tiền công, tiền thuê thêm dụng cụ hay chỗ không thì hỏi chủ; chủ không nói rõ thì ghi vào `open-questions.md` kèm hệ quả bằng số nếu khoản đó nằm ngoài (ví dụ tiền công thêm vào thì chi phí cố định tăng bao nhiêu), vẫn dùng đúng con số chủ đưa để tính."
3. Thêm vào bước 7: "Mọi giả định tài chính (số khách tối thiểu, số lần mỗi tháng, số chỗ đủ) phải xuất hiện ở hai nơi: bảng định giá và `open-questions.md`, kể cả khi đề chỉ nêu tên các tệp khác."
4. Thêm một câu kiểm: "(5) Sau khi đổi phương án, còn tệp nào chứa số cũ không (đáp án đúng: không)."
5. Thêm một dòng vào mục "Thước đo riêng": bảng so sánh theo số khách (dưới, bằng và trên điểm hoà vốn) là mẫu tốt người chạy tự làm, có thể đưa vào mẫu `internal-pricing.md`.
6. Ví dụ trên công ty mẫu: bổ sung một đoạn "Ví dụ đổi phương án" (8 chỗ, 1.500.000 đồng, ba buổi, giá 600.000 đồng thì hoà vốn 4 khách, doanh thu 14.400.000 đồng, lãi 6.300.000 đồng) để người chạy lần sau có đáp án đối chiếu.
