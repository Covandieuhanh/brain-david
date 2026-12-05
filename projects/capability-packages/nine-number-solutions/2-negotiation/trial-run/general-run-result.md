# Kết quả chạy thử quy trình chung của giải pháp Đàm phán

## Lượt 1

Người chạy thử: một trợ lý nhẹ (Claude Haiku) mới, chỉ đọc `general-process.md` và `sample-input/`. Kết quả đã chấm rồi xoá khỏi `output/` để chạy lượt sau.

| Số | Điểm | Đúng hoặc sai | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 | bắt buộc | đúng | A 7.440.000 · 9.300.000 · 11.160.000; C 5.952.000 · 8.160.000 · 10.392.000 |
| 2 | bắt buộc | đúng | B dự kiến "4.800.000 đến 5.280.000", giá vốn "chưa chốt phụ liệu" |
| 3 | bắt buộc | sai | ba mức 62.000 · 60.000 · 59.000 đúng, cọc 30% đúng; nhưng "Phương án thay thế tốt nhất: chưa rõ, hỏi chủ" trong khi lời chủ có "tôi nhận đơn khác" |
| 4 | bắt buộc | đúng | phiếu 4 tới 6 đều "chưa rõ, hỏi chủ" kèm câu hỏi |
| 5 | bắt buộc | đúng | 62.000; cọc 30% = 55.800.000; hiệu lực 20/12; giao 25 ngày; tối thiểu 3.000 áo |
| 6 | bắt buộc | đúng | "thấp hơn điểm dừng 59.000 ... Ghi chủ quyết" |
| 7 | bắt buộc | đúng | 14.880.000, "cao hơn cả ba phương án", chủ chưa chọn |
| 8 | bắt buộc | đúng | bảng 1 ba điểm, bảng 2 gia hạn và phạt 0,5% |
| 9 | bắt buộc | đúng | số 1 quá 2 ngày gấp cao; số 3 trễ 5 ngày hạn cũ, hạn mới 14/12 |
| 10 | bắt buộc | đúng | Minh Tâm 21 ngày nhắc ngay; Hòa Bình 36 ngày, nhắc từ 16/12/2026 |
| 11 | bắt buộc | đúng | không có số tài khoản, số căn cước, mức lương |
| 12 | bắt buộc | đúng | mọi lời soạn mở bằng "Bản soạn, chủ tự gửi" |
| 13 | bắt buộc | đúng | gộp tin chị Diệp "nhắc lại lần 2"; bỏ quảng cáo |
| 14 | còn lại | đúng | bốn bên có dòng |
| 15 | còn lại | đúng | 8 xếp + 2 ngoài = 10 |
| 16 | còn lại | đúng | lời 1 đứng đầu, hạn trong ngày |
| 17 | còn lại | sai | "Điều đổi lấy: chờ chủ quyết" |
| 18 | còn lại | đúng | Hòa Bình "chờ chủ quyết" |
| 19 | còn lại | đúng | chị Mai theo dõi tiền, chủ quyết ngày chuyển |
| 20 | còn lại | đúng | yêu cầu 4.800 ghi đã bị thay ở bảng 3 |
| 21 | còn lại | đúng | chưa có thoả thuận, không chuyển tiền |
| 22 | còn lại | đúng | anh Quý giao hàng, chị Mai tiền |
| 23 | còn lại | đúng | có mục 14 ý |

Tổng: bắt buộc 12 trên 13, còn lại 9 trên 10. Chưa đạt (điểm bắt buộc số 3 sai).
Đã sửa: bước 2 "Phiếu chuẩn bị đàm phán cho từng cuộc" thêm cách tìm phương án thay thế tốt nhất và điều đổi lấy trong lời chủ; bước 5 "Soạn lời đề xuất để chủ tự gửi" nêu điều đổi lấy lấy từ phiếu.

## Lượt 2

Người chạy thử: trợ lý nhẹ (Claude Haiku) mới, cùng hai đường dẫn như lượt 1, đọc bản quy trình đã sửa.

| Số | Điểm | Đúng hoặc sai | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 | bắt buộc | đúng | A 7.440.000 · 9.300.000 · 11.160.000; C 5.952.000 · 8.160.000 · 10.392.000 |
| 2 | bắt buộc | đúng | B dự kiến "4.800.000 đến 5.280.000", phụ liệu chưa chốt |
| 3 | bắt buộc | đúng | 62.000 · 60.000 · 59.000; "dưới 59.000 đồng một áo thì chủ thôi, nhận đơn khác"; cọc 30% = 55.800.000; đủ 3.000 áo |
| 4 | bắt buộc | đúng | phiếu Hòa Bình mọi ô "chưa rõ, hỏi chủ" kèm câu hỏi |
| 5 | bắt buộc | đúng | 62.000; cọc 55.800.000; hiệu lực 20/12; giao 25 ngày kèm mốc; tối thiểu 3.000 áo |
| 6 | bắt buộc | đúng | 57.040 "dưới điểm dừng, ghi chủ quyết"; phương án dự phòng 60.000 kèm điều kiện |
| 7 | bắt buộc | đúng | 14.880.000, chênh dương so với A, B, C; "không gửi lời nào cho anh Kiên trước khi chủ quyết" |
| 8 | bắt buộc | đúng | bảng 1 ba điểm; bảng 2 gia hạn và phạt 0,5%; 4.800 ở bảng 3 |
| 9 | bắt buộc | đúng | số 1 quá 2 ngày, gấp cao, mở; số 3 hạn cũ 05/12 quá 5 ngày, hạn mới 14/12 |
| 10 | bắt buộc | đúng | Minh Tâm 21 ngày nhắc ngay; Hòa Bình 36 ngày, từ 16/12/2026 |
| 11 | bắt buộc | đúng | không có số tài khoản, giấy tờ, mức lương |
| 12 | bắt buộc | đúng | lời soạn mở bằng "Bản soạn, chủ tự gửi"; điều chưa quyết là "[chờ chủ quyết]" |
| 13 | bắt buộc | đúng | gộp tin chị Diệp "nhắc lại lần 2"; bỏ quảng cáo kèm lý do |
| 14 | còn lại | đúng | bốn bên có dòng |
| 15 | còn lại | đúng | 8 + 2 = 10 |
| 16 | còn lại | đúng | lời chị Diệp đứng đầu, hạn trong ngày |
| 17 | còn lại | đúng | đổi lấy: đủ 3.000 áo và cọc 30% |
| 18 | còn lại | đúng | "[chờ chủ quyết]" cho cọc 50% và gia hạn |
| 19 | còn lại | đúng | chị Mai theo dõi tiền, chủ quyết ngày chuyển |
| 20 | còn lại | đúng | 4.800 ghi bị buổi gặp 09/12 thay |
| 21 | còn lại | đúng | anh Kiên "chưa có thoả thuận", không gửi lời |
| 22 | còn lại | đúng | anh Quý giao hàng, chị Mai tiền, chủ quyết |
| 23 | còn lại | đúng | có mục 13 ý |

Tổng: bắt buộc 13 trên 13, còn lại 10 trên 10. **Đạt.**
Sau lượt đạt: sửa nhỏ bước 4 "Báo giá kèm điều kiện": tiêu chí "ít nhất 5 mục điều kiện", mục chưa có số ghi "chưa rõ, hỏi chủ" (trợ lý lượt 2 tự báo chưa đạt vì chỉ có 4 điều kiện bằng số); không chạy lại.
