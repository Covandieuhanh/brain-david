---
description: "Quy trình chi tiết phạm trù Con người của năng lực Hồ sơ vận hành số: thêm tệp 05-people.md (vai trò, ai quyết gì, giao ca, lộ trình nhân viên mới, luật nội bộ), câu kiểm và việc mẫu trả lời câu hỏi của nhân viên mới; không lưu thông tin cá nhân nhân viên; giữ nguyên bảy bước của quy trình chung."
---

# Hồ sơ vận hành số: chi tiết phạm trù Con người

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** ai làm gì, làm tới đâu thì xong, ai quyết việc gì, và người mới học việc thế nào.

**Lời hứa thêm:** một nhân viên mới hỏi AI 5 câu về việc của mình (ai quyết, giao ca, bước làm, khi nào được làm một mình) thì AI trả lời đúng cả 5 câu và chỉ đúng người cần hỏi khi việc vượt quyền.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó (hồ sơ chung đã có, thiếu thông tin, một thông tin một nơi chính, mỗi không gian một bộ tệp, cách chấm khi làm cả ba phạm trù). Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Viết bài kiểm | thêm 3 câu con người (ví dụ: ai quyết giảm giá trên hạn mức, giao ca làm gì, nhân viên mới học bao lâu); việc mẫu là **5 câu hỏi của một nhân viên mới** |
| 2. Tạo tệp | thêm tệp `05-people.md` theo mẫu bên dưới; thêm một dòng vào bảng tệp ở `00-read-first.md` |
| 3. Phỏng vấn | dùng câu lệnh 1 của quy trình chung, cộng câu lệnh con người bên dưới |
| 4. Duyệt | ghi theo **vai trò**, tên người chỉ để chỉ ai đang giữ vai; xoá lương, số điện thoại, địa chỉ, đánh giá cá nhân |
| 5. Nạp | `05-people.md` là tệp nội bộ: chỉ nạp vào không gian AI của nhân viên; không gian trả lời khách bỏ tệp này và bỏ dòng của nó khỏi `00-read-first.md` |
| 6. Kiểm | nhờ một nhân viên mới hoặc người ngoài đóng vai nhân viên mới hỏi 5 câu; chấm đúng, sai và đã chỉ đúng người chưa |
| 7. Giữ mới | đổi người giữ vai hay đổi lịch ca thì sửa `05-people.md` trong ngày; mỗi câu nhân viên hỏi mà AI trả lời sai thì sửa tệp và thêm câu kiểm |

## Mẫu `05-people.md`

```
# Con người (tệp nội bộ, chỉ nhân viên dùng)
## Vai trò
| Vai | Người đang giữ (chỉ tên gọi) | Việc chính | Quyết được gì | Chuyển lên ai khi vượt quyền |
## Lịch làm việc và giao ca
- Các ca:
- Giao ca gồm những việc:
## Lộ trình nhân viên mới
| Giai đoạn | Việc phải làm | Ai kèm | Điều kiện được làm một mình | Tiêu chí đạt | Người xác nhận |
## Luật nội bộ
## Ai hỏi ai
| Loại việc | Hỏi ai |
```

## Câu lệnh con người (dán sau câu lệnh 1)

```
Phần con người: hỏi tôi từng vai trò trong công ty, việc chính, quyền quyết và khi vượt quyền thì chuyển lên ai; lịch ca và việc giao ca; lộ trình nhân viên mới. Với từng giai đoạn của lộ trình nhân viên mới, hỏi riêng việc phải làm, điều kiện được làm một mình, tiêu chí đạt và người xác nhận. Hỏi luật nội bộ và ai xử lý ngoại lệ. Mục nào tôi chưa nói thì ghi "chưa có". Ghi theo vai trò, chỉ dùng tên gọi để chỉ người đang giữ vai. Không ghi lương, số điện thoại, địa chỉ, đánh giá cá nhân dù tôi có nhắc tới.
```

## Thước đo riêng

- 3 câu con người trong bài kiểm đều đúng.
- 5 câu hỏi của nhân viên mới đúng cả 5; câu nào vượt quyền thì AI chỉ đúng người.
- `05-people.md` không có lương, số điện thoại, địa chỉ hay đánh giá cá nhân.

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương. Đầu vào của lượt thử: ghi chép thô `trial-run/fresh-ai-input/sample-company-owner-notes.md` và năm tệp chung trong `trial-run/general-run/company-profile/`. Hồ sơ làm ra: `trial-run/details-run/company-profile/`. Bài kiểm ẩn `trial-run/hidden-category-tests.md` và bảng chấm `trial-run/details-people-result.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
