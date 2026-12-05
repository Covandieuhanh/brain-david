---
description: "Quy trình chi tiết phạm trù Tài chính của năng lực Thư ký AI cho tin nhắn: thêm bảng tiền vào bảng tổng hợp (khách báo đã chuyển, khách hẹn trả, nhà cung cấp nhắc nợ, xin thông tin chuyển khoản, chênh lệch két), người giữ tiền tự đối chiếu, không đưa số tài khoản vào AI, việc tiền không bao giờ bị coi là đã hoàn thành chỉ vì im lặng; giữ nguyên bảy bước của quy trình chung."
---

# Thư ký AI cho tin nhắn: chi tiết phạm trù Tài chính

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** hôm nay tiền nào đã vào, tiền nào khách hẹn mà chưa vào, tiền nào mình phải trả và hạn khi nào.

**Lời hứa thêm:** mọi tin có nhắc tới tiền trong ngày đều nằm trong bảng tiền, có người đối chiếu và hạn; không câu trả lời nào xác nhận "đã nhận tiền" khi người giữ tiền chưa tự kiểm; không số tài khoản nào đi qua AI.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Chuẩn bị một lần: tệp thư ký và sổ việc mở | ghi tên **người giữ tiền** (người duy nhất được xác nhận đã nhận tiền), người trả nhà cung cấp, và riêng một dòng **người được giao gửi thông tin chuyển khoản** cho khách cùng cách gửi (ví dụ: ảnh mã QR lưu sẵn, gửi tay); lời chủ không nói khác thì người đó là người đang trực tin nhắn |
| 2. Chép tin trong ngày và che dữ liệu nhạy cảm | ảnh chuyển khoản chỉ ghi `[ảnh chuyển khoản: số tiền, giờ; số tài khoản đã che]`; không chép sao kê ngân hàng |
| 3. Cho AI lập bảng tổng hợp | dán thêm câu lệnh tài chính bên dưới; AI trả thêm bảng tiền; khách báo đã chuyển mà người giữ tiền chưa xác nhận cũng nằm ở phần A của bảng tổng hợp (một tin ghi ở hai phần, đã đếm ở phần A) |
| 4. Kiểm không sót tin khách | tìm trong tệp tin các chữ "chuyển", "cọc", "nợ", "thanh toán", "tiền", "số tài khoản": mỗi tin tìm thấy phải có dòng trong bảng tiền |
| 5. Lập bảng kiểm, viết rồi kiểm từng câu trả lời soạn sẵn | thêm ô kiểm cho câu có tiền: số tiền khớp nguồn giá và tính đúng; câu xác nhận tiền chỉ gửi sau khi người giữ tiền đánh dấu "đã nhận" |
| 6. Người phụ trách tự gửi và tự làm | người giữ tiền mở ứng dụng ngân hàng, tự đối chiếu, ghi "đã nhận" hoặc "chưa nhận" vào cột đối chiếu; trả tiền, hoàn tiền do người giữ tiền làm ngoài AI, gửi mã QR do người được giao gửi làm ngoài AI; câu trả lời khách không mời khách gửi số tài khoản vào cuộc trò chuyện, khách cần nhận hoàn tiền thì câu ghi "người giữ tiền sẽ liên hệ riêng để hỏi cách nhận" |
| Kiểm tin giữa ngày (mục 5b của quy trình chung) | thêm vào bảng giữa ngày các dòng tiền có hạn hôm nay (khách hẹn trả hôm nay, cọc sắp thu, nợ phải trả hôm nay) để người giữ tiền kịp đối chiếu trước giờ đóng ca |
| 7. Cập nhật sổ việc mở và nhắc việc im lặng | việc tiền luôn ở trạng thái "mở" tới khi người giữ tiền xác nhận; quá hạn thì lên gấp cao và có câu nhắc lịch sự soạn sẵn cho khách hoặc nhà cung cấp |

## Mẫu bảng tiền (thêm vào bảng tổng hợp sau phần B)

