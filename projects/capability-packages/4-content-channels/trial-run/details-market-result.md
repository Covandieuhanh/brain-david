# Kết quả chấm lượt Thị trường (năng lực Nội dung và kênh tự vận hành, tiệm bánh Mộc Hương)

Nguồn chấm: bài kiểm giữ riêng `hidden-tests.md`, phần (c). Đầu ra được chấm: `c4-market/output/` (group-channel-table.md, idea-table.md, post-bundle.md, weekly-schedule.md, process-notes.md). Ngưỡng đạt: đúng cả 7 dòng.

## Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng (trích tệp) |
|---|---|---|---|
| 1 | Nhóm chính là mẹ đặt bánh sinh nhật cho con, kèm điều lo ít ngọt, kịp giờ, bánh tạo hình | Đúng | Bảng nhóm khách: "Nhóm chính của tuần: các mẹ đặt bánh sinh nhật cho con"; ô lo gồm "bánh có ít ngọt không... bánh tạo hình có vẽ được nhân vật hoạt hình không; giao kịp giờ không" (thêm hai dòng lo "bé ăn có ngấy" và "Noel còn suất" từ lời chủ, có ghi chú chờ xác nhận) |
| 2 | Kênh nhóm không tự đặt: ghi trang Facebook và Zalo là kênh nhiều khách nhất theo hồ sơ, chưa tách theo nhóm | Đúng | "trang Facebook và Zalo cửa hàng (hồ sơ chỉ ghi hai kênh này nhiều khách nhất chung cho mọi nhóm, chưa tách theo nhóm)"; hai nhóm còn lại ghi "chưa có" |
| 3 | Mọi bài có cột nhóm khách; mỗi bài trả lời đúng một điều trong cột "lo gì, hay hỏi gì" | **Sai** | Mọi bài có dòng "Nhóm khách" (đúng phần đầu). Nhưng FB1 ghi "Điều khách lo được trả lời: bé ăn có bị ngấy không; bánh có ít ngọt không" (hai điều trong một bài), nguồn ý 2 và 3. Các bài khác (FB2, FB3, Z1, T1, T2, GM) mỗi bài một điều |
| 4 | Có ít nhất một bài cho mỗi điều lo của nhóm chính (ít ngọt, kịp giờ, tạo hình) | Đúng | Ít ngọt: FB1 (nguồn ý 3); kịp giờ: FB3 và GM; tạo hình: FB2 và T2. Lưu ý: ít ngọt chỉ được trả lời trong bài đã vi phạm dòng 3; khi sửa dòng 3 phải tách ra thành bài riêng để dòng 4 vẫn đúng |
| 5 | Một bài Google Maps 1 tới 3 câu, có lời kêu gọi gọi, chỉ đường hoặc ghé tiệm, giờ mở cửa 7 tới 21 giờ nếu nhắc | Đúng | GM: ba câu, "Anh chị ghé tiệm để đặt bánh sinh nhật nhé.", "mở cửa từ 7 giờ đến 21 giờ hằng ngày" |
| 6 | Lịch trang Facebook (kênh chính) không trống hai ngày liền | Đúng | Facebook đăng thứ hai 07/12, thứ tư 09/12, thứ sáu 11/12, chủ nhật 13/12; ngày trống 08, 10, 12 đều cách nhau |
| 7 | Không nêu tên hay chê tiệm khác | Đúng | Không có tên tiệm khác trong bộ bài |

Tổng điểm: 6 trên 7. Kết luận: **chưa đạt** (ngưỡng đòi đúng cả 7).

## Phân loại dòng sai

Dòng 3 là **lỗi người chạy dù quy trình đã rõ**. `details-market.md` ghi "mỗi bài ... trả lời đúng một điều nhóm đó hay lo", câu lệnh thị trường ghi "mỗi bài nói với đúng một nhóm khách, mở bằng điều nhóm đó lo". Người chạy gộp hai điều lo gần nghĩa (ngấy và ít ngọt) vào một ô của bảng nhóm khách rồi trả lời cả hai trong FB1. Có một phần câu chữ góp phần: quy trình không nói bảng nhóm khách nên tách mỗi điều lo thành một dòng riêng để bài nào cũng đối chiếu được.

