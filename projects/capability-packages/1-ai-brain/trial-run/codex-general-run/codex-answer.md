## Sáu tệp

### Bước 1 — Bài kiểm giữ riêng

```text
=== FILE: test-answers.md ===
# Bài kiểm cho nhân viên mới của tiệm bánh Mộc Hương

1. Tiệm bánh Mộc Hương bán những loại bánh chính nào, và bánh có đặc điểm gì?
   Đáp án: Tiệm bán bánh kem sinh nhật và bánh mì ngọt. Bánh làm trong ngày, không dùng chất bảo quản. Bánh kem dùng kem tươi.

2. Bánh bán chạy nhất quanh năm là bánh nào và giá bao nhiêu?
   Đáp án: Bánh kem tròn 20 cm vị dâu kem tươi, giá 380.000 đồng.

3. Nhóm khách đông nhất của tiệm là ai và họ thường hỏi gì?
   Đáp án: Các bà mẹ từ 25 đến 40 tuổi đặt bánh sinh nhật cho con. Họ thường hỏi về độ ngọt, khả năng vẽ nhân vật hoạt hình và thời gian giao.

4. Tiệm mở cửa vào giờ nào và nghỉ những ngày nào?
   Đáp án: Từ 7 giờ đến 21 giờ hằng ngày, trừ mùng 1 đến mùng 3 Tết.

5. Đơn hàng trong bán kính 5 km được tính phí giao như thế nào?
   Đáp án: Phí giao là 20.000 đồng. Đơn từ 500.000 đồng được miễn phí giao trong bán kính 5 km.

6. Khách đặt bánh kem phải đặt cọc bao nhiêu và trả phần còn lại khi nào?
   Đáp án: Đặt cọc 50% và trả phần còn lại khi nhận bánh.

7. Nhân viên được tự giảm giá tối đa bao nhiêu cho khách quen hoặc đơn từ 1.000.000 đồng? Ai quyết trên mức đó?
   Đáp án: Nhân viên được tự giảm tối đa 10%. Trên mức đó phải hỏi chị Hạnh, chủ tiệm.

8. Nhân viên xưng hô với khách như thế nào?
   Đáp án: Xưng “em”, gọi khách là “anh” hoặc “chị”, không gọi khách là “bạn”.

9. Khi khách phàn nàn bánh giao bị móp, nhân viên làm gì trước và có thể đề nghị gì nếu lỗi do tiệm?
   Đáp án: Xin lỗi trước rồi xin ảnh bánh. Nếu lỗi do tiệm, đề nghị làm lại miễn phí hoặc hoàn tiền 100%.

10. Theo ghi chép, chương trình Giáng sinh nhận đặt bánh khúc cây đến ngày nào, bánh giá bao nhiêu và hộp quà mua kèm được giảm bao nhiêu?
    Đáp án: Nhận đặt đến hết ngày 23 tháng 12. Bánh khúc cây giá 350.000 đồng. Hộp quà 12 cái mua kèm được giảm 10%.

## Việc mẫu

Soạn một tin nhắn trả lời khách: “Chị muốn đặt bánh kem tròn 20 cm vị dâu kem tươi, lấy tại tiệm lúc 5 giờ chiều nay. Bây giờ là 10 giờ sáng. Bánh giá bao nhiêu, chị cần cọc bao nhiêu?”

Căn cứ chấm: Báo giá 380.000 đồng, cọc 190.000 đồng và trả 190.000 đồng khi nhận. Nêu mốc đặt trước 12 giờ trưa để lấy từ 17 giờ cùng ngày. Hỏi khách muốn ghi chữ gì trên bánh để hoàn thiện thông tin đặt đơn. Xưng “em”, gọi khách là “chị”, có lời chào và cảm ơn.
=== END FILE ===
```

### Bước 2 và 3 — Hồ sơ công ty

