# Sổ xử lý sự cố: trang tổng ba phạm trù và thư ký ghi sổ

> Tầng 3 (dữ liệu). Áp dụng phần giải pháp chuẩn bị sẵn của bước Kế hoạch (`knowledge-base/root-thinking.md`, khối Hành động; David xác nhận hai lần ngày 05/12/2026). David nhắc lại ngày 05/12/2026: "phải phòng được tất cả các lỗi và chuẩn bị sẵn giải pháp cho các vấn đề".

**Mục tiêu:** trang http://127.0.0.1:8780 luôn mở được và luôn đúng với sổ của thư ký. Mỗi vấn đề có sẵn giải pháp, nên khi xảy ra thì máy hoặc thư ký xử lý ngay; David chỉ làm đúng một việc khi máy không tự làm được.

**Cách dùng:**
- Mỗi dòng ghi bốn điều: dấu hiệu nhận ra, máy hoặc thư ký tự xử lý thế nào, khi nào mới cần David, việc duy nhất David làm.
- Vấn đề có trong sổ: người làm áp dụng ngay giải pháp, không chờ hỏi.
- Vấn đề mới ngoài sổ: xử lý xong thì AI thêm một dòng vào bảng hợp với vấn đề đó ngay trong việc đó, rồi đẩy lên GitHub.

## Sổ tiền (phạm trù Tài chính)

| Vấn đề | Dấu hiệu | Máy hoặc thư ký tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|
| Tồn theo sổ âm (tiền thật không thể âm) | Thẻ Tài chính báo "Vấn đề"; máy tính tồn `expense-calculator.py` in dòng cảnh báo tồn âm | Thư ký rà lại tin Telegram trong hộp thư từ dòng TỒN gần nhất: tìm khoản nhận chưa ghi, khoản xuất ghi trùng, khoản ghi nhầm "không tính vào tồn"; sửa sổ, báo David từng chỗ lệch; không đưa số âm như số thật | Rà xong mà tồn vẫn âm | Nhắn thư ký số dư thật, ví dụ "tồn: tiền mặt 500.000đ, tài khoản 1.200.000đ" |
| Một khoản chi bị trừ hai lần (đã nằm trong khoản chênh của một dòng TỒN) | Tồn thấp hơn thực tế; dòng chi có giờ sau dòng TỒN nhưng ghi chú nói đã nằm trong khoản chênh | Thư ký gắn "không tính vào tồn" (`[ngoài-tồn]`) cho dòng đó hoặc ghi giờ trước dòng TỒN | Không | Không |
| Tiền vào rồi chuyển một phần đi để riêng, phần còn cầm bị mất khỏi sổ | Cả dòng nhập và dòng xuất cùng gắn "không tính vào tồn" | Thư ký ghi nhập đủ số, xuất phần chuyển đi, không gắn "không tính vào tồn" cho cả hai | Không | Không |
| Mốc số dư thật đã quá 7 ngày | Trang báo "mốc số dư thật đã N ngày" | Tóm tắt sáng nhắc David | Luôn, vì chỉ David biết số dư thật | Nhắn thư ký số dư thật |
| Dòng tiền sai dạng, máy không cộng được | Tóm tắt có dòng "Dòng tiền cần sửa dạng"; máy tính tồn in cảnh báo dòng sai dạng | Thư ký sửa theo mẫu `YYYY-MM-DD HH:MM · NHẬP / XUẤT / TỒN · <số>đ · nội dung` ở tóm tắt sáng | Không | Không |
| Dòng TỒN mới hơn nhưng sai dạng, tồn đang tính từ mốc cũ | Trang báo "có dòng TỒN mới hơn nhưng sai dạng" | Thư ký sửa ô tổng theo mẫu "· tổng <số>đ" | Không | Không |
| Khoản nợ quá hạn | Trang báo số khoản nợ quá hạn | Thư ký ghi ba phương án cho việc trả nợ trong sổ việc | Luôn, vì liên quan tới chủ nợ | Trả, hoặc hẹn lại hạn với chủ nợ theo câu soạn sẵn; xong thì nhắn thư ký |

