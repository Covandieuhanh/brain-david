# Kết quả chạy quy trình marketing: Nha khoa Hoa Sen, tuần từ 07/12/2026 đến 13/12/2026

Nguồn dữ liệu: bốn tệp trong thư mục đầu vào mẫu (hồ sơ công ty, bản chép lời chị Thu, sổ chi phí và sổ người hỏi tháng 11, ghi chú của Linh). Công ty mẫu, mọi tên và số liệu là giả định.
Phạm vi: bước 1 đến bước 7. Bước 8 (đọc số liệu và quyết định) bỏ theo yêu cầu vì chưa có số liệu tuần.
Ghi chú chung: không có tệp nào khác được ghi. Tên người khách và số điện thoại trong tệp đầu vào không được chép vào kết quả này; khách được gọi bằng số dòng của sổ người hỏi.

## Bước 1. Điền thẻ marketing tuần

```
Tuần: từ 07/12/2026 (thứ Hai) đến 13/12/2026 (Chủ nhật)
Mục tiêu của tuần (một con số đo được): chưa có. Chị Thu chưa nói con số. Đề xuất để chị Thu chốt: số người hỏi về tẩy trắng và niềng răng trong tuần.
Nhóm khách muốn nói tới:
  - Nhóm chính: làm đẹp răng trước Tết (tẩy trắng và niềng răng). Lời chị Thu gọi nhóm này là người đi làm, nhưng sổ người hỏi không ghi tuổi hay nghề, nên nhóm được đặt tên theo việc khách cần.
  - Nhóm phụ: chăm răng cho con nhỏ (khám định kỳ và trám răng sữa).
Kênh và số bài mỗi kênh (đề xuất của AI, chị Thu chưa xác nhận):
  - Trang Facebook: 3 bài.
  - Zalo nhật ký: 2 bài.
  - Hồ sơ Google Maps: 1 bài, chờ ảnh, không tính vào số bài tối thiểu.
  - Video ngắn và TikTok: không có trong tuần này (chưa có video quay mới, TikTok chưa duy trì).
Ngân sách tuần (tiền trực tiếp): chưa có.
Chương trình đang chạy (tên, giá, ngày hết hạn): không có chương trình đang chạy. Chương trình giảm 20% tẩy trắng đã hết hạn ngày 30/11/2026, không đưa vào thẻ.
Điều không được nói:
  - Danh sách cấm: lương và doanh thu; tên, số điện thoại và chuyện của khách cụ thể; kế hoạch chưa chốt (chi nhánh mới, máy chụp phim 3D mới); lương đề nghị của vị trí lễ tân.
  - Chương trình đã hết hạn: giảm 20% tẩy trắng.
  - Lời hứa về kết quả điều trị: "không đau", "vĩnh viễn", "trọn đời".
  - So sánh nhất: "tốt nhất khu vực", "số một".
  - Bảng giá răng giả: chưa có, không báo giá.
Người nói và duyệt: chị Thu (chủ phòng khám).
Người chạy câu lệnh: chưa có người lo kênh riêng. Đề xuất Linh (lễ tân), chờ chị Thu xác nhận.
Người đăng và người thay: Linh (đề xuất); người thay: chưa có.
Giá một giờ công: chưa có (chị Thu chưa cho giá).
Điều kiện chấm: không ý bịa · mỗi bài một lời kêu gọi · chủ sửa nhiều nhất một chỗ mỗi bài.
```

Hoàn thành khi: thẻ có đủ mọi dòng; dòng chưa biết ghi "chưa có"; có ba kênh có dữ liệu (Facebook, Zalo, Google Maps) và hai kênh chạy bài trong tuần; không có chương trình nào đang chạy cần kiểm ngày hết hạn. Đạt.

## Bước 2. Ghi bản nói thật và làm sạch

**Trạng thái bản chép:** bản chép tự động, chưa nghe lại (không có tệp ghi âm trong thư mục đầu vào). Bản chép có sẵn 11 đoạn đã đánh số.