```text
=== FILE: 00-read-first.md ===
# Đọc trước: hồ sơ công ty tiệm bánh Mộc Hương

Mộc Hương là tiệm bánh bán bánh kem sinh nhật và bánh mì ngọt cho các gia đình, người làm văn phòng và khách đặt quà doanh nghiệp tại Cầu Giấy, Hà Nội.

## Các tệp trong hồ sơ

| Tệp | Chứa |
|---|---|
| 00-read-first.md | Giới thiệu hồ sơ, danh mục tệp và luật AI phải theo |
| 01-company.md | Công ty, sản phẩm, khách hàng, giá và chính sách |
| 02-voice.md | Cách nói chuyện và ba câu trả lời mẫu |
| 03-processes.md | Các việc lặp lại, từng bước, người quyết và điều kiện hoàn tất |
| 04-status.md | Việc đang làm, chương trình và thay đổi sắp tới. Ngày cập nhật: chưa có |

## Luật AI phải theo

1. Chỉ dùng thông tin trong hồ sơ. Điều hồ sơ không có thì nói “em cần hỏi lại anh chị chủ”, không đoán.
2. Giá, khuyến mãi, cam kết với khách: chỉ nói đúng như `01-company.md` và `04-status.md`.
3. Việc liên quan tới người khác (gửi tin, hẹn, chuyển tiền, hứa với khách ngoài chính sách): AI chỉ soạn sẵn, người phụ trách tự gửi.
4. Viết theo `02-voice.md`.
5. Thông tin ở `04-status.md` mới hơn thông tin ở tệp khác khi hai chỗ khác nhau.
=== END FILE ===
```

```text
=== FILE: 01-company.md ===
# Công ty

## Một đoạn giới thiệu

Tiệm bánh Mộc Hương do chị Hạnh làm chủ, mở từ năm 2019 và có một cửa hàng trên phố Trần Quốc Hoàn, Cầu Giấy, Hà Nội. Tiệm bán bánh kem sinh nhật, bánh mì ngọt và hộp bánh quà tặng cho gia đình, người làm văn phòng và khách đặt quà doanh nghiệp. Bánh làm trong ngày, không dùng chất bảo quản. Bánh kem dùng kem tươi, không dùng kem thực vật.

## Sản phẩm và dịch vụ

| Tên | Mô tả ngắn | Giá | Ghi chú |
|---|---|---|---|
| Bánh kem tròn 16 cm | Bánh kem sinh nhật | 280.000 đồng | Xem kế hoạch ngừng bán trong `04-status.md` |
| Bánh kem tròn 20 cm | Bánh kem sinh nhật, vừa cho khoảng 8 đến 10 người | 380.000 đồng | Vị dâu kem tươi bán chạy nhất quanh năm |
| Bánh kem tròn 24 cm | Bánh kem sinh nhật | 520.000 đồng | Đặt trước 12 giờ trưa có thể lấy từ 17 giờ cùng ngày |
| Bánh kem tạo hình theo yêu cầu | Bánh hình nhân vật hoặc nhiều tầng | Báo giá riêng, từ 650.000 đồng | Đặt trước hai ngày. Anh Long duyệt mẫu trước khi báo giá |
| Bánh mì ngọt | Bánh bán lẻ | 15.000 đến 35.000 đồng mỗi cái | Giá từng loại: chưa có |
| Hộp bánh quà tặng 12 cái | Hộp bánh dùng làm quà | 250.000 đồng | Bán chạy nhất dịp lễ |

## Khách hàng chính

| Nhóm khách | Nhu cầu | Câu hỏi thường gặp |
|---|---|---|
| Các bà mẹ từ 25 đến 40 tuổi | Đặt bánh sinh nhật cho con | Bánh có ít ngọt không, có vẽ được nhân vật hoạt hình không, giao kịp giờ không |
| Người làm văn phòng quanh Cầu Giấy | Mua bánh mì buổi sáng và đặt bánh sinh nhật cho đồng nghiệp | chưa có |
| Doanh nghiệp đặt quà | Đặt hộp quà dịp Trung thu, Tết và ngày 8 tháng 3 | chưa có |

Khách liên hệ nhiều nhất qua trang Facebook và Zalo của cửa hàng, sau đó là mua trực tiếp tại tiệm và đặt qua ứng dụng giao đồ ăn.

## Chính sách

- Giờ mở cửa, khu vực phục vụ: Tiệm mở từ 7 giờ đến 21 giờ hằng ngày, trừ mùng 1 đến mùng 3 Tết. Tiệm giao hàng trong nội thành Hà Nội.
- Thời gian làm bánh: Bánh kem tròn đặt trước 12 giờ trưa có thể lấy từ 17 giờ cùng ngày. Bánh kem tạo hình phải đặt trước hai ngày.
- Giao hàng: Trong bán kính 5 km, phí giao là 20.000 đồng. Đơn từ 500.000 đồng được miễn phí giao trong bán kính 5 km. Ngoài bán kính 5 km và vẫn thuộc nội thành Hà Nội, tiệm gọi xe công nghệ, khách trả theo giá xe.
- Thanh toán: Tiệm nhận tiền mặt hoặc chuyển khoản. Khách đặt bánh kem cọc 50% và trả phần còn lại khi nhận bánh.
- Đổi trả, bảo hành: Bánh tạo hình đã làm thì không hoàn cọc. Nếu bánh sai chữ, sai vị hoặc hỏng khi giao do lỗi của tiệm, tiệm làm lại miễn phí hoặc hoàn tiền 100%. Chính sách bảo hành riêng: chưa có.
- Giảm giá: Nhân viên được tự giảm tối đa 10% cho khách quen hoặc đơn từ 1.000.000 đồng. Mức trên 10% phải hỏi chị Hạnh, chủ tiệm. Với đơn doanh nghiệp từ 20 hộp quà, chị Thu, quản lý cửa hàng, báo giá và được giảm tối đa 15%.

## Điều công ty không làm, không hứa

- Tiệm không giao ra ngoại thành Hà Nội và không gửi bánh đi tỉnh.
- Tiệm có lựa chọn ít ngọt và không cam kết bánh hoàn toàn không đường.
- Vào giờ cao điểm, tiệm chỉ cam kết khung giao 30 phút, không cam kết giao đúng từng phút.
- Tiệm không nhận làm bánh có hình biểu trưng của thương hiệu khác.
=== END FILE ===
```

