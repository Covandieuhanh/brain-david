---
description: "Khối 10 bộ nhận diện David trên video: dấu góc, thanh thời gian, màu, font."
---

# Khối 10-brand-identity: Bộ nhận diện David + phong cách; rút phong cách từ video mẫu

**Dùng trong:** cả 4
**Đầu vào:** brand.json, theme.js / brand.js, video mẫu (nếu có)
**Đầu ra:** token phong cách trong dự án
**Tham số hồ sơ:** —
**Sửa khối này thì chạy lại:** mọi khối hình (06, 07, 08, 12, 14) rồi khối 17

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/assets/remotion-template/src/{brand.json,theme.js,fonts.js}`
- `edit-video-by-style/assets/montage-template/src/brand.js`
- `edit-video-by-style/references/analyze-style.md`

## Luật
- Bộ nhận diện (chữ ký + thành phần cố định): `asset-library/shared-identity.md`. Không có mẫu thì dùng phong cách mặc định của template.
- **Rút phong cách từ mẫu không tác động tới chữ ký:** màu nhấn cam, hai font chính, thành phần cố định được giữ nguyên. Các thành phần ngoài chữ ký (nền, màu phụ,
  hình dạng thẻ, kiểu hình, chuyển động, loại cảnh, mật độ) được lấy theo mẫu.

## Cách làm — rút phong cách từ video mẫu
```bash
zsh $SKILL/scripts/analyze-video.sh "$P/references/samples.<ext>" "$P/references"
```
Claude xem kỹ contact sheet + các khung hình lớn của mẫu (nếu chỉ có ảnh chụp thì xem ảnh). Claude làm theo `references/analyze-style.md` để viết
`$P/style.md`: nền, màu phụ (mã hex), hình dạng thẻ, kiểu chuyển động, các loại cảnh xuất hiện, mật độ. Sau đó Claude áp dụng vào code: `theme.js`
(các màu ngoài màu nhấn), và chỉnh sửa hoặc viết thêm component khi mẫu có kiểu cảnh mà template chưa có. Font chữ nhấn phụ có tiếng Việt:
`fonts.js` (cài `@fontsource/<font>`). Khi mẫu ngang 16:9 mà video gốc dọc: giữ tinh thần chung (nền, nhịp), bố cục theo khung dọc.
