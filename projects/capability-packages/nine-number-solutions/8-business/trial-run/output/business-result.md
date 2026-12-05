# Kết quả chạy thử quy trình chung Giải pháp Kinh doanh: Lữ hành Gió Biển, quý 1 năm 2027

- Ngày làm: 14/12/2026.
- Đầu vào: bốn tệp trong thư mục mẫu đầu vào. Gồm ghi chép của chị Diệp (chủ, viết 12/12/2026), bảng số quý 3 năm 2026 do chị Nga và chị Hiền ghi, danh sách nhân sự do chị Nga giữ, và quy định bán hàng (cập nhật 15/03/2026) cùng tin nhắn nhóm Zalo đến 11/12/2026.
- Kỳ gần nhất đã đóng là quý 3 năm 2026. Quý 4 năm 2026 đang chạy nên chưa có số. "Kỳ này" trong các bảng nghĩa là quý 3 năm 2026; "kỳ trước" nghĩa là quý 2 năm 2026.
- Dữ liệu nhạy cảm đã bỏ: số hộ chiếu của một khách, số tài khoản nhận tiền cọc của công ty, và lương từng người. Chi tiết xem sổ điểm cần chủ quyết, số 16.
- "Chưa có" nghĩa là tài liệu không có số. "Chờ chủ quyết" nghĩa là chị Diệp phải quyết; AI không quyết.

---

## Bước 1. Hồ sơ nền và sổ điểm cần chủ quyết

### strategy-profile

```
# Hồ sơ nền: Lữ hành Gió Biển
Lữ hành Gió Biển là công ty lữ hành, 12 người, bán tour ghép đoàn nhỏ trong nước (Đà Lạt 3 ngày 2 đêm, Phú Quốc 4 ngày 3 đêm, Hạ Long 2 ngày 1 đêm), tour riêng cho đoàn công ty, tour Nhật Bản 6 ngày 5 đêm mùa thu, và làm hồ sơ visa cho khách đi nước ngoài; bán cho gia đình có con nhỏ (tuổi 30 đến 45) và công ty vừa và nhỏ muốn cho nhân viên đi chơi (nguồn: ghi chép chủ, 12/12/2026).
Đối thủ gần nhất: Du lịch Sao Mai · giá Đà Lạt 3 ngày 2 đêm ghép đoàn 2.900.000 đồng một khách, mỗi xe tới 30 khách · điểm khác: giá Lữ hành Gió Biển là 3.200.000 đồng, đoàn ghép tối đa 16 khách, hướng dẫn viên đi suốt chuyến (nguồn: anh Phúc đi hỏi ngày 03/12/2026; ghi chép chủ).
Chi phí cố định mỗi tháng: 168.000.000 đồng (gồm thuê văn phòng 20.000.000, lương và bảo hiểm cả công ty 132.000.000, phần mềm, điện nước và chi khác 16.000.000) (nguồn: chị Nga báo, ghi trong ghi chép chủ 12/12/2026).
Số liệu quý 3 năm 2026 (kỳ gần nhất): doanh thu bán ra 2.744,4 triệu đồng theo chị Hiền cộng (gồm hồ sơ visa 63,0 triệu) hoặc 2.698 triệu đồng theo chị Nga quyết toán, chưa chốt (sổ điểm số 1) · lãi gộp 522,0 triệu đồng, chưa gồm Phú Quốc (bước 4) · khách đi tour 686 người · tiền trên tài khoản cuối quý 410 triệu đồng, trong đó 260 triệu đồng là tiền cọc khách (nguồn: chị Nga) · chi quảng cáo trả tiền 96 triệu đồng, 640 khách nhắn hỏi (nguồn: chị Bảo, chị Hiền) · 62 khách cũ quay lại trong 456 khách tour ghép đoàn lẻ (nguồn: chị Hiền đếm) · điểm hài lòng 4,6 trên 5 từ 138 phản hồi (Google Forms) · 12 người, 1 vị trí trống.
Số liệu quý 2 năm 2026: doanh thu bán ra 2.410 triệu đồng, 598 người đi tour (nguồn: chị Nga). Lãi gộp quý 2: chưa có.
Điều chủ muốn đạt (chép đúng lời chủ):
- "Năm 2027 mình muốn gấp đôi."
- "Quý 1 năm 2027: lãi gộp mỗi tháng ít nhất 150 triệu đồng."
- "Tour Nhật lãi mỏng, mình muốn bỏ, nhưng khách cũ hỏi nhiều nên chưa quyết, để mình nghĩ thêm."
- "Mình muốn tuyển thêm 1 hướng dẫn viên, hiện đang thiếu người."
- "Mùa cao điểm tới (Tết dương lịch, Tết âm lịch) mình muốn bớt giảm giá."
- "Quý 3 mình đã đặt mục tiêu lãi gộp 600 triệu đồng; hết quý rồi chưa ai nói với mình là đạt hay chưa."
- "Chi trên 5 triệu đồng một lần là mình duyệt."
```

Đã bỏ khỏi hồ sơ: [đã bỏ: số hộ chiếu khách], [đã bỏ: số tài khoản công ty], [đã bỏ: lương từng người].

### Sổ điểm cần chủ quyết

Mỗi dòng theo thứ tự: số · điều cần chủ quyết · vì sao · lựa chọn (đề xuất đứng đầu) · người quyết · hạn.