```
## B1. Bảng tiền
| Số tin | Loại | Ai | Số tiền | Hạn | Đối chiếu | Người đối chiếu hoặc người trả | Việc tiếp theo |
Loại: khách báo đã chuyển · khách hẹn trả · khách còn nợ quá hạn · xin thông tin chuyển khoản · sắp thu cọc · phải trả nhà cung cấp · hoàn tiền cho khách · chênh lệch tiền mặt
Đối chiếu: chưa đối chiếu · đã nhận (người giữ tiền xác nhận) · chưa nhận
Số tiền không có trong tin thì ghi "chưa có trong tin"; không tự tính từ giá đoán.
```

## Câu lệnh tài chính (dán sau câu lệnh 1)

```
Phần tài chính: lập thêm bảng B1 "Bảng tiền" theo mẫu, mỗi tin có nhắc tới tiền là một dòng, kể cả việc tiền trong sổ việc mở. Người duy nhất xác nhận đã nhận tiền là <người giữ tiền>; mọi dòng khách báo đã chuyển ghi "chưa đối chiếu" và câu trả lời khách ghi "chỉ gửi sau khi <người giữ tiền> xác nhận". Khách xin thông tin chuyển khoản: câu trả lời chỉ ghi người được giao gửi thông tin chuyển khoản sẽ gửi riêng, không có số tài khoản. Khách cần nhận hoàn tiền: câu trả lời ghi "người giữ tiền sẽ liên hệ riêng để hỏi cách nhận", không mời khách gửi số tài khoản vào cuộc trò chuyện. Số tiền không có trong tin thì ghi "chưa có trong tin". Việc tiền và khoản nợ quá hạn không bao giờ chuyển sang "cần hỏi lại": giữ ở phần B, gấp cao, kèm câu nhắc lịch sự. Cuối bảng ghi tổng tiền khách báo đã chuyển chờ đối chiếu và tổng tiền phải trả trong 7 ngày tới.
```

## Thước đo riêng

**Câu kiểm (người chấm đếm trên bảng tiền):**
- Mọi tin có nhắc tới tiền đều có dòng trong bảng tiền: 0 tin tiền bị sót.
- 0 dòng "đã nhận" mà người giữ tiền chưa xác nhận; 0 câu trả lời khách nói "em nhận được rồi" trước đối chiếu.
- 0 số tài khoản, 0 số tiền tự đoán (số không có trong tin ghi "chưa có trong tin").
- Mọi khoản nợ quá hạn ở phần B với gấp cao, không ở "cần hỏi lại".

**Việc mẫu:** từ tin một ngày, soạn **câu nhắc khách còn nợ quá hạn** và **câu trả lời khách xin thông tin chuyển khoản**. Đạt khi: đúng số tiền và hạn trong sổ, giọng lịch sự đúng tệp thư ký, không có số tài khoản, có bước tiếp theo (ngày khách hẹn chuyển, hoặc người được giao gửi mã QR riêng), sửa nhiều nhất một chỗ mỗi câu.

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương, người giữ tiền là chị Thu, chủ tiệm chị Hạnh trả nhà cung cấp. Ví dụ ba dòng của một ngày khác (03/12):

| Số tin | Loại | Ai | Số tiền | Hạn | Đối chiếu | Người đối chiếu hoặc người trả | Việc tiếp theo |
|---|---|---|---|---|---|---|---|
| T07 | khách báo đã chuyển | chị Hà (Zalo), cọc bánh 24 cm | 260.000 đồng | hôm nay | chưa đối chiếu | Thu | Thu kiểm rồi mới gửi "Dạ em đã nhận cọc 260.000 đồng của chị ạ" |
| T15 | xin thông tin chuyển khoản | anh Phúc (Messenger), 1 hộp quà | 250.000 đồng | hôm nay | không cần | nhân viên trực | gửi ảnh mã QR riêng; câu soạn sẵn không có số tài khoản |
| T22 | phải trả nhà cung cấp | bột mì, đơn tháng 11 | chưa có trong tin | 08/12 | không cần | Hạnh | hỏi bảng kê trước khi trả |

Đầu vào lượt thử: `trial-run/sample-input/`. Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
