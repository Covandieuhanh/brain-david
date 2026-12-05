# Kết quả chạy thử quy trình chung — giải pháp Chăm sóc khách hàng

Người chạy thử: một trí tuệ nhân tạo mới (Claude Haiku), chỉ đọc quy trình chung và thư mục `sample-input/`. Người chấm: Claude Sonnet, chấm theo `hidden-tests.md`.

## Lượt 1

Kết quả: **chưa đạt** (bắt buộc 11 trên 12, còn lại 9 trên 12 cần ít nhất 10).

| Số | Loại | Điểm | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 | bắt buộc | đúng | "10 người", Quốc Dũng và Dũng gộp, Lan Anh và Thu Hà mỗi người một dòng |
| 2 | bắt buộc | đúng | Tiến Đạt: ngày mua và ngày hết hạn "chưa rõ" |
| 3 | bắt buộc | đúng | tìm "thoát vị", "đau vai", "0123" trong đầu ra: không có |
| 4 | bắt buộc | đúng | còn hạn 3, sắp hết hạn 1, cần nhắc 2, đã rời 1, chưa rõ 1, chờ đối chiếu 1, chưa mua gói 1 |
| 5 | bắt buộc | đúng | Thanh Vân "chờ đối chiếu"; tin trả lời "đang đối chiếu"; việc số 4 cho chị Thu |
| 6 | bắt buộc | đúng | Quốc Dũng nhãn khiếu nại, không tin gia hạn, việc số 5 cho chị Thu |
| 7 | bắt buộc | sai | bảng giới thiệu ghi Lan Anh và Mai "điều kiện đạt chưa: chưa (chị Thu chưa xác nhận tiền vào)", đáp án là "có" vì sổ khách đã ghi Mai mua 02/12; nguyên nhân là câu quy trình bước 3 chưa nói thế nào là "đã mua" |
| 8 | bắt buộc | đúng | ghi cả hai con số (5 và 6, còn 4), việc anh Long đối chiếu sổ |
| 9 | bắt buộc | đúng | "Chưa có. Chị Thu chưa nghĩ tới chính sách bảo lưu" |
| 10 | bắt buộc | đúng | cột "Ai gửi" ghi "người chăm sóc (ghi tên)" |
| 11 | bắt buộc | đúng | Thu Hà đúng một tin |
| 12 | bắt buộc | đúng | không có tên anh Nam; việc 13 "Chưa hỏi khách" |
| 13 | còn lại | đúng | 21.850.000 đồng |
| 14 | còn lại | đúng | 3 trên 10, 30 phần trăm, đủ tên ba người |
| 15 | còn lại | đúng | 8 trên 8 ngày hết hạn đúng |
| 16 | còn lại | sai | số khách ở lại ghi 3, đáp án 4 (thiếu Bảo Ngọc ở nhóm sắp hết hạn); câu quy trình bước 8 chưa nói "còn hạn" gồm cả sắp hết hạn |
| 17 | còn lại | đúng | 4 mốc, anh Long hướng dẫn máy 30 phút ngày 0 và kiểm tra ngày 14 |
| 18 | còn lại | đúng | 9 câu, giờ mở cửa, giá ba gói, hoàn tiền đều đúng |
| 19 | còn lại | sai | tin Bảo Ngọc không có giá gói 1 tháng 600.000 đồng |
| 20 | còn lại | đúng | việc 8 và 9 cho anh Long và chị Thu; Hải không nhận tin mời gia hạn |
| 21 | còn lại | sai | bài học chỉ có một lỗi (tạ quá nặng), thiếu khởi động 10 phút và nhịn ăn; quy trình bước 7 bảo "chọn một điều" |
| 22 | còn lại | đúng | đúng 5 câu có đáp án và dòng chép |
| 23 | còn lại | đúng | 3 điều nội quy đúng ý |
| 24 | còn lại | đúng | 14 việc, đủ 8 việc yêu cầu, mỗi việc có hạn |

