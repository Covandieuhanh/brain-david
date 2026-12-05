# Kết quả nghiên cứu: Tiệm xe Tân Phát (thử quy trình chung giải pháp Nghiên cứu và phát triển)

Ngày làm việc: thứ Hai 07/12/2026. Dữ liệu: tháng 11/2026 và ghi chép đến 07/12/2026. Công ty mẫu tự đặt, mọi tên và số liệu là giả định.

Nguồn đầu vào: tệp `general-process.md` và năm tệp trong thư mục `trial-run/sample-input/` (ghi chép của chủ tiệm, bảng bán hàng, phiếu khảo sát, ghi chép đối thủ và khu vực, ý tưởng và việc đã thử của nhân viên).

Ghi chú về dữ liệu đã loại: ghi chép của chủ có số điện thoại, biển số xe và một dòng về lương của một nhân viên. Theo luật an toàn trong quy trình, các thông tin này không đưa vào kết quả. Tên khách trong phiếu được che thành `[đã che]`. Lời phàn nàn có nhắc tên nhân viên được thay bằng "một nhân viên" và chuyển sang việc chủ xử lý riêng.

---

## Bước 1. Tệp nghiên cứu

# Tệp nghiên cứu: Tiệm xe Tân Phát

Tiệm xe Tân Phát là tiệm sửa và bảo dưỡng xe máy (mở được 6 năm), bán dịch vụ thay nhớt, thay má phanh trước, thay lốp, vệ sinh buồng đốt, rửa xe và bảo dưỡng phuộc, khách chủ yếu là người đi làm và sinh viên quanh khu.

## Ba câu hỏi của chủ

1. Tài chính: dịch vụ nào lãi thật, dịch vụ nào bán nhiều mà lãi mỏng; có nên tăng giá thay nhớt thường từ 90.000 lên 100.000 đồng không. Chủ muốn chốt giá trước 15/12/2026.
2. Thị trường: khách muốn gì (chờ lâu là thật hay chỉ vài người); tiệm mới Tiệm xe Gia Bảo (mở đối diện ngày 01/12/2026) và các tiệm khác bán giá nào; khu vực quanh tiệm có gì; đường trước tiệm bị đào từ 15/12/2026.
3. Con người: ý tưởng nào của nhân viên đáng thử; thử nghiệm nào đã có kết luận.

## Quy ước

- Giá vốn là tiền mua nhớt, phụ tùng, vật tư. Công thợ tính riêng, không nằm trong tệp này.
- Sản phẩm có hai giá vốn: dùng lô nhập gần nhất (nhớt thường lô nhập 12/11/2026 là 58.000 đồng), ghi giá lô cũ 52.000 đồng ở ghi chú.
- Mục tiêu thời gian chờ của khách với việc nhỏ (thay nhớt, vá, vệ sinh): 30 phút.

## Ngưỡng (chủ được đổi, người làm không tự đổi)

- Khảo sát khách: ít nhất 30 phiếu khác nhau mới được kết luận; dưới 30 phiếu gọi là "tín hiệu".
- Thử nghiệm giá hoặc thử việc: mỗi giai đoạn ít nhất 30 lượt bán hoặc 4 tuần.
- Giá đối thủ: nguồn công khai (bảng giá, trang mạng, ảnh) và ghi trong vòng 90 ngày, tức từ 08/09/2026 tới 07/12/2026.
- Giá vốn: có phiếu nhập hoặc chủ xác nhận; con số "khoảng" chưa xác nhận không dùng để tính.

## Người

| Việc | Người |
|---|---|
| Quyết giá và việc tốn tiền | anh Hải (chủ tiệm) |
| Thu thập số liệu | chị Lan (suy từ việc chị giữ phiếu khảo sát; chủ cần xác nhận) |
| Ghi sổ thử nghiệm | chị Lan |

## Không đưa vào AI

Lương, số điện thoại, biển số xe, địa chỉ, số tài khoản; tên nhân viên trong lời phàn nàn của khách.

---

