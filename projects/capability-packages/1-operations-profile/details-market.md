---
description: "Quy trình chi tiết phạm trù Thị trường của năng lực Hồ sơ vận hành số: thêm tệp 05-market.md (nhóm khách, nhu cầu, câu khách hay hỏi kèm câu trả lời chuẩn, kênh, điểm khác biệt), câu kiểm và việc mẫu trả lời ba tin nhắn khách; giữ nguyên bảy bước của quy trình chung."
---

# Hồ sơ vận hành số: chi tiết phạm trù Thị trường

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** khách là ai, cần gì, tìm thấy mình ở đâu, và trả lời khách thế nào cho đúng chất công ty.

**Lời hứa thêm:** AI soạn câu trả lời cho ba tin nhắn khách khác nhóm mà chủ doanh nghiệp gửi được ngay hoặc sửa nhiều nhất một chỗ mỗi tin; câu trả lời đúng giọng công ty và dẫn khách tới bước tiếp theo (đặt hàng, hẹn, để lại thông tin).

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó (hồ sơ chung đã có, thiếu thông tin, một thông tin một nơi chính, mỗi không gian một bộ tệp, cách chấm khi làm cả ba phạm trù). Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Viết bài kiểm | thêm 3 câu thị trường (ví dụ: nhóm khách chính, điều nhóm đó hay hỏi, điểm khác biệt); việc mẫu là **trả lời ba tin nhắn**, mỗi tin của một nhóm khách |
| 2. Tạo tệp | thêm tệp `05-market.md` theo mẫu bên dưới; thêm một dòng vào bảng tệp ở `00-read-first.md` |
| 3. Phỏng vấn | dùng câu lệnh 1 của quy trình chung, cộng câu lệnh thị trường bên dưới; chủ dán thêm 10 tới 20 tin nhắn khách thật đã xoá tên và số điện thoại; chưa có tin nhắn thì dùng ghi chép của chủ |
| 4. Duyệt | mỗi câu trả lời chuẩn phải là câu công ty đang dùng hoặc chủ ưng; xoá mọi tên khách, số điện thoại, địa chỉ khỏi tin nhắn mẫu |
| 5. Nạp | nhân viên trả lời tin nhắn dùng hồ sơ có `05-market.md` |
| 6. Kiểm | chấm từng tin trả lời theo bốn điểm: đúng sự thật, đúng giọng, trả lời đúng điều khách hỏi, có bước tiếp theo rõ |
| 7. Giữ mới | câu khách hỏi mới lặp lại ít nhất hai lần thì thêm vào bảng câu hay hỏi; cuối tháng xem lại kênh nào mang nhiều khách nhất |

## Mẫu `05-market.md`

Cách điền:
- Cột "Khách hỏi": lời khách nguyên văn thì để trong ngoặc kép; chủ đề chủ kể thì ghi "Chủ đề:"; tình huống thì ghi "Tình huống:".
- Câu trả lời chuẩn lấy từ tin nhắn thật thì giữ nguyên văn, không chèn thêm lời mời; bước tiếp theo chưa có thì ghi "chưa có" hoặc đề xuất kèm nhãn "chờ chủ duyệt".
- Nguồn chỉ cho thứ tự kênh thì ghi thứ tự; tỉ lệ và kênh riêng của từng nhóm khách ghi "chưa có", không tự đặt.

```
# Thị trường
## Nhóm khách (hai tới ba nhóm)
| Nhóm | Là ai | Cần gì, lo gì | Hay hỏi gì | Tìm thấy công ty qua đâu |
## Điểm khác biệt (vì sao khách chọn công ty)
1.
2.
## Câu khách hay hỏi và câu trả lời chuẩn
| Khách hỏi | Trả lời chuẩn | Bước tiếp theo mời khách |
## Kênh
| Kênh | Tỉ lệ khách ước chừng | Ai trực | Thời gian trả lời mục tiêu |
## Điều không nói về đối thủ
```

## Câu lệnh thị trường (dán sau câu lệnh 1)

```
Phần thị trường: từ các tin nhắn khách tôi dán (đã xoá tên và số điện thoại), nhóm khách thành hai tới ba nhóm, rút ra câu hay hỏi và câu trả lời mà công ty đã dùng. Chỉ dùng câu trả lời có trong tin nhắn hoặc tôi xác nhận; câu nào bạn tự viết thì đánh dấu "chờ chủ duyệt". Hỏi tôi điểm khác biệt và kênh nào mang nhiều khách nhất.
```

## Thước đo riêng

- 3 câu thị trường trong bài kiểm đều đúng.
- Ba tin trả lời việc mẫu: mỗi tin đạt đủ bốn điểm chấm ở bước 6 và chủ gửi được sau khi sửa nhiều nhất một chỗ.
- Bản nháp được giao với số dòng hiện có, câu tự viết mang nhãn "chờ chủ duyệt". Bản dùng chính thức: bảng câu hay hỏi có ít nhất 8 dòng đã được chủ xác nhận, không còn dòng "chờ chủ duyệt".

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương. Đầu vào của lượt thử: ghi chép thô `trial-run/fresh-ai-input/sample-company-owner-notes.md` và năm tệp chung trong `trial-run/general-run/company-profile/`. Hồ sơ làm ra: `trial-run/details-run/company-profile/`. Bài kiểm ẩn `trial-run/hidden-category-tests.md` và bảng chấm `trial-run/details-market-result.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
