# Đề bài chung cho tác tử kiểm kê bộ não cũ

Bối cảnh: David Cường đang dựng bộ não mới hoàn toàn `davidcuong`, tổ chức theo một trưởng phòng và chín ông tác tử. Bảng phân vai đã chốt nằm ở `projects/tickets/2026-12-06-davidcuong-nine-agents/role-table.md` (đọc trọn trước). Bộ não cũ `/Users/moon/Documents/brain-david` chỉ là tài liệu tham khảo; bộ mới sẽ viết mới hoàn toàn. Việc của bạn: kiểm kê một phần của bộ não cũ để lập bảng chuyển, không sửa tệp nào của bộ cũ.

Ghi kết quả vào tệp được giao (trong thư mục `research/`), dạng bảng markdown, mỗi dòng một luật, quy trình, công cụ hay sự thật đáng giữ:

| Mục (tên đầy đủ, tự đủ nghĩa) | Nguồn (đường dẫn tương đối:dòng) | Ông chủ đề xuất (mã thư mục, ví dụ 03-marketing; luật chung thì 00-head) | Giữ, gộp hay bỏ | Lý do (một câu) | Xác nhận hai lần (ghi "có, ngày" nếu nguồn ghi David xác nhận hai lần hoặc duyệt; không thì "không") |

Sau bảng, thêm ba mục:
1. "Đề xuất bỏ": những mục đề xuất bỏ, kèm lý do (lỗi thời, trùng, bị thay bởi luật mới hơn, không còn dùng). Mục đã được xác nhận hai lần thì ghi rõ để trưởng phòng hỏi lại David Cường, không tự bỏ.
2. "Trùng lặp và mâu thuẫn": cùng một ý ở nhiều nơi, hai câu cãi nhau (ghi cả hai nguồn).
3. "Phụ thuộc đường dẫn": tệp hay script nào gọi đường dẫn cố định, hook, lịch tự chạy, bot, sẽ gãy khi chuyển thư mục.

Luật viết: tiếng Việt có dấu, đủ từ, không viết tắt, mỗi dòng đứng riêng vẫn hiểu (gọi đủ tên thay cho mã). Gộp những luật nhỏ cùng ý thành một dòng để bảng gọn nhưng không mất ý nào. Không chép mật khẩu, token, số điện thoại, dữ liệu khách hàng vào tệp kết quả.

Trả về cho trưởng phòng một bản tóm tắt dưới 250 chữ: số dòng, số đề xuất bỏ, ba phát hiện quan trọng nhất, đường dẫn tệp kết quả.