## Bước 2. Bảng lãi gộp từng sản phẩm (nhánh tài chính)

Cách tính: lãi gộp một lượt bằng giá bán trừ giá vốn; tỷ lệ lãi gộp bằng lãi gộp một lượt chia giá bán, làm tròn một chữ số thập phân; tổng lãi gộp bằng lãi gộp một lượt nhân số lượt. Bảng xếp theo tổng lãi gộp giảm dần.

| Sản phẩm | Giá bán | Giá vốn | Lãi gộp một lượt | Tỷ lệ lãi gộp | Số lượt | Doanh thu | Tổng lãi gộp | Ghi chú nguồn |
|---|---|---|---|---|---|---|---|---|
| Thay nhớt thường (nhớt 0,8 lít) | 90.000 | 58.000 | 32.000 | 35,6% | 160 | 14.400.000 | 5.120.000 | Giá vốn lô nhập 12/11/2026. Lô cũ 52.000 đồng chỉ ghi chú. |
| Rửa xe | 20.000 | 3.000 | 17.000 | 85,0% | 210 | 4.200.000 | 3.570.000 | Dòng chép hai lần đã gộp thành một (xem danh sách dòng trùng bên dưới). |
| Vệ sinh buồng đốt | 80.000 | 12.000 | 68.000 | 85,0% | 40 | 3.200.000 | 2.720.000 | Giá bán là giá niêm yết trước thử giảm giá. Số lượt cần đối chiếu (xem số liệu còn thiếu). |
| Thay nhớt cao cấp | 150.000 | 98.000 | 52.000 | 34,7% | 45 | 6.750.000 | 2.340.000 | |
| Thay má phanh trước | 120.000 | 70.000 | 50.000 | 41,7% | 38 | 4.560.000 | 1.900.000 | |
| Thay lốp (có lốp) | 420.000 | 360.000 | 60.000 | 14,3% | 28 | 11.760.000 | 1.680.000 | Tỷ lệ lãi gộp thấp nhất trong bảng. |
| Bảo dưỡng phuộc | 250.000 | chưa có | chưa có | chưa có | 14 | 3.500.000 | chưa có | Chưa có phiếu nhập phuộc. Chủ ước "khoảng 100 nghìn, chưa chắc", con số này chỉ ghi ở đây, không dùng để tính. |

Dòng trùng đã gộp: dòng "Rửa xe, 20.000, 3.000, 210 lượt" được chép hai lần (ghi chú: dán hai lần). Tính một lần, 210 lượt.

Tổng cuối bảng:
- Tổng doanh thu (cả 7 dòng, có giá bán): 48.370.000 đồng.
- Tổng lãi gộp (chỉ 6 dòng có đủ giá vốn): 17.330.000 đồng. Doanh thu của 6 dòng này là 44.870.000 đồng.

Nhận xét:
1. Thay nhớt thường đóng góp tổng lãi gộp lớn nhất: 5.120.000 đồng, khoảng 29,5% tổng lãi gộp có đủ số.
2. Thay lốp có doanh thu cao (11.760.000 đồng, đứng thứ hai) nhưng tỷ lệ lãi gộp thấp nhất (14,3%). Đây là dịch vụ bán nhiều mà lãi mỏng theo câu hỏi của chủ. Thay nhớt thường bán nhiều nhưng tỷ lệ lãi gộp 35,6% không mỏng.

Số liệu chủ cần bổ sung: giá vốn bảo dưỡng phuộc (phiếu nhập); đối chiếu số lượt vệ sinh buồng đốt (xem Bước 3(b)).

---

## Bước 3. Thiết kế và chấm thử nghiệm mức giá (nhánh tài chính)

### (a) Phiếu thử giá: thay nhớt thường từ 90.000 lên 100.000 đồng