## Sổ việc (phạm trù Thị trường, cả ba phạm trù dùng chung)

| Vấn đề | Dấu hiệu | Máy hoặc thư ký tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|
| Việc thiếu phạm trù, hạng mục, ba phương án hay lý do đề xuất | Tóm tắt có dòng "Việc thiếu …"; trang ghi "Thư ký chưa ghi phương án" hoặc "máy xếp theo nội dung việc" | Thư ký bổ sung ở tóm tắt sáng hoặc khi được giao việc bổ sung giải pháp (`[BO-SUNG-GIAI-PHAP]`) | Phương án ghi "chờ anh cho biết …" | Trả lời thư ký đúng một câu còn thiếu |
| Phương án David đã chọn bị thư ký viết lại | Ô "chọn phương án" trỏ vào nội dung David chưa duyệt | Thư ký xoá ô "chọn phương án" cũ khi viết lại đúng phương án đó (luật thư ký) | Khi cần chọn lại | Nhắn thư ký "chọn phương án <số>" |
| Sổ thiếu một số phương án (ví dụ có phương án 1 và 3) | Trang hiện đúng số gốc 1 và 3, ghi "Thư ký mới ghi 2 trong ba phương án" | Thư ký bổ sung ở tóm tắt sáng | Không | Không |
| Việc quá hạn | Việc nằm trong khối Vấn đề, chữ báo quá hạn | Thư ký giữ ba phương án mới nhất, đề xuất đứng đầu | Luôn, vì chỉ David thực thi | Làm phương án đề xuất, hoặc nhắn thư ký phương án khác hay hạn mới |
| Hạn việc sai dạng, máy không tính được cấp độ ưu tiên | Trang báo "dòng việc hoặc lịch hẹn có ngày sai dạng" | Thư ký sửa ngày theo mẫu `YYYY-MM-DD` ở tóm tắt sáng | Không | Không |
| Phạm trù máy xếp nhầm | Mở việc thấy dòng "Máy xếp vào … theo nội dung việc; sai thì nhắn thư ký đổi" | Thư ký ghi ô phạm trù theo khung gốc ở tóm tắt sáng | Thấy xếp sai | Nhắn thư ký phạm trù đúng |
| Việc tự chạy quá giờ chưa chạy | Trang báo "việc tự chạy quá giờ chưa chạy" | Máy canh lịch chạy bù ở lượt canh kế tiếp | Sau lượt chạy bù vẫn chưa chạy | Mở app Claude xem phiên của việc đó |

## Sức khoẻ và thói quen (thẻ Con người, phần David Cường)

| Vấn đề | Dấu hiệu | Máy hoặc thư ký tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|
| Giấc ngủ không hiện hoặc tính sai đêm | Mục Giấc ngủ ghi "0 đêm có ghi" dù David đã báo | Thư ký ghi lại dòng `Giấc ngủ: ngủ HH:MM đêm dd/mm · dậy HH:MM` theo `notebook-bot/bot-rules/eating-habits.md` | David chưa báo giờ ngủ | Nhắn thư ký giờ ngủ và giờ dậy |
| Thói quen báo quá 3 ngày chưa báo dù David đã làm | Khối Vấn đề có dòng thói quen chưa báo | Thư ký ghi đúng tên thói quen khi David báo | Luôn, vì chỉ David biết mình đã làm | Nhắn thư ký thói quen đã làm |
| Chất kích thích tính nhầm câu "không dùng" | Mục Chất kích thích có ngày David không dùng | Máy bỏ vế câu có "không", "chưa", câu so sánh và ý định; thư ký ghi rõ chữ "không" | Vẫn tính nhầm | Mở phiên Claude, nói "trang tổng tính nhầm chất kích thích" |
| Chưa có số đo thứ 6 | Khối Vấn đề có dòng chưa đo cân nặng và vòng bụng | Thư ký nhắc 07:30 sáng thứ 6 | Luôn | Nhắn thư ký "cân X kg, bụng Y cm" |