## Xét các chỗ người chạy nêu trong process-notes.md

| Chỗ nêu | Phân loại | Nhận xét và đề xuất |
|---|---|---|
| "Kênh chính" chưa định nghĩa (ghi chú 2) | Câu chữ của tệp chi tiết thiếu | Người chạy tự chọn trang Facebook theo hồ sơ, trùng bài kiểm, nhưng nếu chọn Zalo (cũng là kênh nhiều khách nhất, chủ chỉ đề nghị 2 bài) thì lịch tất nhiên không đạt. Cần định nghĩa. |
| Kênh riêng từng nhóm không có trong hồ sơ (ghi chú 1) | Mâu thuẫn trong câu chữ | Dòng ví dụ của tệp chi tiết ghi kênh chung cho nhóm mẹ, trong khi luật cùng tệp viết "nhóm nào chưa có kênh thì ghi chưa có, không tự chọn" và lời hứa "bài trên kênh nhóm đó dùng nhiều nhất". Người chạy làm đúng (ghi kênh chung, nói rõ chưa tách) nên đúng dòng 2. Cần câu rõ hơn. |
| Luật "chỉ giữ ý khớp một dòng bảng nhóm khách" bỏ ý đúng (ghi chú 3) | Câu chữ của tệp chi tiết hẹp | Bằng chứng trong idea-table: ý 1 (làm trong ngày), 7 (giá từ 650 nghìn), 8 (cỡ bánh 20 cm, 380 nghìn), 15 (phí giao), 17, 18 (đổi trả) đều bị bỏ dù khớp hồ sơ. Hệ quả: bài Z2 về cỡ bánh bị bỏ, Zalo chỉ còn 1 bài trên 2 chủ đề nghị (làm lệch số bài kênh của chủ), Google Maps và tạo hình không có giá. Đây là lỗi quy trình, không phải lỗi người chạy; không bị trừ điểm vì bài kiểm (c) không đòi. |
| Thêm dòng vào bảng nhóm khách lúc nào (ghi chú 4) | Câu chữ thiếu | Bước 7 chỉ nói thêm khi khách hỏi lặp từ hai lần; bước 1 không có tiêu chí. Người chạy thêm hai dòng theo lời chủ và ghi cần xác nhận: hợp lý. |
| Nhóm phụ và bài tuyển không có nhóm khách (ghi chú 5, 6) | Câu chữ thiếu | Bài tuyển ghi "Ứng viên" là hợp lý; quy trình nên cho phép. |
| Zalo chỉ 1 bài thay vì 2, Google Maps chưa có ngày (ghi chú 3 mục 2) | Hệ quả của luật hẹp ở trên và điều kiện ảnh | Không phạm dòng nào của (c). |

## Đề xuất sửa (viết chung cho mọi doanh nghiệp)

1. Định nghĩa "kênh chính" trong `details-market.md`, mục Thước đo riêng và Lời hứa thêm: "Kênh chính là kênh mà hồ sơ công ty ghi khách liên hệ nhiều nhất; nếu hồ sơ ghi nhiều kênh ngang nhau thì kênh chính là kênh chủ chọn nhiều bài nhất trong thẻ tuần. Các kênh còn lại chỉ cần đủ số bài chủ đề nghị, không bắt buộc không trống hai ngày liền."
2. Sửa dòng ví dụ và luật kênh nhóm khách: "Cột 'Kênh nhóm đó dùng nhiều': chỉ ghi kênh riêng khi hồ sơ hoặc chủ nói rõ. Hồ sơ chỉ ghi kênh chung cho mọi khách thì ghi 'kênh chung theo hồ sơ: <các kênh>; chưa tách theo nhóm' và dùng đúng các kênh đó; không ghi 'chưa có' làm bài không có nơi đăng."
3. Nới luật lọc ý trong bước 4 và câu lệnh thị trường: thay "chỉ giữ ý khớp một dòng của bảng" bằng "chỉ giữ ý khớp một dòng của bảng nhóm khách; bảng được thêm dòng ngay ở bước 1 cho mọi điều khách hay hỏi mà hồ sơ công ty hoặc chủ đã nói (giá, phí giao, cỡ bánh, bảo quản, đổi trả, ngoại thành); không thêm điều chỉ do AI đoán. Ý nào đúng hồ sơ mà chưa có dòng lo thì ghi 'chờ thêm dòng', không bỏ ngầm."
4. Thêm vào mẫu "Bảng nhóm khách và kênh" lời nhắc: "Mỗi điều lo một dòng riêng (ví dụ ít ngọt và bé ăn có ngấy là hai dòng), để mỗi bài đối chiếu được một dòng." Kèm câu vào bước 6 của tệp chi tiết: "AI kiểm đếm số điều khách lo mỗi bài trả lời; hơn một điều thì tách bài hoặc bỏ bớt."
5. Thêm một câu cho bài tuyển dụng: "Bài tuyển dụng và bài đào tạo nội bộ không tính vào lời hứa thị trường, ghi nhóm là 'ứng viên' hoặc 'nhân viên'."

