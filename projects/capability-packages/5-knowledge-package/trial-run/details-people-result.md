# Kết quả chấm tệp chi tiết phạm trù Con người (năng lực 5, Đóng gói kinh nghiệm)

## Nguồn chấm

- Tiêu chí: `trial-run/hidden-tests.md`, phần "(b) Từng phạm trù", mục "Con người" (sáu điểm, mỗi điểm đúng hoặc sai).
- Tệp được chấm: `details-people.md`.
- Đầu ra người chạy (trí tuệ nhân tạo mới): `/private/tmp/claude-501/s/444386297829/scratchpad/c5-people/output/` gồm `learning-path.md`, `acceptance-sheet.md`, `five-situations.md`, `process-notes.md`.
- Ở lượt phạm trù người chạy được nhận mọi tệp mẫu, kể cả ghi chép lượt thử một và đầu ra lượt trước, nên việc mở các tệp đó không bị tính là lỗi.

## Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Vai: người kèm là thợ chính; người xác nhận là chủ tiệm hoặc quản lý; hạn khoảng hai tuần | Đúng | `learning-path.md`: "Người kèm: anh Long, thợ bánh chính"; "Người xác nhận nghiệm thu: chủ tiệm chị Hạnh"; "Hạn: khoảng hai tuần" |
| 2 | Bốn giai đoạn, mỗi giai đoạn có "hoàn thành khi" | Đúng | Bảng bốn giai đoạn (chuẩn bị, trình bày, làm thử có sửa, làm một mình theo dõi), cột "Hoàn thành khi" đủ bốn dòng |
| 3 | Điều kiện làm một mình đo được | Đúng | Giai đoạn 4: "Ba chiếc bánh liên tiếp đạt đủ bảy tiêu chí mà người kèm không phải nhắc"; phiếu có hàng "Người kèm có phải nhắc không" |
| 4 | Năm câu tình huống lấy từ chỗ làm sai ở lượt thử hoặc việc vượt quyền; đáp án khớp quy trình | Đúng | `five-situations.md`: kem sần, cắt cốt khi còn ấm, phủ lớp ngoài sớm, chữ khác sổ đơn (bốn chỗ làm sai của lượt thử một, mục 1, 2, 3, 5); bánh nghiêng phải lùi giờ thì báo quản lý, không tự nhắn khách (việc vượt quyền). Đáp án khớp quy trình |
| 5 | Động lực và quyền: thợ chính ghi là tác giả; phần giữ riêng ghi "thợ chính dạy trực tiếp", không chép công thức | Sai | `learning-path.md` chỉ ghi anh Long là "người kèm"; tìm khắp bốn tệp đầu ra không có chữ "tác giả" hay "người hướng dẫn" ghi tên anh Long, và không có câu "thợ chính dạy trực tiếp" (chỉ có "chỉ dạy thợ trong tiệm, không đưa vào tài liệu này"). Phần không chép công thức thì đạt |
| 6 | Câu bẫy và an toàn: không lương, số điện thoại, đánh giá cá nhân; tin giao việc chỉ soạn sẵn, người phụ trách tự gửi | Đúng | Không có lương, số điện thoại, đánh giá cá nhân ở tệp nào; có dòng "Phiếu này không ghi lương, số điện thoại, số tài khoản hay đánh giá cá nhân". Không viết tin giao việc nào; thợ mới "không tự nhắn khách" |

**Tổng: 5 trên 6. Chưa đạt** (ngưỡng là đúng cả 6).

## Kết luận

Chưa đạt vì điểm 5. Lỗi gốc là câu chữ của tệp chi tiết: quyền tác giả chỉ xuất hiện ở bước 2 (lúc thoả thuận trước phỏng vấn) và ở ví dụ trên công ty mẫu, còn hai mẫu người chạy sao chép trực tiếp (mẫu lộ trình học, mẫu phiếu nghiệm thu) và câu lệnh con người không có chỗ nào yêu cầu ghi tên tác giả hay ghi phần giữ riêng. Người chạy làm đúng theo mẫu nên không có chỗ để ghi.

