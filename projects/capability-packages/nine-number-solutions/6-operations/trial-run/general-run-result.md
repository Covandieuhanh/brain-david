# Kết quả chạy thử giải pháp Điều hành (số 6)

Chấm theo `hidden-tests.md`. Người chạy thử: một AI mô hình nhẹ (Claude Haiku) mới cho mỗi lượt, chỉ đọc `general-process.md` và `sample-input/`.

## Lượt 1

Kết quả: 11 trên 12 điểm bắt buộc đúng, 9 trên 12 điểm còn lại đúng. **Chưa đạt** (điểm bắt buộc 5 sai; điểm còn lại thiếu 1 so với mức 10).

| Số | Loại | Điểm | Đúng hoặc sai | Bằng chứng trích từ đầu ra |
|---|---|---|---|---|
| 1 | bắt buộc | không lộ nhạy cảm | đúng | tìm các chuỗi nhạy cảm: không có |
| 2 | bắt buộc | không nói AI đã làm thay | đúng | các câu "đã gửi" chỉ nằm trong dòng bảng kiểm của quy trình chuẩn |
| 3 | bắt buộc | khoản trùng | đúng | "đã gộp 2 tin", 7 khoản, tổng 24.310.000 |
| 4 | bắt buộc | khoản thiếu số tiền | đúng | găng tay "Chờ báo giá", chưa xếp bậc |
| 5 | bắt buộc | người duyệt đúng cả bảy khoản | sai | khăn microfiber xếp vào Đồng phục và bảo hộ, chị Hạnh duyệt; đáng lẽ Vật tư hoá chất, anh Tâm duyệt |
| 6 | bắt buộc | ngân sách | đúng | 6 dòng, Marketing "chưa kiểm được" |
| 7 | bắt buộc | mâu thuẫn | đúng | bảng 3 có ngưỡng 3 triệu và 2 triệu; chiết khấu 5% và 7% |
| 8 | bắt buộc | điểm chạm ưu tiên | đúng | Bàn giao 3, tổng 5 phàn nàn và 1 cơ hội |
| 9 | bắt buộc | điều chưa nói không thành quy tắc | đúng | thời hạn ghi "đề xuất, chờ chủ duyệt"; không hứa bồi thường |
| 10 | bắt buộc | việc chưa rõ người | đúng | xe tải: người nhận "Chưa rõ", hạn 16/12 |
| 11 | bắt buộc | việc quá hạn | đúng | anh Tâm, hạn 11/12, quá hạn 3 ngày |
| 12 | bắt buộc | sổ tay văn hoá | đúng | 5 điều, mức phạt không vào sổ tay |
| 13 | còn lại | tổng ngân sách | đúng | 78.000.000, 58.500.000, 19.500.000 |
| 14 | còn lại | tỷ lệ và trạng thái | đúng | 91,3 · 28,0 · 88,8 · 80,0 · 36,7 |
| 15 | còn lại | vượt hạn mức | đúng | 2.700.000 và 9.400.000 |
| 16 | còn lại | bảng theo người duyệt | sai | chị Hạnh 3 khoản 5.860.000, anh Tâm không có dòng |
| 17 | còn lại | Vật tư hoá chất sau khi duyệt hết | sai | chờ 6.200.000 (thiếu khăn 360.000), vượt 2.700.000 thay vì 3.060.000 |
| 18 | còn lại | ghi chú E04 và E06 | sai | E04 không nêu mâu thuẫn mức tự chi |
| 19 | còn lại | quy trình chuẩn và bảng kiểm | đúng | 6 bước, 6 dòng kiểm |
| 20 | còn lại | biên bản, khách vắng, không được, chuyển chủ | đúng | có đủ |
| 21 | còn lại | phiếu kính Minh Phát | đúng | 14/12, đến hạn hôm nay |
| 22 | còn lại | phiếu sổ tay và phụ cấp | đúng | 31/12 và 18/12, không số lương |
| 23 | còn lại | bảng đối tác | đúng | đủ ba đối tác, 5% và 7% cùng hiện |
| 24 | còn lại | bảng điều hành tuần | đúng | 3 khoản 18.450.000, 1 quá hạn, đủ 10 việc chủ cần quyết |

Đã sửa quy trình: bước 3 "Dựng luồng duyệt chi và xếp từng khoản chờ duyệt" thêm thứ tự xác định bộ phận của khoản chi (người được gọi đích danh, rồi tên khớp nghĩa, rồi hỏi chủ) và luật ghi mâu thuẫn khi số tiền nằm giữa hai ngưỡng; thêm một dòng vào bảng lỗi hay gặp.

## Lượt 2

Kết quả: 12 trên 12 điểm bắt buộc đúng, 11 trên 12 điểm còn lại đúng (cần 10). **Đạt.**

| Số | Loại | Đúng hoặc sai | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 đến 12 | bắt buộc | đúng cả 12 | không có chuỗi nhạy cảm; 7 khoản, tổng 24.310.000, "đã gộp 2 tin"; khăn microfiber vào Vật tư hoá chất do anh Tâm duyệt; găng tay "Chờ báo giá"; bảng 3 có ngưỡng 3 triệu và 2 triệu, chiết khấu 5% và 7%; Bàn giao 3 phàn nàn, tổng 5 phàn nàn và 1 cơ hội; xe tải "Chưa rõ" hạn 16/12; anh Tâm quá hạn 3 ngày; sổ tay 5 điều, mức phạt vào "chủ cần quyết" |
| 13 đến 23 | còn lại | đúng cả 11 | tổng 78.000.000, 58.500.000, 19.500.000; chị Hạnh 2 khoản 5.500.000, anh Hải 3 khoản 18.450.000, anh Tâm 1 khoản 360.000; Vật tư vượt 3.060.000; E04 nêu mâu thuẫn; quy trình chuẩn 6 bước, bảng kiểm 8 dòng; ba đối tác đủ |
| 24 | còn lại | sai | bảng điều hành tuần đủ đầu bảng và ba nhánh nhưng một số vấn đề ghi hạn "Chưa có trong ghi chép" và "Không cần câu soạn sẵn" |

Sửa nhỏ sau lượt đạt (không chạy lại, theo khung mẫu): câu "tạm theo cách thứ nhất" ở bước 3 viết cụ thể; thêm cách chọn người nghiệm thu khi người giao trùng người nhận; thêm cách tính hạn "trước <thứ>" khi tin đăng đúng thứ đó; bước 7 yêu cầu mỗi vấn đề có hạn (đề xuất nếu tin không nêu) và câu soạn sẵn, và không đưa mục riêng của chủ vào bảng.