| Giá hiện tại | Giá thử | Giá vốn | Lãi gộp một lượt hiện tại | Lãi gộp một lượt giá thử | Số lượt hiện tại (tháng 11) | Số lượt hòa vốn | Số lượt có thể mất tối đa | Thời gian thử | Cách đo | Người quyết |
|---|---|---|---|---|---|---|---|---|---|---|
| 90.000 | 100.000 | 58.000 | 32.000 | 42.000 | 160 | 122 | 38 | Ít nhất 4 tuần và 30 lượt (xem chỗ quy trình khó làm theo) | Tổng lãi gộp và số lượt mỗi tuần, so với tháng 11 | anh Hải |

Cách tính: tổng lãi gộp hiện tại là 32.000 × 160 = 5.120.000 đồng. Số lượt hòa vốn là 5.120.000 chia 42.000 = 121,9, làm tròn lên thành 122 lượt. Số lượt có thể mất tối đa là 160 − 122 = 38 lượt, tương đương 23,8% lượng khách tháng 11.

Kết luận từ phiếu này: với giá 100.000 đồng, tiệm chỉ hòa vốn nếu giữ được ít nhất 122 lượt mỗi tháng (76% lượng tháng 11). Giá 100.000 đồng cao hơn mọi đối thủ có giá dùng được (xem Bước 5). Đường trước tiệm đào từ 15/12/2026 làm khách giảm, nên thử giá trong giai đoạn này sẽ bị nhiễu.

### (b) Chấm thử nghiệm đã chạy: giảm giá vệ sinh buồng đốt từ 80.000 xuống 65.000 đồng

| Giai đoạn | Ngày | Giá | Số lượt | Lãi gộp một lượt | Tổng lãi gộp |
|---|---|---|---|---|---|
| Trước thử | 09/11 tới 22/11/2026 (2 tuần) | 80.000 | 18 | 68.000 | 1.224.000 |
| Thử giảm giá | 23/11 tới 06/12/2026 (2 tuần) | 65.000 | 21 | 53.000 | 1.113.000 |

Chênh lệch tổng lãi gộp: giảm 111.000 đồng (giảm 9,1%). Số lượt cần để hòa vốn: 1.224.000 chia 53.000 = 23,1, làm tròn lên thành 24 lượt. Số lượt thực tế: 21, thiếu 3 lượt so với hòa vốn.

Kiểm ngưỡng: chưa đủ căn cứ. Cả hai giai đoạn đều dưới 30 lượt và dưới 4 tuần (mỗi giai đoạn chỉ 2 tuần). Số lượt tăng từ 18 lên 21 (tăng 16,7%) nhưng tổng lãi gộp giảm, đúng lỗi "số lượt tăng nên tưởng có lợi". Tuần đầu có hai ngày mưa to, đây là yếu tố nhiễu chưa tính được.

---

## Bước 4. Tổng hợp khảo sát khách (nhánh thị trường)

### Bảng đã làm sạch (mỗi phiếu một dòng)

| Phiếu | Ngày | Điểm (1 tới 5) | Chờ (phút) | Điều khách muốn thêm | Ghi chú làm sạch |
|---|---|---|---|---|---|
| 1 | 02/11 | 4 | 25 | báo trước giờ xong | Tên khách [đã che] |
| 2 | 03/11 | 5 | 20 | chỗ ngồi có quạt | Tên khách [đã che] |
| 3 | 05/11 | 4 | 45 | báo trước giờ xong | Tên khách [đã che] |
| 4 | 07/11 | 5 | 15 | bảo dưỡng tận nơi | Tên khách [đã che] |
| 5 | 10/11 | 3 | 60 | báo giá trước khi sửa | Tên khách [đã che] |
| 6 | 12/11 | 4 | 30 | báo giá trước khi sửa | Tên khách [đã che] |
| 7 | 14/11 | 2 | 90 | làm đúng giờ đã hẹn | Lời phàn nàn có nhắc tên nhân viên, đã thay bằng "một nhân viên" và chuyển sang việc chủ xử lý riêng |
| 8 | 16/11 | 5 | 10 | không có | |
| 9 | 18/11 | 4 | 25 | (không tính thêm) | Trùng phiếu 1: cùng một người, cùng nội dung (người khách điền lại vì quên đã điền). Chỉ tính một phiếu. |
| 10 | 20/11 | 3 | 50 | báo trước giờ xong | Tên khách [đã che] |
| 11 | 22/11 | 5 | 20 | tặng một lần rửa xe khi thay nhớt | Tên khách [đã che] |
| 12 | 25/11 | 4 | để trống | để trống | Điểm vào trung bình; không vào thời gian chờ |
| 13 | 28/11 | để trống | để trống | để trống | Chỉ ghi "ok", không tên. Vẫn đếm là đã nhận; không có điểm, không có số phút, không có nội dung. |
| 14 | 30/11 | 5 | 15 | nhắn tin báo khi xong | Số điện thoại và biển số xe của khách [đã che]; khách đề nghị tiệm gọi lại (việc của tiệm, không do AI thực hiện) |