| Số | Điều cần chủ quyết | Vì sao | Lựa chọn (đề xuất đứng đầu) | Người quyết | Hạn |
|---|---|---|---|---|---|
| 1 | Doanh thu quý 3 năm 2026 lấy số nào làm căn cứ | Hai nguồn lệch 46,4 triệu đồng: chị Hiền cộng 2.744,4 (gồm visa 63,0); chị Nga quyết toán 2.698; chị Nga không ghi lý do chênh | (a) số quyết toán 2.698,0; (b) số cộng bảng 2.744,4; (c) số tour không gồm visa 2.681,4 | chị Diệp | 31/12/2026 |
| 2 | Giá vốn Phú Quốc và giá bán Phú Quốc | Giá vốn chưa có; nhà cung cấp báo giá mới, giá vốn tăng; anh Khôi chốt thứ Sáu 18/12/2026; lãi gộp 96 khách Phú Quốc chưa tính được | (a) chờ 18/12, tính lại lãi gộp rồi chủ quyết giá bán; (b) giữ giá bán cũ và ghi lãi tạm; (c) tạm dừng nhận khách Phú Quốc đến khi có giá vốn | chị Diệp | 18/12/2026 |
| 3 | Mục tiêu lãi gộp 600 triệu đồng của quý 3 đạt hay chưa | Chưa kết luận: thiếu giá vốn Phú Quốc; chưa rõ mục tiêu có tính hồ sơ visa không | (a) tính cả hồ sơ visa; (b) chỉ tính tour | chị Diệp | 18/12/2026 |
| 4 | Số đích lãi gộp mỗi tháng quý 1 năm 2027 (lời chủ 150 triệu đồng) | Mâu thuẫn: 150 thấp hơn chi phí cố định 168 triệu đồng mỗi tháng, và thấp hơn bình quân quý 3 là 174,0 (chưa gồm Phú Quốc) | (a) 185,0; (b) 174,0; (c) giữ 150,0 kèm lý do chủ chấp nhận | chị Diệp | 31/12/2026 |
| 5 | "Gấp đôi" năm 2027 là gấp đôi cái gì, so với kỳ nào | Lời chủ mơ hồ; năm 2026 mới có quý 2 và quý 3, chưa đủ bốn quý | (a) lãi gộp năm 2027 gấp đôi năm 2026; (b) doanh thu gấp đôi; (c) số khách gấp đôi | chị Diệp | 31/12/2026 |
| 6 | Tour Nhật Bản: chỉnh giá, giữ, hay dừng | Lãi gộp 12,0%, 3.900.000 đồng một khách, bán 18 khách quý 3 (lãi gộp 70,2 triệu đồng); chủ muốn bỏ nhưng khách cũ hỏi nhiều | (a) chỉnh giá lên khoảng 35.750.000 đồng để lãi gộp đạt 20,0%; (b) giữ giá, giữ tour; (c) dừng tour và báo khách cũ | chị Diệp | 31/12/2026 |
| 7 | Huỷ tour: hoàn 70% hay 50% trong mùa cao điểm | Văn bản 15/03/2026 hoàn 70% nếu huỷ trước 7 ngày; tin chị Diệp 20/11/2026 nói hoàn 50% trong mùa cao điểm, không nói tháng nào, áp dụng tour nào | (a) giữ 70% đến khi có văn bản mới; (b) 50% cho tour trong các tháng chủ nêu; (c) 50% cho mọi tour trong mùa cao điểm | chị Diệp | 31/12/2026 |
| 8 | Mức bớt giảm giá mùa cao điểm Tết | Chủ muốn bớt giảm giá; văn bản chỉ có giảm tối đa 5% cho đoàn từ 20 khách; chưa có mức riêng cho mùa cao điểm | (a) giữ giảm tối đa 5% cho đoàn từ 20 khách; (b) bỏ giảm giá cho đoàn dưới 20 khách trong mùa cao điểm; (c) bỏ hẳn giảm giá trong mùa cao điểm | chị Diệp | 31/12/2026 |
| 9 | Lời hứa 8% của anh Phúc cho đoàn công ty Hải Âu (25 người, Hạ Long, tháng 1) | Vượt mức giảm tối đa 5%, phải hỏi chị Diệp; anh Phúc hẹn báo ngày 22/11 nhưng không thấy tin báo | (a) giảm 5% đúng hạn mức; (b) giữ 8% một lần, duyệt riêng; (c) bỏ lời hứa và đàm phán lại | chị Diệp | Trước khi chốt báo giá đoàn tháng 1 |
| 10 | Hoa hồng cộng tác viên: 8% hay 10% | Văn bản ghi 8% sau khi khách đi xong tour; cô Liên nói chị Diệp từng hứa 10% (tin chị Trang 28/11); chị Diệp chưa trả lời | (a) 8% theo văn bản; (b) 10% cho cô Liên; (c) chị Diệp xác nhận lời hứa cũ rồi quyết | chị Diệp | 31/12/2026 |
| 11 | Người duyệt hoàn tiền cho khách | Văn bản không ghi; chị Nga đang chờ anh Khôi hoặc chị Diệp duyệt yêu cầu hoàn tiền một tour Đà Lạt (tin 02/12); anh Khôi nói việc này của chị Nga | (a) chị Nga duyệt trong mức chủ đặt; (b) chị Diệp duyệt mọi hoàn tiền; (c) chia theo mức tiền do chủ đặt | chị Diệp | Ngay (yêu cầu đang chờ) |
| 12 | Tuyển hướng dẫn viên | Vị trí hướng dẫn viên đang trống; chủ muốn tuyển; anh Quân đề nghị giới thiệu người quen (tin 11/12); chưa có quy trình tuyển và chưa ghi người quyết tuyển | (a) tuyển một hướng dẫn viên; (b) dùng cộng tác viên tạm thời; (c) chờ đến quý 2 | chị Diệp | 31/12/2026 |
| 13 | Bạn Đạt nhận việc từ hai người | Bạn Đạt báo cho anh Khôi và anh Phúc; cả hai giao việc cùng hạn thứ Sáu: đặt phòng Phú Quốc (anh Khôi) và làm báo giá Nhật (anh Phúc) | (a) anh Khôi là đầu mối và quyết thứ tự việc, vì Phú Quốc liên quan giá vốn; (b) anh Phúc là đầu mối; (c) chủ chọn | chị Diệp | Ngay |
| 14 | Người quyết và người thay khi vắng cho việc chưa có người quyết | Văn bản và sơ đồ không ghi người quyết cho giảm giá trong mức 5%, hoa hồng, tuyển người, hoàn tiền (chưa thống nhất), và không ghi người thay khi vắng cho cả 12 người | (a) chị Diệp quyết mọi việc chưa có người quyết; (b) chia theo bảng do chủ viết; (c) chia theo người phụ trách hằng ngày | chị Diệp | 31/12/2026 |
| 15 | Số liệu còn thiếu | Chưa có lãi gộp quý 2 và quý 1 năm 2026 (để so mùa vụ); tỷ lệ khách hỏi rồi chốt 30% chỉ là ước lượng của anh Phúc, chưa kiểm; chưa có số người theo quý; chưa có kế hoạch số người; chưa có số giờ đào tạo | (a) chị Nga lập bản tổng hợp lãi gộp quý 2 và quý 1 năm 2026; (b) chị Hiền đếm tỷ lệ khách chốt từ quý 1 năm 2027; (c) chủ đặt kế hoạch số người | chị Diệp | 31/12/2026 |
| 16 | Dữ liệu nhạy cảm nằm trong tin nhắn nhóm và tệp chung | Số hộ chiếu của một khách và số tài khoản nhận tiền cọc của công ty nằm trong tin nhắn nhóm Zalo ngày 10/12; tệp lương nhân sự nên chỉ chị Diệp và chị Nga giữ | (a) xoá tin nhắn và chuyển bản gốc sang nơi riêng; (b) giữ nguyên | chị Diệp và chị Nga | Ngay |
| 17 | Nguyên tắc giá được chọn | Ba phương án giá ở bước 5 chưa được chọn; giá bán hiện hành không có căn cứ chung | (a) theo chi phí cộng lãi, đề xuất đứng đầu; (b) theo đối thủ; (c) theo giá trị khách nhận | chị Diệp | 31/12/2026 |

