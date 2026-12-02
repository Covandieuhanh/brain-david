# Khuôn clip sự kiện (chờ David duyệt)

Khuôn dựng clip ghép nhiều cảnh không lời theo nhịp nhạc, học bố cục và chuyển động từ clip mẫu Veltrix (phiếu: `../../../layout-design/reference-sources/veltrix-event-highlight-2026-12-02.md`). Màu: biến thể vàng kim `event-gold` trong `design-tokens.js`, ngoại lệ duy nhất dành cho clip sự kiện (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"); tiêu đề viết bằng Playfair Display, dòng phụ và nhãn nhỏ giữ Be Vietnam Pro.

1. `zsh create-event-highlight.sh <thư mục dự án>`: chép mã, bộ màu, font vào `<dự án>/motion`.
2. Cắt sẵn từng cảnh vào `motion/public/` (30 hình/giây, 1920×1080, không tiếng), ảnh tĩnh cho cụm mở đầu, nhạc `music.mp3`, `transition.wav`, `sting.wav` từ `../sound-effects/`.
3. Viết `motion/src/plan.json` theo `plan-example.json`: `beatSeconds` = 60 / số nhịp mỗi phút của nhạc; mỗi cảnh có `kind` (collage, title, framed, triptych, outro), `startBeat`, `endBeat`. Đoạn video phải dài hơn thời lượng cảnh (cụm mở đầu chạy suốt cả màn tiêu đề nên dùng ảnh tĩnh).
4. Xuất: `cd <dự án>/motion && npx remotion render src/entry.jsx event-highlight ../checks/render-raw.mp4 --crf=16`, rồi chuẩn độ lớn tiếng về -14 LUFS bằng ffmpeg `loudnorm`.