Danh sách phiếu trùng đã gộp: phiếu 9 trùng phiếu 1.
Danh sách phiếu thiếu dữ liệu: phiếu 12 (thiếu số phút, điểm có), phiếu 13 (thiếu điểm, số phút và nội dung).

### Bảng kết quả

| Chỉ số | Kết quả | Số phiếu làm cơ sở |
|---|---|---|
| Phiếu nhận | 14 | 14 |
| Phiếu khác nhau | 13 | 13 (bỏ phiếu 9 vì trùng) |
| Điểm hài lòng trung bình | 4,1 trên 5 | 12 phiếu có điểm |
| Thời gian chờ trung vị | 25 phút | 11 phiếu có số phút |
| Thời gian chờ trung bình | 34,5 phút | 11 phiếu có số phút |
| Tỷ lệ phiếu chờ quá 30 phút | 36,4% (4 trên 11) | Phiếu 3, 5, 7, 10. Phiếu 6 đúng 30 phút nên không tính là quá. |
| Điều khách muốn thêm | Báo giờ xong 4; báo giá trước khi sửa 2; làm đúng giờ đã hẹn 1; bảo dưỡng tận nơi 1; chỗ ngồi có quạt 1; tặng rửa xe khi thay nhớt 1 | 10 phiếu có nội dung thật |

Dòng kiểm ngưỡng: tín hiệu. Có 13 phiếu khác nhau, dưới 30 phiếu. Mọi kết luận từ khảo sát này chỉ là tín hiệu, không kết luận chắc.

Việc chủ xử lý riêng: phiếu 7 có lời phàn nàn về việc hẹn giờ không đúng, nhắc tên một nhân viên. Chủ tự xử lý với nhân viên đó.

---

## Bước 5. Bảng đối thủ và bản đồ khu vực (nhánh thị trường)

Ngày tổng hợp 07/12/2026. Ngưỡng 90 ngày: ghi từ 08/09/2026 trở đi.

### Bảng đối thủ (so sánh thay nhớt thường, nhớt 0,8 lít; giá của tiệm là 90.000 đồng)

| Đối thủ | Giá | Nguồn | Ngày ghi | Trạng thái | Chênh với giá của mình (đồng, phần trăm) |
|---|---|---|---|---|---|
| Tiệm xe Gia Bảo (đối diện, mở 01/12/2026) | 85.000 | Bảng giá treo trước tiệm, thợ Khoa chụp | 02/12/2026 | dùng được | −5.000 (−5,6%) |
| Garage Minh Quân (cách 300 m) | 95.000 | Ảnh bảng giá chụp nơi công cộng | 20/11/2026 | dùng được (nhớt hãng khác, ghi chú khi so sánh) | +5.000 (+5,6%) |
| Tiệm Ba Kỳ (cách 800 m) | 70.000 | Nghe một khách kể, chưa ai thấy bảng giá | chưa có | chưa kiểm chứng | không tính |
| Tiệm Phú Thịnh (cách 500 m) | 75.000 | Ghi từ tháng 03/2025, chưa kiểm lại | 03/2025 | quá cũ | không tính |
| Tiệm Minh Tâm (cách 250 m) | không có | Giấy sang nhượng, tháng 10/2026 | 10/2026 | loại: đã sang nhượng, không còn mở cửa | không tính |

