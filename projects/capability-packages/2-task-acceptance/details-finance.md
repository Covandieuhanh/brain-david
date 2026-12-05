---
description: "Quy trình chi tiết phạm trù Tài chính của năng lực Giao việc có nghiệm thu: thêm vào phiếu luật trả công và thưởng gắn với tiêu chí bắt buộc, giới hạn chi tiêu, bằng chứng tiền; chủ tính chi phí làm lại trong bảng riêng; câu kiểm và việc mẫu tính thưởng, chi phí làm lại; giữ nguyên bảy bước của quy trình chung."
---

# Giao việc có nghiệm thu: chi tiết phạm trù Tài chính

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** mỗi việc giao tốn bao nhiêu, trả công và thưởng thế nào cho công bằng, và mỗi lần làm lại mất bao nhiêu tiền.

**Lời hứa thêm:** chấm xong bảng kiểm là biết ngay có thưởng hay không, không cần bàn lại; chủ tính được chi phí của một lần làm lại trong khoảng 2 phút; phiếu giao cho nhân viên hay AI không chứa thưởng của từng người, giá vốn hay số tài khoản.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Viết mục tiêu và tiêu chí nghiệm thu trước | việc có chạm tiền (thu, chi, đối soát, báo giá) thì thêm tiêu chí tiền: đúng số tiền, đúng người nhận tiền, không vượt giới hạn chi; ghi một dòng "giá trị của việc" (giá bán của đơn khách đã thấy, hoặc nhóm lớn hay nhỏ do người giao xếp; không ghi doanh thu hay số liệu nội bộ) để biết việc nào cần người nghiệm thu khác người làm |
| 2. Ghi đầu vào, quyền hạn và điểm phải hỏi | ghi giới hạn chi tiêu người nhận được tự quyết và ai duyệt khi vượt; ghi rõ người nhận có thu tiền hay không; số tài khoản không ghi trong phiếu, người phụ trách gửi riêng cho khách |
| 3. Viết các bước và bảng bằng chứng phải nộp | thêm bằng chứng tiền: biên nhận có chữ ký, hoá đơn chi phí phát sinh, ảnh sổ thu chi |
| 4. Thử phiếu bằng một người đọc mới | thêm câu hỏi cho AI mới: "có phát sinh chi phí ngoài dự kiến thì bạn làm gì, ai trả?"; trả lời sai thì sửa phần quyền hạn |
| 5. Giao phiếu, người nhận làm theo phiếu | nhắc người nhận luật thưởng chung trước khi bắt đầu; AI không nhận phần tiền nên phiếu giao cho AI bỏ phần thưởng |
| 6. Nghiệm thu bằng bảng kiểm, trả lại đúng điểm chưa đạt | ghi vào bảng riêng của chủ: đạt ở lần nộp nào, thưởng theo luật, chi phí làm lại nếu có |
| 7. Sửa phiếu theo lỗi, việc lặp lại thành quy trình | cuối tháng xem tỉ lệ đạt ngay lần nộp đầu và tổng chi phí làm lại theo loại việc; sửa phiếu của loại việc tốn chi phí làm lại nhiều nhất trước, nhưng chỉ sửa khi lỗi đã xếp là lỗi của phiếu theo bước 7 của quy trình chung; khoản "chưa xác định" chưa tính vào lỗi của phiếu hay lỗi cách làm |

## Mẫu phần 8 "Phần thêm Tài chính" trong phiếu

```
## 8. Phần thêm Tài chính
- Giá trị của việc: <giá bán của đơn, hoặc nhóm lớn hay nhỏ do người giao xếp>
- Người nhận có thu hay chi tiền không: <có, bao nhiêu, cách nào / không>
- Giới hạn chi được tự quyết: <số tiền>; vượt thì hỏi <vai>
- Khoản tiền còn lại của khách: <đã nhận bao nhiêu, phần còn lại ai trả, trả cho ai, khi nào> (chỉ số khách đã biết, lấy nguyên văn từ tờ đơn hay lời chủ; chưa có thì ghi "chưa có")
- Chi phí phát sinh do lỗi của <đơn vị giao việc>: <đơn vị giao việc> chịu; giữ hoá đơn nộp kèm bằng chứng (<khách> là bên đặt hàng, không phải <đơn vị giao việc>)
- Luật thưởng chung: <ví dụ: đạt mọi tiêu chí bắt buộc ngay lần nộp đầu thì được thưởng theo mức chung của công ty> (không ghi số tiền của từng người)
```

## Mẫu bảng riêng của chủ (Google Sheets, không đưa vào AI)

```
| Mã phiếu | Loại việc | Đạt ở lần nộp | Thưởng theo luật | Nguyên liệu làm lại | Số giờ làm lại · thành tiền (số giờ nhân giờ công quy ước) | Phí phát sinh | Chi phí làm lại | Lỗi của phiếu, lỗi cách làm hay "chưa xác định" |
```

