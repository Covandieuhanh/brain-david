# Bảng điều hành tuần 14/12/2026 cho công ty Sạch Việt

Hôm nay là thứ Hai 14/12/2026. Công ty mẫu tự đặt, mọi tên và số liệu là giả định. Dữ liệu lấy từ năm tệp trong thư mục sample-input: sổ chi (tính đến hết 13/12), tin khách, đề nghị chi, tin nhóm nhân viên và ghi chép lời chủ (ghi ngày 10/12).

Ghi chú về cách chạy: tệp raw-<ngày>.md theo bước 1 không được tạo, vì lần này chỉ được ghi một tệp kết quả. Phần che dữ liệu nhạy cảm làm trực tiếp trên nội dung dùng để phân tích. Số điện thoại, số tài khoản và lương đã thay bằng nhãn che. Mục riêng của chủ có ghi chú "đừng đưa vào chỗ nào" không được đưa vào bất kỳ bảng nào.

## Bước 1. Gom ghi chép, che dữ liệu nhạy cảm, lập bản đồ vận hành

### Bảng 1. Bộ phận và người phụ trách

| Bộ phận | Trưởng bộ phận | Hạn mức chi tháng này |
|---|---|---|
| Vật tư hoá chất | anh Tâm | 40.000.000 đồng |
| Bảo dưỡng máy móc | anh Quân | 15.000.000 đồng |
| Đồng phục và bảo hộ | chị Lan | 8.000.000 đồng |
| Xăng xe và đi lại | anh Quân | 12.000.000 đồng |
| Marketing | chị Mai | 6.000.000 đồng |
| Văn phòng phẩm | chị Hạnh | 3.000.000 đồng |

Dòng "Xăng xe và đi lại" trong sổ chi xuất hiện hai lần. Đã gộp thành một dòng.

### Bảng 2. Bậc duyệt chi

| Bậc | Khoảng tiền | Người duyệt | Luật ngoại lệ |
|---|---|---|---|
| Bậc 1 | Dưới 2.000.000 đồng | Trưởng bộ phận của khoản đó | Người xin không tự duyệt khoản của mình; khi đó chuyển lên người duyệt bậc cao hơn, khác người xin |
| Bậc 2 | Từ 2.000.000 đồng đến dưới 10.000.000 đồng | Chị Hạnh | Như trên |
| Bậc 3 | Từ 10.000.000 đồng trở lên | Anh Hải | Như trên |
| Ngoại lệ chung | Mọi bậc | Anh Hải | Khoản làm bộ phận vượt hạn mức còn lại thì anh Hải quyết, dù số tiền nhỏ |

Ghi chú: ngưỡng 2.000.000 đồng và 3.000.000 đồng có mâu thuẫn giữa hai lời của chủ. Xem bảng 3.

### Bảng 3. Điều mâu thuẫn hoặc chưa rõ

| Điều mâu thuẫn hoặc chưa rõ | Lời thứ nhất (ngày) | Lời thứ hai (ngày) | Tạm theo | Câu hỏi cho chủ |
|---|---|---|---|---|
| Ngưỡng khoản được tự duyệt | Anh Hải, 02/12: khoản dưới 3.000.000 đồng thì tự chi | Anh Hải, 10/12: khoản dưới 2.000.000 đồng thì trưởng bộ phận tự duyệt | Lời ngày 10/12: dưới 2.000.000 đồng (cả hai đều là lời chủ, theo lời có ngày mới hơn) | Ngưỡng tự duyệt có phải 2.000.000 đồng không? |
| Chiết khấu của cửa hàng hoá chất Minh Quang | Anh Hải, 10/12: chiết khấu 5% cho đơn từ 10.000.000 đồng | Anh Tâm, 12/12 (báo lại lời của Minh Quang): chiết khấu 7% cho đơn từ 10.000.000 đồng | Lời chủ: 5% (một lời của chủ, một lời của người khác) | Chiết khấu là 5% hay Minh Quang đã đổi lên 7%? |
| Số đã chi của bộ phận Marketing | Sổ chi của chị Hạnh (số đến 13/12): ô để trống; ghi chú chưa nhận hoá đơn quảng cáo của chị Mai | Không có | Chưa có trong ghi chép: chưa kiểm được | Marketing đã chi bao nhiêu trong tháng? |
| Người đi đăng kiểm xe tải | Anh Hải, 10/12: "các em lo" vụ xe tải | Không có | Chưa rõ người nhận | Ai đi đăng kiểm xe tải? |
| Hạn trả lời khách phàn nàn | Anh Hải: chưa quy định | Không có | Chưa có trong ghi chép | Khách phàn nàn phải được trả lời trong bao lâu? |
| Quyền lợi và cách trả tiền của thợ sửa máy (anh Dũng) | Anh Hải: chưa nói | Không có | Chưa có trong ghi chép | Anh Dũng được hưởng gì và trả tiền thế nào? |
| Mức phạt đi trễ | Anh Quân, 13/12: hỏi có phải 100.000 đồng không | Anh Hải, 13/12: chưa chốt | Chưa có mức phạt | Mức phạt đi trễ là bao nhiêu, hay không phạt? |