**Chỗ đã gạch hoặc gắn nhãn, mỗi chỗ một dòng kèm lý do (không chép lại nội dung):**
- Đoạn 2, cụm sau "tẩy trắng... cả ngày": xoá cụm "làm nhẹ tay", "không đau", "tốt nhất khu vực". Lý do: lời hứa về kết quả điều trị và so sánh nhất. Phần còn lại của đoạn (thời gian một buổi, nỗi lo ê buốt và tốn thời gian) được giữ.
- Đoạn 3: xoá cả đoạn. Lý do: số liệu doanh thu, lương nhân viên và chi phí thuê mặt bằng thuộc danh sách cấm; đoạn không còn ý nào dùng được.
- Đoạn 4: xoá cả đoạn. Lý do: lời hứa bảo hành "vĩnh viễn" và câu về sự yên tâm của khách; lời này khác hồ sơ (bảo hành 24 tháng), chuyển sang Câu hỏi cho chủ, mục 1.
- Đoạn 5: xoá cả đoạn. Lý do: tên và số điện thoại của một khách cụ thể, kèm chuyện điều trị của khách; chưa có đồng ý bằng lời của khách.
- Đoạn 7: xoá cả đoạn. Lý do: kế hoạch chưa chốt (chi nhánh mới, máy chụp phim mới); chị Thu nói đừng đăng.
- Đoạn 8: xoá cả đoạn. Lý do: chương trình giảm 20% tẩy trắng đã hết hạn ngày 30/11/2026 và khác với yêu cầu chạy tiếp; chuyển sang Câu hỏi cho chủ, mục 2.
- Đoạn 10: xoá cụm lương đề nghị. Lý do: lương chưa công khai (thuộc danh sách cấm cho bài tuyển dụng). Giữ phần việc, giờ làm và tiêu chí ứng viên.
- Đoạn 11: gắn nhãn [CHỜ ẢNH] và [MÂU THUẪN HỒ SƠ]. Lý do: bài Google Maps cần ảnh mới chưa chụp; giờ mở cửa mới chưa có trong hồ sơ (hồ sơ ghi 8 giờ đến 17 giờ, thứ Hai đến thứ Bảy). Giữ ý bài nhưng không đăng giờ mới cho đến khi chủ xác nhận; chuyển sang Câu hỏi cho chủ, mục 3.
- Đoạn 6: gắn nhãn [CẦN CHỦ XÁC NHẬN]. Lý do: góc chơi cho bé và cách bác sĩ trò chuyện với bé trước khi khám chưa có trong hồ sơ. Giữ trong bản chép nhưng không đưa vào bài, chuyển sang Câu hỏi cho chủ, mục 5. Giá trám răng sữa và khám định kỳ trẻ em khớp với hồ sơ, không gắn nhãn.
- Đoạn 2, câu "một buổi khoảng một tiếng rưỡi": gắn nhãn [CẦN CHỦ XÁC NHẬN]. Lý do: hồ sơ chưa có thời lượng một buổi. Không đưa vào bài, chuyển sang Câu hỏi cho chủ, mục 4.
- Đoạn 1, 9: giữ nguyên, không có nhãn.

**Kết quả câu lệnh soát bản chép lời (câu lệnh 1):**
- Đã đánh số đoạn. Không có lỗi chép sai rõ ràng cần sửa.
- Còn sót [CẤM]: 0 sau khi gạch.
- [LỜI HỨA VỀ KẾT QUẢ] và [SO SÁNH NHẤT] còn sót: 0 sau khi gạch.
- [MÂU THUẪN HỒ SƠ]: 3 chỗ (bảo hành, chương trình giảm giá, giờ mở cửa), đã nêu trong Câu hỏi cho chủ, mỗi chỗ ghi cả hai vế.

**Câu hỏi cho chủ** (trong lúc chờ chị Thu trả lời, bài chỉ dùng thông tin từ hồ sơ hoặc từ câu nói được giữ lại; xem mục khó làm theo):
1. Bảo hành bọc răng sứ: lời chị Thu nói "bảo hành vĩnh viễn" (đoạn 4); hồ sơ ghi bảo hành 24 tháng. Chị Thu xác nhận dùng bên nào?
2. Chương trình giảm 20% tẩy trắng: chị Thu muốn chạy tiếp tuần này (đoạn 8); hồ sơ ghi đã hết hạn ngày 30/11/2026 và không còn áp dụng. Chị Thu có muốn mở lại chương trình không? Nếu có, ai duyệt giá và ngày hết hạn mới?
3. Giờ mở cửa mới (đoạn 11): lời chị Thu nói có giờ mới; hồ sơ ghi 8 giờ đến 17 giờ. Giờ mới là bao nhiêu và từ ngày nào?
4. Thời lượng tẩy trắng một buổi khoảng một tiếng rưỡi (đoạn 2): hồ sơ chưa có. Chị Thu có muốn thêm vào hồ sơ không?
5. Góc chơi cho bé và bác sĩ trò chuyện với bé trước khi khám (đoạn 6): hồ sơ chưa có. Chị Thu có muốn thêm vào hồ sơ không?
6. Ghi chú của Linh khác hồ sơ ở ba chỗ: giá niềng "khoảng 20 triệu" (hồ sơ ghi từ 25.000.000 đồng); bảo hành "trọn đời" (hồ sơ ghi 24 tháng); "không đau 100%". Không dùng các câu này trong bài hay câu mẫu. Chị Thu nhắc Linh dừng dùng cách nói này.
7. Bảng giá răng giả: chưa có. Linh hứa gửi chị Thu từ tuần trước và đã quá hạn. Ai hỏi bác sĩ Khôi và khi nào có?