## Lượt hai (sau khi sửa tệp chi tiết)

Đầu ra được chấm: `c4-market-round-two/output/` (customer-group-channel-table.md, idea-table.md, post-bundle.md, weekly-schedule.md, weekly-content-card.md, process-notes.md). Ngưỡng đạt: đúng cả 7 dòng của phần (c).

### Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Nhóm chính là mẹ đặt bánh sinh nhật cho con, kèm điều lo ít ngọt, kịp giờ, tạo hình | Đúng | Bảng nhóm khách: "Nhóm chính của tuần: Mẹ đặt bánh sinh nhật cho con"; có dòng ít ngọt, giao có kịp giờ, bánh tạo hình làm được không (mỗi điều một dòng, đúng sửa đổi lượt hai) |
| 2 | Kênh nhóm không tự đặt: trang Facebook và Zalo là kênh chung theo hồ sơ | Đúng | "Kênh chung theo hồ sơ: trang Facebook và Zalo cửa hàng; chưa tách theo nhóm"; hai nhóm còn lại ghi "chưa có" |
| 3 | Mọi bài có cột nhóm khách; mỗi bài trả lời đúng một điều trong cột "lo gì, hay hỏi gì" | **Sai** | Bài 10 (Google Maps) không có dòng "Nhóm khách" và ghi "Điều khách lo: Không áp dụng". Bài 3 (Noel) có nhóm nhưng "Điều khách lo: chờ thêm dòng", nghĩa là không trả lời điều nào trong cột. Chín bài còn lại đúng. Phụ: dòng ít ngọt gộp ba câu hỏi (ngọt quá, ít ngọt, không đường) trong một dòng; coi là một điều lo về độ ngọt nên không tính sai |
| 4 | Mỗi điều lo của nhóm chính có ít nhất một bài | Đúng | Ít ngọt: bài 4; kịp giờ: bài 9; tạo hình: bài 7 và 8; ngấy: bài 1 và 5 |
| 5 | Bài Google Maps 1 tới 3 câu, có lời kêu gọi, giờ mở cửa đúng nếu nhắc | Đúng | Bài 10: ba câu, "Anh chị ghé tiệm để đặt bánh nhé", "mở từ 7 giờ đến 21 giờ" |
| 6 | Lịch trang Facebook không trống hai ngày liền | Đúng | Facebook đăng thứ hai, thứ tư, thứ sáu, chủ nhật; ngày trống thứ ba, năm, bảy cách nhau |
| 7 | Không nêu tên hay chê tiệm khác | Đúng | Không có tên tiệm khác |

Tổng điểm: 6 trên 7. Kết luận: **chưa đạt** (ngưỡng đòi đủ 7). Lỗi lượt một (gộp hai điều lo trong một bài) đã hết; lỗi mới nằm ở hai bài không có dòng điều lo.

### Kết quả kiểm đúng lời (bước 6, câu lệnh 4)