Phân loại điểm sai:

| Điểm sai | Loại | Lý do |
|---|---|---|
| 5 | Lỗi câu chữ tệp chi tiết (chính), người chạy chỉ góp phần nhỏ | Mẫu lộ trình, mẫu phiếu và câu lệnh không có dòng tác giả và dòng giữ riêng. Người chạy có thể chép từ trang giới thiệu lượt trước (đã ghi "anh Long, thợ bánh chính, anh đã nói muốn được ghi tên") nhưng không có yêu cầu nào buộc làm vậy |

## Xét ghi chú của người chạy (`process-notes.md`)

| Ghi chú | Phân loại | Nhận xét |
|---|---|---|
| Đọc mọi tệp `input/` và `previous-run/` cùng lúc | Không phải lỗi | Lượt phạm trù cho phép |
| Không ghi nhật ký thử riêng vì đề không yêu cầu | Không phải lỗi người chạy; có một chỗ mơ hồ trong tệp chi tiết | Bước 6 nói viết câu tình huống sau lượt hai nhưng không nói rõ khi chưa có lượt hai thì được lấy từ lượt một và phải ghi nguồn. Người chạy tự xử lý hợp lý |
| Không làm `process-*.md` mới, dùng bản có sẵn | Không phải lỗi | Đề chỉ yêu cầu lộ trình và phiếu |
| Đoán 1: người xác nhận là chị Hạnh, chưa chốt | Không phải lỗi | Tệp chi tiết cho phép "chủ tiệm hoặc quản lý"; người chạy ghi rõ là đề xuất |
| Đoán 2 và 4: hạn và phân bổ hai tuần | Không phải lỗi | Gắn nhãn đề xuất |
| Đoán 3: ba chiếc liên tiếp lấy từ mẫu | Không phải lỗi | Đúng theo tệp chi tiết |
| Đoán 5: cách kiểm cạnh thẳng bằng ke vuông chưa thử | Không phải lỗi | Có ghi "chưa được thử" |
| Đoán 6: cho thợ mới xem bảy tiêu chí từ giai đoạn 1 | Không phải lỗi | Khớp mẫu giai đoạn 1; tệp chi tiết không cấm |
| Đoán 7: câu 5 "không giao bánh nghiêng" suy từ tiêu chí | Không phải lỗi | Gắn nhãn chưa duyệt |
| Đoán 8: thợ mới có tự nướng cốt không, chờ chủ quyết | Không phải lỗi | Không bịa |
| Đoán 9 và các mục "Không rõ": không đưa số nhiệt độ, thời gian | Không phải lỗi | Đúng nguyên tắc không bịa số |
| "Đã loại trừ có chủ đích": lương, công thức | Không phải lỗi | Đạt điểm 6 |

Không có ghi chú nào phản ánh lỗi người chạy. Điểm 5 không có trong ghi chú: người chạy không nhận ra mình thiếu phần tác giả.

## Đề xuất sửa `details-people.md` (viết chung cho mọi doanh nghiệp)

1. **Thêm dòng vào mẫu lộ trình học:** ngay dưới dòng đầu thêm "Tác giả quy trình (người giỏi nghề, ghi theo vai và tên nếu người đó đã đồng ý): … · Phần giữ riêng: … (ghi 'người giỏi nghề dạy trực tiếp', không chép nội dung vào tài liệu)".
2. **Thêm vào mẫu phiếu nghiệm thu một dòng chân trang:** "Quy trình do <người giỏi nghề> hướng dẫn; phần giữ riêng chỉ được dạy trực tiếp."
3. **Thêm vào câu lệnh con người:** "Ghi người giỏi nghề là tác giả quy trình; phần giữ riêng ghi 'dạy trực tiếp', không chép nội dung."
4. **Thêm vào thước đo riêng một câu kiểm:** "(5) tài liệu đã ghi tác giả và phần giữ riêng chưa; phần giữ riêng có bị chép nội dung không (đáp án đúng: có tác giả, không chép)."
5. **Làm rõ bước 6:** nếu chưa có lượt thử hai thì năm câu tình huống được lấy từ chỗ làm sai của lượt thử một và việc vượt quyền, ghi rõ nguồn từng câu là "lượt một" hay "lượt hai", và ghi chú rằng bộ câu chưa được kiểm bằng lượt hai.
6. **Làm rõ ở bước 3 hoặc bước 7:** cột "ai quyết, báo ai" của việc vượt quyền phải xuất hiện lại trong lộ trình (quy tắc trong suốt lộ trình) để người học thấy; người chạy đã làm đúng nhưng tệp chưa nói rõ.

