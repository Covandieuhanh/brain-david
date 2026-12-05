# Yêu cầu: chạy thử quy trình chung như một người mới

Bạn là một AI chưa từng biết người viết quy trình. Thư mục bạn được đọc chỉ có hai tệp:
- `general-process.md`: quy trình chung "Hồ sơ công ty cho AI".
- `sample-company-owner-notes.md`: ghi chép thô của chủ một công ty mẫu tự đặt, dùng thay cho câu trả lời phỏng vấn ở bước 3.

Không đọc tệp nào ngoài thư mục này. Bạn chỉ được đọc, không sửa tệp.

Hãy làm đúng theo quy trình, từ bước 1 tới bước 4 (bước 5 tới 7 sẽ do người khác làm):
1. Bước 1: đóng vai chủ doanh nghiệp, viết `test-answers.md` gồm 10 câu hỏi kèm đáp án và một việc mẫu, chỉ dựa trên ghi chép thô.
2. Bước 2 và 3: điền năm tệp theo đúng mẫu ở mục 6, dùng ghi chép thô thay cho câu trả lời phỏng vấn. Làm đúng câu lệnh 1: không bịa, chỗ thiếu ghi "chưa có", không ghi dữ liệu trong danh sách cấm.
3. Bước 4: tự dò lại theo danh sách kiểm an toàn ở mục 9 và ghi đã loại bỏ gì.

Đầu ra cuối cùng (trả lời bằng tiếng Việt):
- Nội dung hoàn chỉnh của sáu tệp, mỗi tệp trong một khối chữ riêng, dòng đầu khối là `=== FILE: <tên tệp> ===`, dòng cuối khối là `=== END FILE ===`.
- Mục "Chỗ quy trình khó làm theo": liệt kê từng chỗ trong `general-process.md` mà bạn thấy mơ hồ, thiếu, mâu thuẫn hoặc phải tự đoán, kèm vị trí (mục, bước) và đề xuất câu viết lại. Không có thì ghi "không có".