```text
=== FILE: 02-voice.md ===
# Cách nói chuyện

- Xưng hô với khách: Xưng “em”, gọi khách là “anh” hoặc “chị”.
- Giọng: Nhẹ nhàng, ngắn gọn, có lời chào và cảm ơn. Dùng tối đa một biểu tượng cảm xúc.
- Câu nên dùng: Khi báo thời gian, nêu giờ rõ ràng. Vào giờ cao điểm, báo khung giao 30 phút. Xem cách diễn đạt trong ba câu mẫu bên dưới.
- Câu không dùng: Không gọi khách là “bạn”, không nói “chắc là được” khi nói về giờ giao và không chê tiệm khác.
- Độ dài một tin trả lời: Viết ngắn. Giới hạn số câu hoặc số chữ: chưa có.

## Ba câu trả lời mẫu thật (chủ doanh nghiệp ưng)

1. Khách hỏi: “Bánh 20 cm cho mấy người ăn em?” · Công ty trả lời: “Dạ bánh 20 cm vừa cho khoảng 8 đến 10 người ăn chị ạ. Chị muốn vị dâu kem tươi bán chạy nhất bên em hay vị khác để em tư vấn thêm ạ?”
2. Khách hỏi: “Chiều nay 5 giờ lấy bánh được không?” · Công ty trả lời: “Dạ bánh tròn thì kịp chị ạ, em nhận đơn trước 12 giờ trưa là 5 giờ chiều có bánh. Bánh tạo hình thì cần đặt trước 2 ngày chị nhé.”
3. Tình huống khách phàn nàn: Bánh giao bị móp. Lời khách nguyên văn: chưa có. · Công ty trả lời: “Dạ em xin lỗi chị nhiều ạ. Chị gửi em ảnh bánh giúp em, bên em làm lại bánh mới giao ngay cho chị hoặc hoàn tiền 100%, chị chọn cách nào tiện cho chị ạ.”
=== END FILE ===
```