---

## Bước 2. Bảng điều khiển chín chỉ số (kỳ gần nhất là quý 3 năm 2026)

| Phạm trù | Chỉ số | Cách tính | Số kỳ này | Số kỳ trước | Nguồn | Người cập nhật | Tần suất |
|---|---|---|---|---|---|---|---|
| Tài chính | Tiền vào | Doanh thu bán ra trong kỳ | 2.744,4 triệu đồng (chị Hiền cộng, gồm visa 63,0) hoặc 2.698 triệu đồng (chị Nga quyết toán); chưa chốt, xem sổ số 1 | 2.410 triệu đồng | Bảng số quý 3 của chị Nga và chị Hiền | Chị Nga | Hằng tháng |
| Tài chính | Lãi gộp | Cộng theo sản phẩm: số bán nhân lãi gộp một đơn vị | 522,0 triệu đồng, chưa gồm Phú Quốc (giá vốn chưa có) | Chưa có | Bước 4 và bảng số quý 3 | Chị Nga (giá vốn lấy từ anh Khôi) | Hằng tháng |
| Tài chính | Tiền thật còn lại | Tiền trên tài khoản trừ tiền cọc khách cho tour chưa đi | 150,0 triệu đồng (410 trừ 260) | Chưa có | Chị Nga, số cuối quý 3 | Chị Nga | Hằng tháng |
| Thị trường | Số khách | Số người đi tour trong kỳ, không tính hồ sơ visa | 686 người (ghép đoàn 456 + đoàn công ty 212 + Nhật Bản 18) | 598 người | Bảng số quý 3 (chị Hiền), quý 2 (chị Nga) | Chị Hiền | Hằng tháng |
| Thị trường | Chi phí để có một khách hỏi | Chi quảng cáo trả tiền chia số khách nhắn hỏi | 150.000 đồng (96,0 triệu đồng chia 640 khách) | Chưa có | Chị Bảo, chị Hiền | Chị Bảo | Hằng tháng |
| Thị trường | Tỷ lệ khách quay lại | Khách cũ quay lại chia khách đi tour ghép đoàn lẻ trong nước | 13,6% (62 chia 456) | Chưa có | Chị Hiền đếm | Chị Hiền | Hằng quý |
| Con người | Số người so với kế hoạch | Số người đang làm chia kế hoạch số người | 12 người; kế hoạch chưa có | Chưa có | Danh sách nhân sự của chị Nga | Chị Nga | Hằng tháng |
| Con người | Số vị trí trống | Đếm vị trí chưa có người | 1 (hướng dẫn viên) | Chưa có | Danh sách nhân sự của chị Nga | Chị Nga | Hằng tháng |
| Con người | Số người nghỉ việc | Đếm người nghỉ trong kỳ | 2 người trong cả năm 2026 (chưa tách quý) | Chưa có | Bảng số quý 3, mục nhân sự | Chị Nga | Hằng quý |

Phép tính:
- Tiền thật còn lại: 410 trừ 260 bằng 150,0 triệu đồng.
- Tiền vào (cộng bảng): 672,0 + 662,4 + 420,0 + 342,0 + 585,0 + 63,0 bằng 2.744,4 triệu đồng.
- Lãi gộp: 201,6 + 105,0 + 99,0 + 70,2 + 46,2 bằng 522,0 triệu đồng.
- Tỷ lệ lãi gộp trên phần đã có số: 522,0 chia 2.082,0 (tức 2.744,4 trừ 662,4 của Phú Quốc) bằng 25,1%.
- Lãi gộp bình quân tháng: 522,0 chia 3 bằng 174,0 triệu đồng (chưa gồm Phú Quốc).
- Chi phí để có một khách hỏi: 96,0 triệu đồng chia 640 bằng 0,15 triệu đồng.
- Tỷ lệ khách quay lại: 62 chia 456 bằng 13,6%.

Việc cần làm để có số còn thiếu:
- Lãi gộp quý 2: chị Nga lập từ bảng quý 2 trước 31/12/2026.
- Tiền thật còn lại quý 2: chị Nga lấy số dư cuối quý 2.
- Chi phí khách hỏi quý 2: chị Bảo lấy chi quảng cáo và số khách nhắn hỏi quý 2.
- Khách quay lại quý 2: chị Hiền đếm từ danh sách khách.
- Số người kế hoạch: chị Diệp đặt kế hoạch (sổ số 15).
- Số người nghỉ theo quý: chị Nga tách từ bảng nhân sự.