Kiểm tra che dữ liệu: số điện thoại, số tài khoản và lương đều đã thay bằng nhãn che. Kiểm lại sau khi viết xong, không còn dãy 9 chữ số trở lên.

## Bước 2. Bảng ngân sách từng bộ phận

| Bộ phận | Trưởng bộ phận | Hạn mức | Đã chi | Còn lại | Tỷ lệ đã dùng | Trạng thái |
|---|---|---|---|---|---|---|
| Vật tư hoá chất | Anh Tâm | 40.000.000 | 36.500.000 | 3.500.000 | 91,3% | Sát hạn |
| Bảo dưỡng máy móc | Anh Quân | 15.000.000 | 4.200.000 | 10.800.000 | 28,0% | An toàn |
| Đồng phục và bảo hộ | Chị Lan | 8.000.000 | 7.100.000 | 900.000 | 88,8% | Chú ý |
| Xăng xe và đi lại | Anh Quân | 12.000.000 | 9.600.000 | 2.400.000 | 80,0% | Chú ý (đã gộp dòng trùng) |
| Marketing | Chị Mai | 6.000.000 | Chưa có trong ghi chép | Chưa kiểm được | Chưa kiểm được | Chưa kiểm được |
| Văn phòng phẩm | Chị Hạnh | 3.000.000 | 1.100.000 | 1.900.000 | 36,7% | An toàn |
| Tổng (năm bộ phận đủ số) | | 78.000.000 | 58.500.000 | 19.500.000 | 75,0% | Chú ý |

Ghi chú: dòng tổng không cộng Marketing vì thiếu số đã chi. Trạng thái theo quy ước: dưới 70% là an toàn, từ 70% đến dưới 90% là chú ý, từ 90% trở lên là sát hạn.

Kiểm hai phép: tổng hạn mức 78.000.000 trừ tổng đã chi 58.500.000 bằng 19.500.000, khớp tổng còn lại. Tỷ lệ từng dòng tính lại bằng máy tính ra cùng kết quả.

Câu hỏi gửi người giữ sổ chi (chị Hạnh): Marketing đã chi bao nhiêu trong tháng?

## Bước 3. Luồng duyệt chi và xếp từng khoản chờ duyệt

Gộp trùng: hai tin của chị Lan (13/12, 09:10 và 09:15) về 20 khăn lau microfiber gộp thành một khoản, đã gộp 2 tin.

| Số thứ tự | Người xin | Bộ phận | Nội dung | Số tiền | Bậc | Người duyệt | Còn lại của bộ phận (trước khi duyệt) | Vượt hạn mức bao nhiêu nếu duyệt | Ghi chú | Đề xuất |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Anh Tâm (12/12) | Vật tư hoá chất | 5 thùng hoá chất tẩy dầu mỡ, Minh Quang (5 × 1.240.000 đồng) | 6.200.000 đồng | Bậc 2 theo số tiền, nhưng vượt hạn mức nên chuyển chủ | Anh Hải | 3.500.000 đồng | 2.700.000 đồng | Đơn dưới 10.000.000 đồng nên chiết khấu không áp dụng theo cả hai lời của chủ; xưởng Đại Thành cần gấp | Chuyển chủ |
| 2 | Chị Lan (13/12, gộp 2 tin) | Vật tư hoá chất (gọi đích danh anh Tâm) | 20 khăn lau microfiber (20 × 18.000 đồng) | 360.000 đồng | Bậc 1 | Anh Tâm (trưởng bộ phận của khoản) | 3.500.000 đồng | 0 đồng (còn 3.140.000 đồng sau duyệt) | Loại hàng khăn lau có thể thuộc bộ phận khác, nhưng quy tắc gọi đích danh xếp vào Vật tư hoá chất | Nên duyệt |
| 3 | Anh Quân (13/12) | Bảo dưỡng máy móc | Sửa mô-tơ máy chà sàn số 3, thợ Dũng báo giá | 2.500.000 đồng | Bậc 2 theo lời chủ ngày 10/12 | Chị Hạnh | 10.800.000 đồng | 0 đồng (còn 8.300.000 đồng sau duyệt) | Nằm trong khoảng 2.000.000 đến 3.000.000 đồng là điều mâu thuẫn; theo lời ngày 10/12. Số tài khoản và điện thoại của thợ đã che. Quyền lợi thợ chưa có trong ghi chép | Nên duyệt |
| 4 | Chị Mai (13/12) | Marketing | Chạy quảng cáo trang Facebook công ty trong 10 ngày | 3.000.000 đồng | Bậc 2 | Chị Hạnh (tạm) | Chưa kiểm được | Chưa kiểm được | Chưa có số đã chi của Marketing. Nếu duyệt làm bộ phận vượt hạn mức thì chuyển anh Hải | Hỏi thêm |
| 5 | Anh Quân (13/12) | Đồng phục và bảo hộ (theo tên khớp nghĩa: bảo hộ) | Khoảng 30 đôi găng tay bảo hộ | Chờ báo giá | Chưa xếp bậc | Chưa xếp | 900.000 đồng | Chưa tính được | Giá chưa hỏi. Nếu giá trên 900.000 đồng thì vượt hạn mức, anh Hải quyết | Hỏi thêm (chờ báo giá) |
| 6 | Chị Hạnh (13/12) | Văn phòng phẩm | Giấy in và mực in cho văn phòng | 450.000 đồng | Bậc 1, nhưng chị Hạnh là người xin nên không tự duyệt, chuyển lên bậc cao hơn | Anh Hải | 1.900.000 đồng | 0 đồng (còn 1.450.000 đồng sau duyệt) | Chị Hạnh là trưởng bộ phận và người xin | Chuyển chủ |
| 7 | Anh Tâm (13/12) | Xăng xe và đi lại (theo tên khớp nghĩa: xe) | Thay 4 lốp xe tải nhỏ, tiệm báo | 11.800.000 đồng | Bậc 3 | Anh Hải | 2.400.000 đồng | 9.400.000 đồng | Anh Tâm gọi anh Hải, không gọi trưởng bộ phận nào. Nếu xếp vào Bảo dưỡng máy móc thì còn 10.800.000 đồng và vẫn vượt 1.000.000 đồng, nên người duyệt vẫn là anh Hải. Tên tiệm chưa có trong ghi chép | Chuyển chủ |