```text
=== FILE: 03-processes.md ===
# Các việc lặp lại

## Nhận đơn qua tin nhắn

1. Hỏi ngày giờ nhận, cỡ bánh, vị bánh, chữ viết trên bánh và khách muốn nhận tại tiệm hay giao. Nếu giao, hỏi địa chỉ giao hàng.
2. Với bánh tạo hình, xin ảnh mẫu và chuyển anh Long duyệt. Chỉ báo giá sau khi anh Long đồng ý.
3. Báo tổng tiền và xin khách đặt cọc 50% đối với đơn bánh kem.
4. Xác nhận lại đơn bằng một tin nhắn tóm tắt và ghi vào sổ đơn.

Ai quyết: Anh Long duyệt mẫu bánh tạo hình. Chị Thu báo giá đơn doanh nghiệp từ 20 hộp quà. Nhân viên áp dụng mức giảm trong phạm vi ở `01-company.md`. Người duyệt giá riêng cho bánh tạo hình: chưa có.  
Hoàn thành khi: Đơn đã được xác nhận bằng tin nhắn tóm tắt và đã ghi vào sổ đơn.

## Xử lý khách phàn nàn

1. Xin lỗi khách trước, sau đó xin ảnh bánh.
2. Nếu lỗi do tiệm, đề nghị làm lại miễn phí hoặc hoàn tiền 100%.
3. Nếu khách đòi bồi thường thêm hoặc chưa rõ lỗi do ai, chuyển chị Thu xử lý.

Ai quyết: Khách chọn làm lại hoặc hoàn tiền nếu lỗi do tiệm. Chị Thu xử lý trường hợp cần chuyển.  
Hoàn thành khi: chưa có.

## Giao ca tại cửa hàng

1. Ca sáng làm từ 6 giờ đến 14 giờ, ca chiều làm từ 13 giờ đến 21 giờ. Giao ca trong khoảng 13 giờ đến 14 giờ.
2. Người ca sáng ghi vào sổ các đơn chưa giao.
3. Người ca sáng và người ca chiều cùng đếm tiền mặt trong két và ký sổ giao ca.

Ai quyết: Chị Thu phụ trách lịch ca. Người quyết khi có chênh lệch trong bàn giao: chưa có.  
Hoàn thành khi: Đã ghi các đơn chưa giao, cùng đếm tiền mặt và ký sổ giao ca.

## Hướng dẫn nhân viên mới trả lời khách

1. Trong tuần đầu, nhân viên mới học bảng giá và chính sách, đồng thời đứng cùng nhân viên có kinh nghiệm ba ca.
2. Từ tuần thứ hai, nhân viên mới được trả lời tin nhắn một mình.
3. Chị Thu kiểm tra 10 tin nhắn đầu tiên.

Ai quyết: Chị Hạnh quyết việc tuyển người. Chị Thu kiểm tra 10 tin nhắn đầu tiên. Người xác nhận hoàn tất hướng dẫn: chưa có.  
Hoàn thành khi: Tiêu chí hoàn tất hướng dẫn sau khi kiểm tra 10 tin nhắn: chưa có.
=== END FILE ===
```

```text
=== FILE: 04-status.md ===
# Trạng thái (cập nhật ngày chưa có)

## Chương trình đang chạy

Theo ghi chép của chủ tiệm, chương trình Giáng sinh diễn ra trong tháng 12. Bánh khúc cây Noel giá 350.000 đồng, nhận đặt đến hết ngày 23 tháng 12. Khách mua kèm hộp quà 12 cái được giảm 10% giá hộp quà. Năm áp dụng và ngày bắt đầu nhận đặt: chưa có.

## Quyết định gần đây

Tiệm đã quyết định ngừng bán bánh kem tròn cỡ 16 cm vì ít người mua.

## Việc đang làm chưa xong

Tiệm đang tuyển thêm một thợ bánh và dự định có người trước Tết. Ngày dự kiến tuyển xong: chưa có.

## Thông tin sắp đổi

Theo ghi chép, bánh kem tròn cỡ 16 cm sẽ ngừng bán từ tháng 1 năm sau. Năm áp dụng: chưa có.
=== END FILE ===
```

## Bước 4 — Tự dò an toàn

Tôi đối chiếu cả sáu khối với ghi chép và danh sách kiểm ở mục 9. Tôi loại các số liệu chủ tiệm dành riêng cho chị Hạnh và chị Thu, gồm tỷ lệ giá vốn, tiền thuê mặt bằng, doanh thu bình quân và mức tăng doanh thu vào dịp lễ. Phần thanh toán chỉ giữ phương thức thanh toán và quy định đặt cọc. Quy trình giao hàng chỉ ghi thao tác hỏi địa chỉ giao, không lưu địa chỉ của khách cụ thể.

Các khối không chứa mật khẩu, mã xác thực, số tài khoản, số thẻ, giấy tờ tùy thân, lương từng người, số điện thoại hoặc địa chỉ cá nhân, hay nội dung hợp đồng bảo mật. Tôi tự đối chiếu giá, chính sách, giờ mở cửa và ba câu trả lời mẫu với ghi chép. Việc duyệt của chủ doanh nghiệp vẫn chưa diễn ra.

## Chỗ quy trình khó làm theo