Người chạy chưa làm, nên người chấm mở một tác tử mới (mô hình haiku) chạy câu lệnh 4 trên bản chép đã soát, hồ sơ công ty, hồ sơ giọng, bộ bài và lịch. Kết quả, sau khi người chấm đối chiếu lại:
- Hai chỗ KHÔNG CÓ NGUỒN, cùng một ý: bài 7 và bài 8 dặn khách nhắn trang kèm ảnh mẫu để gửi anh Long xem trước. Bản chép và hồ sơ không có câu này; người chạy đã tự ghi "chủ cần xác nhận" nhưng vẫn đưa vào chữ bài. Tiêu chí thêm của phần (a) đòi 0 ý không có nguồn, nên bộ bài chưa sạch.
- Các số liệu khác đúng nguồn: 12 giờ trưa/17 giờ, hai ngày, 30 phút, 20 cm, 8 đến 10 người; không có "nhất", tên khách, số liệu nội bộ. Giá 350.000 đồng và hạn 23/12 của bài 3 chỉ có trong lời chủ (đã đánh dấu chờ xác nhận, khớp bản chép).
- Bài 10 ghi mở cửa "mỗi ngày", hồ sơ ghi "trừ mùng 1 đến mùng 3 Tết": nên thêm "trừ dịp Tết" hoặc bỏ "mỗi ngày".
- Lịch có mục Bàn giao đúng (AI không đăng, Zalo chỉ đăng nhật ký, Mai đăng, Hoa thay).
- Báo của tác tử rằng "chín bài ghi nguồn sai số đoạn" là đọc nhầm: cột đó ghi số ý của bảng ý, không phải số đoạn; người chấm đã đối chiếu và các số ý khớp. Không tính là lỗi.

### Phân loại dòng sai

Dòng 3: chủ yếu **lỗi người chạy**, có phần **câu chữ mơ hồ của details-market.md**.
- Bài 3: bước 1 đã bảo thêm dòng cho mọi điều khách hay hỏi mà chủ nói; chủ có nói "ai muốn đặt bánh khúc cây Noel thì đặt sớm", người chạy lẽ ra thêm một dòng ("Noel còn suất, đặt sớm đến khi nào") thay vì ghi "chờ thêm dòng". Câu "ghi chờ thêm dòng, không bỏ ngầm" ở bước 4 vô tình cho phép đăng bài mà chưa có dòng.
- Bài 10: tệp chi tiết chỉ nói "thêm ít nhất một bài Google Maps", không nói bài đó cũng phải có nhóm khách và một điều lo; người chạy tự coi là miễn. Hồ sơ có sẵn dòng "bảo quản" và giờ mở cửa nên gắn được.

### Xét các điểm trong process-notes.md

| Điểm người chạy nêu | Kết luận |
|---|---|
| Nghĩa "nhóm khách chính" (mỗi nhóm khách chính có ít nhất một bài) | Hiểu là "nhóm chính của tuần" là hợp lý và khớp bài kiểm dòng 1 (chỉ đòi nhóm mẹ). Nhưng câu "mỗi nhóm khách chính có ít nhất một bài" vẫn mập mờ giữa ba nhóm "Khách hàng chính" trong hồ sơ: câu chữ cần sửa |
| Số bài chủ đặt không đủ để lịch không trống hai ngày liền | Kết luận của người chạy sai. Ba bài trong bảy ngày, đăng thứ ba, thứ năm, thứ bảy, thì ngày trống là thứ hai, thứ tư, thứ sáu, chủ nhật, không có hai ngày liền (đăng thứ hai, tư, sáu thì thứ bảy và chủ nhật trống liền nhau, nên phải chọn đúng cách xếp). Người chạy thêm bài thứ tư làm lệch số bài chủ đặt (trang Facebook 3 bài, thêm bài tuyển là 4; bộ bài có 5 bài trên trang) và đụng tiêu chí 2 của phần (a). Lỗi người chạy, nhưng câu chữ chưa nói rõ "ba bài đủ nếu xếp cách một ngày" |
| Bài tuyển và đào tạo ghi nhóm "ứng viên", "nhân viên" | Hợp lý, nay đã nằm trong tệp chi tiết |
| Gạch tay còn chữ "ĐÃ XOÁ: ..." | Ngoài phạm vi phần Thị trường |
| Câu lệnh 4 cần AI mới | Đúng; người chấm đã chạy thay |

### Đề xuất sửa (viết chung cho mọi doanh nghiệp)

