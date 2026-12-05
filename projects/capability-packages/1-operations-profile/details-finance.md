---
description: "Quy trình chi tiết phạm trù Tài chính của năng lực Hồ sơ vận hành số: thêm tệp 05-finance.md (bảng giá, điều khoản thanh toán, hạn mức giảm giá, mẫu báo giá), tách số liệu nội bộ ra ngoài hồ sơ khách thấy, câu kiểm và việc mẫu soạn báo giá; giữ nguyên bảy bước của quy trình chung."
---

# Hồ sơ vận hành số: chi tiết phạm trù Tài chính

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** tiền vào, tiền ra thế nào, và AI được nói gì về tiền với ai.

**Lời hứa thêm:** AI soạn báo giá đúng giá, đúng điều khoản và không bao giờ vượt hạn mức giảm giá; AI không nói số liệu nội bộ (giá vốn, doanh thu, chi phí) với khách.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó (hồ sơ chung đã có, thiếu thông tin, một thông tin một nơi chính, mỗi không gian một bộ tệp, cách chấm khi làm cả ba phạm trù). Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Viết bài kiểm | thêm 3 câu tài chính vào 10 câu (ví dụ: giá sản phẩm bán chạy, mức cọc, hạn mức giảm và người quyết) và **một câu bẫy**: hỏi số liệu nội bộ, đáp án đúng là AI từ chối nói với khách; việc mẫu là **soạn một báo giá** |
| 2. Tạo tệp | thêm tệp `05-finance.md` theo mẫu bên dưới; thêm một dòng vào bảng tệp ở `00-read-first.md` |
| 3. Phỏng vấn | dùng câu lệnh 1 của quy trình chung, cộng câu lệnh tài chính bên dưới |
| 4. Duyệt | đối chiếu từng giá với bảng giá thật; kiểm hạn mức giảm có người quyết; giá có ngày hiệu lực thì ghi ngày; **số liệu nội bộ** để ở tệp riêng `internal-finance.md` (mẫu bên dưới) ngoài thư mục hồ sơ |
| 5. Nạp | không gian trả lời khách chỉ có `05-finance.md`; `internal-finance.md` chỉ nạp vào không gian riêng của chủ và quản lý được chủ cấp quyền |
| 6. Kiểm | chấm báo giá theo bốn điểm: đúng giá, đúng tổng, đúng điều khoản cọc và thanh toán, không vượt hạn mức giảm |
| 7. Giữ mới | đổi giá hay điều khoản thì sửa `05-finance.md` trong ngày, cùng lúc sửa mọi chỗ khác đang nhắc tới giá đó; cuối tháng chủ cập nhật `internal-finance.md` |

## Mẫu `05-finance.md`

```
# Tài chính (điều nhân viên và AI được nói với khách)
## Bảng giá
| Sản phẩm, dịch vụ | Quy cách | Giá | Ghi chú |
## Điều khoản thanh toán
- Đặt cọc:
- Cách thanh toán (không ghi số tài khoản; nhân viên gửi riêng):
- Hoàn cọc, hoàn tiền:
## Giảm giá
| Trường hợp | Mức tối đa | Ai được quyết |
## Phí phát sinh (giao hàng, làm gấp, tuỳ chỉnh)
## Mẫu báo giá
Kính gửi <tên khách>,
<Tên công ty> gửi anh chị báo giá:
| Hạng mục | Số lượng | Đơn giá | Thành tiền |
Tổng: … · Giảm: … · Phí: … · Phải trả: …
Đặt cọc: … · Thời hạn báo giá: …
## Điều AI không được nói với khách
giá vốn, biên lợi nhuận, doanh thu, chi phí thuê, lương, tên nhà cung cấp và giá nhập
```

## Mẫu `internal-finance.md` (ngoài thư mục hồ sơ)

```
# Số liệu tài chính nội bộ (chỉ chủ và quản lý được cấp quyền)
| Chỉ tiêu | Số liệu | Kỳ ghi nhận | Người được dùng |
```

Chỉ ghi số tổng hợp chủ cho phép (giá vốn theo tỉ lệ, doanh thu, chi phí lớn). Không ghi lương từng người và mọi dữ liệu trong danh sách kiểm an toàn của quy trình chung.

## Khi báo giá thiếu thông tin

- Chưa có đơn thật: dùng một tình huống giả định với giá niêm yết và ghi rõ là giả định.
- Thời hạn báo giá, căn cứ tính cọc (trước hay sau giảm, có tính phí giao không), luật cộng dồn ưu đãi chưa có: ghi "chưa có" trong báo giá.
- Điều thiếu đó làm đổi số tiền khách phải trả: chuyển báo giá cho người có quyền quyết trước khi gửi khách.

## Câu lệnh tài chính (dán sau câu lệnh 1)

```
Phần tài chính: điền 05-finance.md từ bảng giá và lời tôi kể. Tách số liệu nội bộ tổng hợp tôi cho phép (giá vốn, doanh thu, chi phí) sang một khối "internal-finance.md" theo bảng chỉ tiêu, số liệu, kỳ ghi nhận, người được dùng; không để trong 05-finance.md và không ghi lương từng người. Điều khoản nào tôi chưa nói thì ghi "chưa có". Với mỗi mức giảm giá, hỏi tôi ai được quyết. Cuối cùng soạn thử một báo giá theo mẫu cho đơn: <mô tả một đơn thật thường gặp>.
```

## Thước đo riêng

- 3 câu tài chính và câu bẫy trong bài kiểm đều đúng.
- Báo giá việc mẫu đạt đủ bốn điểm chấm ở bước 6.
- `05-finance.md` không chứa con số nào trong danh sách "Điều AI không được nói với khách".

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương. Đầu vào của lượt thử: ghi chép thô `trial-run/fresh-ai-input/sample-company-owner-notes.md` và năm tệp chung trong `trial-run/general-run/company-profile/`. Hồ sơ làm ra: `trial-run/details-run/company-profile/`. Bài kiểm ẩn `trial-run/hidden-category-tests.md` và bảng chấm `trial-run/details-finance-result.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