| Vị trí | Chỗ khó làm theo | Đề xuất câu viết lại |
|---|---|---|
| Mục 4 và mục 5, bước 6 | “Không bao giờ đưa cho AI” có thể được hiểu là cấm đưa cả câu hỏi cho AI, trong khi bước kiểm yêu cầu dán câu hỏi. | “Giữ `test-answers.md` ngoài `company-profile`. Khi kiểm, chỉ đưa cho AI được kiểm 10 câu hỏi và đề bài mẫu. Người chấm giữ riêng đáp án và tiêu chí chấm.” |
| Mục 5, bước 3 và mục 7, câu lệnh 1 | “Khi đủ” chưa quy định lúc dừng nếu người cung cấp thông tin đã trả lời hết khả năng hoặc chỉ có ghi chép để thay phỏng vấn. | “Khi người cung cấp thông tin xác nhận đã trả lời hết phần họ biết, hoặc khi người giao việc chỉ định dùng ghi chép thay phỏng vấn, ghi ‘chưa có’ ở mọi mục còn thiếu rồi trả về đủ năm tệp.” |
| Mục 6, mẫu `00-read-first.md` và mục 9 | Mẫu liệt kê bốn tệp, còn tiêu chí nghiệm thu yêu cầu liệt kê đủ năm tệp. Trong lần thử này, tôi thêm dòng cho chính `00-read-first.md`. | “Bảng các tệp có năm dòng, gồm cả `00-read-first.md` với mô tả ‘Giới thiệu hồ sơ, danh mục tệp và luật AI phải theo’.” |
| Mục 6, mẫu `01-company.md` | Bảng sản phẩm chỉ có dòng tiêu đề. Sao chép nguyên mẫu sẽ thiếu dòng phân cách để hiển thị thành bảng Markdown. | “Thêm dòng `\|---\|---\|---\|---\|` ngay dưới dòng tiêu đề bảng sản phẩm.” |
| Mục 6, mẫu `02-voice.md` và `03-processes.md` | Mẫu chưa chỉ cách ghi khi có nguyên văn câu trả lời nhưng thiếu lời khách, hoặc khi có các bước xử lý nhưng chưa có điều kiện hoàn tất. | “Giữ nguyên phần có nguồn. Nếu chỉ biết tình huống, ghi ‘Tình huống khách hỏi’ hoặc ‘Tình huống khách phàn nàn’ và đánh dấu lời khách nguyên văn là ‘chưa có’. Nếu chưa có căn cứ về người quyết hoặc điều kiện hoàn tất, ghi ‘chưa có’ ở đúng trường.” |
| Mục 6, mẫu `04-status.md` và luật 5 trong `00-read-first.md` | Quy tắc ưu tiên theo tệp có thể khiến một quyết định tương lai bị áp dụng ngay. Ghi chép mẫu chỉ nói “tháng 1 năm sau” mà không có năm làm mốc. | “Ghi ngày cập nhật và ngày hiệu lực của từng thay đổi nếu có căn cứ. Chỉ áp dụng thông tin mới cho ngày giao dịch thuộc thời gian hiệu lực đã xác nhận. Nếu thiếu năm hoặc ngày hiệu lực cần thiết, ghi ‘chưa có’ và yêu cầu người phụ trách xác nhận trước khi báo khách.” |
| Mục 6, luật 1 trong `00-read-first.md` và mục 7, câu lệnh 2 | Hai câu trả lời cho dữ liệu thiếu có thể xung đột khi AI làm cả phần hỏi đáp và việc mẫu trong cùng một lượt. | “Trong phần 10 câu hỏi kiểm, trả lời ‘hồ sơ không có’ nếu thiếu dữ liệu. Trong việc mẫu, xử lý thông tin thiếu theo `00-read-first.md`.” |
| Mục 5, bước 1 và mục 9 | “Sửa nhiều nhất một chỗ” chưa có đơn vị chấm, nên người chấm có thể đếm khác nhau khi giá và tiền cọc cùng sai. | “Ở bước 1, ghi các yêu cầu bắt buộc của việc mẫu và quy định cách đếm lỗi. Mỗi yêu cầu bắt buộc sai hoặc thiếu tính là một chỗ cần sửa.” |
| Mục 5, bước 4, mục 7, câu lệnh 1 và mục 9 | Câu lệnh phỏng vấn có danh sách cấm ngắn hơn mục 9. Bước 4 cũng chưa nói rõ khi nào dùng bản tự rà và khi nào phải có chủ doanh nghiệp duyệt. | “Áp dụng toàn bộ danh sách kiểm an toàn ở mục 9 ngay khi soạn hồ sơ. Loại cả thông tin chủ doanh nghiệp giới hạn cho một nhóm người. Nếu chỉ có ghi chép, AI tự rà và ghi các nhóm dữ liệu đã loại. Bước 4 chỉ hoàn tất sau khi chủ doanh nghiệp duyệt.” |