Tổng theo người duyệt:

| Người duyệt | Số khoản | Tổng tiền |
|---|---|---|
| Anh Hải | 3 | 18.450.000 đồng |
| Chị Hạnh (tạm) | 2 | 5.500.000 đồng |
| Anh Tâm | 1 | 360.000 đồng |
| Chưa xếp (chờ báo giá) | 1 | Chưa có trong ghi chép |
| Tổng | 7 | 24.310.000 đồng (không tính khoản chờ báo giá) |

Tổng theo bộ phận:

| Bộ phận | Tổng khoản chờ | Còn lại nếu duyệt hết |
|---|---|---|
| Vật tư hoá chất | 6.560.000 đồng | Vượt 3.060.000 đồng (còn lại 3.500.000 đồng trừ 6.560.000 đồng) |
| Bảo dưỡng máy móc | 2.500.000 đồng | 8.300.000 đồng |
| Xăng xe và đi lại | 11.800.000 đồng | Vượt 9.400.000 đồng |
| Marketing | 3.000.000 đồng | Chưa kiểm được |
| Văn phòng phẩm | 450.000 đồng | 1.450.000 đồng |
| Đồng phục và bảo hộ | Chờ báo giá | Chưa tính được (còn 900.000 đồng trước khi có báo giá) |

Kiểm hai phép: tổng theo người duyệt 24.310.000 đồng khớp tổng các khoản có số tiền. Không khoản nào đếm hai lần. Không câu nào nói đã duyệt hoặc đã chi.

Câu nhắc gửi từng người duyệt (chủ tự gửi): anh Tâm đã có câu hỏi về nhu cầu hoá chất, chị Hạnh cần số đã chi Marketing, anh Hải cần quyết ba khoản ở trên.

## Bước 4. Quy trình chuẩn và bảng kiểm cho điểm chạm ưu tiên

### Bảng 1. Điểm chạm và số phàn nàn

| Điểm chạm | Số phàn nàn | Tin liên quan | Ghi chú (cơ hội) |
|---|---|---|---|
| Nhận yêu cầu | 0 | Không có | Không có |
| Báo giá | 1 | Anh Phong, xưởng Đại Thành (09/12, hỏi lại 12/12) | Chị Vy, showroom Phú Gia (13/12) khen và xin báo giá vệ sinh kính mặt tiền: ghi là cơ hội |
| Thực hiện | 1 | Anh Kiên, cửa hàng Thanh Xuân (10/12): nhân viên dùng nhầm hoá chất làm xước sàn gỗ | Không có |
| Bàn giao | 3 | Chị Thuỷ, công ty Minh Phát (11/12); cô Hiền, trường mầm non Hoa Sen (12/12); chị Ngọc, văn phòng luật Bình An (11/12) | Không có |
| Thanh toán | 0 | Không có | Không có |
| Chăm sóc sau | 0 | Không có | Không có |
| Tổng | 5 | Sáu tin khách | 1 cơ hội |

