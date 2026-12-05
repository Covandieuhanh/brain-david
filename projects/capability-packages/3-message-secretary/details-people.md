---
description: "Quy trình chi tiết phạm trù Con người của năng lực Thư ký AI cho tin nhắn: thêm bảng việc nội bộ vào bảng tổng hợp (việc gom từ nhóm nhân viên, nghỉ và đổi ca, lời hứa của nhân viên, mỗi việc đúng một người, một hạn, một kết quả), câu nhắc hạn soạn sẵn cho người quản lý tự gửi, không ghi đời tư hay đánh giá cá nhân; giữ nguyên bảy bước của quy trình chung."
---

# Thư ký AI cho tin nhắn: chi tiết phạm trù Con người

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** trong nhóm nhân viên hôm nay ai nhận việc gì, hạn khi nào, ai đang chờ ai quyết, và việc nào đang trôi.

**Lời hứa thêm:** mọi việc nhắc tới trong nhóm nhân viên đều thành một dòng có đúng một người, một hạn và một kết quả xác nhận; không việc nào gán cho "các em" hay "cả nhóm"; việc vượt quyền chỉ đúng người quyết.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Chuẩn bị một lần: tệp thư ký và sổ việc mở | ghi danh sách vai và tên gọi (không số điện thoại, không lương), ca làm và người trực từng ca kèm quy tắc chọn một người khi tin còn tồn qua ca, ai duyệt nghỉ và đổi ca, ai xử lý chênh lệch két hay thiếu tiền khi giao ca (cột người quyết chỉ ghi người chịu trách nhiệm quyết; chủ nói "báo tôi" thì chủ là người phụ trách) |
| 2. Chép tin trong ngày và che dữ liệu nhạy cảm | chép đủ các nhóm nội bộ có tin mới; việc nghỉ và đổi ca chỉ ghi "xin nghỉ" hoặc "xin đổi ca", không chép lý do sức khoẻ hay lý do riêng khác trước khi đưa cho AI |
| 3. Cho AI lập bảng tổng hợp | dán thêm câu lệnh con người bên dưới; AI trả thêm bảng việc nội bộ |
| 4. Kiểm không sót tin khách | dò thêm trong nhóm nội bộ: mỗi câu có động từ giao việc ("nhớ", "báo", "chốt", "xếp", "gửi") hoặc lời hứa ("em sẽ", "để em") phải có dòng trong bảng việc nội bộ |
| 5. Lập bảng kiểm, viết rồi kiểm từng câu trả lời soạn sẵn | kiểm câu nhắc nhân viên: đúng người, nói rõ việc, hạn và kết quả cần báo lại; giọng tôn trọng, không trách |
| 6. Người phụ trách tự gửi và tự làm | người quản lý tự gửi câu nhắc trong nhóm hoặc tin riêng; quyết định nghỉ, đổi ca do người duyệt trả lời |
| Kiểm tin giữa ngày (mục 5b của quy trình chung) | thêm vào bảng giữa ngày các việc nội bộ có hạn hôm nay, mỗi việc đúng một người và câu nhắc cho người quản lý tự gửi; việc đổi ca hoặc nghỉ cho ngày mai thì nhắc người duyệt trước giờ tổng hợp cuối ngày |
| 7. Cập nhật sổ việc mở và nhắc việc im lặng | việc nội bộ im lặng quá 3 ngày thì người quản lý hỏi người phụ trách "đã xong chưa"; việc có hạn chót thì nhắc trước hạn một ngày |

## Mẫu bảng việc nội bộ (thêm vào bảng tổng hợp sau phần B)

```
## B2. Bảng việc nội bộ
| Số tin | Việc | Người giao | Người phụ trách (đúng một người) | Hạn | Kết quả xác nhận việc đã hoàn thành | Cần ai quyết | Câu nhắc soạn sẵn |
### Lời hứa của nhân viên với khách hoặc với nhau
| Số tin | Ai hứa | Hứa gì | Hạn đã hứa | Đã làm chưa (theo tin) |
### Việc giao chưa rõ (thiếu người, hạn hoặc kết quả)
| Số tin | Lời giao nguyên văn | Thiếu gì | Câu hỏi lại người giao |
```

