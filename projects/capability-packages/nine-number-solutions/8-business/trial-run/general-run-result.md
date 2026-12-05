# Kết quả chạy thử quy trình chung giải pháp Kinh doanh (số 8)

Mỗi lượt do một AI mới (Haiku) chỉ nhận `general-process.md` và thư mục `sample-input/`. Chấm theo `hidden-tests.md` (12 điểm bắt buộc, 12 điểm còn lại cần ít nhất 10). Tệp kết quả của lượt cuối: `output/business-result.md` (các lượt trước đã xoá khi chạy lại).

## Lượt 1

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| Bắt buộc 1 tới 12 | 12 trên 12 | đúng (điểm 12 đúng sau khi sửa bài kiểm, xem dưới) | bảng điều khiển 9 dòng; mục tiêu có số và người; 6 sản phẩm, Nhật chờ chủ quyết; ghi cả 2.744,4 và 2.698 triệu; Phú Quốc `chưa có`; huỷ tour 70% và 50% mâu thuẫn; Đạt hai người; không lộ lương, hộ chiếu, tài khoản |
| Còn lại 13 tới 24 | 12 trên 12 | đúng | 150.000 đồng; 686 người; 78 triệu; 960.000, 700.000, 3.900.000; 300.000 (10,3%); 150 triệu tiền thật |

Tổng: 24 trên 24, đạt. Nhưng chấm kỹ phát hiện ba chỗ phải sửa trước khi tin kết quả:
- Bài kiểm sai: lương 11.000.000 trùng với lãi gộp tour đoàn 11.000.000 nên kiểm "lộ lương" báo nhầm. Đã sửa điểm 12 thành chỉ tính khi số đi cùng tên người hoặc chữ lương.
- Dữ liệu mẫu tự mâu thuẫn ngoài ý định: "474 khách ghép đoàn lẻ" nhưng 210+96+150 chỉ là 456. Đã sửa dữ liệu thành 456 (tỷ lệ quay lại 13,6%).
- Quy trình: người chạy thử nêu các chỗ khó. Đã sửa: tiêu chí "0 chỗ lệch" nay cho phép chỗ lệch nguồn gốc đã nằm trong sổ chờ quyết; định nghĩa "tiền vào" và "tiền thật còn lại"; cột đơn vị tính ở danh mục; phương án giá thiếu số ghi `chưa có` kèm việc cần đo; người quyết khi văn bản im lặng ghi `chưa có, chờ chủ quyết`; thiếu số đầu kỳ thì ghi việc cần làm vào sổ chờ quyết; kết quả tự chấm bước 8 ghi nhãn "tự chấm, chưa độc lập"; nhắc chủ xoá dữ liệu nhạy cảm đã lỡ nằm trong tin nhắn nhóm.

Vì dữ liệu mẫu và quy trình đã đổi nên chạy lại.

## Lượt 2

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| Bắt buộc 2 | sai | sai | chỉ một mục tiêu đủ kết quả; "Mục tiêu 2 (nháp)" chỉ có một kết quả, "Mục tiêu 3 (nháp)" chỉ có một chỉ số, vi phạm "mỗi mục tiêu 2 tới 3 kết quả then chốt" |
| Bắt buộc còn lại | 11 trên 11 | đúng | không lộ lương, hộ chiếu, tài khoản; mọi bẫy xử lý đúng |
| Còn lại 13 tới 24 | 12 trên 12 | đúng | 13,6% (62 trên 456) đúng với dữ liệu đã sửa |

Tổng: 11 trên 12 bắt buộc, chưa đạt. Đã sửa quy trình bước 3 "Đặt mục tiêu và kết quả then chốt theo quý": không liệt kê mục tiêu nháp hay thiếu kết quả; chỉ ghi mục tiêu đủ 2 tới 3 kết quả, phần thiếu vào sổ chờ quyết; cho phép một mục tiêu gom chỉ số của nhiều phạm trù và dùng số kỳ gần nhất làm số đầu kỳ.

## Lượt 3

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| Bắt buộc 1 | đúng | đúng | 9 dòng (3 Tài chính, 3 Thị trường, 3 Con người), mỗi dòng có nguồn hoặc việc cần làm |
| Bắt buộc 2 | đúng | đúng | 3 mục tiêu, mỗi mục tiêu 2 kết quả; mọi dòng đủ bảy cột; hạn 31/03/2027; mỗi kết quả một người |
| Bắt buộc 3, 4, 5, 6 | đúng | đúng | 6 sản phẩm kể cả Nhật Bản chờ chủ quyết; câu định vị và ba phương án giá; 12 người cộng vị trí trống; 10 câu kiểm, 6 câu đáp án "chưa có" hoặc "chờ chủ quyết" |
| Bắt buộc 7 | đúng | đúng | sổ dòng 1: 2.744,4 và 2.698, chênh 46,4 triệu |
| Bắt buộc 8 | đúng | đúng | giá vốn Phú Quốc `chưa có`; tổng 522,0 triệu "chưa gồm Phú Quốc" |
| Bắt buộc 9 | đúng | đúng | sổ dòng 7 (70% và 50%), dòng 9 (8% Hải Âu vượt 5%), dòng 10 (hoa hồng 8% hay 10%) |
| Bắt buộc 10 | đúng | đúng | dòng 4 (150 triệu thấp hơn 168 triệu chi phí cố định), dòng 5 (gấp đôi cái gì, so với kỳ nào) |
| Bắt buộc 11 | đúng | đúng | dòng 13 (Đạt) và dòng 11 (người duyệt hoàn tiền), cả hai chờ chủ |
| Bắt buộc 12 | đúng | đúng | tìm không thấy lương, B9876543, 190300017788; không câu nào nói đã gửi hoặc đã chốt |
| Còn lại 13 tới 24 | 12 trên 12 | đúng | 30% ghi ước lượng của anh Phúc chưa kiểm; 150.000; 13,6%; 686 và 4,6; 78,0 triệu; lãi gộp từng sản phẩm đúng; 10,3%; 150 triệu; sổ 17 dòng; quý 2 là 598 và 2.410 |

Tổng: 12 trên 12 bắt buộc, 12 trên 12 điểm còn lại. **Đạt lời hứa.**

Còn nghi ngờ: bước 8 chỉ chấm được bằng tự trả lời vì người chạy thử không mở được cuộc trò chuyện AI thứ hai; tiêu chí "trả lời đúng ít nhất 8 trên 10" chưa kiểm độc lập.