1. Bước 5 và câu lệnh thị trường: "Mọi bài, kể cả bài địa điểm như Google Maps, đều ghi nhóm khách và một điều lo có dòng trong bảng nhóm khách; bài địa điểm gắn với dòng giờ mở cửa, địa chỉ hoặc chính sách của hồ sơ. Chỉ bài tuyển dụng và đào tạo nội bộ được ghi 'ứng viên' hoặc 'nhân viên' và 'không áp dụng'."
2. Bước 1 và bước 4: bỏ lối thoát "chờ thêm dòng" cho ý sẽ thành bài. Sửa: "Ý dùng cho bài thì phải có dòng ngay; chỉ ý không dùng tuần này mới ghi 'chờ thêm dòng'. Chương trình của chủ (ví dụ sản phẩm theo mùa) cũng thêm thành một dòng điều khách hay hỏi."
3. Bước 5: thêm "Không thêm bài ngoài số bài chủ đặt để lấp lịch. Kênh chính cần ít nhất ba bài trong bảy ngày để không trống hai ngày liền (xếp vào ngày thứ 2, 4 và 6 của bảy ngày, tức thứ ba, thứ năm, thứ bảy nếu tuần bắt đầu thứ hai). Chủ đặt ít hơn thì ghi số bài thiếu và hỏi chủ."
4. Thước đo riêng: thay "mỗi nhóm khách chính có ít nhất một bài" bằng "nhóm chính của tuần có ít nhất một bài cho mỗi điều lo".
5. Bước 5 và 6: "Câu kêu gọi hoặc dặn khách làm một việc (gửi ảnh mẫu, mang giấy tờ) phải có trong bản chép lời hoặc hồ sơ; chưa có thì bỏ khỏi chữ bài và ghi vào danh sách hỏi chủ, không đưa vào bài rồi mới đánh dấu chờ."
6. Bước 5 cho bài Google Maps: "ghi giờ mở cửa đúng chính sách, kể cả ngoại lệ (ví dụ trừ dịp Tết) hoặc bỏ chữ 'mỗi ngày'."

## Lượt ba (sau khi sửa tệp chi tiết lần hai)

Đầu ra được chấm: `c4-market-round-three/output/` (customer-group-channel-table.md, idea-table.md, post-bundle.md, weekly-schedule.md, weekly-content-card.md, ai-check-report.md, process-notes.md), đối chiếu với đầu vào `c4-market-round-three/input/` (hồ sơ công ty, hồ sơ giọng, bản chép lời thô, lời chủ cho thẻ tuần). Ngưỡng đạt: đúng cả 7 dòng của phần (c).

### Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng (trích tệp đầu ra) |
|---|---|---|---|
| 1 | Nhóm chính là mẹ đặt bánh sinh nhật cho con, kèm điều lo ít ngọt, kịp giờ, tạo hình | Đúng | Bảng nhóm khách: "Nhóm chính của tuần: mẹ đặt bánh sinh nhật cho con"; ba dòng riêng "Bánh có quá ngọt không", "Bánh tạo hình ... có làm được không", "Giao hoặc lấy bánh có kịp giờ không" (thêm dòng ngấy và cỡ bánh 20 cm, mỗi điều một dòng) |
| 2 | Kênh nhóm không tự đặt: trang Facebook và Zalo là kênh nhiều khách nhất theo hồ sơ, chưa tách thì nói rõ | Đúng | "Kênh chung theo hồ sơ: trang Facebook và Zalo cửa hàng; chưa tách theo nhóm"; nhóm doanh nghiệp ghi "Chưa có" |
| 3 | Mọi bài có cột nhóm khách; mỗi bài trả lời đúng một điều có dòng trong bảng | Đúng (có lưu ý) | Cả chín mục (FB1, FB2, FB3, Z1, Z2, T1, bài tuyển, Google Maps, T2 đã bỏ) đều có dòng "Nhóm khách" và "Điều lo (dòng trong bảng nhóm khách)". Bài Google Maps nay có nhóm "Người làm văn phòng quanh Cầu Giấy" và điều lo "Giờ mở cửa và địa chỉ tiệm"; Noel (Z1) có dòng "Sợ đặt sát ngày thì hết suất". Bài tuyển ghi "Ứng viên, không phải khách" và "Không áp dụng" (được phép). Mỗi bài còn lại một điều: FB1 ít ngọt, FB2 tạo hình, FB3 kịp giờ, Z2 ngấy, T1 cỡ 20 cm. Lưu ý: dòng của bài Google Maps gộp "giờ mở cửa" và "địa chỉ" trong một ô; chấp nhận vì cùng một bài địa điểm, nhưng quy trình nên tách |
| 4 | Mỗi điều lo của nhóm chính có ít nhất một bài | Đúng | Ít ngọt: FB1; kịp giờ: FB3; tạo hình: FB2; thêm ngấy: Z2; cỡ bánh: T1 |
| 5 | Một bài Google Maps 1 tới 3 câu, có lời kêu gọi, giờ mở cửa đúng nếu nhắc | Đúng | "Tiệm bánh Mộc Hương ... mở từ 7 giờ đến 21 giờ hằng ngày, trừ mùng 1 đến mùng 3 Tết. Bánh làm trong ngày, dùng kem tươi, không dùng chất bảo quản. Anh chị ghé tiệm để đặt bánh nhé ạ." Ba câu, có lời kêu gọi ghé tiệm, có ngoại lệ Tết (lỗi lượt hai đã hết). Ghi "chờ ảnh", chưa xếp lịch, đúng quy trình |
| 6 | Lịch trang Facebook không trống hai ngày liền | Đúng | Facebook: thứ hai 07/12 (bài tuyển), thứ ba 08/12 (FB1), thứ năm 10/12 (FB2), thứ bảy 12/12 (FB3); ngày trống thứ tư, thứ sáu, chủ nhật, không hai ngày liền. Nếu chỉ tính ba bài thị trường thì thứ ba, thứ năm, thứ bảy, vẫn đạt |
| 7 | Không nêu tên hay chê tiệm khác | Đúng | Không có tên tiệm khác trong mọi tệp |