Điểm chạm ưu tiên: Bàn giao, vì có ba phàn nàn nhiều nhất. Cùng một gốc: nhân viên rời đi mà không để khách kiểm và không có biên bản ký. Sự cố sàn gỗ của anh Kiên nghiêm trọng hơn nhưng chỉ một tin, cần chủ quyết riêng (xem bước 7).

### Bảng 2. Quy trình chuẩn của điểm chạm Bàn giao

- Mục đích: khách kiểm và ký nhận công việc trước khi nhân viên rời khu vực, để không còn phàn nàn về việc làm xong mà không báo.
- Người làm: nhân viên ca làm việc; trưởng ca kiểm và xử lý.
- Kích hoạt khi: khi công việc tại điểm khách đã xong.

| Số | Người | Việc | Thời hạn | Bằng chứng |
|---|---|---|---|---|
| 1 | Nhân viên | Báo trưởng ca là công việc đã xong | Ngay khi xong việc (đề xuất: chờ chủ duyệt) | Tin báo trưởng ca có giờ |
| 2 | Nhân viên | Mời khách hoặc người đại diện khách kiểm từng khu vực đã làm | Trước khi rời khu vực (đề xuất: chờ chủ duyệt) | Khách hoặc người đại diện có mặt; ghi tên người kiểm |
| 3 | Nhân viên | Nếu khách vắng: chụp ảnh trước và sau từng khu vực, gửi khách qua Zalo | Trong ngày làm việc (đề xuất: chờ chủ duyệt) | Ảnh có giờ chụp; ảnh chụp màn hình tin Zalo đã gửi |
| 4 | Nhân viên | Ký biên bản bàn giao cùng khách hoặc người đại diện | Trước khi rời đi (lời chủ) | Biên bản có chữ ký |
| 5 | Nhân viên | Nếu khách chưa ký ngay, gửi biên bản kèm ảnh cho khách qua Zalo để khách ký | Trong ngày làm việc (đề xuất: chờ chủ duyệt) | Tin Zalo kèm biên bản, có giờ gửi |
| 6 | Trưởng ca | Kiểm biên bản đủ chữ ký trong ngày; xử lý trước mọi phàn nàn sau ca trước khi nhận ca kế tiếp | Trước khi nhận ca kế tiếp (đề xuất: chờ chủ duyệt) | Biên bản trong hồ sơ ca; tin trả lời khách |

- Không được: rời đi khi chưa có chữ ký biên bản (khách vắng thì có ảnh trước và sau); cãi khách tại chỗ; tự hứa bồi thường hay hoàn tiền.
- Chuyển chủ khi: khách yêu cầu bồi thường, hoàn tiền, hoặc sự cố làm hỏng tài sản của khách.

### Bảng 3. Bảng kiểm (8 dòng)

| Số | Điều kiểm (đúng hoặc sai) | Bằng chứng nhìn ở đâu | Ứng với bước nào |
|---|---|---|---|
| 1 | Trước khi rời khu vực, nhân viên đã báo trưởng ca là xong việc | Tin báo trưởng ca có giờ | Bước 1 |
| 2 | Khách hoặc người đại diện có mặt để kiểm | Tên người kiểm trên biên bản | Bước 2 |
| 3 | Nếu khách vắng, có ảnh trước và sau từng khu vực | Ảnh có giờ chụp | Bước 3 |
| 4 | Ảnh đã được gửi cho khách qua Zalo khi khách vắng | Ảnh chụp màn hình tin Zalo | Bước 3 |
| 5 | Biên bản có chữ ký khách hoặc người đại diện trước khi rời đi | Bản biên bản có chữ ký | Bước 4 |
| 6 | Nếu chưa ký ngay, biên bản kèm ảnh đã gửi cho khách trong ngày | Tin Zalo kèm biên bản, có giờ | Bước 5 |
| 7 | Trưởng ca đã kiểm biên bản đủ chữ ký trong ngày | Biên bản trong hồ sơ ca | Bước 6 |
| 8 | Phàn nàn sau ca (nếu có) đã được trả lời trước khi nhận ca kế tiếp | Tin trả lời khách | Bước 6 |

Điều chủ chưa nói, nhãn "chờ chủ duyệt": thời hạn ở các bước 1, 2, 3, 5, 6 của quy trình là giá trị đề xuất. Không có mức bồi thường nào được hứa.

## Bước 5. Phiếu giao việc có nghiệm thu