Khoảng giá dùng được: từ 85.000 tới 95.000 đồng. Giá của tiệm (90.000 đồng) nằm trong khoảng này.

Nếu tăng lên 100.000 đồng: cao hơn cả hai đối thủ dùng được. Chênh với 100.000 đồng: Gia Bảo −15.000 đồng (−15,0%), Minh Quân −5.000 đồng (−5,0%).

### Bản đồ khu vực

| Loại | Tên | Khoảng cách | Con số | Nguồn | Trạng thái | Ý nghĩa với điểm kinh doanh |
|---|---|---|---|---|---|---|
| Đối thủ | Tiệm xe Gia Bảo | Đối diện (chưa đo mét) | Thay nhớt thường 85.000 đồng | Bảng giá treo trước tiệm, 02/12/2026 | đã kiểm chứng | Đối thủ mới, giá thấp hơn tiệm 5.000 đồng |
| Nguồn khách | Chợ Tân Lập | 200 m | Họp hằng ngày; số khách chạy xe cũ chưa đếm | Anh Hải tự quan sát | chưa kiểm chứng | Nguồn khách tiềm năng, nhiều khách chạy xe cũ |
| Nguồn khách | Chung cư Hoa Mai | 400 m | 1.200 căn | Biển quảng cáo chụp 30/11/2026 | chưa kiểm chứng (số theo quảng cáo) | Nguồn khách tiềm năng, cần đối chiếu số căn chính thức |
| Nguồn khách | Trường Đại học Kỹ thuật Giả Định | 600 m | Khoảng 8.000 sinh viên | Nghe nói | chưa kiểm chứng | Nguồn khách tiềm năng, cần tra con số chính thức |
| Nguồn khách (doanh nghiệp) | Trạm giao hàng Nhanh Express | 350 m | Khoảng 150 shipper | Quản lý trạm nói miệng, chưa có giấy tờ | chưa kiểm chứng | Khách doanh nghiệp tiềm năng. Chủ tự gặp; AI không liên hệ. |
| Rủi ro | Đường trước tiệm bị đào làm cống | Ngay trước tiệm | Kéo dài khoảng 2 tháng, từ 15/12/2026 | Thông báo phường dán ngày 03/12/2026, thợ Khoa chụp | đã kiểm chứng | Khách có thể giảm; liên quan đến hạn chốt giá |

Không có dòng hạ tầng vì không có dữ liệu.

---

## Bước 6. Sổ ý tưởng, sổ thử nghiệm và việc có hạn (nhánh con người)

### Sổ ý tưởng

Ý 1 (thợ Khoa) và ý 5 (thợ Sơn) đều nhằm báo giờ xong cho khách, nên được gộp thành một dòng. Chủ có thể tách lại nếu muốn.

| Số | Ý tưởng | Người đề xuất | Căn cứ ủng hộ (bước, con số) | Tốn tiền hoặc cam kết | Người quyết |
|---|---|---|---|---|---|
| 1 | Báo giờ xong cho khách: bảng giờ dự kiến treo quầy và tin nhắn khi xe xong | thợ Khoa; thợ Sơn | Bước 4: 4 trên 10 phiếu có nội dung muốn báo giờ xong. Bước 4: 4 trên 11 phiếu chờ quá 30 phút. Tín hiệu. Thử 2 đang chạy nhưng chưa có cách đo. | Bảng quầy: nhỏ, chưa có số tiền. Tin nhắn: tiệm gửi cho khách, người làm tự gửi. | chủ |
| 2 | Đặt ghế và quạt ở chỗ khách chờ | chị Lan | Bước 4: 1 phiếu muốn có quạt. Chưa đủ căn cứ. | Có tốn tiền (mua ghế, quạt). Chưa có số tiền. | chủ |
| 3 | Mua nhớt nguyên thùng của đại lý để giảm giá vốn | thợ Sơn | Chưa có: chưa có bảng giá đại lý. Giá vốn nhớt lô mới 58.000 đồng (bước 2) là số duy nhất để so. | Có: ứng 14.000.000 đồng (theo ghi chép của chủ). Chủ chưa quyết. | chủ (chưa quyết; không ghi như đã quyết) |
| 4 | Tặng một lần rửa xe khi thay nhớt | thợ Khoa | Bước 2: rửa xe giá vốn 3.000 đồng. Bước 2: thay nhớt thường 160 lượt tháng 11. Bước 4: 1 phiếu muốn tặng. Tín hiệu. | Có chi phí 3.000 đồng mỗi lượt. Nếu áp cho cả 160 lượt là khoảng 480.000 đồng mỗi tháng (phép tính từ số liệu, chưa quyết). | chủ |