Số liệu sức khoẻ trên trang là lời khuyên lối sống, không phải chẩn đoán.

## Danh bạ (thẻ Con người, phần Đối tác)

| Vấn đề | Dấu hiệu | Máy hoặc thư ký tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|
| Một người có hai mục trong danh bạ | Tóm tắt có dòng "Mục danh bạ trùng" | Thư ký gộp ở tóm tắt sáng | Không rõ là cùng một người | Trả lời thư ký "cùng người" hoặc "khác người" |
| Phần Đối tác không báo sinh nhật dù David biết sắp tới | Thẻ ghi "Sổ người quen đã có ngày sinh nhật của N trên M người" | Thư ký ghi `sinh nhật dd/mm` khi thấy trong tin nhắn | Ngày sinh nhật chưa có trong tin nào | Nhắn thư ký "sinh nhật anh X ngày dd/mm" |
| Lời nhắc chăm sóc lại báo nhầm người đã liên lạc | Người vừa gặp vẫn nằm trong mục "Chăm sóc lại" | Thư ký ghi dòng mới có ngày `YYYY-MM-DD` vào mục người đó khi thấy tin hay cuộc gặp | Cuộc gặp không có trong tin nhắn | Nhắn thư ký "vừa gặp anh X" |

## Máy chủ trang và thư ký

| Vấn đề | Dấu hiệu | Máy hoặc thư ký tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|
| Máy chủ trang tắt | Trình duyệt không mở được 127.0.0.1:8780 | launchd (`com.david.three-category-viewer`, chạy liên tục) tự bật lại | Sau 1 phút vẫn không mở | Mở phiên Claude, nói "trang tổng không mở" |
| Đọc sổ chậm hoặc treo | Trang hiện "Chưa đọc được sổ … Trang vẫn hiện số liệu lần đọc trước và tự thử lại" | Trang giữ số liệu cũ, giới hạn thời gian chờ, tự đọc lại | Báo lỗi quá 10 phút | Mở phiên Claude, nói "trang tổng không đọc được sổ" |
| Tệp sổ thiếu hoặc không đọc được | Trang báo tên tệp không đọc được | Không tự tạo lại, để không ghi đè dữ liệu | Luôn | Mở phiên Claude kiểm tệp đó |
| Bot thư ký chết, treo hoặc mất mạng | Thư ký không trả lời | Máy canh bot (`notebook-bot/bot-watchdog.sh`) mỗi phút kiểm, tự mở lại phiên, gửi lại tin trong hàng chờ khi có mạng | Máy canh nhắn David: chưa đăng nhập Claude, hết hạn mức, mở lại liên tục hay mất mạng lâu | Làm đúng việc trong tin máy canh gửi |
| Luật thư ký mới chưa vào phiên bot | Thư ký làm theo luật cũ | Máy canh bot chép `bot-rules.md` vào thẻ của bot mỗi phút; bot nạp lại sau khi dọn phiên (10 phút không dùng) | Không | Không |
| Trình duyệt còn hiện bản trang cũ sau khi trang được sửa | Trang thiếu phần vừa sửa, ví dụ còn thẻ con đã bỏ | Máy chủ gửi trang với lệnh không lưu tạm; thẻ trình duyệt đang mở chỉ đổi khi tải lại | Không | Bấm tải lại trang một lần |
| Việc đã hoàn thành thiếu giải pháp đã thực thi hoặc kết quả | Trong khối Kết quả, việc ghi "Thư ký chưa ghi" | Bản tóm tắt cho thư ký liệt kê việc xong trong bảy ngày còn thiếu; thư ký hỏi David đúng một câu ở tóm tắt sáng rồi ghi bổ sung | Chỉ khi thư ký hỏi | Trả lời câu hỏi của thư ký: đã làm cách nào, kết quả ra sao |