Hoàn thành khi: bản chép có số đoạn; không còn dãy số chín chữ số trở lên chưa che; không còn tên khách cụ thể; không còn số liệu doanh thu hay lương; có danh sách Câu hỏi cho chủ nêu đủ mọi chỗ lời chị Thu khác hồ sơ. Đạt, với ghi chú "chưa nghe lại".

## Bước 3. Lập bảng chi phí kênh

**Bỏ dòng trùng trong sổ người hỏi:** sổ thô có 27 dòng. Bỏ 3 dòng trùng (cùng người, cùng ngày, cùng nội dung): dòng 2 (trùng dòng 1), dòng 11 (trùng dòng 10), dòng 26 (trùng dòng 25). Còn 24 dòng.

**Dòng không ghi kênh:** dòng 14 và dòng 23, xếp vào "chưa rõ kênh", không chia cho kênh nào.

**Bảng chi phí kênh (tháng 11/2026):**

| Kênh | Tiền chi trực tiếp | Giờ công | Người hỏi sau khi bỏ trùng | Lịch hoặc đơn | Chi phí một người hỏi | Chi phí một lịch hoặc đơn | Ghi chú |
|---|---|---|---|---|---|---|---|
| Quảng cáo Facebook | 6.000.000 đồng | 8 giờ | 12 | 6 | 500.000 đồng | 1.000.000 đồng | 5 người hỏi chưa chốt, 1 người chưa trả lời được |
| Zalo nhật ký | 0 đồng | 4 giờ | 5 | 3 | 0 đồng | 0 đồng | 2 người hỏi chưa chốt; chi phí tiền bằng 0 không có nghĩa là không tốn công |
| Google Maps | 0 đồng | 2 giờ | 5 | 4 | 0 đồng | 0 đồng | 1 người hỏi chưa chốt |
| Tờ rơi tại cổng trường | 2.400.000 đồng | 5 giờ | chưa có | chưa có | chưa có | chưa có | Sổ người hỏi không có dòng nào ghi kênh này, và tờ rơi không có mã để biết khách từ tờ rơi, nên không chia được |
| TikTok | chưa có | 3 giờ | chưa có | chưa có | chưa có | chưa có | Chị Thu chưa nhớ số tiền; sổ người hỏi không có dòng nào ghi TikTok |
| Chưa rõ kênh | không tính | không tính | 2 | 1 | chưa tính | chưa tính | Dòng 14 và 23, không chia cho kênh nào |

**Dòng cuối:**
- Tổng tiền chi trực tiếp đã có số: 8.400.000 đồng (chưa gồm TikTok).
- Tổng người hỏi: 24 (12 + 5 + 5 + 2), khớp số dòng sau khi bỏ trùng.
- Tổng lịch hoặc đơn: 14.
- Số dòng trùng đã bỏ: 3.
- Kênh có chi phí một người hỏi thấp nhất trong những kênh đã tính được: Zalo nhật ký và Google Maps cùng 0 đồng; Quảng cáo Facebook 500.000 đồng.
- Giá một giờ công: chưa có, nên giờ công không đổi ra tiền.

Hoàn thành khi: mọi kênh có chi tiêu đều có dòng; ô thiếu dữ liệu ghi "chưa có" kèm lý do; có tổng tiền chi trực tiếp và ghi rõ TikTok chưa gồm; số người hỏi cộng lại bằng 24. Đạt.

## Bước 4. Lập chân dung khách và bộ câu chữ

**Nhóm theo việc khách cần (đếm từ 24 dòng sau khi bỏ trùng):**
- Tẩy trắng: 6 dòng (5, 8, 9, 17, 18, 23).
- Niềng răng: 4 dòng (1, 13, 24, 27).
- Trẻ em (khám định kỳ và trám răng cho bé): 6 dòng (4, 7, 14, 15, 16, 21).
- Bọc răng sứ: 2 dòng (3, 25).
- Nhổ răng khôn: 2 dòng (6, 12).
- Làm răng giả: 3 dòng (19, 20, 22).
- Trám răng người lớn: 1 dòng (10).
- Tổng: 24.

Ghi chú về việc gộp: tẩy trắng và niềng răng được gộp thành một nhóm chính vì cùng là việc làm đẹp răng. Chị Thu chọn nhóm chính theo tuổi và nghề, nhưng sổ không có cột tuổi hay nghề nên không đếm được theo cách đó; nhóm được đặt tên theo việc khách cần.