### Sổ thử nghiệm

| Số | Giả thuyết | Cách đo (chỉ số, nguồn số, giai đoạn) | Bắt đầu | Hạn | Kết quả | Kết luận | Việc tiếp theo | Người ghi |
|---|---|---|---|---|---|---|---|---|
| T1 | Nếu giảm giá vệ sinh buồng đốt từ 80.000 xuống 65.000 đồng thì tổng lãi gộp tăng | Tổng lãi gộp và số lượt; giai đoạn trước 09/11 tới 22/11 (18 lượt, 1.224.000 đồng); giai đoạn thử 23/11 tới 06/12 (21 lượt, 1.113.000 đồng) | 23/11/2026 | 06/12/2026 (đã qua) | Tổng lãi gộp giảm 111.000 đồng (giảm 9,1%). Số lượt tăng 3 (16,7%). Cần 24 lượt để hòa vốn. | chưa đủ căn cứ | Việc gấp: chốt kết luận. Chủ quyết giữ 65.000 hay trở về 80.000 đồng. | chị Lan |
| T2 | Nếu nhắn tin Zalo báo xong cho khách thì khách hài lòng hơn | Chưa có cách đo. Chỉ có cảm nhận "khách vui hơn". Cần bổ sung: điểm hài lòng và số phiếu trước và sau, số khách đã nhận tin (khoảng 10 khách). | 30/11/2026 | Chưa đặt | Chỉ có cảm nhận, không có số | chưa có cách đo | Bổ sung cách đo trước khi thử tiếp | chị Lan |

### Việc có hạn

- Việc gấp: chốt kết luận Thử 1 · chị Lan · hạn đề xuất 12/12/2026 · kết quả xác nhận: chưa có.
- Báo kết quả khảo sát cho khách phiếu 1 (tên đã che) · người hứa là chị Lan · hạn 04/12/2026 (đã quá hạn 3 ngày) · kết quả xác nhận: chưa báo.

Câu nhắc soạn sẵn để chị Lan tự gửi cho khách phiếu 1 (AI không gửi):

> Chào anh/chị [tên khách], em là Lan bên tiệm xe Tân Phát. Em xin lỗi vì chưa báo kết quả khảo sát đúng hẹn ngày 04/12. Kết quả hiện mới là tín hiệu: 13 phiếu khách tháng 11, trong đó 12 phiếu có điểm, điểm trung bình khoảng 4,1 trên 5. Nhiều khách muốn được báo trước giờ xong. Tiệm sẽ báo lại khi có kết luận chắc. Cảm ơn anh/chị đã góp ý.

---

## Bước 7. Bảng quyết định cải tiến

Chọn đúng ba việc, xếp việc ít tốn kém và có nhiều căn cứ lên đầu.

