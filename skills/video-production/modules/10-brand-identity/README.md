---
description: "Khối 10 bộ nhận diện David trên video: dấu góc, thanh thời gian, màu, font."
---

# Khối 10-brand-identity: Bộ nhận diện David + phong cách; rút phong cách từ video mẫu

**Dùng trong:** cả 4
**Đầu vào:** brand.json, theme.js / brand.js, video mẫu (nếu có)
**Đầu ra:** token phong cách trong dự án
**Tham số hồ sơ:** —
**Sửa khối này thì chạy lại:** mọi khối hình (06, 07, 08, 12, 14) rồi khối dựng và kiểm tra (khối 17)

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/assets/remotion-template/src/{brand.json,theme.js,fonts.js}`
- `edit-video-by-style/references/analyze-style.md`

## Luật
- Bộ nhận diện: `asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho", nguồn duy nhất. Mọi hiệu ứng và thành phần cố định vẽ theo một bộ lấy từ hình mẫu
  Sang Huỳnh (màu, font Barlow Condensed và Be Vietnam Pro, nét, bo góc, bóng, nền), mã ở `asset-library/design-tokens.js`.
- **Rút phong cách từ mẫu không tác động tới bộ nhận diện:** từ mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động, nhịp, loại cảnh, mật độ; màu, font của mẫu chỉ là tư liệu. Không sửa màu trong `theme.js`, không cài font phụ. Đổi bộ nhận diện là đổi màu chủ đạo và chữ ký nhận diện: hỏi David trước.

## Cách làm — rút phong cách từ video mẫu
```bash
zsh $SKILL/scripts/analyze-video.sh "$P/references/samples.<ext>" "$P/references"
```
Claude xem kỹ contact sheet + các khung hình lớn của mẫu (nếu chỉ có ảnh chụp thì xem ảnh). Claude làm theo `references/analyze-style.md` để viết `$P/style.md`: biến thể nền (tối hay sáng kem), bố cục thẻ, kiểu chuyển động, các loại cảnh xuất hiện, mật độ. Khi dựng, Claude chỉ chọn trong kho đã duyệt; mẫu có kiểu cảnh mà kho chưa có thì viết lại một lần trong kho theo bộ nhận diện chung, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng. Khi mẫu ngang 16:9 mà video gốc dọc: giữ tinh thần chung (nhịp, thứ tự hiện), bố cục theo khung dọc.
