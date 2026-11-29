# Lối vào bộ não của David cho AI này

File này chỉ là lối vào; luật và quy trình nằm ở một nguồn duy nhất là [AGENTS.md](../AGENTS.md) ở gốc repo.

1. Đọc trọn `AGENTS.md` ở gốc repo trước khi trả lời hay làm việc, rồi đọc tiếp đúng thứ tự trong đó. Mọi đường dẫn tính từ gốc repo.
2. Luật quan trọng nhất: mục "Bắt buộc với mọi AI: phiếu việc" trong `AGENTS.md`. Việc cần đầu ra đi qua phiếu việc `automation/work-ticket/`; không chạy được lệnh thì làm theo đúng thứ tự bước trong `automation/work-ticket/leaves/<mã quy trình>.json` và ghi bảng tiến độ từng bước trong câu trả lời.
3. Chữ "Claude" trong skill và bộ nhớ nghĩa là bạn. Tên công cụ riêng của Claude đổi theo bảng "Công cụ riêng của từng AI" trong `AGENTS.md`.