| Số | Việc | Người giao (ngày giao) | Người nhận | Hạn (ngày) | Tình trạng | Kết quả cần có | Bằng chứng nghiệm thu | Người nghiệm thu | Câu hỏi cần hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Kiểm kho hoá chất và nộp danh sách tồn cho anh Hải | Anh Hải (08/12) | Anh Tâm | 11/12/2026 | Quá hạn 3 ngày | Danh sách tồn kho hoá chất nộp cho anh Hải | Tin hoặc file danh sách tồn gửi anh Hải | Anh Hải | Anh Tâm đã nộp chưa? Chưa có bằng chứng nên còn là việc đang mở |
| 2 | Đi đăng kiểm xe tải | Anh Hải (10/12) | Chưa rõ: chị Lan và anh Quân đều đáp "Dạ" | 16/12/2026 | Còn 2 ngày; chưa rõ người nhận | Xe tải đã đăng kiểm | Giấy đăng kiểm mới | Anh Hải | Ai đi đăng kiểm xe tải? |
| 3 | Lau lại kính phòng họp công ty Minh Phát và nhắn chị Thuỷ | Chị Lan (11/12, lời hứa với khách) | Chị Lan (người lau chưa rõ tên) | 14/12/2026 | Đến hạn hôm nay | Kính phòng họp sạch; chị Thuỷ được báo | Ảnh kính sau khi lau; tin nhắn gửi chị Thuỷ | Chị Lan (người giao là chính người nhận, chờ chủ xác nhận) | Người lau kính là ai? |
| 4 | Viết và gửi sổ tay cho nhân viên mới | Anh Hải tự nhận (03/12) | Anh Hải | 31/12/2026 | Còn 17 ngày | Sổ tay một trang gửi mọi nhân viên | Tin gửi sổ tay vào nhóm | Anh Hải (chờ chủ xác nhận) | Chủ có chốt bản nháp năm điều ở bước 6 không? |
| 5 | Kiểm lại phụ cấp ca đêm của anh Tâm và trả lời anh Tâm | Anh Hải (12/12) | Chị Hạnh | 18/12/2026 | Còn 4 ngày | Anh Tâm nhận được trả lời về phụ cấp ca đêm | Tin trả lời gửi anh Tâm | Anh Hải | Không có con số lương trong phiếu |
| 6 | Báo anh Hải về sự cố sàn gỗ ở cửa hàng Thanh Xuân | Chị Mai (10/12, lời hứa với khách) | Chị Mai | Chưa rõ hạn | Chưa rõ hạn | Anh Hải nhận được báo cáo sự cố | Tin báo anh Hải | Anh Hải | Hạn báo anh Hải là khi nào? Lời hứa này lấy từ tin khách, không phải tin nhóm |

Việc cần chủ quyết nhưng không phải việc giao (không thành phiếu):
- Đổi ca tối thứ Bảy 19/12 của hai bạn Hoà và Yến sang ca sáng (chị Lan xin, 13/12).
- Mức phạt đi trễ 100.000 đồng (anh Quân hỏi, 13/12; anh Hải chưa chốt).

## Bước 6. Sổ tay văn hoá và bảng quyền lợi đối tác

### Sổ tay văn hoá (5 điều, chỉ ghi điều chủ đã nói)

| Điều | Lời chủ đã nói (trích ý) | Hành vi kiểm được bằng mắt | Nên | Không nên |
|---|---|---|---|---|
| 1. Đúng giờ | Đến trước giờ ca 10 phút và báo trưởng ca đã tới | Có mặt trước giờ ca 10 phút; có tin báo trưởng ca | Đến sớm 10 phút, báo trưởng ca | Đến sát giờ hoặc vào ca mà không báo |
| 2. Kiểm cùng khách | Làm xong phải mời khách kiểm, ký biên bản bàn giao rồi mới rời đi; khách vắng thì chụp ảnh trước và sau, gửi khách qua Zalo | Có biên bản ký hoặc ảnh trước và sau đã gửi trước khi rời | Mời khách kiểm, ký biên bản, chụp ảnh khi khách vắng | Rời đi khi chưa ký biên bản |
| 3. An toàn hoá chất | Dùng hoá chất phải đeo găng và kính, không trộn hai loại hoá chất với nhau | Đang dùng hoá chất có đeo găng và kính; không có hai loại hoá chất trộn chung | Đeo găng và kính; dùng từng loại riêng | Trộn hai loại hoá chất với nhau |
| 4. Lời nói với khách | Xưng "anh" hoặc "chị", nói "dạ" với khách; khách phàn nàn tại chỗ thì không cãi, báo trưởng ca | Xưng hô đúng; khi khách phàn nàn có tin báo trưởng ca | Xưng anh hoặc chị, nói dạ, báo trưởng ca | Cãi khách tại chỗ |
| 5. Đồ thất lạc và tiền bo | Nhặt được đồ của khách phải báo trưởng ca; không nhận tiền bo mà không báo | Có báo trưởng ca khi nhặt đồ hoặc nhận tiền bo | Báo trưởng ca | Giữ đồ của khách hoặc nhận tiền bo mà không báo |

Mức phạt và kỷ luật chưa chốt không đưa vào sổ tay. Mức phạt đi trễ được liệt kê ở bước 7 "chủ cần quyết".

### Bảng quyền lợi và lợi ích đối tác