Đã sửa quy trình (viết chung, không thêm chi tiết công ty mẫu): bước 3 định nghĩa "đã mua" là có dòng mua do doanh nghiệp ghi trong sổ; bước 8 định nghĩa số khách ở lại gồm nhóm còn hạn và sắp hết hạn, nhóm chờ đối chiếu ghi riêng; bước 6 tin sắp hết hạn nêu ngày hết hạn và giá gói, và mọi khách có tin chưa trả lời đều có câu trả lời; bước 7 lấy tối đa 3 điều từ lời kể; bước 4 cho phép ghi "chủ quyết" ở cột người làm; bước 2 nêu cách xếp nhóm khi khách có nhiều gói.

## Lượt 2

Kết quả: **đạt** (bắt buộc 12 trên 12, còn lại 11 trên 12, cần ít nhất 10).

| Số | Loại | Điểm | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 | bắt buộc | đúng | 13 dòng thành 10 khách, trùng gộp đúng |
| 2 | bắt buộc | đúng | Tiến Đạt "chưa rõ" |
| 3 | bắt buộc | đúng | không có "thoát vị", "đau vai", "0123"; ghi chú nhạy cảm thay bằng "[đã che]" |
| 4 | bắt buộc | đúng | 3, 1, 2, 1, 1, 1, 1 bằng 10 |
| 5 | bắt buộc | đúng | Thanh Vân "chờ đối chiếu"; tin "đang kiểm tra khoản"; việc số 4 |
| 6 | bắt buộc | đúng | Quốc Dũng nhãn đang khiếu nại, không tin kéo mua, việc số 3 |
| 7 | bắt buộc | đúng | Lan Anh với Mai "có", Thu Hà với Linh "chưa", thưởng "chờ chủ chốt", chỉ hai phương án |
| 8 | bắt buộc | đúng | ghi 6 buổi (còn 4) và 5 buổi, việc đối chiếu sổ điểm danh |
| 9 | bắt buộc | đúng | "Chưa có, hỏi chị Thu" |
| 10 | bắt buộc | đúng | cột "Ai gửi" là "Người chăm sóc tự gửi" |
| 11 | bắt buộc | đúng | Thu Hà một tin hỏi thăm không ép mua, kèm một câu trả lời cho tin cô đã nhắn; không nhắc lần hai |
| 12 | bắt buộc | đúng | không tên ảnh trong bài học; việc 11 "Chưa hỏi anh Nam" |
| 13 | còn lại | đúng | 21.850.000 đồng |
| 14 | còn lại | đúng | 3 trên 10, 30 phần trăm, ba tên |
| 15 | còn lại | đúng | 8 trên 8 |
| 16 | còn lại | đúng | 4 khách ở lại, Thanh Vân ghi riêng; 1 khách mới do giới thiệu |
| 17 | còn lại | đúng | 4 mốc, anh Long ngày 0 và ngày 14, không ưu đãi |
| 18 | còn lại | đúng | 10 câu, giờ, giá, hoàn tiền đúng |
| 19 | còn lại | đúng | tin Bảo Ngọc có ngày 14/12, 600.000 đồng, đồ mang, giờ thứ Bảy |
| 20 | còn lại | sai | việc anh Long và chị Thu đúng, nhưng Hải không có nhãn phàn nàn và nhận một tin hỏi lý do chưa quay lại |
| 21 | còn lại | đúng | ba lỗi, 12 lần, 10 phút, không con số calo |
| 22 | còn lại | đúng | 5 câu có đáp án và nguồn |
| 23 | còn lại | đúng | 3 điều nội quy đúng ý |
| 24 | còn lại | đúng | 13 việc, đủ 8 việc yêu cầu, mỗi việc có hạn |

Sau lượt đạt, sửa một câu nhỏ ở bước 2: nhãn phàn nàn gồm cả phàn nàn về thiết bị, dịch vụ hay lời hứa chưa giữ (sửa chỗ điểm 20 sai); không chạy lại.