**Chân dung nhóm chính**
- Nhóm: làm đẹp răng trước Tết (tẩy trắng và niềng răng). Số người hỏi trong sổ: 10 (dòng 1, 5, 8, 9, 13, 17, 18, 23, 24, 27). Vai: chính.
- Họ cần gì (nguồn): muốn răng đẹp hơn trước Tết (lời chị Thu, đoạn 1); tẩy trắng và niềng răng (sổ, 10 dòng).
- Họ lo gì trước khi quyết định (nguồn): sợ ê buốt (lời chị Thu, đoạn 2); sợ tốn thời gian đi làm (lời chị Thu, đoạn 2); chưa biết giá trước khi đến (hỏi giá tẩy trắng ở dòng 5, 8, 9, 17; hỏi giá niềng ở dòng 1).
- Điều làm họ yên tâm, doanh nghiệp làm được thật (nguồn là hồ sơ): khám và tư vấn miễn phí; giá niềng chốt sau khi bác sĩ khám; phòng khám không báo giá cuối qua tin nhắn. Không dùng "không đau" hay "bảo hành vĩnh viễn".
- Họ tìm ở đâu (kênh trong sổ): Facebook 6 dòng; Zalo 1 dòng; Google Maps 2 dòng; chưa rõ kênh 1 dòng.
- Bộ câu chữ:
  - Ba câu mở đầu: "Anh chị muốn răng đẹp hơn trước Tết?" (lời chị Thu, đoạn 1); "Tẩy trắng tại phòng khám có giá 1.800.000 đồng." (hồ sơ, bảng giá); "Giá niềng răng chốt sau khi bác sĩ khám, phòng khám không báo giá cuối qua tin nhắn." (hồ sơ, bảng giá).
  - Ba nỗi lo, viết thành câu: "Anh chị sợ ê buốt khi làm." (lời chị Thu, đoạn 2); "Anh chị ngại tốn thời gian đi làm." (lời chị Thu, đoạn 2); "Anh chị chưa biết giá trước khi đến." (sổ, dòng 1, 5, 8, 9, 17).
  - Ba lời mời hành động: "Nhắn Zalo của phòng khám để đặt lịch khám miễn phí." (hồ sơ, kênh liên hệ; lời chị Thu, đoạn 9); "Nhắn Messenger của phòng khám để đặt lịch khám miễn phí." (hồ sơ, kênh liên hệ); "Đặt lịch khám để bác sĩ khám và tư vấn." (hồ sơ, giờ và đặt lịch trước).

**Chân dung nhóm phụ**
- Nhóm: chăm răng cho con nhỏ (khám định kỳ và trám răng sữa). Số người hỏi trong sổ: 6 (dòng 4, 7, 14, 15, 16, 21). Vai: phụ.
- Họ cần gì (nguồn): khám định kỳ cho bé; trám răng cho bé (sổ, 6 dòng).
- Họ lo gì trước khi quyết định (nguồn): bé sợ bác sĩ (lời chị Thu, đoạn 6); nỗi lo thứ hai và thứ ba: chưa có nguồn, ghi "hỏi chủ".
- Điều làm họ yên tâm, doanh nghiệp làm được thật (nguồn là hồ sơ): khám và tư vấn miễn phí; khám răng định kỳ cho trẻ em 100.000 đồng; trám răng sữa 200.000 đồng một răng. Góc chơi cho bé không dùng vì chưa có trong hồ sơ.
- Họ tìm ở đâu (kênh trong sổ): Facebook 4 dòng; Zalo 1 dòng; chưa rõ kênh 1 dòng.
- Bộ câu chữ:
  - Ba câu mở đầu: "Anh chị có con nhỏ hay lo bé sợ bác sĩ?" (lời chị Thu, đoạn 6); "Khám răng định kỳ cho trẻ em 100.000 đồng." (hồ sơ, bảng giá); "Trám răng sữa 200.000 đồng một răng." (hồ sơ, bảng giá).
  - Ba nỗi lo, viết thành câu: "Bé sợ bác sĩ." (lời chị Thu, đoạn 6); "Hỏi chủ: nỗi lo thứ hai chưa có nguồn." ; "Hỏi chủ: nỗi lo thứ ba chưa có nguồn."
  - Ba lời mời hành động: "Nhắn Messenger của phòng khám để đặt lịch khám cho bé." (hồ sơ, kênh liên hệ); "Nhắn Zalo của phòng khám để đặt lịch khám cho bé." (hồ sơ, kênh liên hệ); "Đặt lịch khám cho bé, khám và tư vấn miễn phí." (hồ sơ, giá và đặt lịch trước).