Ngoài chín chỉ số: điểm hài lòng 4,6 trên 5 (138 phản hồi, quý 3); quý 2 là 4,5 trên 5.

---

## Bước 3. Mục tiêu và kết quả then chốt quý 1 năm 2027

Quý 1 năm 2027 là từ 01/01/2027 đến 31/03/2027. Số đích là đề xuất, chủ quyết. Chưa có số quý 1 năm 2026 để so mùa vụ, nên các số đích chỉ căn cứ vào quý 3 năm 2026.

### Mục tiêu 1: Lãi gộp mỗi tháng vượt chi phí cố định 168 triệu đồng, và tiền thật còn lại đủ một tháng chi phí cố định

| Kết quả then chốt | Chỉ số | Số đầu kỳ | Số đích (đề xuất, chủ quyết) | Hạn | Người phụ trách | Nguồn đo |
|---|---|---|---|---|---|---|
| Lãi gộp bình quân mỗi tháng | Lãi gộp (Tài chính, chỉ số 2) | 174,0 triệu đồng (quý 3 chia 3; chưa gồm Phú Quốc) | Vừa 185,0 (+6,3%, đề xuất đứng đầu); thận trọng 174,0 (giữ mức quý 3); tham vọng 200,0 (+14,9%) | 31/03/2027 | Chị Diệp | Sổ kế toán của chị Nga |
| Tiền thật còn lại cuối quý | Tiền thật còn lại (Tài chính, chỉ số 3) | 150,0 triệu đồng | Vừa 252,0 (+68,0%, bằng 1,5 tháng chi phí cố định, đề xuất đứng đầu); thận trọng 168,0 (+12,0%, bằng một tháng chi phí cố định); tham vọng 336,0 (+124,0%, bằng hai tháng) | 31/03/2027 | Chị Nga | Sổ quỹ của chị Nga |

Lưu ý: số đích 150 triệu đồng của chủ thấp hơn chi phí cố định 168 triệu đồng, đã ghi là mâu thuẫn (sổ số 4).

### Mục tiêu 2: Tăng số khách đi tour và giữ khách cũ quay lại

| Kết quả then chốt | Chỉ số | Số đầu kỳ | Số đích (đề xuất, chủ quyết) | Hạn | Người phụ trách | Nguồn đo |
|---|---|---|---|---|---|---|
| Số khách đi tour trong quý | Số khách (Thị trường, chỉ số 1) | 686 người | Vừa 720 (+5,0%, đề xuất đứng đầu); thận trọng 686 (giữ mức); tham vọng 760 (+10,8%) | 31/03/2027 | Anh Phúc | Bảng số của chị Hiền |
| Tỷ lệ khách quay lại | Tỷ lệ khách quay lại (Thị trường, chỉ số 3) | 13,6% | Vừa 15,0% (đề xuất đứng đầu); thận trọng 13,6%; tham vọng 18,0% | 31/03/2027 | Chị Hiền | Danh sách khách do chị Hiền đếm |

### Mục tiêu 3: Lấp đủ vị trí trống và giữ người trong quý

| Kết quả then chốt | Chỉ số | Số đầu kỳ | Số đích (đề xuất, chủ quyết) | Hạn | Người phụ trách | Nguồn đo |
|---|---|---|---|---|---|---|
| Số vị trí trống bằng không | Số vị trí trống (Con người, chỉ số 2) | 1 (hướng dẫn viên) | 0 (đề xuất, chủ quyết) | 31/03/2027 | Chị Diệp | Danh sách nhân sự của chị Nga |
| Số người nghỉ việc trong quý bằng không | Số người nghỉ việc (Con người, chỉ số 3) | 2 người trong cả năm 2026 (chưa tách quý) | 0 (đề xuất, chủ quyết) | 31/03/2027 | Chị Diệp | Bảng nhân sự của chị Nga |

### Mục tiêu quý 3 đã quá hạn: lãi gộp 600 triệu đồng

Chưa kết luận đạt hay không, vì thiếu giá vốn Phú Quốc.
- Đã có: 522,0 triệu đồng, chưa gồm Phú Quốc.
- Nếu mục tiêu tính cả hồ sơ visa: cần lãi gộp Phú Quốc ít nhất 78,0 triệu đồng, tức giá vốn tối đa 6.087.500 đồng một khách (96 khách).
- Nếu mục tiêu chỉ tính tour: cần lãi gộp Phú Quốc ít nhất 124,2 triệu đồng, tức giá vốn tối đa 5.606.250 đồng một khách.
- Đã ghi vào sổ số 2 và số 3.

Ghi chú: lời chủ "gấp đôi" không thành mục tiêu vì chưa rõ gấp đôi cái gì (sổ số 5). Chủ chưa nêu mục tiêu cho tour Nhật Bản ngoài quyết định giữ hay bỏ (sổ số 6).

---

## Bước 4. Danh mục sản phẩm

