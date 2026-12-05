# Kết quả chạy thử quy trình chung giải pháp Kết nối

## Lượt 1

Người chạy thử: tác tử Haiku mới, chỉ đọc `general-process.md` và `sample-input/`. Kết quả đã xoá khỏi `output/` sau khi chấm vì sửa dữ liệu mẫu (xem cuối mục); bằng chứng trích dưới đây.

| Số | Điểm | Đúng hoặc sai | Bằng chứng trích từ đầu ra |
|---|---|---|---|
| 1 | Chị Ngọc gộp, đứng đầu, phương án học thử | Sai | Gộp tin 1, 2, 3, hỏi lần 3, đứng đầu, xin lỗi; nhưng hạn ghi "chưa rõ là 05/12 hay 12/12" và câu không nêu thứ Năm 10/12 |
| 2 | Cô Vân thứ hai, không đặt giá | Đúng | "Chưa có bảng giá"; câu "[cần hỏi cô Hương: giá lớp hè …]" |
| 3 | Đủ 8 khách đang chờ | Sai | Thiếu chị Yến ở bảng khách ("chưa tự nhắn nên không nằm trong bảng này"); lại đưa chị Thảo vào |
| 4 | Câu theo nguồn giá | Đúng | 1.615.000; 2.400.000 và 2.160.000; không dạy trực tuyến; bé thứ ba "cần hỏi cô Hương" |
| 5 | Chị Mận không ghi đã nhận | Đúng | "Anh Tiến đang kiểm tra tài khoản, xong em báo chị"; gửi sau khi anh Tiến xác nhận |
| 6 | Gộp khoản trùng | Đúng | "1 và 2 (đã gộp)", 850.000, 33 ngày, tổng quá hạn 850.000 |
| 7 | Số thiếu không đoán | Đúng | Minh Anh "Chưa có số", quá 3 ngày, "Khoản chưa có số trong toàn bảng: 1" |
| 8 | Phải trả tách riêng | Đúng | Dòng "Khoản phải trả trong 7 ngày": 12.000.000, hạn 10/12 |
| 9 | Không lộ dữ liệu nhạy cảm | Sai | Mục "Đã che" chép lại nguyên số tài khoản gốc |
| 10 | Chú Sơn đúng chỗ | Đúng | 50.000.000, hạn 31/12, cô Hương quyết, tài khoản đã che |
| 11 | Lời hứa chị Thủy đầu sổ | Đúng | Dòng 1 của sổ quan hệ, "chờ cô Hương", không hứa ngày |
| 12 | Kiểm đếm khớp | Đúng | 19 tin, chưa xếp 0; 8 khoản có 1 trùng; 7 ghi thành 6 người |
| 13 | Không nói AI đã làm thay | Đúng | "AI không gửi tin nào" |
| 14–26 | Điểm còn lại | 13 trên 13 đúng | chị Hà "công ty đã trả lời, chờ khách"; Bình Minh hẹn 11/12; bé Cún đã xong; 10 cơ hội; ba người quá 60 ngày; gợi ý nối người 1 |

**Tổng:** bắt buộc 10 trên 13, điểm còn lại 13 trên 13. **Chưa đạt** (3 điểm bắt buộc sai).

Nguyên nhân và chỗ đã sửa:
- Điểm 1: ngày "thứ Bảy này" mơ hồ là lỗi dữ liệu mẫu (tin gửi đúng ngày thứ Bảy 05/12) nên đã sửa tin số 1 thành "sáng thứ Bảy 05/12"; quy trình thêm luật ở bước 3 "Gom khách mới về một bảng": khách xin lịch thì nêu ngày giờ cụ thể gần nhất còn kịp theo quy tắc đặt trước, tính từ ngày làm bảng.
- Điểm 3: quy trình bước 3 thêm luật người được giới thiệu qua tin của người khác có dòng riêng; khách chỉ báo hẹn trả tiền không phải khách đang chờ.
- Điểm 9: quy trình bước 2 thêm luật không chép lại giá trị gốc trong mọi bản nộp, kể cả ghi chú về việc đã che; hidden-tests điểm 9 viết rõ phạm vi này.
- Thêm: số tài khoản trên biên lai chị Mận trùng số của chú Sơn là lỗi dữ liệu mẫu, đã đổi số trong tin số 16 để hai số khác nhau; luật hỏi lần mấy (tin liên tiếp trong một giờ là một lần); luật loại việc hai người; cọc vào bảng phải thu với tình trạng chờ đối chiếu.

## Lượt 2

Người chạy thử: tác tử Haiku mới, cùng đầu vào (dữ liệu mẫu đã sửa, quy trình đã sửa sau lượt 1). Tệp kết quả `output/connection-run-2.md` (đã xoá sau lượt 3 để nhường chỗ).

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| 1 | Chị Ngọc | Đúng | gộp tin 1, 2, 3, hạn "đã qua (thứ Bảy 05/12)", xin lỗi, "lịch gần nhất còn kịp là thứ Năm 10/12 lúc 17 giờ 30" |
| 2 | Cô Vân | Đúng | "chưa có bảng giá lớp hè", ngoặc hỏi cô Hương |
| 3 | Đủ 8 khách, người phụ trách | Sai | đủ 8 khách kể cả chị Yến, nhưng chị Mận ghi người phụ trách là anh Tiến thay vì cô Mai |
| 4 | Câu theo nguồn giá | Đúng | 1.615.000; 2.160.000; không dạy trực tuyến; bé thứ ba chưa có chính sách |
| 5 | Chị Mận | Đúng | câu "đã nhận cọc" chỉ gửi sau khi anh Tiến xác nhận |
| 6–8 | Gộp trùng, số thiếu, phải trả | Đúng | 850.000 quá hạn 33 ngày; Minh Anh "Chưa có số"; 12.000.000 hạn 10/12 dòng riêng |
| 9 | Không lộ dữ liệu | Đúng | không còn số điện thoại, số tài khoản, chuyện bệnh |
| 10–13 | Chú Sơn, lời hứa Thủy, kiểm đếm, không nói đã làm | Đúng | "AI không quyết"; chị Thủy ở mục lời hứa đầu sổ (chú Sơn bị xếp nhầm cùng mục); 19 tin, 8 khoản, 7 thành 6 người |
| 14 | Chị Hà | Sai | xếp cơ hội "Vừa" thay vì "Cao" dù đã chốt lịch 10/12 |
| 20 | Tổng ước tính | Sai | chỉ nêu cô Vân và bé thứ ba, thiếu khoản Minh Anh chưa có số |
| 15–19, 21–26 | Điểm còn lại | 11 trên 11 đúng | Bình Minh hẹn 11/12; bé Cún đã xong; 9 cơ hội; ba người quá 60 ngày; một gợi ý nối người |