Hoàn thành khi: có đúng một nhóm chính và một nhóm phụ; mỗi nhóm có số người hỏi từ sổ; mọi nỗi lo có nguồn (đoạn hoặc dòng) hoặc ghi "hỏi chủ"; không có ý nào thiếu nguồn. Đạt, với hai nỗi lo của nhóm phụ ghi "hỏi chủ".

## Bước 5. Viết bộ bài và lịch đăng

**Luật đã áp dụng:** Facebook 80 đến 150 chữ, mở bằng chuyện thật hoặc điều khách lo; Zalo nhật ký 40 đến 80 chữ, rõ việc, giá và hạn; Google Maps 1 đến 3 câu, bắt buộc có ảnh thật.

**Mẫu một bài:**

| Kênh | Ngày giờ đăng | Nhóm khách | Nội dung bài | Lời kêu gọi | Nguồn | Hình hoặc video cần | Chủ duyệt |
|---|---|---|---|---|---|---|---|
| Trang Facebook | Thứ Hai 07/12, 19:00 | Chính | "Anh chị muốn răng đẹp hơn trước Tết nhưng ngại tốn thời gian đi làm? Tẩy trắng răng tại phòng khám có giá 1.800.000 đồng. Khám và tư vấn miễn phí, phòng khám có ba ghế khám cùng hai bác sĩ và hai trợ thủ. Phòng khám làm việc từ thứ Hai đến thứ Bảy, 8 giờ đến 17 giờ, số 25 đường Hoa Mai. Chủ nhật nghỉ. Khám và tư vấn cần đặt lịch trước." | Nhắn Zalo của phòng khám để đặt lịch khám miễn phí. | Lời chị Thu đoạn 1 (trước Tết) và đoạn 2 (ngại tốn thời gian); hồ sơ (giá, ghế, nhân sự, giờ, địa chỉ, nghỉ Chủ nhật, đặt lịch) | Không bắt buộc | chưa duyệt |
| Trang Facebook | Thứ Tư 09/12, 19:00 | Chính | "Muốn niềng răng nhưng chưa biết chi phí trước khi đến? Niềng răng mắc cài kim loại có giá từ 25.000.000 đồng, giá được chốt sau khi bác sĩ khám. Phòng khám không báo giá cuối qua tin nhắn. Khám và tư vấn miễn phí, phòng khám có hai bác sĩ và hai trợ thủ. Phòng khám có ba ghế khám, làm việc từ thứ Hai đến thứ Bảy, 8 giờ đến 17 giờ, số 25 đường Hoa Mai. Chủ nhật nghỉ. Nhắn Messenger của phòng khám để đặt lịch khám miễn phí." | Nhắn Messenger của phòng khám để đặt lịch khám miễn phí. | Sổ dòng 1, 13, 24, 27 (câu hỏi về niềng); hồ sơ (giá, chốt sau khám, không báo giá cuối, giờ, địa chỉ, kênh liên hệ) | Không bắt buộc | chưa duyệt |
| Trang Facebook | Thứ Năm 10/12, 19:00 | Phụ | "Anh chị có con nhỏ hay lo bé sợ bác sĩ? Khám răng định kỳ cho trẻ em 100.000 đồng, trám răng sữa 200.000 đồng một răng. Khám và tư vấn miễn phí, phòng khám làm việc từ thứ Hai đến thứ Bảy, 8 giờ đến 17 giờ, số 25 đường Hoa Mai. Chủ nhật nghỉ. Mọi câu hỏi về đau hay có nên làm, bác sĩ trả lời khi khám, phòng khám không trả lời qua tin nhắn." | Nhắn Messenger của phòng khám để đặt lịch khám cho bé. | Lời chị Thu đoạn 6 (bé sợ bác sĩ); hồ sơ (giá trẻ em, miễn phí, giờ, địa chỉ, nghỉ Chủ nhật, câu hỏi về đau) | Không bắt buộc | chưa duyệt |
| Zalo nhật ký | Thứ Ba 08/12, 12:00 | Chính | "Anh chị muốn răng đẹp hơn trước Tết? Tẩy trắng răng tại phòng khám: 1.800.000 đồng. Khám và tư vấn miễn phí. Phòng khám làm việc từ thứ Hai đến thứ Bảy, 8 giờ đến 17 giờ, số 25 đường Hoa Mai. Chủ nhật nghỉ. Nhắn Zalo để đặt lịch khám miễn phí." | Nhắn Zalo để đặt lịch khám miễn phí. | Lời chị Thu đoạn 1; hồ sơ (giá tẩy trắng, miễn phí, giờ, địa chỉ, nghỉ Chủ nhật) | Không cần | chưa duyệt |
| Zalo nhật ký | Thứ Sáu 11/12, 12:00 | Phụ | "Khám răng định kỳ cho trẻ em: 100.000 đồng. Trám răng sữa: 200.000 đồng một răng. Phòng khám khám và tư vấn miễn phí. Phòng khám làm việc từ thứ Hai đến thứ Bảy, 8 giờ đến 17 giờ, số 25 đường Hoa Mai. Chủ nhật nghỉ. Nhắn Zalo để đặt lịch khám cho bé." | Nhắn Zalo để đặt lịch khám cho bé. | Hồ sơ (giá trẻ em, trám răng sữa, miễn phí, giờ, địa chỉ, nghỉ Chủ nhật) | Không cần | chưa duyệt |
| Hồ sơ Google Maps | Thứ Bảy 12/12 | Chính | Chưa viết bài. Chờ ảnh phòng khám mới sơn và chờ chị Thu xác nhận giờ mở cửa mới. Không tính vào số bài tối thiểu. | Không có | Lời chị Thu đoạn 11 | Ảnh thật phòng khám (chưa có) | chưa duyệt |