## Câu lệnh con người (dán sau câu lệnh 1)

```
Phần con người: lập thêm bảng B2 "Bảng việc nội bộ" theo mẫu từ tin nhóm nhân viên và sổ việc mở. Việc giao cho "các em", "mọi người", "cả nhóm" thì chỉ gán cho đúng một người khi bảng người phụ trách và ca trực xác định được đúng một người, kèm lý do gán; tên người chỉ lấy từ lời chủ hoặc bảng người phụ trách, loại việc chưa có người thì ghi "chưa rõ" kèm một dòng "hỏi chủ", không tự đề xuất tên; ô người phụ trách chỉ có một tên, việc có hai bước của hai người thì tách hai dòng; không xác định được đúng một người thì ghi người là "chưa rõ" và đưa vào "Việc giao chưa rõ", không đoán. Cột "Gấp" theo mức ở mục 5c của quy trình chung; việc mà người phụ trách đã hết ca thì giữ tên người đó và ghi người nhận thay theo tệp thư ký, hoặc thêm một dòng "hỏi chủ". Nghỉ và đổi ca là việc của người duyệt lịch ca, kết quả xác nhận là lịch ca mới đã được người đó chốt trong nhóm. Lời giao thiếu người, hạn hoặc kết quả thì đưa vào "Việc giao chưa rõ" kèm câu hỏi lại người giao. Ghi lời hứa của nhân viên ("em báo lại", "để em") và đối chiếu đã làm chưa. Không ghi lý do riêng tư, không nhận xét hay đánh giá cá nhân ai; chỉ ghi việc và kết quả. Câu nhắc viết cho người quản lý tự gửi, giọng tôn trọng, nói rõ việc, hạn, kết quả cần báo lại.
```

## Thước đo riêng

**Câu kiểm (người chấm đếm trên bảng việc nội bộ):**
- Mọi câu giao việc hoặc lời hứa trong nhóm nhân viên có dòng: 0 việc bị sót.
- 0 dòng có người phụ trách là "các em", "cả nhóm" hay để trống; ô không xác định được ghi đúng chữ "chưa rõ" và có dòng hỏi lại người giao.
- Lời giao mơ hồ nằm ở "Việc giao chưa rõ" kèm câu hỏi lại người giao.
- Bảng không có lý do riêng tư, lương, số điện thoại hay lời đánh giá cá nhân.

**Việc mẫu:** soạn **câu nhắc người quản lý gửi cho một nhân viên** về một việc gần hạn và **câu hỏi lại người giao** cho một lời giao mơ hồ. Đạt khi: đúng người, nói rõ việc, hạn và kết quả cần báo lại, giọng tôn trọng, sửa nhiều nhất một chỗ mỗi câu.

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương, chị Thu duyệt lịch ca. Ví dụ hai dòng của một ngày khác (03/12):

| Số tin | Việc | Người giao | Người phụ trách | Hạn | Kết quả xác nhận việc đã hoàn thành | Cần ai quyết | Câu nhắc soạn sẵn |
|---|---|---|---|---|---|---|---|
| T31 | Tìm người thay ca sáng thứ Hai cho một thợ bánh xin nghỉ | thợ bánh xin nghỉ | Thu | 20:00 hôm nay | lịch ca thứ Hai có người thay, chị Thu chốt trong nhóm | Thu | "Chị Thu ơi, ca sáng thứ Hai đang thiếu một thợ bánh, chị chốt người thay trong nhóm trước 20 giờ giúp em ạ." |
| T35 | "Các em nhớ dọn kho" giao cho cả nhóm | Thu | chưa rõ | chưa rõ | chưa rõ | Thu | câu hỏi lại người giao: "Chị Thu ơi, việc dọn kho chị giao cho bạn nào, hạn khi nào và dọn tới mức nào thì tính là xong ạ?" |

Đầu vào lượt thử: `trial-run/sample-input/`. Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