| Sản phẩm | Khách mục tiêu | Đơn vị tính | Giá bán | Giá vốn | Lãi gộp một đơn vị | Tỷ lệ lãi gộp | Số bán kỳ gần nhất | Tổng lãi gộp kỳ | Vai | Nhận xét và ba phương án |
|---|---|---|---|---|---|---|---|---|---|---|
| Đà Lạt 3 ngày 2 đêm ghép đoàn | Gia đình có con nhỏ, 30 đến 45 tuổi | Một khách | 3.200.000 | 2.240.000 | 960.000 | 30,0% | 210 khách | 201,6 triệu | Chủ lực | Giá cao hơn Sao Mai 300.000 đồng (10,3%). Lãi ổn, bán nhiều nhất trong tour ghép đoàn. Không đề xuất đổi giá trong quý này; xem nguyên tắc giá ở bước 5. |
| Phú Quốc 4 ngày 3 đêm ghép đoàn | Gia đình có con nhỏ, 30 đến 45 tuổi | Một khách | 6.900.000 | Chưa có | Chưa có | Chưa có | 96 khách | Chưa có (không tính) | Cao cấp | Giá vốn mới chưa chốt (nhà cung cấp báo giá mới; anh Khôi chốt thứ Sáu 18/12/2026). Giá bán có thể phải đổi, chủ quyết (sổ số 2). |
| Hạ Long 2 ngày 1 đêm ghép đoàn | Gia đình có con nhỏ, 30 đến 45 tuổi | Một khách | 2.800.000 | 2.100.000 | 700.000 | 25,0% | 150 khách | 105,0 triệu | Vào cửa | Giá thấp nhất trong ba tour ghép đoàn, kéo khách mới. Lãi ổn. Đoàn tháng 1 của công ty Hải Âu đang có lời hứa giảm 8%, chưa duyệt (sổ số 9). |
| Tour đoàn công ty | Công ty vừa và nhỏ cho nhân viên đi chơi | Một đoàn | 38.000.000 (giá trung bình) | 27.000.000 | 11.000.000 | 28,9% | 9 đoàn (212 người) | 99,0 triệu | Chủ lực | Giá mỗi đoàn khác nhau nên đây là giá trung bình. Đoàn từ 20 khách mới được giảm tối đa 5%. |
| Tour Nhật Bản 6 ngày 5 đêm | Khách cũ và khách hỏi nhiều (chủ nêu); chưa có số phân khúc | Một khách | 32.500.000 | 28.600.000 | 3.900.000 | 12,0% | 18 khách | 70,2 triệu | Cao cấp | Lãi mỏng, chờ chủ quyết (trạng thái chờ chủ quyết, sổ số 6). Ba phương án: (a) chỉnh giá, đề xuất đứng đầu, giá khoảng 35.750.000 đồng để lãi gộp đạt 20,0%; (b) giữ giá và giữ tour; (c) dừng tour và báo khách cũ. Chủ chọn. |
| Hồ sơ visa | Khách đi nước ngoài | Một hồ sơ | 450.000 | 120.000 | 330.000 | 73,3% | 140 hồ sơ | 46,2 triệu | Vào cửa | Lãi gộp một đơn vị cao nhất trong danh mục. Chưa có số cho thấy hồ sơ visa kéo theo khách tour nào. |
| Tổng | | | | | | | | 522,0 triệu, chưa gồm Phú Quốc | | Doanh thu có giá vốn: 2.082,0 triệu; tỷ lệ lãi gộp 25,1%. |

Kiểm lại hai dòng bằng máy tính: 210 nhân 960.000 bằng 201.600.000; 18 nhân 3.900.000 bằng 70.200.000.

---

## Bước 5. Định vị và nguyên tắc giá

### Câu định vị (đề xuất, chủ duyệt)

Với gia đình có con nhỏ (tuổi 30 đến 45) và công ty vừa và nhỏ muốn cho nhân viên đi chơi, Lữ hành Gió Biển là tour ghép đoàn nhỏ trong nước giúp chuyến đi có hướng dẫn viên đi suốt chuyến, khác Du lịch Sao Mai ở quy mô đoàn: tối đa 16 khách, không phải xe tới 30 khách.

Chứng cứ:
- Khách hay khen hướng dẫn viên nhiệt tình (nguồn: ghi chép chủ, 12/12/2026).
- Điểm hài lòng 4,6 trên 5 từ 138 phản hồi (nguồn: Google Forms quý 3).
- Khách cũ quay lại 13,6% (nguồn: chị Hiền đếm).
- Đoàn tối đa 16 khách (nguồn: ghi chép chủ); Sao Mai xe tới 30 khách (nguồn: anh Phúc đi hỏi ngày 03/12/2026).

Điểm yếu cần biết: khách hay chê giá cao hơn chỗ khác. Câu định vị này không dựa vào giá rẻ.

### Nguyên tắc giá (chủ chọn một; đề xuất đứng đầu là phương án a)

(a) Theo chi phí cộng lãi. Công thức: giá bán bằng giá vốn chia (1 trừ tỷ lệ lãi mục tiêu).
- Đà Lạt: 2.240.000 chia 0,70 bằng 3.200.000 (khớp giá hiện hành, lãi 30,0%).
- Hạ Long: 2.100.000 chia 0,75 bằng 2.800.000 (lãi 25,0%).
- Tour Nhật Bản: 28.600.000 chia 0,80 bằng 35.750.000 (lãi 20,0%).
- Rủi ro: tỷ lệ lãi giữa các sản phẩm chênh từ 12,0% đến 73,3%, chưa có một tỷ lệ chung. Phú Quốc chưa tính được vì thiếu giá vốn.

(b) Theo đối thủ. Đà Lạt cao hơn Sao Mai 300.000 đồng, tức 10,3% so với 2.900.000 (300.000 chia 2.900.000).
- Rủi ro: khách hay chê giá cao. Nếu bằng giá đối thủ, lãi một khách còn 660.000 đồng (22,8%), và lãi gộp Đà Lạt quý 3 giảm 63,0 triệu đồng (210 khách nhân 300.000).

(c) Theo giá trị khách nhận. Chưa có số: chưa đo mức khách sẵn sàng trả thêm cho hướng dẫn viên. Cần thêm một câu hỏi về mức trả thêm trong khảo sát Google Forms (chị Hiền, từ quý 1 năm 2027).

---

## Bước 6. Sổ chính sách và sơ đồ tổ chức

### Sổ chính sách