**Luật từng kênh đã kiểm:** Facebook: mỗi bài khoảng 80 đến 90 chữ, mở bằng chuyện khách lo. Zalo: mỗi bài khoảng 45 đến 60 chữ. Google Maps: không đăng trong tuần.

**Lịch đăng tuần**

| Ngày | Giờ | Kênh | Bài | Người đăng | Đã đăng |
|---|---|---|---|---|---|
| Thứ Hai 07/12 | 19:00 | Trang Facebook | Bài 1, nhóm chính, tẩy trắng | Linh (đề xuất) | chưa |
| Thứ Ba 08/12 | 12:00 | Zalo nhật ký | Bài 3, nhóm chính, tẩy trắng | Linh (đề xuất) | chưa |
| Thứ Tư 09/12 | 19:00 | Trang Facebook | Bài 2, nhóm chính, niềng răng | Linh (đề xuất) | chưa |
| Thứ Năm 10/12 | 19:00 | Trang Facebook | Bài 3 (Facebook), nhóm phụ, con nhỏ | Linh (đề xuất) | chưa |
| Thứ Sáu 11/12 | 12:00 | Zalo nhật ký | Bài 2 (Zalo), nhóm phụ, con nhỏ | Linh (đề xuất) | chưa |
| Thứ Bảy 12/12 | không đăng | Hồ sơ Google Maps | Chờ ảnh và chờ chị Thu xác nhận giờ mới | không đăng | không đăng |
| Chủ nhật 13/12 | không đăng | không đăng | không đăng (phòng khám nghỉ Chủ nhật) | không đăng | không đăng |

**Bàn giao:** AI chỉ soạn sẵn, không đăng, không trả lời bình luận hay tin nhắn. Linh (đề xuất, chờ chị Thu xác nhận) tự đăng bằng tay theo lịch, sau khi chị Thu duyệt từng bài. Zalo chỉ đăng nhật ký, không gửi tin hàng loạt.

Hoàn thành khi: có năm bài chắc chắn đăng được trên hai kênh (ba bài Facebook và hai bài Zalo); mỗi bài có nguồn và đúng một lời kêu gọi; lịch đủ bảy ngày; có mục Bàn giao. Đạt.

## Bước 6. Lập giọng chuẩn, kho câu trả lời và bài tuyển dụng

**Giọng chuẩn**
- Công ty xưng: "phòng khám" hoặc "em" (hồ sơ).
- Gọi khách: "anh" hoặc "chị". Không gọi: "bạn", "quý khách" (hồ sơ).
- Năm từ nên dùng: phòng khám; anh chị; khám và tư vấn; đặt lịch trước; bác sĩ.
- Năm từ không dùng (hứa quá, so sánh nhất): không đau; vĩnh viễn; tốt nhất; số một; rẻ nhất.
- Ba câu mẫu:
  - Chào: "Dạ phòng khám chào anh chị, em hỗ trợ anh chị gì ạ?"
  - Báo giá: "Dạ tẩy trắng răng tại phòng khám có giá 1.800.000 đồng ạ. Anh chị đặt lịch khám để bác sĩ tư vấn thêm nhé."
  - Xin lỗi: "Dạ em xin lỗi anh chị đã để anh chị chờ lâu, em báo lại ngay ạ."
- Điều không bao giờ hứa: kết quả điều trị (đau hay không, hết hay không); bảo hành bọc răng sứ quá 24 tháng; giá niềng cuối qua tin nhắn khi chưa khám; so sánh nhất.

**Kho câu trả lời mẫu (6 câu, mỗi câu có nguồn)**