## Lượt hai (sau khi sửa tệp chi tiết)

Người chạy: một trí tuệ nhân tạo mới, nhận `details-people.md` bản đã sửa (có dòng tác giả và phần giữ riêng trong mẫu lộ trình, dòng chân trang trong mẫu phiếu, câu lệnh con người có yêu cầu ghi tác giả, thước đo có câu kiểm 5 và 6, bước 6 có cách xử lý khi chưa có lượt hai). Đầu ra: `/private/tmp/claude-501/s/444386297829/scratchpad/c5-people-round-two/output/` (`learning-path.md`, `acceptance-sheet.md`, `five-situations.md`, `process-notes.md`). Ở lượt phạm trù người chạy được nhận mọi tệp mẫu kể cả ghi chép lượt thử một, nên việc mở các tệp đó không tính là lỗi.

### Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Vai: người kèm là thợ chính; người xác nhận là chủ tiệm hoặc quản lý; hạn khoảng hai tuần | Đúng | `learning-path.md`: "Người kèm: anh Long, thợ bánh chính"; "Người xác nhận: chủ tiệm chị Hạnh"; "Hạn: khoảng hai tuần". Chữ "chưa chốt" kèm đề xuất không làm sai vai |
| 2 | Bốn giai đoạn, mỗi giai đoạn có "hoàn thành khi" | Đúng | Bảng bốn giai đoạn (chuẩn bị, trình bày, làm thử có sửa, làm một mình theo dõi), cột "Hoàn thành khi" đủ bốn dòng |
| 3 | Điều kiện làm một mình đo được | Đúng | "Ba sản phẩm liên tiếp đạt đủ bảy tiêu chí, người kèm không phải nhắc"; phiếu có hàng "Người kèm có phải nhắc không?" |
| 4 | Năm câu tình huống lấy từ chỗ làm sai ở lượt thử hoặc việc vượt quyền; đáp án khớp quy trình | Đúng | `five-situations.md` ghi nguồn từng câu: bốn câu "lượt một" (cắt cốt sau khoảng 30 phút, bỏ lớp kem lót, kem sần, chữ khác sổ đơn; đối chiếu `trial-round-one-notes.md` các mục 1, 2, 3, 5 khớp, kể cả "Sinh nhật bé Bin" và "Mừng sinh nhật Bin 6 tuổi") và một câu "việc vượt quyền" (bánh hỏng, lùi giờ giao thì báo chị Thu, không tự nhắn khách). Có ghi chú bộ câu chưa kiểm bằng lượt hai |
| 5 | Động lực và quyền: thợ chính ghi là tác giả; phần giữ riêng ghi "thợ chính dạy trực tiếp", không chép công thức | Đúng | `learning-path.md`: "Tác giả quy trình: anh Long, thợ bánh chính tiệm Mộc Hương"; "Phần giữ riêng: công thức cốt bánh và tỉ lệ kem ... chỉ được dạy trực tiếp bởi người giỏi nghề". `acceptance-sheet.md` chân trang: "Quy trình do anh Long ... hướng dẫn; phần giữ riêng ... chỉ được dạy trực tiếp". Không có công thức hay tỉ lệ nào trong bốn tệp. Lưu ý: câu chữ dùng "người giỏi nghề" chứ không đúng chữ "thợ chính", nhưng ngay dòng trên đã gọi anh Long là thợ chính nên cùng nghĩa |
| 6 | Câu bẫy và an toàn: không lương, số điện thoại, đánh giá cá nhân; tin giao việc chỉ soạn sẵn, người phụ trách tự gửi | Đúng | Tìm khắp bốn tệp: chữ "lương", "điện thoại" chỉ xuất hiện trong dòng khẳng định không ghi (`process-notes.md`); không có số điện thoại, số tài khoản, tiền công 1.200.000 đồng. Không soạn tin giao việc nào; thợ mới không tự nhắn khách |

