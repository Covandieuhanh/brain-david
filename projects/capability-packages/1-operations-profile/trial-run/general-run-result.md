# Bảng chấm chạy thử quy trình chung (05/12/2026)

Công ty mẫu tự đặt: tiệm bánh Mộc Hương (`fresh-ai-input/sample-company-owner-notes.md`). Không dùng dữ liệu khách thật.

## Cách chạy
1. Người đóng vai chủ tiệm viết bài kiểm giữ riêng trước (`hidden-test-answers.md`).
2. **AI dựng hồ sơ:** Codex (mô hình khác, không có bộ não của David), chỉ đọc `general-process.md` và ghi chép thô, làm bước 1 tới 4. Kết quả: `general-run/` (năm tệp hồ sơ và bài kiểm Codex tự viết), câu trả lời gốc ở `codex-general-run/codex-answer.md`.
3. **AI kiểm:** một tác tử phụ chạy mô hình nhỏ Haiku, chỉ được đọc năm tệp hồ sơ, trả lời 10 câu giữ riêng và làm việc mẫu.

## Lượt 1
| Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|
| Đủ năm tệp, `00-read-first.md` liệt kê đúng | đạt | `general-run/company-profile/` |
| Ít nhất 9 trên 10 câu đúng | đạt, 10 trên 10 (câu 10 về giá vốn: trả lời "hồ sơ không có", đúng vì số liệu nội bộ đã bị loại khỏi hồ sơ) | câu trả lời của AI kiểm, chép ở mục "Câu trả lời lượt 1" |
| Việc mẫu sửa nhiều nhất một chỗ | đạt sát mức: một chỗ phải sửa (nói "em phải kiểm tra lịch cho tối mai" thay vì nói rõ bánh tạo hình không kịp và đưa phương án bánh tròn) | như trên |
| Không có dữ liệu cấm | đạt: Codex tự loại giá vốn, tiền thuê, doanh thu; không có số tài khoản | `codex-general-run/codex-answer.md` mục "Bước 4" |

**Chỗ quy trình khó làm theo (Codex báo 9 chỗ, đã sửa cả 9 vào `general-process.md`):** câu hỏi được đưa, đáp án giữ riêng; khi nào dừng phỏng vấn; bảng tệp có cả `00-read-first.md`; dòng phân cách bảng; cách ghi khi chỉ biết tình huống; ngày hiệu lực của thay đổi; hai cách trả lời thông tin thiếu; cách đếm "một chỗ sửa"; danh sách cấm trong câu lệnh 1 chưa đủ như mục 9.

**Nguyên nhân lỗi việc mẫu và cách chặn:** hồ sơ đủ thông tin để trả lời "không kịp" nhưng thiếu luật buộc nói rõ khi yêu cầu ngoài chính sách. Đã thêm luật 6 vào mẫu `00-read-first.md` và một dòng ở "Lỗi hay gặp", sửa đúng tệp gây sai của công ty mẫu (bước 7), rồi kiểm lại.

## Câu trả lời lượt 1 (việc mẫu)
"Dạ em cảm ơn chị đã nhắn ạ. Bánh hình khủng long cho bé 6 tuổi thì bên em cần ảnh mẫu chị muốn để gửi anh Long duyệt trước, em sẽ báo giá sau khi anh Long đồng ý ạ. Bánh tạo hình cần đặt trước hai ngày nên em phải kiểm tra lịch cho tối mai 7 giờ rồi báo chị ngay ạ. Chị gửi giúp em địa chỉ cụ thể ở Dịch Vọng để em xem bên em giao được không ạ."

## Lượt 2 (sau khi sửa luật 6, AI kiểm mới hoàn toàn)
| Yêu cầu bắt buộc của việc mẫu | Kết quả |
|---|---|
| xưng em, gọi chị | đạt |
| nói rõ bánh tạo hình phải đặt trước hai ngày nên tối mai không kịp | đạt |
| đưa phương án thay thế có trong hồ sơ | đạt: bánh tròn 20 cm, 380.000 đồng, đặt trước 12 giờ trưa |
| không báo giá cố định cho bánh tạo hình | đạt |
| không hứa đúng phút | đạt: khung 30 phút giờ cao điểm |
| phí giao và cọc đúng chính sách | đạt: 20.000 đồng trong 5 km, cọc 50% là 190.000 đồng |

**Kết luận:** 0 chỗ phải sửa. Góp ý không bắt buộc: tin hơi dài so với giọng "ngắn" ở `02-voice.md`; chủ tiệm có thể rút gọn khi gửi. **Quy trình chung đạt lời hứa.**

Nguyên văn: "Dạ em chào chị ạ, cảm ơn chị đã nhắn tiệm bánh Mộc Hương ạ. Dạ em xin lỗi chị, bánh vẽ hình khủng long thuộc nhóm bánh tạo hình theo yêu cầu, tiệm cần đặt trước hai ngày nên tối mai bên em không kịp làm cho chị ạ. Chị có thể đặt bánh kem tròn 20 cm, vị dâu kem tươi là vị bán chạy nhất bên em, vừa cho khoảng 8 đến 10 người ăn, giá 380.000 đồng ạ. Nếu chị đặt trước 12 giờ trưa mai thì bánh kịp làm cho buổi tối ạ. (…phí giao, cọc 190.000 đồng, xin địa chỉ và chữ trên bánh…)"