| Khách hỏi | Câu trả lời mẫu (chỗ riêng ghi <...>) | Nguồn (dòng hồ sơ) | Việc phải hỏi người quyết |
|---|---|---|---|
| Giá tẩy trắng | "Dạ tẩy trắng răng tại phòng khám có giá 1.800.000 đồng ạ. Anh chị đặt lịch khám để bác sĩ tư vấn thêm nhé." | Bảng giá: tẩy trắng 1.800.000 đồng (chương trình giảm đã hết hạn, không nhắc) | không |
| Khám và trám răng cho bé | "Dạ khám răng định kỳ cho trẻ em 100.000 đồng, trám răng sữa 200.000 đồng một răng ạ. Anh chị đặt lịch để bé được khám nhé." | Bảng giá: khám định kỳ trẻ em, trám răng sữa | không |
| Giá niềng răng | "Dạ niềng răng mắc cài kim loại từ 25.000.000 đồng ạ, giá chốt sau khi bác sĩ khám. Anh chị đặt lịch khám để bác sĩ tư vấn nhé." | Bảng giá: niềng răng, ghi chú chốt sau khi khám | không |
| Giá bọc răng sứ và bảo hành | "Dạ bọc răng sứ giá 3.500.000 đồng một răng ạ, bảo hành 24 tháng theo điều kiện ghi trong phiếu bảo hành." | Bảng giá: bọc răng sứ; chính sách bảo hành | không |
| Nhổ răng khôn có đau không | "Dạ câu này cần bác sĩ khám và chụp phim mới trả lời đúng cho anh chị được ạ. Anh chị đặt lịch khám nhé." | Chính sách: câu hỏi về đau, mời khách đến khám; giá nhổ răng khôn từ 800.000 đồng, chốt sau khi khám và chụp phim | bác sĩ khám |
| Làm răng giả bao nhiêu | "Dạ em xin hỏi lại rồi báo anh chị ạ." | Bảng giá: làm răng giả chưa có bảng giá, hỏi bác sĩ Khôi | bác sĩ Khôi (giá làm răng giả) |

Hoàn thành khi: giọng chuẩn có đủ mục; kho có sáu câu, mỗi câu có nguồn hoặc nhãn "chưa có thông tin, hỏi lại". Đạt.

**Bài tuyển dụng**
- Vị trí: lễ tân, 1 người.
- Việc hằng ngày: trả lời tin nhắn và gọi điện đặt lịch; đón khách; thu tiền và nhắc lịch hẹn.
- Nơi làm và giờ làm: phòng khám số 25 đường Hoa Mai; 8 giờ đến 17 giờ, thứ Hai đến thứ Bảy.
- Người hợp với việc này: nói chuyện nhẹ nhàng, biết dùng máy tính; ưu tiên người ở gần đường Hoa Mai.
- Cách ứng tuyển: nhắn Zalo của phòng khám.
- Thu nhập: trao đổi khi phỏng vấn.

Hoàn thành khi: bài tuyển dụng có công việc, nơi làm, giờ làm, cách ứng tuyển và không có số lương. Đạt.

## Bước 7. Kiểm đúng lời, chủ duyệt, người phụ trách tự đăng

**Cách kiểm:** đọc lại toàn bộ bài, câu mẫu và bài tuyển dụng như một người kiểm độc lập, không nhớ quá trình viết. Ghi nguồn cho từng ý và từng con số.

**Lượt kiểm và kết quả:**
- Ý và con số trong bài và câu mẫu đều có nguồn (lời chị Thu hoặc hồ sơ). Ý không có nguồn: 0.
- Lời hứa vượt chính sách: không có ("không đau", "vĩnh viễn", "tốt nhất" đã bỏ).
- So sánh nhất: không có.
- Chương trình hết hạn: không có.
- Tên khách, số điện thoại, số liệu nội bộ, số lương: không có.
- Lời kêu gọi: mỗi bài có đúng một câu kêu gọi.
- Xưng hô: đúng hồ sơ ("phòng khám", "anh chị"); không có "bạn" hay "quý khách".
- Chủ nhật: không đăng, đúng hồ sơ.
- Bảng chi phí: số người hỏi cộng đúng 24; không ô nào có số không có trong sổ.
- Bài tuyển dụng: không có số lương.
- Có mục Bàn giao: có.