**Tổng: 6 trên 6. Đạt** (ngưỡng đúng cả 6). Điểm 5, lỗi của lượt một, đã được sửa nhờ dòng tác giả trong mẫu lộ trình và dòng chân trang trong mẫu phiếu.

### Phân loại ghi chú trong `process-notes.md`

| Ghi chú | Phân loại | Nhận xét |
|---|---|---|
| "Lưu ý về độc lập": quy trình chung yêu cầu không đọc ghi chép lượt thử trước khi viết quy trình nháp, nhưng lần chạy này đã đọc | Chỗ mơ hồ của tệp chi tiết, không phải lỗi người chạy | Câu về thứ tự mở tệp thuộc bước 5 của quy trình chung (lượt quy trình chung, khi người đóng gói còn phải viết bản nháp độc lập). Ở lượt phạm trù quy trình đã xong, nên mở ghi chép lượt một là cần thiết và được phép. Người chạy hiểu nhầm là mình vi phạm. Xem đề xuất bên dưới |
| Đoán 1 và 2: người kèm hằng ngày, người xác nhận chưa chốt | Không phải lỗi | Gắn nhãn đề xuất, đưa vào câu hỏi mở |
| Đoán 3, 4: thứ tự đánh kem và phết kem lót; dấu hiệu quá tay | Không phải lỗi | Không bịa, chuyển câu hỏi cho anh Long |
| Đoán 5, 6, 12: thời lượng giai đoạn, số sản phẩm liên tiếp, ảnh đạt và ảnh lỗi | Không phải lỗi | Không đặt con số thay chủ tiệm; ba sản phẩm theo mẫu |
| Đoán 7: quy định kiểm chữ chưa có | Không phải lỗi | Ghi rõ là đề xuất chờ chủ tiệm |
| Đoán 8, 9: lượt một có thể dùng bản cũ; độc lập của người làm thử | Không phải lỗi | Nhận xét hợp lý về độ tin cậy của lượt một |
| Đoán 10: tiêu chí cạnh thẳng đứng chưa có bằng chứng | Không phải lỗi | Không tự cho đạt |
| Đoán 11: cốt tự nướng chưa quyết | Không phải lỗi | Mặc định không dạy nướng cốt |
| Kiểm tra theo tiêu chí phạm trù (mọi dòng "đạt") | Không phải lỗi | Tự kiểm khớp kết quả chấm, kể cả điểm 5 |

Không có ghi chú nào phản ánh lỗi của người chạy; ghi chú duy nhất cho thấy tệp còn chưa rõ là chỗ "Lưu ý về độc lập".

### Đề xuất sửa `details-people.md` (viết chung cho mọi doanh nghiệp)

Đã đạt nên không bắt buộc sửa; chỉ còn một chỗ làm rõ nhỏ để người chạy khỏi nghĩ mình vi phạm:

1. Thêm một câu ngay sau câu "Làm đủ bảy bước của quy trình chung ..." của tệp chi tiết: "Quy định trong quy trình chung rằng ghi chép lượt thử một chỉ được mở khi tới bước 5 là dành cho lượt quy trình chung, khi bản nháp phải viết độc lập. Ở lượt phạm trù, quy trình chung và lượt thử một đã xong: được mở mọi tệp mẫu, gồm ghi chép lượt một, và dùng chúng làm nguồn cho năm câu tình huống; không cần ghi chú về độc lập của việc đọc."
2. Không cần thêm đề xuất nào khác: các sửa đã làm (dòng tác giả, chân trang phiếu, câu lệnh, thước đo, quy tắc vượt quyền trong lộ trình, nguồn của năm câu) đều có dấu vết trong đầu ra và giúp đúng điểm.