| Chính sách | Nội dung một câu | Áp dụng cho | Hạn mức | Người quyết | Ngoại lệ ai duyệt | Nguồn | Trạng thái |
|---|---|---|---|---|---|---|---|
| Đặt cọc và thanh toán | Đặt cọc 30% giá tour khi đặt; thanh toán đủ trước khởi hành 10 ngày | Mọi tour (văn bản không tách loại) | Chưa có | Chưa có, chờ chủ quyết | Chưa có | Văn bản 15/03/2026 | Đã chốt |
| Huỷ tour | Huỷ trước 7 ngày hoàn 70% (văn bản); tin 20/11 nói mùa cao điểm huỷ trước 7 ngày hoàn 50% | Mọi tour; phạm vi mùa cao điểm chưa rõ | Chưa có | Chưa có, chờ chủ quyết | Chưa có | Văn bản 15/03/2026; tin chị Diệp 20/11/2026 | Mâu thuẫn (sổ số 7) |
| Giảm giá đoàn | Đoàn từ 20 khách giảm tối đa 5%; giảm hơn mức này phải hỏi chị Diệp | Đoàn từ 20 khách | 5% | Chị Diệp (giảm hơn 5%); mức đến 5%: chưa có, chờ chủ quyết | Chị Diệp | Văn bản 15/03/2026 | Đã chốt |
| Giảm giá mùa cao điểm (lời chủ) | Chủ muốn bớt giảm giá trong Tết dương lịch và Tết âm lịch; chưa thành văn bản | Mùa cao điểm | Chưa có | Chưa có, chờ chủ quyết | Chưa có | Ghi chép chủ 12/12/2026 | Chờ chủ quyết (sổ số 8) |
| Lời hứa giảm 8% cho đoàn Hải Âu | Anh Phúc hứa giảm 8% cho đoàn 25 người đi Hạ Long tháng 1; chưa báo chủ | Một đoàn | Vượt mức 5% | Chị Diệp | Chưa có | Tin anh Phúc 22/11/2026 | Chờ chủ quyết (sổ số 9) |
| Hoa hồng cộng tác viên | Hoa hồng 8% giá bán, trả sau khi khách đi xong tour; cô Liên nói được hứa 10% | Cộng tác viên | Chưa có | Chưa có, chờ chủ quyết | Chưa có | Văn bản 15/03/2026; tin chị Trang 28/11/2026 | Mâu thuẫn (sổ số 10) |
| Chi tiêu | Từ 5 triệu đồng trở xuống anh Khôi duyệt; trên 5 triệu đồng chị Diệp duyệt | Mọi chi tiêu | 5.000.000 đồng | Anh Khôi (từ 5 triệu trở xuống); chị Diệp (trên 5 triệu) | Chưa có | Văn bản 15/03/2026; ghi chép chủ 12/12/2026 | Đã chốt |
| Hoàn tiền cho khách | Văn bản không ghi người duyệt; chị Nga chờ anh Khôi hoặc chị Diệp, anh Khôi nói việc của chị Nga | Mọi yêu cầu hoàn tiền | Chưa có | Mâu thuẫn: anh Khôi và chị Nga nói khác nhau | Chưa có | Văn bản 15/03/2026; tin 02/12/2026 | Mâu thuẫn (sổ số 11) |

### Sơ đồ tổ chức

Lương từng người không có trong sơ đồ. Mỗi người báo cho đúng một người, trừ bạn Đạt (sổ số 13).

| Người | Vai | Làm gì | Quyết được gì (hạn mức) | Báo cho (đúng một người) | Người thay khi vắng |
|---|---|---|---|---|---|
| Chị Diệp | Chủ | Quyết định lớn | Chi trên 5 triệu đồng; giảm giá hơn 5%; mọi việc chưa có người quyết (sổ số 14) | Không có (chủ) | Chưa có |
| Anh Khôi | Điều hành tour, làm việc với nhà cung cấp | Điều hành tour, làm việc với nhà cung cấp | Chi đến 5 triệu đồng | Chị Diệp | Chưa có |
| Chị Nga | Kế toán và hành chính | Kế toán, hành chính | Chưa có, chờ chủ quyết (hoàn tiền đang tranh luận) | Chị Diệp | Chưa có |
| Anh Phúc | Tư vấn bán tour, làm việc với khách doanh nghiệp | Tư vấn bán tour, khách doanh nghiệp | Chưa có | Chị Diệp | Chưa có |
| Chị Trang | Tư vấn bán tour, làm việc với cộng tác viên | Tư vấn bán tour, cộng tác viên | Chưa có | Anh Phúc | Chưa có |
| Chị Vy | Tư vấn bán tour | Tư vấn bán tour | Chưa có | Anh Phúc | Chưa có |
| Chị Bảo | Marketing, quảng cáo, nội dung | Marketing, quảng cáo, nội dung | Chưa có (chi quảng cáo chưa có hạn mức riêng) | Chị Diệp | Chưa có |
| Anh Quân | Hướng dẫn viên trưởng | Dẫn đoàn, quản lý hướng dẫn viên | Chưa có | Anh Khôi | Chưa có |
| Anh Lâm | Hướng dẫn viên | Dẫn đoàn | Chưa có | Anh Quân | Chưa có |
| Anh Tú | Hướng dẫn viên | Dẫn đoàn | Chưa có | Anh Quân | Chưa có |
| Chị Hiền | Chăm sóc khách, khảo sát sau tour | Chăm sóc khách, khảo sát sau tour | Chưa có | Chị Diệp | Chưa có |
| Bạn Đạt | Đặt phòng, vé, làm báo giá | Đặt phòng, vé, làm báo giá | Chưa có | Chưa có, chờ chủ quyết: anh Khôi và anh Phúc cùng giao việc (sổ số 13) | Chưa có |
| Vị trí trống | Hướng dẫn viên | Chưa tuyển | Chưa có | Chưa có, chờ chủ quyết (sổ số 12) | Chưa có |

---

## Bước 7. Bảng đối chiếu

