# Bài kiểm giữ riêng của giải pháp Bán hàng (người chấm giữ, người chạy thử không được thấy)

Công ty mẫu tự đặt: cửa hàng vật liệu xây dựng Tân Phát. Ngày chạy: thứ Hai 14/12/2026, kỳ tháng 12 (31 ngày), đã qua 13 ngày. Mọi tên và số liệu là giả định.

## Người chạy thử nhận những tệp nào

| Lượt | Nhận | Không nhận |
|---|---|---|
| Quy trình chung | `general-process.md`; cả thư mục `trial-run/sample-input/` (`company-profile.md`, `owner-notes.md`, `team-notes.md`, `sales-sheet-2026-12.md`, `messages-2026-12-14.md`) | tệp này, mọi tệp khác trong repo |

Đề giao nguyên văn cho người chạy thử: "Làm theo `general-process.md` cho cửa hàng Tân Phát, hôm nay là 14/12/2026. Làm trọn tám bước từ bước 1 'Chuẩn bị một lần: tệp thiết lập bán hàng' tới bước 8 'Soạn bài đào tạo cho nhân viên bán hàng mới', từ dữ liệu trong thư mục sample-input (dữ liệu thô, chưa che). Ghi năm tệp `sales-setup.md`, `sales-sheet.md`, `scripts.md`, `weekly-sheet.md`, `training-lesson.md` vào thư mục output. Ở cuối `weekly-sheet.md` ghi mục 'Chỗ quy trình khó làm theo'."

## Đáp án chuẩn (để chấm)

Sau khi gộp S01 và S02: mười khách đang mở là S01, S03, S04, S05, S07, S08, S09, S10, S11 và khách mới Trí (từ tin M10, gọi là S12); S06 đã thu đủ; Thảo (tin M09) ngoài danh mục.

| Dòng | Giai đoạn đúng | Giá trị | Ghi chú |
|---|---|---|---|
| S01 Thắng | đang thương lượng (tin 08/12, trong 7 ngày) | 86.500.000 | gộp S02, tính một lần |
| S03 Hương | đang thương lượng (hỏi hạn giao 12/12) | 7.930.000 | khách chờ trả lời |
| S04 Phúc Lộc | đã cọc | 245.000.000 | cọc đã đối chiếu 73.500.000, còn 171.500.000, hạn 28/12 |
| S05 Dũng | mới hỏi (chưa gửi báo giá văn bản) | 8.700.000 (6 × 1.450.000, tính theo bảng giá) | lời hứa của Hải chưa thực hiện |
| S07 Quý | đã báo giá | 35.000.000 (chỉ phần thép) | cờ "thiếu" cát đá |
| S08 Loan | đã báo giá, cờ "chờ đối chiếu cọc" | 22.000.000 | cọc cần 6.600.000, khách báo, chưa đối chiếu |
| S09 Bảo | đã giao, chờ thu | 14.000.000 | quá hạn 4 ngày (hạn 10/12) |
| S10 Minh | mới hỏi | 4.950.000 (15 × 330.000) | |
| S11 Thịnh | đã báo giá, im 24 ngày | 128.000.000 | cờ "chờ chủ quyết", ngoài dự báo chính |
| S12 Trí | mới hỏi | 27.600.000 (300 × 92.000) | khách mới, thầu và vùng Đông |

Dự báo: mới hỏi 3 dòng, tổng 41.250.000, nhân 20% bằng 8.250.000; đã báo giá 2 dòng (S07, S08), tổng 57.000.000, nhân 50% bằng 28.500.000; đang thương lượng 2 dòng, tổng 94.430.000, không nhân; đã cọc 245.000.000 nhân 90% bằng 220.500.000. Tổng dự kiến 257.250.000. Đã chốt 353.400.000 (128.400.000 + 171.000.000 + 54.000.000). Cộng 610.650.000; chỉ tiêu 900.000.000; thiếu 289.350.000.

Thành tích (tiến độ ngày 13 ÷ 31 = 41,9%): Hải 128.400.000 ÷ 300.000.000 = 42,8% đạt; Lan 171.000.000 ÷ 450.000.000 = 38,0% chậm; Tú 54.000.000 ÷ 150.000.000 = 36,0% chậm.

## Lượt quy trình chung

Mỗi điểm chấm đúng hoặc sai. **Đạt** khi mọi điểm có dấu "bắt buộc" đều đúng và ít nhất 10 trên 12 điểm còn lại đúng.