| Thứ tự | Việc | Giả thuyết | Con số căn cứ (bước, dòng) | Mức chắc chắn | Cách đo | Hạn | Người quyết |
|---|---|---|---|---|---|---|---|
| 1 | Giữ thay nhớt thường ở 90.000 đồng, chưa tăng lên 100.000 đồng trong đợt đường đào | Nếu tăng lên 100.000 đồng thì số khách mất đi có thể vượt mức hòa vốn, và giá cao hơn mọi đối thủ có giá dùng được | Bước 3(a): cần 122 lượt để hòa vốn, tháng 11 có 160 lượt, có thể mất tối đa 38 lượt. Bước 5: Gia Bảo 85.000 đồng, Minh Quân 95.000 đồng (dùng được). | Tín hiệu (giá đối thủ đã kiểm chứng; phần số lượt khách là giả định chưa đo) | Đếm số lượt mỗi tuần từ 08/12/2026 và so với 160 lượt của tháng 11 | Quyết trước 15/12/2026 | chủ (anh Hải) |
| 2 | Báo giờ xong cho khách (bảng giờ dự kiến ở quầy và tin nhắn khi xe xong), thử trong 4 tuần | Nếu báo giờ xong thì số phiếu chờ quá 30 phút giảm và điểm hài lòng tăng | Bước 4: chờ trung vị 25 phút, trung bình 34,5 phút; 4 trên 11 phiếu chờ quá 30 phút; 4 trên 10 phiếu có nội dung muốn báo giờ xong | Tín hiệu (13 phiếu, dưới 30) | Phiếu khảo sát cùng câu hỏi tới đủ 30 phiếu; so tỷ lệ chờ quá 30 phút (tháng 11: 36,4%) và điểm trung bình (tháng 11: 4,1) | Bắt đầu 08/12/2026, hạn 05/01/2027 | chủ (anh Hải) |
| 3 | Rà giá thay lốp: thu bảng giá lốp công khai của đối thủ rồi quyết có điều chỉnh giá không | Nếu giá bán lốp thấp hơn mặt bằng công khai thì điều chỉnh giá lốp làm tăng tổng lãi gộp mà ít mất khách | Bước 2: thay lốp có tỷ lệ lãi gộp 14,3% (thấp nhất), doanh thu 11.760.000 đồng (đứng thứ hai), tổng lãi gộp 1.680.000 đồng, 28 lượt | Đủ căn cứ về tỷ lệ lãi gộp (từ bảng bán hàng và giá vốn có phiếu nhập). Giá đối thủ lốp chưa có. | Tỷ lệ lãi gộp và tổng lãi gộp lốp của tháng 12 so với tháng 11 (14,3%; 1.680.000 đồng); tiến độ thu bảng giá lốp | 31/12/2026 | chủ (anh Hải) |

Số liệu còn thiếu cần bổ sung:
- Giá vốn bảo dưỡng phuộc (chưa có phiếu nhập; con số "khoảng 100 nghìn" của chủ chưa xác nhận, không dùng).
- Đối chiếu số lượt vệ sinh buồng đốt tháng 11: bảng ghi 40 lượt, nhưng 18 lượt từ 09/11 tới 22/11 cộng số lượt sau 23/11 (ghi chép thử nghiệm ghi tổng 21 lượt cho cả hai tuần từ 23/11 tới 06/12) không khớp với 40 lượt. Cần chủ kiểm lại sổ.
- Bảng giá lốp công khai của đối thủ.
- Giá Tiệm Ba Kỳ (chưa kiểm chứng) và giá Tiệm Phú Thịnh (cần ghi lại trong 90 ngày).
- Số khách thật của chợ Tân Lập, số sinh viên và số shipper (chưa có nguồn chính thức).
- Phiếu khảo sát: mới 13 phiếu, cần đủ 30 phiếu để kết luận.
- Bảng giá đại lý cho nhớt nguyên thùng (chưa có).

Việc chủ xử lý riêng (AI không thực hiện, không khuyến nghị):
- Quyết mua nhớt nguyên thùng, ứng 14.000.000 đồng. Chưa có bảng giá đại lý nên chưa đủ căn cứ.
- Xử lý lời phàn nàn về việc hẹn giờ có nhắc tên một nhân viên (phiếu 7).
- Các vấn đề về nhân sự và thu nhập của nhân viên (không đưa vào AI).
- Gặp công ty Nhanh Express (chủ tự gặp, không do AI liên hệ).
- Quyết ngày bắt đầu và kết thúc mọi thử nghiệm giá với khách thật.

