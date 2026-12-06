---
description: "Khuôn ảnh nhận diện (David xác nhận hai lần ngày 06/12/2026): thumbnail kiểu A, ảnh bìa dọc D1 và D2, ảnh bài hằng ngày kiểu chính và kiểu phụ; một lệnh dựng đọc dấu nhận diện và màu từ tệp giá trị nhận diện."
---

# Khuôn ảnh nhận diện

Luật của từng khuôn (vị trí chữ, số chữ, luật tương phản, nguồn ảnh) nằm ở tiêu chuẩn đóng gói `skills/video-production/modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa", đoạn "Khuôn ảnh". Thư mục này chỉ giữ khuôn và lệnh dựng.

| Khuôn | Tệp | Khung |
|---|---|---|
| Thumbnail kiểu A: mặt người kèm câu hỏi | `thumbnail-face-question.html` | 1280×720 |
| Ảnh bìa dọc D1: một hộp cam một câu | `cover-vertical-hook-box.html` | 1080×1920 |
| Ảnh bìa dọc D2: hộp cam phía trên, dải minh hoạ nền đặc | `cover-vertical-top-box-strip.html` | 1080×1920 |
| Ảnh bài hằng ngày kiểu chính: ảnh thật kèm câu hỏi nỗi đau | `daily-post-question.html` | 1080×1350 |
| Ảnh bài hằng ngày kiểu phụ: thẻ một câu, ảnh thật ở khối riêng | `daily-post-quote-card.html` | 1080×1350 |

Lệnh dựng:

```bash
python3 -I automation/image-tools/identity-template/render-identity-image.py <khuôn> <ảnh thật> "<câu>" <tệp xuất .png hoặc .jpg>
```

- Dấu "|" trong câu là xuống dòng; phần trong ngoặc vuông là chữ then chốt.
- Cờ tuỳ chọn chỉnh vị trí: `--photo-height`, `--photo-left`, `--photo-top`, `--box-top`, `--frame-top`, `--strip-top`, `--strip "Tài chính|Thị trường|Con người"`.
- Dấu nhận diện và màu lấy từ `skills/brand-guide/brand-tokens.json`; khuôn chỉ gọi tên màu (`--accent`, `--charcoal`, `--ink`, `--light-text`).
- Mỗi lần xuất kèm bản thu nhỏ `<tên>@160` để soát trên điện thoại.
- Kiểm sau khi sửa khuôn: dựng lại năm bản mẫu trong thư mục việc làm mới bộ nhận diện và so từng điểm ảnh.