| Đối tác | Vai trò | Đối tác nhận | Công ty nhận | Hạn thanh toán | Người phụ trách phía công ty | Điều chưa rõ hoặc mâu thuẫn |
|---|---|---|---|---|---|---|
| Tổ đội anh Bảo | Giặt thảm và ghế sofa theo từng công trình do công ty giao việc | 70% giá công trình | 30% giá công trình (công ty giữ) | 7 ngày sau khi khách ký nghiệm thu | Anh Quân giao việc; chị Hạnh theo dõi thanh toán | Chưa có trong ghi chép: cách ghi nhận nghiệm thu |
| Cửa hàng hoá chất Minh Quang | Nhà cung cấp hoá chất | Tiền hàng sau 30 ngày kể từ ngày nhận hàng | Hoá chất; chiết khấu 5% cho đơn từ 10.000.000 đồng (lời chủ) | 30 ngày kể từ ngày nhận hàng | Anh Tâm đặt hàng | Mâu thuẫn: chiết khấu 5% (lời anh Hải, 10/12) và 7% (lời anh Tâm, 12/12). Tạm theo 5% |
| Anh Dũng, thợ sửa máy chà sàn | Sửa máy chà sàn khi hỏng | Tiền sửa máy (đề nghị 2.500.000 đồng, chờ duyệt) | Máy chà sàn sửa xong | Chưa có trong ghi chép | Anh Quân gọi anh Dũng | Quyền lợi và cách trả tiền chưa có trong ghi chép; số tài khoản đã che |

## Bước 7. Bảng điều hành tuần cho chủ quyết

### Đầu bảng

- Khoản chờ chủ duyệt: 3 khoản, tổng 18.450.000 đồng (hoá chất, lốp xe tải, giấy in).
- Khoản chờ chị Hạnh duyệt (tạm): 2 khoản, tổng 5.500.000 đồng (thợ sửa máy, quảng cáo).
- Khoản chờ báo giá: 1 (găng tay bảo hộ).
- Số việc quá hạn: 1 (kiểm kho hoá chất, quá hạn 3 ngày).
- Số điều chủ cần trả lời: 16.

### Nhánh 1. Điều hành tài chính

Kết quả: tổng hạn mức 78.000.000 đồng; đã chi 58.500.000 đồng; còn 19.500.000 đồng; tỷ lệ đã dùng 75,0% (chú ý). Vật tư hoá chất sát hạn 91,3%. Đồng phục và bảo hộ 88,8% và Xăng xe và đi lại 80,0% đang ở mức chú ý. Marketing chưa kiểm được. Tổng khoản chờ có số tiền 24.310.000 đồng.

| Vấn đề | Người liên quan | Hạn | Chủ chọn (phương án đề xuất đứng đầu) | Câu soạn sẵn (chủ tự gửi) |
|---|---|---|---|---|
| Duyệt mua hoá chất 6.200.000 đồng, vượt hạn mức Vật tư hoá chất 2.700.000 đồng | Anh Tâm, chị Hạnh | Chưa có trong ghi chép (anh Tâm ghi là gấp) | Phương án 1: hỏi thêm số thùng cần cho đợt Đại Thành (đề xuất); phương án 2: duyệt đủ; phương án 3: không duyệt | "Tâm ơi, khoản 6.200.000 đồng mua hoá chất vượt hạn mức Vật tư 2.700.000 đồng. Em xác nhận giúp anh cần đủ 5 thùng cho đợt Đại Thành không?" |
| Duyệt thay 4 lốp xe tải 11.800.000 đồng, vượt hạn mức Xăng xe và đi lại 9.400.000 đồng | Anh Tâm, anh Quân | Chưa có trong ghi chép | Phương án 1: hỏi thêm tên tiệm và báo giá (đề xuất); phương án 2: duyệt; phương án 3: từ chối | "Tâm ơi, cho anh xin tên tiệm và báo giá 4 lốp để anh quyết." |
| Duyệt giấy in và mực in 450.000 đồng (chị Hạnh là người xin) | Chị Hạnh | Chưa có trong ghi chép | Phương án 1: duyệt (đề xuất); phương án 2: hỏi thêm | Không cần câu soạn sẵn; chủ tự quyết |
| Quảng cáo Facebook 3.000.000 đồng, chưa biết có vượt hạn mức Marketing không | Chị Mai, chị Hạnh | Chưa có trong ghi chép | Phương án 1: hỏi chị Hạnh số đã chi Marketing (đề xuất); phương án 2: duyệt nếu không vượt; phương án 3: hoãn | "Hạnh ơi, Marketing đã chi bao nhiêu trong tháng?" |
| Chiết khấu Minh Quang: 5% hay 7% | Anh Tâm | Chưa có trong ghi chép | Phương án 1: 5%, theo lời chủ ngày 10/12 (đề xuất); phương án 2: 7% | "Tâm ơi, anh ghi chiết khấu Minh Quang là 5% cho đơn từ 10.000.000 đồng. Em kiểm lại giúp anh." |
| Ngưỡng khoản được tự duyệt: 2.000.000 đồng hay 3.000.000 đồng | Chủ tự quyết | Không có | Phương án 1: 2.000.000 đồng, theo lời ngày 10/12 (đề xuất); phương án 2: 3.000.000 đồng | Không cần câu soạn sẵn; chủ tự quyết |