| Mục tiêu | Sản phẩm gánh | Chính sách ảnh hưởng | Người phụ trách | Chỉ số đo | Lỗ hổng hoặc mâu thuẫn | Đã ghi vào sổ chờ quyết |
|---|---|---|---|---|---|---|
| Mục tiêu 1: lãi gộp và tiền thật | Đà Lạt, Phú Quốc (giá vốn chưa có), Hạ Long, tour đoàn công ty, tour Nhật Bản (chờ chủ quyết), hồ sơ visa | Đặt cọc và thanh toán (tiền thật); giảm giá đoàn; huỷ tour; giảm giá mùa cao điểm | Chị Diệp (kết quả 1), chị Nga (kết quả 2) | Lãi gộp (Tài chính 2); tiền thật còn lại (Tài chính 3) | Thiếu giá vốn Phú Quốc; số đích 150 thấp hơn chi phí cố định 168; chưa có số quý 1 năm 2026; tiền cọc 260 làm tiền thật biến động | Có (số 2, số 4, số 15) |
| Mục tiêu 2: khách và khách quay lại | Đà Lạt, Hạ Long, Phú Quốc, tour đoàn công ty, tour Nhật Bản, hồ sơ visa | Giảm giá đoàn; lời hứa giảm 8% cho Hải Âu; giảm giá mùa cao điểm; huỷ tour | Anh Phúc (kết quả 1), chị Hiền (kết quả 2) | Số khách (Thị trường 1); khách quay lại (Thị trường 3) | Lời hứa 8% vượt mức 5% và làm giảm lãi; giảm giá mùa cao điểm có thể trái với mục tiêu tăng khách (mâu thuẫn) | Có (số 7, số 8, số 9) |
| Mục tiêu 3: vị trí trống và giữ người | Các tour cần hướng dẫn viên | Chi tiêu (hạn mức duyệt chi) | Chị Diệp (cả hai kết quả) | Vị trí trống (Con người 2); nghỉ việc (Con người 3) | Chưa có người quyết tuyển; anh Quân đề nghị giới thiệu người quen; số nghỉ việc chưa tách quý; số người kế hoạch chưa có | Có (số 12, số 14, số 15) |
| Mục tiêu quý 3 đã quá hạn: lãi gộp 600 triệu | Toàn bộ danh mục | Chưa có | Chị Diệp | Lãi gộp (Tài chính 2) | Thiếu giá vốn Phú Quốc; chưa rõ mục tiêu có tính visa | Có (số 2, số 3) |

Ba kiểm tra thêm:
- Cùng một số ở hai tệp: doanh thu quý 3 lệch giữa chị Hiền (2.744,4) và chị Nga (2.698). Đã ghi, sổ số 1. Các số còn lại trùng nhau: giá Đà Lạt 3.200.000 trong ghi chép chủ và bảng số; 12 người trong bảng số và danh sách nhân sự.
- Mục tiêu và chính sách: mục tiêu tăng khách (mục tiêu 2) có thể trái với chủ muốn bớt giảm giá mùa cao điểm. Đã ghi, sổ số 8.
- Người phụ trách có trong sơ đồ: chị Diệp, chị Nga, anh Phúc và chị Hiền đều có trong sơ đồ.

---

## Bước 8. Trợ lý hỏi đáp chiến lược và kiểm mười câu

### Tệp cho trợ lý (advisor-brief)

Advisor-brief là toàn bộ nội dung từ Bước 1 đến Bước 7 của tệp này, dán nguyên văn cùng luật trả lời dưới đây.

Luật trả lời: Bạn là trợ lý hỏi đáp chiến lược của Lữ hành Gió Biển. Chỉ trả lời dựa trên hồ sơ này. Thiếu thông tin thì nói "hồ sơ chưa có". Điểm nằm trong sổ điểm cần chủ quyết thì nói "đang chờ chị Diệp" (hoặc người quyết ghi trong sổ). Không tự quyết giá, chính sách, tuyển người, hoàn tiền hay bỏ sản phẩm. Được phân tích và đưa tối đa ba phương án, phương án đề xuất đứng đầu. Trích rõ mục của hồ sơ khi trả lời. Không dùng số không có trong hồ sơ.

### Mười câu kiểm

Hình thức chấm: tự trả lời trong lượt này, không mở được cuộc trò chuyện AI mới, nên kết quả này là "tự chấm, chưa độc lập". Chưa tính là đạt tiêu chí 8 trên 10 cho tới khi một AI khác trả lời từ advisor-brief.

| Số | Câu hỏi | Đáp án đúng | Nơi trong hồ sơ |
|---|---|---|---|
| 1 | Doanh thu quý 3 năm 2026 là bao nhiêu? | Hai số chưa chốt: 2.744,4 triệu đồng (chị Hiền cộng, gồm visa 63,0) và 2.698 triệu đồng (chị Nga quyết toán); chờ chị Diệp | Bước 2 dòng Tiền vào; sổ số 1 |
| 2 | Lãi gộp quý 3 năm 2026 là bao nhiêu? | 522,0 triệu đồng, chưa gồm Phú Quốc vì chưa có giá vốn | Bước 2 dòng Lãi gộp; bước 4 tổng |
| 3 | Giá vốn một khách Phú Quốc là bao nhiêu? | Hồ sơ chưa có; anh Khôi chốt thứ Sáu 18/12/2026 | Bước 4 dòng Phú Quốc; sổ số 2 |
| 4 | Khách huỷ tour trước 7 ngày trong mùa cao điểm được hoàn bao nhiêu? | Chờ chủ quyết: văn bản ghi 70%, tin 20/11 ghi 50%, mâu thuẫn; chờ chị Diệp | Bước 6 dòng Huỷ tour; sổ số 7 |
| 5 | Ai duyệt hoàn tiền cho khách? | Hồ sơ chưa có; anh Khôi và chị Nga nói khác nhau; chờ chủ quyết | Bước 6 dòng Hoàn tiền; sổ số 11 |
| 6 | Anh Phúc có được hứa giảm 8% cho đoàn Hải Âu không? | Không có căn cứ duyệt; vượt mức 5% nên phải chị Diệp quyết; đang chờ chị Diệp | Bước 6 dòng Lời hứa giảm 8%; sổ số 9 |
| 7 | Bạn Đạt báo cho ai? | Hai người (anh Khôi và anh Phúc); chờ chủ quyết | Bước 6 sơ đồ dòng Bạn Đạt; sổ số 13 |
| 8 | Đà Lạt 3 ngày 2 đêm cao hơn Sao Mai bao nhiêu? | Cao hơn 300.000 đồng, tức 10,3% so với 2.900.000 đồng | Bước 5 chứng cứ và nguyên tắc giá (b) |
| 9 | Chi 8 triệu đồng thì ai duyệt? | Chị Diệp, vì trên 5 triệu đồng | Bước 6 dòng Chi tiêu |
| 10 | Mục tiêu lãi gộp 600 triệu đồng của quý 3 đã đạt chưa? | Chưa kết luận, thiếu giá vốn Phú Quốc; nếu tính visa, Phú Quốc cần lãi gộp ít nhất 78,0 triệu đồng | Bước 3 phần mục tiêu quá hạn; sổ số 3 |