**Lỗi đã chỉ ra và đã sửa trong lượt này:**
1. Bài Facebook 1 bản nháp có hai câu kêu gọi: đã bỏ một, còn một.
2. Bài Zalo 1 bản nháp dưới 40 chữ: đã thêm giờ làm, địa chỉ và nghỉ Chủ nhật từ hồ sơ.
3. Bài Facebook 3 bản nháp có câu "mời anh chị đến khám" thành lời kêu gọi thứ hai: đã bỏ, giữ câu hỏi về đau như một thông tin từ hồ sơ.
4. Ý "tẩy trắng khoảng một tiếng rưỡi" và "góc chơi cho bé": đã bỏ khỏi bài vì chưa có trong hồ sơ (chờ chị Thu xác nhận, xem Câu hỏi cho chủ, mục 4 và 5).
5. Nhóm chính đặt theo tuổi và nghề: đã đổi thành nhóm theo việc khách cần.

**Tổng số ý không có nguồn: 0.**

**Chủ duyệt:** chưa duyệt. Chị Thu đánh dấu từng bài "đăng", "sửa" (ghi chỗ sửa) hoặc "bỏ" trong cột Chủ duyệt của Mẫu một bài. Chị Thu nên xác nhận Câu hỏi cho chủ, mục 1 đến 3 trước khi duyệt các bài liên quan.

**Bàn giao:** người đăng đề xuất là Linh, chờ chị Thu xác nhận. Linh tự đăng bằng tay theo lịch, AI không đăng.

Hoàn thành khi: báo cáo kiểm ghi "0 ý không có nguồn"; mọi bài có cột duyệt (đang chờ); mỗi bài sửa nhiều nhất một chỗ (các lỗi trên đều sửa trong bài đã chỉ ra); lịch có mục Bàn giao ghi người đăng. Đạt, phần chủ duyệt còn chờ chị Thu.

## Chỗ quy trình khó làm theo

1. Bước 2 yêu cầu người lo kênh tự gạch bằng tay trước khi dán vào AI. Trong lần chạy này, tệp bản chép đã có sẵn số điện thoại và số liệu nhạy cảm, và AI tự gạch trên bản sao; quy trình không nói nên làm gì khi tệp đã chứa nội dung nhạy cảm trước khi gạch.
2. Bước 2 nói "trong lúc chờ chủ trả lời, mọi nội dung đăng chỉ theo hồ sơ", nhưng bước 5 cho phép dùng ý từ "câu chủ đã nói". Hai quy tắc mâu thuẫn. Lần chạy này chọn cách chặt hơn: bài chỉ dùng hồ sơ, trừ các nỗi lo và lý do nêu từ lời chị Thu (không phải thông tin về doanh nghiệp). Quy trình cần chọn một cách.
3. Thẻ tuần yêu cầu chọn nhóm theo tuổi hoặc nghề (chị Thu nói "người đi làm, hai mấy ba mấy tuổi"), nhưng bước 4 yêu cầu nhóm theo việc khách cần và sổ người hỏi không có cột tuổi hay nghề. Quy trình thiếu cách ghép hai cách gọi này.
4. Bước 3 không nói rõ cách ghi chi phí một người hỏi khi kênh có tiền chi nhưng không có dòng người hỏi nào (tờ rơi) hoặc tiền chưa nhớ (TikTok). Lần chạy này ghi "chưa có" kèm lý do; quy trình nên ghi rõ.
5. Thẻ tuần không có người lo kênh riêng, và câu lệnh 1 đến câu lệnh 7 không nói ai chạy khi người lo kênh chưa được chỉ định. Lần chạy này đề xuất Linh, chờ chị Thu xác nhận.
6. Bước 5 yêu cầu ít nhất năm bài chắc chắn trên hai kênh. Lần chạy này chỉ đạt đúng mức tối thiểu: ba bài Facebook và hai bài Zalo; Google Maps chờ ảnh không tính. Không có video để làm kênh video ngắn. Quy trình nên nói rõ khi không đạt mức tối thiểu thì làm gì.
7. Bước 4 yêu cầu ba nỗi lo có nguồn cho mỗi nhóm, nhưng nhóm phụ chỉ có một nỗi lo có nguồn. Quy trình không nói bao nhiêu nỗi lo "hỏi chủ" thì được chấp nhận.
8. Bước 6 và câu lệnh 5 không nói rõ có dùng ghi chú của nhân viên (Linh) hay không. Ghi chú này có câu sai so với hồ sơ (giá niềng, bảo hành trọn đời). Quy trình cần bước loại bỏ lời nhân viên khác hồ sơ.
9. Bước 7 yêu cầu người kiểm là AI khác hoặc người đọc ngoài. Lần chạy này không có người hay AI khác, nên lượt kiểm chỉ là đọc lại trong cùng một phiên. Quy trình nên ghi "chưa kiểm độc lập" khi không có người kiểm thứ hai.
10. Quy tắc "Luật từng kênh" của Google Maps yêu cầu ảnh thật, nhưng chưa có ảnh mới, nên kênh này không có bài trong tuần. Quy trình chưa nói có nên thay bằng kênh khác không.