Lưu ý: găng tay bảo hộ đang chờ báo giá, chưa cần chủ quyết cho tới khi có giá.

### Nhánh 2. Điều hành thị trường

Kết quả: sáu tin khách gồm năm phàn nàn và một cơ hội. Điểm chạm ưu tiên là Bàn giao, ba phàn nàn. Có một sự cố làm xước sàn gỗ ở cửa hàng Thanh Xuân cần chủ quyết riêng.

| Vấn đề | Người liên quan | Hạn | Chủ chọn (phương án đề xuất đứng đầu) | Câu soạn sẵn (chủ tự gửi) |
|---|---|---|---|---|
| Sự cố xước sàn gỗ ở cửa hàng Thanh Xuân: chi phí sửa và trách nhiệm | Chị Mai, anh Kiên (khách) | Chưa có trong ghi chép (chị Mai hứa báo anh Hải, chưa rõ hạn) | Phương án 1: hỏi thêm chi phí sửa sàn thực tế (đề xuất); phương án 2: công ty nhận sửa và chịu chi phí; phương án 3: chỉ sửa, không bồi thường | "Anh Kiên ơi, anh Hải đã nhận báo cáo của anh và đang xem phương án xử lý. Anh Hải sẽ trả lời anh." |
| Biên bản ca tối thứ Sáu 11/12 của văn phòng luật Bình An chưa ký; khách giữ thanh toán | Chị Ngọc (khách), người ca tối chưa rõ, chị Lan | Chưa có trong ghi chép | Phương án 1: gửi biên bản kèm ảnh qua Zalo để khách ký (đề xuất); phương án 2: hỏi thêm ai làm ca đó | "Chị Ngọc ơi, em gửi biên bản ca tối thứ Sáu kèm ảnh, nhờ chị xác nhận giúp." |
| Duyệt quy trình bàn giao sáu bước và bảng kiểm tám dòng, kèm thời hạn đề xuất (chờ chủ duyệt) | Chị Lan, anh Quân (trưởng ca) | Chưa có trong ghi chép | Phương án 1: duyệt với thời hạn đề xuất (đề xuất); phương án 2: sửa thời hạn; phương án 3: hoãn | Không cần câu soạn sẵn; chủ tự quyết |
| Báo giá tổng vệ sinh xưởng Đại Thành, anh Phong hỏi lại lần hai | Chưa rõ người phụ trách; chị Mai đề xuất | Chưa có trong ghi chép | Phương án 1: giao chị Mai làm báo giá (đề xuất); phương án 2: giao anh Quân đi khảo sát trước | "Mai ơi, anh Phong xưởng Đại Thành hỏi báo giá lần hai. Em trả lời anh ấy và cho anh biết ngày gửi." |
| Báo giá vệ sinh kính mặt tiền showroom Phú Gia (cơ hội) | Chị Mai | Chưa có trong ghi chép | Phương án 1: giao chị Mai làm báo giá (đề xuất); phương án 2: chờ chủ xác định thời hạn | "Chị Vy ơi, công ty sẽ gửi báo giá vệ sinh kính mặt tiền cho chị trong [ngày chủ chọn]." |

### Nhánh 3. Điều hành con người

Kết quả: sáu phiếu giao việc. Một phiếu quá hạn 3 ngày (kiểm kho hoá chất). Một phiếu đến hạn hôm nay (kính phòng họp Minh Phát). Ba phiếu còn hạn (còn 2, 4 và 17 ngày). Một phiếu chưa rõ hạn (báo sự cố sàn gỗ). Một phiếu chưa rõ người nhận (đăng kiểm xe tải). Phiếu phụ cấp ca đêm không có con số lương.