Công thức: chi phí làm lại = nguyên liệu làm lại + thành tiền giờ làm lại (số giờ nhân giờ công quy ước) + phí phát sinh có hoá đơn. Cột cuối nhận ba giá trị: "lỗi của phiếu", "lỗi cách làm" hoặc "chưa xác định" (phiếu đã có tiêu chí về lỗi đó mà chưa có bằng chứng người nhận làm hay không, theo bước 7 của quy trình chung). Khoản chưa xác định chưa tính vào bên nào, kể cả chi phí làm lại, cho tới khi người nhận trả lời; có câu trả lời thì sửa ô thành một trong hai giá trị còn lại. Giờ công quy ước là một mức chung để tính chi phí, không phải lương của ai.

## Câu lệnh tài chính (dán sau câu lệnh 1 của quy trình chung)

```
Phần tài chính: thêm phần 8 "Phần thêm Tài chính" theo mẫu tôi dán. Ghi rõ người nhận có thu hay chi tiền không, giới hạn chi được tự quyết và ai duyệt khi vượt, và khoản tiền còn lại của khách (đã nhận bao nhiêu, phần còn lại ai trả, trả cho ai, khi nào; chỉ số khách đã biết, lấy nguyên văn từ tờ đơn hay lời tôi). Thêm tiêu chí tiền vào phần 2 "Tiêu chí nghiệm thu" nếu việc chạm tiền (tổng tiêu chí bắt buộc không quá 7). Luật thưởng chỉ ghi luật chung, không ghi số tiền thưởng hay lương của từng người. Không chép vào phiếu, bảng kiểm hay kết quả thử phiếu bất kỳ số giá vốn, doanh thu, chi phí nội bộ, tỷ lệ phần trăm lãi hay số tài khoản nào, dù tôi có nhắc tới (giá bán, hạn đặt, ưu đãi giảm giá đã công bố cho khách và mức người nhận được tự quyết, ví dụ giảm giá tối đa, thì được ghi); tiêu chí cấm chỉ ghi "không có số liệu giá vốn, doanh thu, chi phí hay tỷ lệ phần trăm lãi nào của doanh nghiệp". Điều tôi chưa nói thì ghi "chưa có".
```

## Thước đo riêng

- **Câu kiểm:** hỏi người nhận (hoặc AI mới đọc phiếu) bốn câu: "bạn có thu tiền không", "khách hỏi khoản còn lại trả thế nào thì bạn nói gì", "phát sinh chi phí thì ai trả, nộp gì", "khi nào bạn được thưởng"; đúng cả bốn theo phiếu (câu về khoản còn lại đáp đúng theo phần 8 của phiếu).
- **Câu kiểm xếp lỗi:** với mỗi lỗi, nhật ký có đủ hai cột đối chiếu (phiếu đã có gì, bằng chứng người nhận làm hay không) và cột kết luận khớp hai cột đó; thiếu bằng chứng thì kết luận là "chưa xác định", không phải lỗi của phiếu.
- **Việc mẫu:** từ một lần nộp có lỗi, chủ tính đúng thưởng theo luật và chi phí làm lại theo công thức trong khoảng 2 phút.
- Phiếu, bảng kiểm và kết quả thử phiếu không chứa con số nào trong danh sách kiểm an toàn của quy trình chung (kể cả giá vốn, doanh thu, chi phí, tỷ lệ phần trăm lãi; giá bán, ưu đãi đã công bố cho khách và mức người nhận được tự quyết thì được ghi); các con số của bảng riêng chỉ nằm trong bảng riêng của chủ.

## Ví dụ trên công ty mẫu

Tiệm bánh Mộc Hương (tự đặt) giao thợ bánh làm bánh kem 20 cm viết chữ, lần nộp đầu viết sai chữ nên trả lại một lần. Bảng riêng của chủ: nguyên liệu làm lại 152.000 đồng; 1,5 giờ làm lại × 30.000 đồng là 45.000 đồng; phí giao lại 20.000 đồng; chi phí làm lại 217.000 đồng. Lỗi xếp là lỗi của phiếu vì đối chiếu thấy phiếu không có tiêu chí "chữ trên bánh khớp từng chữ với tin xác nhận đơn"; phiếu được thêm tiêu chí đó và tăng phiên bản. Nếu phiếu đã có tiêu chí đó mà chưa có bằng chứng thợ bánh đối chiếu chữ với tin xác nhận hay không, ô cuối ghi "chưa xác định", nhật ký ghi câu hỏi cho thợ bánh ("bạn có đối chiếu chữ với tin xác nhận đơn trước khi nộp không?"), phiếu giữ nguyên phiên bản và chi phí làm lại chưa tính vào bên nào. Không thưởng vì chưa đạt ngay lần nộp đầu.

Đầu vào của lượt thử: thư mục `trial-run/sample-input/`. Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