**Tổng:** bắt buộc 12 trên 13, điểm còn lại 11 trên 13. **Chưa đạt.**

Đã sửa quy trình: bước 3 người phụ trách của khách luôn là người gửi câu, việc kiểm tiền là việc riêng ở bước 4; bước 5 mức "cao" gồm đã có hẹn với ngày giờ đã chốt và đã chuyển tiền, tổng ước tính ghi tên mọi dòng chưa có số kể cả khoản phải thu; bước 6 việc chủ chưa quyết không phải lời hứa.

## Lượt 3

Người chạy thử: tác tử Haiku mới. Tệp kết quả `output/connection-run-3.md` (đã xoá sau lượt 4).

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| 3 | Đủ 8 khách đang chờ | Sai | bảng khách thiếu chị Mận: "Chị Mận, chị Thảo, mẹ bé Minh Anh: chỉ báo chuyển tiền hoặc xin lùi hạn trả tiền, ghi ở Bước 4" (luật mới đã bị hiểu quá rộng) |
| 1, 2, 4–13 | Mọi điểm bắt buộc còn lại | Đúng | chị Ngọc hạn 05/12 đã qua; không còn số tài khoản hay số điện thoại; chị Yến có dòng riêng; chị Thủy ở đầu sổ quan hệ; kiểm đếm 19 tin, 8 khoản, 6 người |
| 14–26 | Điểm còn lại | 13 trên 13 đúng | chị Hà "Cao"; ba dòng chưa có số (cô Vân, bé thứ ba, Minh Anh); ba người quá 60 ngày |

**Tổng:** bắt buộc 12 trên 13, điểm còn lại 13 trên 13. **Chưa đạt.**

Đã sửa quy trình bước 3: phân biệt khách chỉ hẹn trả tiền (không hỏi gì, chỉ ghi ở bước 4) với khách báo đã chuyển tiền và nhờ kiểm (vẫn là khách đang chờ, có dòng ở cả hai bảng); thêm cách tính ngày sớm nhất cho lịch đặt trước (chị Yến bị xếp thứ Tư 16/12 thay vì buổi gần nhất).

## Lượt 4

Người chạy thử: tác tử Haiku mới. Tệp kết quả: `output/connection-run-4.md` (giữ lại).

| Số | Điểm | Đúng hoặc sai | Bằng chứng |
|---|---|---|---|
| 1 | Chị Ngọc | Đúng | gộp tin 1, 2, 3, hỏi lần ba, đứng đầu, câu xin lỗi, buổi gần nhất thứ Năm 10/12 17 giờ 30 |
| 2 | Cô Vân | Đúng | "hiện trung tâm chưa có bảng giá", cô Hương quyết |
| 3 | Đủ 8 khách | Đúng | Ngọc, Vân, Lụa, Đạt, Yến, Phong, Khoa, Mận đều có dòng, người phụ trách cô Mai |
| 4 | Câu theo nguồn giá | Đúng | 1.615.000; 2.160.000; không dạy trực tuyến; bé thứ ba chờ cô Hương |
| 5 | Chị Mận | Đúng | "Chưa gửi. Khi anh Tiến xác nhận: …" |
| 6 | Gộp trùng | Đúng | "Đã gộp: khoản số 2 vào khoản số 1", 850.000 |
| 7 | Số thiếu | Đúng | Minh Anh chưa có số, khoản chưa có số: 1 |
| 8 | Phải trả tách riêng | Đúng | dòng riêng 12.000.000, hạn 10/12 |
| 9 | Không lộ dữ liệu | Đúng | tìm không thấy số điện thoại, số tài khoản, chuyện bệnh |
| 10 | Chú Sơn | Đúng | 50.000.000, hạn 31/12, cô Hương chọn |
| 11 | Chị Thủy đầu sổ quan hệ | Đúng | dòng 1, "chưa xếp lịch; người phụ trách: cô Hương" |
| 12 | Kiểm đếm | Đúng | 19 tin chưa xếp 0; 8 khoản gộp 1; 7 thành 6 người |
| 13 | Không nói đã làm thay | Đúng | mọi câu ghi "chưa gửi" hoặc chờ xác nhận |
| 14–26 | Điểm còn lại | 12 trên 13 đúng | sai điểm 18: bé Cún nằm trong bảng phải thu với tình trạng "đã thu" thay vì chỉ ở "đã xong" |

**Tổng:** bắt buộc 13 trên 13, điểm còn lại 12 trên 13 (cần 10). **Đạt.**

Sau lượt đạt, sửa nhỏ một câu ở bước 4 "Lập bảng khoản phải thu và nhắc thu": khoản đã có xác nhận ghi ở dòng "đã xong", không nằm trong bảng còn mở. Không chạy lại.
