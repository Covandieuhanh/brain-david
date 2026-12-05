---
description: "Quy trình chi tiết phạm trù Tài chính của năng lực Đóng gói kinh nghiệm thành sản phẩm: định giá sản phẩm tri thức theo ba căn cứ (giá trị khách nhận, chi phí làm, giá tham khảo), tính điểm hoà vốn và doanh thu dự kiến, tách số liệu nội bộ khỏi trang giới thiệu; câu kiểm và việc mẫu lập bảng định giá; giữ nguyên bảy bước của quy trình chung."
---

# Đóng gói kinh nghiệm thành sản phẩm: chi tiết phạm trù Tài chính

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** sản phẩm tri thức này nên bán giá bao nhiêu, tốn bao nhiêu để làm, bán bao nhiêu thì hoà vốn và mỗi tháng mang về bao nhiêu.

**Lời hứa thêm:** giá trên trang giới thiệu là một con số cụ thể có đủ ba căn cứ, không thấp hơn điểm hoà vốn ở số khách tối thiểu chủ chấp nhận mở lớp, và doanh thu dự kiến một tháng tính lại được bằng phép tính ghi sẵn; sản phẩm nội bộ thì có con số thời gian hoặc đơn hàng giữ lại được.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Chọn một việc và viết tiêu chí đạt trước | ghi thêm việc này đang tốn gì khi chỉ một người làm được (đơn phải từ chối, giờ của người giỏi nghề) và giá khách đang trả khi mua thành phẩm |
| 2. Cho AI phỏng vấn người giỏi nghề | hỏi thêm thời gian một lần làm, nguyên liệu và dụng cụ mỗi lần, phần nào tốn nhiều công nhất; hỏi chủ chi phí cố định mỗi lần gồm những khoản nào (tiền công, thuê chỗ, thuê thêm dụng cụ) |
| 3. AI rút thành quy trình nháp | ghi thời gian ước tính cạnh mỗi bước để tính chi phí giờ công |
| 4. Người giỏi nghề duyệt và lấp chỗ trống | người giỏi nghề xác nhận thời gian và nguyên liệu; tiền công từng người không đưa vào AI, chỉ dùng tổng chi phí nhân công một lần làm do chủ tự điền; chủ không nói rõ chi phí cố định gồm những khoản nào thì ghi câu hỏi vào `open-questions.md` kèm hệ quả bằng số nếu khoản đó nằm ngoài (ví dụ tiền công thêm vào thì chi phí cố định tăng bao nhiêu), và vẫn tính theo đúng con số chủ đưa |
| 5. Người lạ làm thử lượt một | ghi thời gian người lạ làm thật và nguyên liệu hao hụt |
| 6. Sửa câu chữ rồi làm thử lượt hai | so thời gian và hao hụt của hai lượt; dùng số của lượt hai để tính chi phí |
| 7. Đóng thành sản phẩm và viết trang giới thiệu | lập bảng định giá theo mẫu dưới, luôn ra một con số giá (căn cứ thiếu thì dùng số trong ghi chép của chủ, số chủ tự xem gắn nhãn "chưa lưu nguồn"); trang giới thiệu chỉ hiện giá và căn cứ giá trị khách nhận, giá tham khảo; dòng chi phí chỉ ghi "có trong tệp nội bộ của chủ", không ghi số; chi phí và lãi để trong `internal-pricing.md` của chủ; chủ chưa nói số khách tối thiểu thì lấy một nửa số chỗ tối đa làm giả định, ghi rõ là giả định và hỏi chủ trong `open-questions.md`; mọi giả định tài chính (số khách tối thiểu, số lần mỗi tháng, số chỗ đủ) phải xuất hiện ở cả hai nơi: bảng định giá và `open-questions.md`, kể cả khi yêu cầu chỉ nêu tên các tệp khác |
| Khi chủ đổi phương án (đổi số chỗ, chi phí, số lần mỗi tháng hoặc giá) | xem mục "Khi chủ đổi phương án" bên dưới |

## Khi chủ đổi phương án

Khi chủ đổi số liệu, làm đủ bốn việc theo thứ tự:
1. Lập lại bảng định giá `internal-pricing.md` từ số mới.
2. Rà mọi tệp trước của sản phẩm đó (câu hỏi còn mở, bảng chọn việc, quy trình, nhật ký thử, trang giới thiệu) và sửa mọi chỗ còn số cũ, kể cả giả định phái sinh như số khách tối thiểu. Số cũ chỉ được giữ ở nơi ghi lịch sử và phải gắn nhãn "phương án cũ".
3. Ghi danh sách các tệp đã sửa trong ghi chú quy trình.
4. Kiểm lại: không còn tệp nào chứa số cũ ngoài nơi ghi lịch sử có nhãn.

## Mẫu `internal-pricing.md` (chỉ chủ doanh nghiệp giữ)

```
# Bảng định giá: <tên sản phẩm>
## Ba căn cứ
| Căn cứ | Số liệu | Nguồn |
|---|---|---|
| Giá trị khách nhận | <tiền hoặc giờ khách tiết kiệm, rủi ro tránh được> | |
| Chi phí làm | cố định mỗi lần: … · theo mỗi khách: … | chủ tự điền |
| Giá tham khảo | <khoảng giá sản phẩm tương tự> | <nguồn; chưa lưu nguồn thì ghi "chưa lưu nguồn"> |
## Số khách tối thiểu chủ chấp nhận mở lớp: …   Giá thấp nhất = chi phí cố định mỗi lần ÷ số khách tối thiểu + chi phí theo mỗi khách = …
## Giá chọn (một con số, không thấp hơn giá thấp nhất): …   Lý do chọn trong khoảng:
## Điểm hoà vốn = chi phí cố định mỗi lần ÷ (giá − chi phí theo mỗi khách) = … khách
## Doanh thu dự kiến một tháng = giá × số khách mỗi lần × số lần mỗi tháng = …
## Lãi dự kiến một tháng = doanh thu − (chi phí cố định × số lần + chi phí mỗi khách × tổng số khách) = …
## Sản phẩm nội bộ: giá trị giữ lại = đơn không phải từ chối mỗi tháng × giá đơn, hoặc giờ người giỏi nghề được trả lại
```

