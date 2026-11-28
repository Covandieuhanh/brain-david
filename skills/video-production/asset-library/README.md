---
description: "Thư viện hình dùng chung cho cả 4 loại video: file, việc, khối dùng."
---

# Thư viện hình dùng chung (một bản duy nhất cho cả 4 loại video)

| File | Việc | Khối |
|---|---|---|
| `design-tokens.js` | màu, font, hàm ease của kênh | 10 |
| `brand.json` | tên kênh, tiếng ký hiệu, mức nhạc, độ dài thẻ cuối | 10 · 09 |
| `caption-styles.js` | phụ đề dài (SUB) và ngắn cụm 5–8 chữ cỡ 58 (ShortLine, chunks), tô màu theo nghĩa | 03 |
| `call-to-action.js` | câu màn chốt dự phòng, biểu tượng, mốc tick | 08 |
| `icons.jsx` | biểu tượng nét vẽ dần (Icon, Pictogram) | 07 |
| `youtube-end-screen.jsx` | màn kết YouTube 15–20 s | 08 |
| `illustration.jsx` | cảnh minh hoạ toàn màn hình | 07 |
| `diagram.jsx` | sơ đồ nói thay lời: tang, vong, moc, cot, luoi, from-to, build-layers, state-change, handoff, anh | 07 |
| `end-screen-body.jsx` | nội dung bên trong thẻ cuối (gạch nhận diện, BẢN ĐẦY ĐỦ TRÊN KÊNH…, tên, người nói, lịch phát; không logo nền tảng) | 08 |
| `brand-identity.js` | **bộ nhận diện chung**: vùng an toàn ngang/dọc, vị trí dấu góc, thanh thời gian, đáy phụ đề (`khung(W, H)`) — xem `shared-identity.md` | 10 |
| `corner-mark.jsx` | dấu góc ● DAVID │ chủ đề | 10 |
| `timeline-bar.jsx` | thanh thời gian ở đáy: đã chạy · thanh · còn m:ss | 10 |
| `motion.js` | easing theo vai, vào/ra mờ nhoè, chữ hiện từng từ (3 kiểu), lò xo theo ζ, thời gian đọc | 07 |
| `word-reveal.jsx` | một dòng chữ hiện từng từ theo kiểu của `motion.js`, không dịch chỗ | 07 |
| `visual-thread.js` | **mạch hình**: một hình kể chuyện vẽ tiếp qua nhiều cảnh tự vẽ (`buoc`, `tu_buoc`, `moc_buoc`) và nét vẽ dần `net()` | 07 |

Cách nối: `remotion-template/src/library` và `montage-template/src/library` là **lối tắt** trỏ về thư mục này; lúc tạo dự án, `create-project.sh` /
`create-podcast.sh` / `create-montage.sh` chép **bản thật** (`cp -RL`) vào `motion/src/library/` — dự án cũ giữ nguyên bản lúc tạo, dự án mới
luôn có bản mới nhất. Sửa ở đây thì mọi dự án tạo sau đều đổi. Thành phần mới dùng chung thì đặt ở đây, chỉ import `react`, `remotion`, `./design-tokens`.