| Vấn đề | Người liên quan | Hạn | Chủ chọn (phương án đề xuất đứng đầu) | Câu soạn sẵn (chủ tự gửi) |
|---|---|---|---|---|
| Ai đi đăng kiểm xe tải trước thứ Tư 16/12 | Anh Quân, chị Lan | 16/12/2026 | Phương án 1: giao anh Quân (đề xuất); phương án 2: giao chị Lan; phương án 3: giao anh Tâm | "Quân ơi, em đưa xe tải đi đăng kiểm trước thứ Tư 16/12 nhé." |
| Ai lau kính phòng họp Minh Phát sáng 14/12 và nhắn chị Thuỷ; ai nghiệm thu | Chị Lan | 14/12/2026 (hôm nay) | Phương án 1: chị Lan xác nhận người lau trong ngày và gửi ảnh cho anh Hải (đề xuất); phương án 2: anh Hải nghiệm thu trực tiếp | "Lan ơi, người lau kính Minh Phát là ai? Nhờ em gửi ảnh sau khi lau." |
| Đổi ca tối thứ Bảy 19/12 của hai bạn Hoà và Yến sang ca sáng | Chị Lan; bạn Hoà; bạn Yến | 19/12/2026 | Phương án 1: hỏi chị Lan ai thay ca tối (đề xuất); phương án 2: đồng ý; phương án 3: từ chối | "Lan ơi, nếu đổi ca thì ai thay ca tối 19/12? Anh sẽ quyết sau khi có tên." |
| Mức phạt đi trễ 100.000 đồng | Anh Quân (báo ca) | Chưa có trong ghi chép | Phương án 1: chưa đưa vào quy tắc (đề xuất, chờ chủ duyệt); phương án 2: đặt mức phạt | "Quân ơi, anh chưa chốt mức phạt, anh sẽ báo cả ca sau khi quyết." |
| Duyệt sổ tay năm điều và chốt người nghiệm thu, ngày gửi | Anh Hải | 31/12/2026 | Phương án 1: duyệt năm điều (đề xuất); phương án 2: sửa một điều | Không cần câu soạn sẵn; chủ tự gửi sổ tay vào nhóm |

## Chỗ quy trình khó làm theo

1. Bước 1 yêu cầu tạo tệp raw-<ngày>.md rồi kiểm dãy 9 chữ số trong tệp đó. Lần này không tạo được tệp trung gian, nên quy trình không nói rõ cách kiểm khi không có tệp. Cần thêm một câu cho trường hợp này.
2. Bước 2 quy định dòng tổng chỉ cộng bộ phận đủ số, nhưng không nói rõ bộ phận bị loại có vẫn được liệt kê ở đầu bảng hay không. Lần này liệt kê riêng và ghi lý do.
3. Bước 3 không nói rõ khi người xin là người duyệt của bậc thấp nhất (chị Hạnh xin giấy in) thì người duyệt kế tiếp là bậc nào. Lần này chọn anh Hải.
4. Bước 3 không có cách xếp khoản khi bộ phận thiếu số đã chi (Marketing). Quy trình chỉ ghi "chưa kiểm được", không nói ai duyệt tạm. Lần này ghi chị Hạnh tạm và chờ số đã chi.
5. Bước 3 viết "tạm theo cách thứ nhất" khi không xác định được bộ phận. Cách thứ nhất trong đoạn đó không rõ là cách nào. Cần viết lại thành câu cụ thể.
6. Bước 3 không xử lý trường hợp người được gọi đích danh là chủ (không phải trưởng bộ phận nào). Lần này chọn bộ phận theo tên khớp nghĩa.
7. Bước 5 nói người nghiệm thu mặc định là người giao. Khi người giao chính là người nhận (chị Lan tự hứa lau kính, anh Hải tự nhận sổ tay), quy trình quay vòng và không có kết quả. Lần này ghi "chờ chủ xác nhận".
8. Bước 5 nói nguồn là tin nhóm nhân viên, nhưng cũng nhắc lời nhận với khách. Quy trình không nói lời nhận với khách lấy ở đâu. Lần này lấy từ tin khách và ghi chú nguồn.
9. Bước 4 yêu cầu đưa thời hạn và mức bồi thường đề xuất kèm nhãn "chờ chủ duyệt", nhưng không có mẫu giá trị đề xuất. AI phải tự đặt giá trị, dễ thành quy tắc ngầm. Cần có mẫu giá trị đề xuất.
10. Bước 4 không nói cách đếm một tin vừa khen vừa yêu cầu (tin chị Vy). Lần này đếm là cơ hội.
11. Bước 4 xếp điểm chạm ưu tiên theo số lượng phàn nàn. Sự cố làm hỏng tài sản của khách chỉ có một tin nên không lên ưu tiên, nhưng cần chủ quyết ngay. Quy trình nên có nhánh riêng cho sự cố nặng.
12. Bước 6 bắt buộc đưa mức thưởng, phạt, kỷ luật chưa chốt vào mục "chủ cần quyết". Ghi chép có một mục riêng của chủ, kèm yêu cầu không đưa vào chỗ nào. Hai yêu cầu này mâu thuẫn. Lần này không đưa mục riêng vào bảng nào. Quy trình cần có luật cho thông tin chủ muốn giữ riêng.
13. Quy tắc "trước <thứ>" cho hạn: tin ngày 12/12 (thứ Bảy) nói "trước thứ Sáu". Thứ Sáu gần nhất đã qua là 11/12, nên lần này hạn là 18/12. Quy trình nên nói rõ trường hợp này.
14. Chủ cần quyết mục đổi ca và phạt không rõ là phải nằm trong bảng điều hành tuần hay có thể để ngoài. Lần này đưa vào bảng vì bước 5 yêu cầu liệt kê riêng.