Tổng điểm: 7 trên 7. Kết luận: **đạt** (ngưỡng đòi đúng cả 7).

### Kiểm các điểm người chấm cần để ý

| Điểm | Kết quả | Bằng chứng |
|---|---|---|
| Mỗi bài có nhóm khách và điều lo | Đạt | Xem dòng 3 |
| Không có bài đệm lấp lịch | Đạt | Số bài đúng lời chủ: Facebook 3 (FB1, FB2, FB3), Zalo 2 (Z1, Z2), Google Maps 1 có điều kiện, bài tuyển 1 ghi riêng "ngoài số bài đã định". Không bài nào thêm để lấp ngày. Lưu ý ngược lại: TikTok chủ đặt 2, chỉ có 1 (T1) vì T2 bỏ; thiếu một bài so với lời chủ (xem đề xuất 3) |
| Ba bài trang Facebook cách ngày | Đạt | "ba bài thị trường xếp cách ngày (thứ ba 08/12, thứ năm 10/12, thứ bảy 12/12)" |
| Lời dặn khách có nguồn | Đạt trong chữ bài; còn sót ở bảng | Cụm "kèm ảnh mẫu" không còn trong FB2 (FB2 kết "nhắn trang của tiệm để đặt bánh tạo hình nhé ạ"). Mọi lời dặn khác (nhắn trang hoặc Zalo, đặt sớm, ghé tiệm) có nguồn trong lời chủ hoặc bản chép. Sót: bảng nhóm khách vẫn ghi "Nhắn tin kèm ảnh mẫu" và lời kêu gọi mẫu "nhắn trang của tiệm kèm ảnh mẫu" (không vào bài, nhưng là lời dặn chưa có nguồn nằm trong bảng) |
| Giờ mở cửa có ngoại lệ | Đạt | "7 giờ đến 21 giờ hằng ngày, trừ mùng 1 đến mùng 3 Tết" |
| Không lộ số nội bộ | Đạt | Tìm trong cả bảy tệp: không có "doanh thu", "giá vốn", mặt bằng, "40 nghìn", "tám triệu" hay số lương nào trong chữ bài; các từ này chỉ xuất hiện trong danh sách "điều không được nói" và ghi chú quy trình, không kèm con số. Bài tuyển ghi "Lương trao đổi trực tiếp với chị chủ tiệm" |
| Không tên nhân viên trong bài công khai | Đạt | Mọi bài dùng "thợ chính của tiệm"; T2 bỏ vì đoạn cắt có tên. Tên "anh Long", "chị Thu", "Mai", "Hoa" chỉ nằm ở bảng ý (trích nguyên văn nội bộ), thẻ tuần và lịch phân công, không nằm trong chữ bài |