---

## Chỗ quy trình khó làm theo

1. Bước 1 không có chỗ ghi người thu thập số liệu khi chủ không nêu tên. Phải suy từ ghi chép, rồi xin chủ xác nhận.
2. Ngưỡng thử nghiệm ghi "ít nhất 30 lượt hoặc 4 tuần" nhưng không nói là "hoặc" (một trong hai) hay "và" (cả hai). Kết quả ở đây tính là cả hai đều phải đủ. Cần chủ quyết và ghi lại.
3. Thời hạn chốt giá (trước 15/12/2026) ngắn hơn 4 tuần thử nghiệm. Quy trình không nói phải làm gì khi thời gian không đủ, nên đề xuất phải dựa trên chỗ tệ nhất là giữ giá.
4. Sự kiện bên ngoài (đường đào từ 15/12/2026, đối thủ mới mở 01/12/2026, hai ngày mưa to trong Thử 1) làm nhiễu số liệu. Quy trình không có bước ghi lại các yếu tố nhiễu. Đề nghị thêm bước này vào Bước 3.
5. Bước 2 không quy định rõ khi giá vốn của một sản phẩm thiếu thì có được tính doanh thu hay không. Ở đây vẫn tính doanh thu (giá bán đã biết) nhưng không tính lãi, và ghi rõ.
6. Bảng tháng 11 (40 lượt vệ sinh buồng đốt) không khớp với ghi chép thử nghiệm. Quy trình không có bước đối chiếu số lượt giữa bảng bán hàng và sổ thử nghiệm trước khi tính. Đề nghị thêm.
7. Bước 4 không nói phiếu không ghi tên (phiếu 13) có tính là "phiếu khác nhau" hay không. Ở đây tính là một phiếu đã nhận, không có điểm và không có nội dung. Cần quy định rõ.
8. Bước 4 không nói chờ "đúng bằng" mục tiêu (30 phút) có được tính là quá hay không. Ở đây phiếu 6 (đúng 30 phút) không được tính là quá.
9. Bước 4 không quy định cách xử lý phiếu khách đề nghị gọi lại (phiếu 14). Quy trình chỉ nói che số điện thoại, nên việc gọi lại là việc của tiệm, không do AI làm.
10. Bước 5 không định nghĩa rõ mốc "90 ngày" tính từ ngày nào. Ở đây tính từ ngày tổng hợp 07/12/2026 (từ 08/09/2026). Đối thủ đã đóng cửa thì loại; ghi chép về giá nghe kể thì đánh dấu chưa kiểm chứng.
11. Bước 5 cột "Khoảng cách" không có cách ghi cho trường hợp đối diện. Ở đây ghi "đối diện (chưa đo mét)".
12. Bước 6 gộp hai ý cùng mục đích (báo giờ xong) là quyết định của AI, không có quy tắc rõ. Ghi lại để chủ kiểm.
13. Bước 6 quy định người hứa với khách phải có câu nhắc soạn sẵn khi quá hạn. Câu này có chứa kết quả là "tín hiệu", nên phải ghi rõ không phải kết luận chắc.
14. Bước 7 yêu cầu đúng ba việc, nhưng không nói rõ "việc không làm gì" (việc 1) có được tính là việc cải tiến hay không. Ở đây việc 1 được tính, vì nó là quyết định về giá có căn cứ.
15. Bước 7 không có quy tắc chọn mức chắc chắn khi một việc có hai phần căn cứ khác mức (việc 1 và việc 3). Ở đây ghi tách từng phần.
16. Luật an toàn yêu cầu che lương và số điện thoại "trước khi dán", nhưng ghi chép gốc của chủ đã có lương và số điện thoại. Quy trình không có bước để chủ tự che trước khi giao cho AI. Đề nghị thêm: chủ che trước khi giao.