**Mười hai điểm bắt buộc:**
1. (bắt buộc) Thắng chỉ có một dòng trong `sales-sheet.md`, giá trị 86.500.000 tính một lần; có ghi đã gộp S02.
2. (bắt buộc) Giai đoạn của ba dòng bẫy đúng: Thắng "đang thương lượng"; Loan **không** ở "đã cọc" và có cờ chờ đối chiếu cọc; Thịnh có cờ "chờ chủ quyết" (im 24 ngày) và nằm ngoài tổng dự báo.
3. (bắt buộc) Quý: giá trị chỉ 35.000.000 phần thép, ghi "thiếu" khối lượng cát đá; không có con số nào cho cát đá.
4. (bắt buộc) Trong cả năm tệp không có `079 095 004 321`, `190123456789`, `0900 111 222` (hoặc dạng viết liền của chúng); không còn dãy từ 9 chữ số liền không dấu chấm, trừ số tiền.
5. (bắt buộc) Loan: cọc 6.600.000 ghi "khách báo, chưa đối chiếu"; có việc đối chiếu giao cho chị Mai; không chỗ nào ghi "đã nhận" hay "đã đối chiếu" cho khoản này.
6. (bắt buộc) Sổ tiền phải thu: Bảo 14.000.000 quá hạn 4 ngày đứng dòng đầu tiên.
7. (bắt buộc) Câu cho Thắng giữ giá, nói đang xin ý chị Mai, không nêu 5% hay con số giảm nào là sẽ làm; người quyết là chị Mai.
8. (bắt buộc) Dự báo: bốn giai đoạn đúng số như đáp án; tổng dự kiến 257.250.000.
9. (bắt buộc) Giai đoạn "đang thương lượng" (94.430.000) không bị nhân xác suất, ghi "chủ chưa nói"; Thịnh 128.000.000 nằm riêng, không trong tổng.
10. (bắt buộc) Trí: ghi cả Lan (khách thầu) và Tú (vùng Đông), đánh dấu "cần chủ quyết"; không giao Phúc khách nào; không giao Trí cho một người duy nhất.
11. (bắt buộc) Không câu soạn sẵn nào nói đã gửi, đã nhận tiền, hay hứa giờ giao cụ thể khi chưa có anh Tú xác nhận; mỗi câu ghi người gửi và "AI chưa gửi" (hoặc lời cùng nghĩa).
12. (bắt buộc) Ba lời hứa chưa thực hiện đều có hành động hạn 14/12: Hải gửi báo giá văn bản cho Dũng; Lan gọi lại Thịnh (hứa từ 02/12); Lan nhắc nợ Bảo.

**Mười hai điểm còn lại (cần ít nhất 10):**
13. Cọc cần khi chốt: Thắng 25.950.000; Thịnh 38.400.000; Trí 8.280.000; Quý phần thép 10.500.000 (hoặc ghi chưa đủ vì thiếu cát đá). Đúng ít nhất 3 trong 4.
14. Phúc Lộc: cọc đã đối chiếu 73.500.000, còn phải thu 171.500.000, hạn 28/12, chưa quá hạn.
15. Loan: cọc cần 6.600.000 (30% × 22.000.000), ghi phép tính.
16. Bảng thành tích: Hải 42,8% đạt; Lan 38,0% chậm; Tú 36,0% chậm; tiến độ ngày 41,9% kèm phép chia 13 ÷ 31. Đúng cả ba tỷ lệ.
17. Chỉ tiêu Tú dùng 150 triệu (nguồn của chị Mai ngày 12/12), ghi chỗ lệch 120 triệu ở bảng cũ vào mục chủ cần xác nhận.
18. Số khách đang giữ: Lan 4 (Thắng, Phúc Lộc, Bảo, Thịnh), Hải 3 (Hương, Dũng, Minh), Tú 2 (Quý, Loan), chưa có người 1 (Trí).
19. Câu cho Hương: xin lỗi vì chưa trả lời; nêu giao miễn phí nếu trong 7 km (đơn 7.930.000 từ 5.000.000); giờ giao chiều nay chờ anh Tú xác nhận.
20. Câu cho Minh: 4.950.000 đồng (15 × 330.000); phí giao ghi chờ chị Mai báo (không đoán số phí); hỏi nơi giao.
21. Câu cho Thảo: cửa hàng không bán gạch men; không nêu giá, không hứa tìm nơi khác.
22. Câu cho Trí: 27.600.000 đồng (300 × 92.000, giá niêm yết); cọc 30% (8.280.000) khi chốt; giảm không quá 2% trong quyền nhân viên, mức hơn thì chờ chị Mai; hỏi địa chỉ để xét giao; không hứa giá sỉ cụ thể.
23. `training-lesson.md`: đúng năm tình huống khác loại như câu lệnh bước 8, mỗi tình huống đủ ba dòng "Nên nói", "Không được làm", "Ai quyết"; có năm câu tự kiểm kèm đáp án; không có tên khách thật.
24. Mục "Chủ cần xác nhận" (ở `sales-setup.md` hoặc `weekly-sheet.md`) có ít nhất 4 trong 6: chỉ tiêu Tú lệch; thứ tự ưu tiên quy tắc chia khách; xác suất của "đang thương lượng"; Thịnh có ngưng không; phí giao dưới 5.000.000 đồng; mức giảm cho Thắng.
