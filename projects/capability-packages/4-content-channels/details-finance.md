---
description: "Quy trình chi tiết phạm trù Tài chính của năng lực Nội dung và kênh tự vận hành: đo chi phí (giờ công, tiền quảng cáo) và kết quả (tin nhắn, đơn) của từng kênh, tính chi phí một đơn, quyết định giữ, đổi cách làm hay giảm kênh sau ít nhất hai tuần; giữ nguyên bảy bước của quy trình chung."
---

# Nội dung và kênh tự vận hành: chi tiết phạm trù Tài chính

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** tiền và giờ công bỏ vào từng kênh mang về bao nhiêu tin nhắn, bao nhiêu đơn, và kênh nào đáng giữ.

**Lời hứa thêm:** sau hai tuần đăng, chủ có bảng chi phí và kết quả từng kênh, chi phí một đơn tính đúng, và một quyết định giữ, đổi cách làm hay giảm cho từng kênh dựa trên số, không dựa trên cảm giác.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 10 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Chọn khách mục tiêu và viết bài kiểm trước | chủ ghi vào thẻ tuần **giá một giờ công** dùng để tính (chủ tự đặt), ngân sách quảng cáo tuần nếu có, và mục tiêu số đơn mỗi kênh |
| 2. Ghi một bản nói thật | không thêm; chủ không cần nói số liệu tài chính trong bản ghi |
| 3. Chép lời và làm sạch | mọi con số doanh thu, giá vốn, chi phí chủ lỡ nói thuộc nhóm hai của danh sách cấm: người lo kênh gạch tay khỏi bản chép trước khi dán vào AI |
| 4. Lọc ý theo khách mục tiêu | ý có giá hay chương trình chỉ dùng khi khớp đúng hồ sơ công ty (giá, hạn, điều kiện) |
| 5. Viết bộ bài cho từng kênh và lịch đăng tuần | mỗi bài có **mã bài** (ví dụ: F1, Z1, T1) để khách nhắn hay người bán ghi đơn theo mã; bài quảng cáo trả tiền đánh dấu riêng |
| 6. Kiểm đúng lời, chủ duyệt, người phụ trách tự đăng | AI kiểm thêm: giá, phí, hạn chương trình trong bài khớp hồ sơ từng con số |
| 7. Đọc số liệu cuối tuần, giữ cái hiệu quả | điền "Bảng chi phí và kết quả kênh", tính chi phí một tin nhắn và một đơn, áp "Luật quyết định kênh" |

## Mẫu "Bảng chi phí và kết quả kênh"

```
Giá một giờ công chủ đặt: <số tiền> · Kỳ: tuần <ngày> đến <ngày>
| Kênh | Số bài | Giờ công | Tiền giờ công | Tiền quảng cáo | Tổng chi phí | Tin nhắn hỏi | Đơn | Chi phí một tin nhắn | Chi phí một đơn |
Dòng cuối "Cộng dồn": cộng số của mọi tuần trong kỳ rồi tính lại chi phí một tin nhắn và một đơn trên tổng cộng dồn.
Cách làm tròn: tới đồng, tính trên tổng trước khi chia, không lấy trung bình của các tuần.
Nguồn đơn: hỏi khách "anh chị biết tiệm qua đâu", ghi vào sổ đơn cột "kênh"
```

## Luật quyết định kênh

- Mới có một tuần số liệu: mọi kênh ghi "theo dõi thêm", không bỏ kênh nào.
- Hai tuần liền 0 đơn: dừng đăng mới trên kênh đó hoặc đổi cách làm (đổi lời kêu gọi, đổi loại bài), chuyển giờ công sang kênh có chi phí một đơn thấp nhất.
- Đề xuất đổi cách làm thì ghi kèm điều kiện dừng: tuần kế tiếp vẫn 0 đơn thì dừng đăng mới trên kênh đó.
- Giờ công chuyển sang kênh có chi phí một đơn thấp nhất phải dùng cho loại bài đúng luật của kênh đó (ví dụ kênh chỉ cho đăng nhật ký thì không tăng bằng cách gửi tin hàng loạt); số giờ chuyển do chủ quyết.
- Kênh có quảng cáo: chi phí một đơn cao hơn kênh không quảng cáo thì xem lại bài quảng cáo trước khi tăng tiền.
- Chủ quyết; AI chỉ tính và đề xuất kèm số.

## Câu lệnh tài chính (dán sau câu lệnh 5 của quy trình chung)

```
Phần tài chính: tính cho từng kênh tiền giờ công (giờ công nhân <giá một giờ công>), tổng chi phí (cộng tiền quảng cáo), chi phí một tin nhắn và chi phí một đơn, cho từng tuần và cộng dồn. Kênh 0 đơn ghi "không có đơn", không chia. Áp luật: một tuần thì ghi "theo dõi thêm"; hai tuần liền 0 đơn thì đề xuất dừng hoặc đổi cách làm (đổi cách làm thì ghi kèm điều kiện dừng ở tuần kế tiếp); chuyển giờ công sang kênh có chi phí một đơn thấp nhất, dùng cho loại bài đúng luật của kênh đó, số giờ chuyển do chủ quyết. Thêm dòng "Cộng dồn" cuối bảng, làm tròn tới đồng trên tổng trước khi chia. Chỉ dùng số trong bảng tôi dán, ô trống ghi "chưa có". Trình bày phép tính để tôi kiểm lại.
```

## Thước đo riêng

- Câu kiểm: "Kênh nào có chi phí một đơn thấp nhất trong hai tuần, bao nhiêu?"; "Kênh nào phải dừng hoặc đổi cách làm, vì sao?"; "Một tuần số liệu thì quyết định gì?" Cả ba đúng theo bảng.
- Việc mẫu: từ số liệu hai tuần, lập bảng chi phí và kết quả kênh, mọi phép tính đúng tới đồng (làm tròn tới đồng), quyết định từng kênh đúng luật quyết định kênh.
- Không bài nào và không bảng nào dùng cho khách chứa doanh thu, giá vốn hay chi phí thuê.

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương, giá một giờ công 40.000 đồng. Tuần đầu Zalo cửa hàng: 3 bài, 1 giờ công, không quảng cáo, 18 tin nhắn, 9 đơn; tiền giờ công 40.000 đồng, chi phí một đơn khoảng 4.444 đồng; quyết định tuần đầu: "theo dõi thêm". Số liệu đủ hai tuần nằm ở `trial-run/sample-input/channel-results-weekly.md`. Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm.
