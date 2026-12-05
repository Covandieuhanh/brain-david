---
description: "Khung mẫu cố định của mọi năng lực trong gói quy trình năng lực: quy trình chung có lời hứa đo được, đầu vào, 5–8 bước kiểm được, công cụ miễn phí trước, tiêu chí nghiệm thu, lỗi hay gặp; quy trình chi tiết giữ bước chung và thêm mẫu điền, ví dụ, câu lệnh, thước đo cho một phạm trù."
---

# Khung mẫu của một năng lực

Khung học từ hình mẫu ở `knowledge-base/role-models/5-ai-technology-solutions.md` mục 5.4: quy trình ngắn chỉ giữ bước tạo kết quả, mỗi bước kiểm được bằng mắt, người lạ làm theo vẫn ra kết quả, phần chung cố định và phần riêng là mẫu điền có ví dụ, chạy thử thật rồi mới giao.

## Thư mục của một năng lực

```
<số>-<tên năng lực>/
├── general-process.md      quy trình chung, tự đủ: người đọc không cần tệp nào khác
├── details-finance.md      quy trình chi tiết phạm trù Tài chính
├── details-market.md       quy trình chi tiết phạm trù Thị trường
├── details-people.md       quy trình chi tiết phạm trù Con người
└── trial-run/              công ty mẫu tự đặt, kết quả chạy thử, bảng chấm
```

## Quy trình chung có đủ các mục sau, theo thứ tự

1. **Lời hứa:** kết quả đo được người làm theo sẽ có, trong bao lâu. Ví dụ đúng: "sau khoảng 2 giờ, một AI mới đọc hồ sơ trả lời đúng ít nhất 9 trên 10 câu hỏi về công ty". Ví dụ sai: "AI hiểu doanh nghiệp hơn".
2. **Khi nào dùng:** dấu hiệu doanh nghiệp đang cần năng lực này.
3. **Đầu vào:** người tham gia, thời gian, tài liệu cần có sẵn, công cụ.
4. **Các bước:** từ 5 tới 8 bước. Mỗi bước có bốn ý: làm gì, vì sao, câu lệnh hay mẫu dùng (chép được ngay), **hoàn thành khi** (điều kiểm được bằng mắt).
5. **Công cụ:** cách miễn phí đứng trước, cách trả phí là lựa chọn thêm; không ghi công cụ chỉ một thiết bị có.
6. **Tiêu chí nghiệm thu:** hai tới bốn dòng, mỗi dòng đo được.
7. **Lỗi hay gặp:** lỗi, dấu hiệu nhận ra, cách sửa.
8. **Luật an toàn:** dữ liệu không được đưa vào; việc liên quan tới người khác thì AI chỉ soạn, chủ doanh nghiệp tự gửi.

Mẫu điền và câu lệnh nằm ngay trong quy trình chung, không tách tệp, để người đọc mở một tệp là làm được.

## Quy trình chi tiết theo một phạm trù

- **Giữ nguyên số bước và tên bước của quy trình chung;** chỉ ghi phần thêm của từng bước, không chép lại phần chung.
- Mỗi quy trình chi tiết có bốn phần thêm: **mẫu điền** của phạm trù, **ví dụ** đã điền trên công ty mẫu, **câu lệnh** riêng, **thước đo** riêng (câu kiểm và việc mẫu của phạm trù).
- Đầu tệp ghi một dòng: phạm trù này trả lời câu hỏi gì của chủ doanh nghiệp (Tài chính: tiền vào ra thế nào; Thị trường: khách là ai, cần gì, tìm ở đâu; Con người: ai làm gì, làm tới đâu, vì sao muốn làm).

## Cách nghiệm thu một năng lực

1. **Chạy thử quy trình chung bằng AI mới:** một AI khác, không có bộ não của David, chỉ nhận quy trình chung và ghi chép thô của công ty mẫu; kết quả phải đạt lời hứa. Bước nào AI hiểu sai thì sửa câu chữ của quy trình, rồi chạy lại.
2. **Chạy thử từng quy trình chi tiết trên công ty mẫu:** đạt thước đo riêng của phạm trù.
3. **Ghi bảng chấm** vào `trial-run/` (tiêu chí, kết quả, bằng chứng, đã sửa gì).
4. **David duyệt** rồi mới làm năng lực tiếp theo.