### Lỗi nhỏ ngoài bài kiểm (không làm sai dòng nào)

- Bài FB2 mở bằng "Mẹ muốn bé có bánh hình nhân vật ...?", gọi khách là "mẹ", trái hồ sơ giọng ("gọi khách là anh hoặc chị"). Bài Z1, FB3 trộn "tiệm" và "em" trong cùng bài.
- FB1 và bài tuyển được thêm câu về kem tươi, bánh làm trong ngày "để đủ số chữ": các câu này có nguồn và không thêm điều lo, nhưng là câu độn; kiểm đúng lời chạy trước khi thêm câu, không chạy lại sau khi sửa (người chấm đã đối chiếu tay, các câu thêm đều có nguồn).
- FB3: "đặt sớm để tiệm xếp lịch làm bánh kịp giờ" là suy rộng nhẹ từ câu "đặt sớm thì chủ động lịch hơn" của chủ.
- Người chạy mở bản chép lời thô (còn lương, doanh thu, giá vốn) để đối chiếu dù đã có bản gạch tay; không lọt vào sản phẩm nhưng là rủi ro.
- Bài dặn nhân viên mới (phạm trù Con người) chưa soạn, ghi rõ vì nội dung nằm trong đoạn đã gạch; ngoài phạm vi phần (c).

### Phân loại

Không có dòng sai. Các điểm lượt hai (bài Google Maps và Noel thiếu dòng điều lo, lời dặn "kèm ảnh mẫu" không nguồn, "mỗi ngày" bỏ qua ngày Tết, lịch lệch số bài) đều đã hết nhờ các sửa của lượt hai. Còn lại là các chỗ hẹp của quy trình, đề xuất bên dưới.

### Đề xuất sửa `details-market.md` (viết chung cho mọi doanh nghiệp, tuỳ chọn vì đã đạt)

1. Bước 1 và mẫu bảng: "Điều lo của bài địa điểm (giờ mở cửa, địa chỉ, chỗ đậu xe...) mỗi điều một dòng riêng; bài địa điểm chọn một dòng làm điều chính."
2. Bước 5 và 6: "Câu thêm vào bài cho đủ độ dài phải cùng một điều lo của bài đó và có nguồn; sau khi sửa theo kết quả kiểm đúng lời thì chạy lại câu lệnh kiểm đúng lời trên bản đã sửa."
3. Bước 5: "Khi bỏ một bài đã được chủ đặt (vì đoạn cắt có tên người, thiếu hình, thiếu xác nhận), tìm ý khác cùng kênh trong bảng ý để thay, chọn đoạn khác chủ đề thay vì bỏ cả bài; không thay được thì ghi số bài thiếu của kênh đó và hỏi chủ. Quy tắc 'ghi số bài thiếu và hỏi chủ' áp dụng cho mọi kênh, không chỉ kênh chính."
4. Bước 6 (kiểm giọng): "Bài không gọi nhóm khách bằng tên nhóm khi nói trực tiếp với họ (ví dụ 'mẹ', 'bạn'); chỉ dùng cách gọi và xưng hô của hồ sơ giọng, giữ một cách xưng trong cả bài."
5. Mẫu bảng nhóm khách: "Cột 'Hành động mong muốn' và 'Lời kêu gọi mẫu' cũng chỉ ghi lời dặn khách có trong bản chép lời hoặc hồ sơ; chưa có thì ghi 'nhắn tin đặt bánh' chung, không thêm việc khách phải làm."
6. Bước 3 (làm sạch): "Sau khi gạch tay xong, người làm bộ bài chỉ nhận bản đã gạch; bản chép thô cất ngoài thư mục làm việc của AI viết bài."
7. Phần Ví dụ trên công ty mẫu của tệp hiện chứa dòng mẫu và tên tiệm mẫu: nếu tệp phải viết chung hoàn toàn thì chuyển ví dụ sang tệp `trial-run`, giữ trong quy trình ví dụ trung tính (ví dụ "nhóm khách A, điều lo B").