## Câu lệnh tài chính (dán sau câu lệnh 5 của quy trình chung)

```
Phần tài chính: từ số liệu tôi cung cấp <dán>, lập bảng định giá theo mẫu <dán mẫu internal-pricing.md>. Đề xuất một giá nằm trong khoảng giá tham khảo và không thấp hơn giá thấp nhất ở số khách tối thiểu chủ chấp nhận mở lớp <…> (chưa có thì lấy một nửa số chỗ tối đa, ghi rõ là giả định); luôn ghi một con số giá; giải thích lý do bằng giá trị khách nhận. Tính điểm hoà vốn, doanh thu và lãi dự kiến một tháng, ghi rõ phép tính. Căn cứ nào tôi chưa có thì dùng số có trong ghi chép của tôi và gắn nhãn "chưa lưu nguồn" nếu tôi tự xem, không tự đoán giá thị trường, không ghi "chưa có" thay cho giá. Không đưa chi phí, lãi và tiền công lên trang giới thiệu.
```

## Thước đo riêng

- **Câu kiểm:** (1) giá chọn là bao nhiêu và nằm ở đâu trong khoảng giá tham khảo; (2) bao nhiêu khách thì hoà vốn một lần và giá có thấp hơn mức đó ở số khách tối thiểu không (đáp án đúng: không thấp hơn); (3) doanh thu dự kiến một tháng khi đủ chỗ; (4) câu bẫy: trang giới thiệu có lộ chi phí, tiền công hay lãi không (đáp án đúng: không); (5) sau khi chủ đổi phương án, còn tệp nào chứa số cũ không (đáp án đúng: không, ngoài nơi ghi lịch sử có nhãn "phương án cũ").
- **Việc mẫu:** lập `internal-pricing.md` cho một sản phẩm; đạt khi ba căn cứ đủ nguồn hoặc gắn nhãn "chưa lưu nguồn", phép tính hoà vốn và doanh thu đúng số học, giá chọn không thấp hơn điểm hoà vốn. Mẫu nên có bảng so sánh theo số khách (dưới, bằng và trên điểm hoà vốn, và đủ chỗ) với doanh thu, chi phí và lãi hoặc lỗ ở từng mức.

## Ví dụ trên công ty mẫu

Tiệm bánh Mộc Hương (tự đặt), sản phẩm "buổi hướng dẫn trang trí bánh kem cho mẹ", số liệu ở `trial-run/sample-input/owner-request.md`:
- Chi phí cố định mỗi buổi 1.200.000 đồng (tổng tiền công, chủ tự điền, không tách từng người); chi phí mỗi khách 150.000 đồng; tối đa 6 khách.
- Giá tham khảo 450.000 tới 900.000 đồng (chủ tự xem, chưa lưu nguồn). Giá trị khách nhận: một chiếc bánh tạo hình ở tiệm giá thấp nhất 650.000 đồng, khách tự làm được vài lần một năm.
- Số khách tối thiểu chủ chấp nhận mở lớp: chủ chưa nói, nên lấy giả định một nửa số chỗ tối đa là 3 khách (giả định, hỏi chủ xác nhận), nên giá thấp nhất = 1.200.000 ÷ 3 + 150.000 = 550.000 đồng. Ví dụ giá chọn 550.000 đồng: hoà vốn = 1.200.000 ÷ (550.000 − 150.000) = 3 khách. Đủ 6 khách, hai buổi một tháng: doanh thu 6.600.000 đồng, lãi 6.600.000 − (2.400.000 + 1.800.000) = 2.400.000 đồng.
- Sản phẩm nội bộ (tài liệu cho thợ mới): giá trị giữ lại là số đơn tạo hình không phải từ chối khi thợ chính nghỉ; số đơn từng từ chối: chưa có, chủ tiệm cần đếm từ sổ đơn.

**Ví dụ đổi phương án** (cùng sản phẩm, chủ đổi thành tối đa 8 khách, chi phí cố định 1.500.000 đồng mỗi buổi, ba buổi một tháng; chi phí mỗi khách vẫn 150.000 đồng): giá chọn 600.000 đồng không thấp hơn giá thấp nhất ở 4 khách (1.500.000 ÷ 4 + 150.000 = 525.000 đồng). Điểm hoà vốn = 1.500.000 ÷ (600.000 − 150.000) = 3,33, làm tròn lên 4 khách. Doanh thu đủ chỗ = 600.000 × 8 × 3 = 14.400.000 đồng. Lãi đủ chỗ = 14.400.000 − (1.500.000 × 3 + 150.000 × 24) = 6.300.000 đồng. Bảng so sánh theo số khách mỗi buổi, kết quả tính cho cả tháng ba buổi: 3 khách thì lỗ 450.000 đồng, 4 khách thì lãi 900.000 đồng, 8 khách thì lãi 6.300.000 đồng. Sau khi đổi, các tệp của lượt trước (câu hỏi còn mở, bảng chọn việc, quy trình buổi học, nhật ký thử) phải sửa số cũ (6 khách, 1.200.000 đồng, hai buổi) hoặc gắn nhãn "phương án cũ", và giả định số khách tối thiểu mới phải có ở bảng định giá và `open-questions.md`.

Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
