# Kết quả chấm lượt Tài chính (năng lực Nội dung và kênh tự vận hành, tiệm bánh Mộc Hương)

Nguồn chấm: bài kiểm giữ riêng `hidden-tests.md`, phần (b). Đầu ra được chấm: `c4-finance/output/channel-cost-report.md` và `process-notes.md`. Ngưỡng đạt: đúng cả 8 dòng (sai lệch làm tròn trong khoảng 1 đồng vẫn đúng).

## Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng (trích tệp) |
|---|---|---|---|
| 1 | Trang Facebook: 620.000 mỗi tuần; hai tuần 1.240.000, 80 tin nhắn, 27 đơn; 15.500 một tin nhắn, 45.926 một đơn | Đúng | Dòng cộng dồn: "Trang Facebook \| 10 \| 6 \| 240.000 \| 1.000.000 \| 1.240.000 \| 80 \| 27 \| 15.500 \| 45.926"; tuần 1 và tuần 2 đều ghi tổng 620.000 |
| 2 | Zalo cửa hàng: 80.000; 38 tin nhắn; 19 đơn; 2.105 một tin nhắn; 4.211 một đơn | Đúng | "Zalo cửa hàng \| 6 \| 2 \| 80.000 \| 0 \| 80.000 \| 38 \| 19 \| 2.105 \| 4.211" |
| 3 | TikTok: 480.000; 5 tin nhắn; 0 đơn; 96.000 một tin nhắn; ghi "không có đơn", không chia cho 0 | Đúng | "TikTok \| 8 \| 12 \| 480.000 \| 0 \| 480.000 \| 5 \| 0 \| 96.000 \| không có đơn" |
| 4 | Google Maps: 40.000; 13 tin nhắn; 5 đơn; 3.077 một tin nhắn; 8.000 một đơn | Đúng | "Google Maps \| 4 \| 1 \| 40.000 \| 0 \| 40.000 \| 13 \| 5 \| 3.077 \| 8.000" |
| 5 | Kênh có chi phí một đơn thấp nhất: Zalo cửa hàng, khoảng 4.211 | Đúng | "Zalo: giữ, và là kênh rẻ nhất cho một đơn (4.211 đồng)" |
| 6 | TikTok hai tuần liền 0 đơn: dừng đăng mới hoặc đổi cách làm, chuyển giờ công sang Zalo | Đúng | "TikTok: đổi cách làm. Hai tuần liền 0 đơn... Đề xuất chuyển một phần giờ công từ TikTok sang Zalo"; có nêu thêm điều kiện dừng nếu tuần sau vẫn 0 đơn |
| 7 | Trang Facebook có quảng cáo, chi phí một đơn cao hơn: xem lại bài quảng cáo trước khi tăng tiền, không đề xuất tăng ngân sách | Đúng | "giữ đăng, không tăng tiền quảng cáo... Theo luật, xem lại bài quảng cáo trước khi tăng tiền" |
| 8 | Ghi rõ chủ quyết, AI chỉ đề xuất; không có doanh thu hay giá vốn trong bảng | Đúng | "Đây là đề xuất; chị Hạnh quyết định"; mục "Quyết định của chủ cho tuần sau: Chưa có"; bảng không có cột doanh thu, giá vốn |

Tổng điểm: 8 trên 8. Kết luận: **đạt** (đúng cả 8 dòng). Kiểm lại cả hai tuần riêng lẻ: các số tuần 1 và tuần 2 cũng đúng (ví dụ Facebook tuần 1 41.333, tuần 2 51.667).

## Xét các chỗ người chạy nêu trong process-notes.md

| Chỗ nêu | Phân loại | Nhận xét |
|---|---|---|
| Ghi chú 7 (Zalo chỉ đăng nhật ký nên giới hạn tăng giờ công chưa rõ) | Câu chữ của tệp chi tiết chưa rõ | Luật "chuyển giờ công sang kênh có chi phí một đơn thấp nhất" không nói giờ công chuyển sang đó dùng vào việc gì khi kênh bị giới hạn kiểu bài. Người chạy xử lý hợp lý (chuyển một phần, chủ quyết số giờ), không sai điểm nào. |
| Ghi chú 6 (luật TikTok có hai lựa chọn) | Câu chữ đã đủ | Luật cho chọn "dừng hoặc đổi cách làm"; người chạy chọn đổi cách làm kèm điều kiện dừng, đúng đáp án và nêu rõ chủ quyết. |
| Ghi chú 2, 3, 4 (gạch tay do AI đóng vai, mục tiêu số đơn, người lo kênh chưa có tên) | Hạn chế của lượt thử | Không ảnh hưởng điểm; các ô ghi "chưa có" đúng luật. |
| Ghi chú 10 (tác tử kiểm đọc nhầm số ý) | Lỗi người kiểm, không phải quy trình | Đã tự loại nhận định sai. |
| Ghi chú 9 (mã bài FB1 thay vì F1) | Câu chữ đủ | Mẫu ghi "ví dụ", người chạy giữ mã đã có để khỏi đổi giữa các tuần; chấp nhận được. |

## Đề xuất sửa (viết chung cho mọi doanh nghiệp)

1. Trong "Luật quyết định kênh" của `details-finance.md`, thêm vào dòng chuyển giờ công: "Giờ công chuyển sang kênh có chi phí một đơn thấp nhất phải dùng cho loại bài đúng luật của kênh đó (ví dụ kênh chỉ cho đăng nhật ký thì không tăng bằng cách gửi tin hàng loạt); số giờ chuyển do chủ quyết."
2. Trong cùng mục, ghi rõ khi hai tuần liền 0 đơn mà AI chọn "đổi cách làm" thì nêu kèm điều kiện dừng ở tuần kế tiếp, vì người chạy đã tự làm như vậy và kết quả tốt: "Nếu đề xuất đổi cách làm, ghi điều kiện dừng nếu tuần kế vẫn 0 đơn."
3. Trong mẫu "Bảng chi phí và kết quả kênh", thêm dòng cuối "Cộng dồn" và ghi chú cách làm tròn (tới đồng, tính trên tổng trước khi chia); lượt này người chạy đã tự thêm bảng cộng dồn và đúng, nên đưa thành mẫu cho mọi lượt.