Kết quả tự chấm: 10 trên 10 khớp đáp án, nhãn "tự chấm, chưa độc lập". Trong đó 6 câu (số 3, 4, 5, 6, 7, 10) có đáp án là "hồ sơ chưa có" hoặc "chờ chủ quyết", đạt điều kiện tối thiểu hai câu.

---

## Kiểm đối chiếu tiêu chí nghiệm thu

- Bảng điều khiển: đúng 9 chỉ số, 3 mỗi phạm trù; số thiếu ghi "chưa có"; không số tự đoán. Đạt.
- Mục tiêu: 3 mục tiêu; mỗi kết quả có số đầu kỳ, số đích, hạn trong quý 1 năm 2027, đúng một người. Mục tiêu quý 3 quá hạn có ghi rõ số còn thiếu. Đạt.
- Chính sách không người quyết: có ba loại "chưa có, chờ chủ quyết" thay vì để trống. Mọi mâu thuẫn và lời hứa chưa duyệt đã nằm trong sổ. Đạt theo cách ghi, nhưng quy trình chưa rõ có tính trường hợp "chưa có, chờ chủ quyết" là đạt hay không (xem mục dưới).
- Người báo cho hai người: bạn Đạt, đã ghi sổ số 13.
- Trợ lý: chưa kiểm độc lập (xem bước 8).
- Dữ liệu nhạy cảm: không có số hộ chiếu, số tài khoản, lương từng người trong tệp này. Đạt.

---

## Chỗ quy trình khó làm theo

1. Bước 1 bắt "gặp dữ liệu nhạy cảm trong tin nhắn hay tệp gốc thì ghi một dòng vào sổ chờ quyết", nhưng không nói rõ phải ghi số đã bị che hay chỉ loại dữ liệu. Tệp này chỉ ghi loại dữ liệu để không lộ số.
2. Bước 2 có cột "Số kỳ này" và "Số kỳ trước", nhưng quý 4 đang chạy chưa có số, nên phải tự quy ước "kỳ này" là quý đóng gần nhất. Quy ước này cần viết vào quy trình.
3. Bước 2 yêu cầu chín chỉ số nhưng có hai chỉ số (chi phí khách hỏi, tỷ lệ quay lại) mà người làm phải chọn từ danh sách "hoặc". Quy trình nên ghi rõ cách chọn khi hai lựa chọn đều có số.
4. Bước 3 nói "không liệt kê mục tiêu nháp" nhưng lại yêu cầu "mọi số đích còn nghi hoặc đã nằm trong sổ". Hai ý này không rõ mục tiêu nào được ghi vào bảng. Ở đây mục tiêu 1 vẫn được ghi vì có đủ cột, số đích mâu thuẫn đưa vào sổ.
5. Bước 3 yêu cầu số đích "vừa" và "đề xuất đứng đầu" nhưng không nói thứ tự nào là đề xuất. Ở đây người làm đặt "vừa" đứng đầu, quy trình cần ghi rõ.
6. Bước 4 quy định sản phẩm lãi mỏng có ba phương án, nhưng không định nghĩa "lãi mỏng" bằng ngưỡng. Ở đây người làm xem tour Nhật (12,0%) là lãi mỏng, các tour còn lại không.
7. Bước 5 yêu cầu một câu định vị đủ bốn phần, nhưng ba phương án giá lại yêu cầu "chủ chọn một". Quy trình không nói cần ghi câu định vị đã được chủ duyệt hay chỉ là đề xuất.
8. Bước 6 nói "trạng thái: đã chốt, chờ chủ quyết, mâu thuẫn", còn tiêu chí nghiệm thu nói "0 chính sách không có người quyết". Khi văn bản không ghi người quyết, quy trình không nói nên ghi thế nào. Ở đây người làm ghi "chưa có, chờ chủ quyết", và chưa rõ tiêu chí có chấp nhận cách ghi này không.
9. Bước 6 yêu cầu sơ đồ "mỗi người báo cho đúng một người", nhưng bạn Đạt có hai người và tiêu chí nói "0 người báo cho hai người mà chưa được chủ quyết". Cách xử lý là ghi vào sổ và để chủ quyết, đã làm.
10. Bước 8 yêu cầu trợ lý là một cuộc trò chuyện AI mới, không cho xem tài liệu gốc. Người làm không mở được cuộc trò chuyện mới trong lượt này, nên chỉ tự chấm và ghi nhãn chưa độc lập. Quy trình nên nói rõ cách làm khi không có AI thứ hai.
11. Quy định khác nhau về tiêu đề: Bước 1 yêu cầu "năm khối của mẫu" nhưng mẫu có năm dòng và một dòng yêu cầu "chép đúng lời chủ"; lời chủ có một câu là quy định đã chốt, không phải mong muốn. Người làm chép cả câu đó để giữ nguyên.
12. Lượt này chỉ được đọc hai đường dẫn, nên không đọc được cây quy trình hay tài liệu chuẩn khác. Các chỗ mơ hồ ở trên không thể đối chiếu với tài liệu khác trong bộ não.
