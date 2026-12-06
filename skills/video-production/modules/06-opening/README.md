---
description: "Khối mở đầu (khối 06) phần mở đầu: khung ba đoạn cho mọi video (mở đầu đại diện, intro riêng có TRAINER DAVID CƯỜNG, nội dung chính)."
---

# Khối 06-opening: Mở đầu đại diện, intro riêng của video, nội dung chính

**Dùng trong:** cả 4
**Đầu vào:** lời + bản đồ ý
**Đầu ra:** dòng mở đầu đại diện và dòng intro trong danh sách đoạn `.tsv` · cảnh `IntroTitle` (scenes.js) · `intro: {start, end}` (projects.js) · teaser.py (video trên 3 phút)
**Tham số hồ sơ:** talking-video: opening_title_card_seconds, vlog-montage: opening.*, chung: youtube.teaser_*
**Sửa khối này thì chạy lại:** 05, 17

**File thật (mã nguồn, một bản duy nhất):**
- `edit-video-by-style/assets/remotion-template/src/components/overlay.jsx (Hook)`
- `edit-video-by-style/scripts/teaser.py`
- `edit-video-by-style/scripts/create-video.sh` (danh sách đoạn `.tsv`, các dòng mở đầu)
- `edit-video-by-style/assets/remotion-template/src/custom/intro-title.jsx` (intro riêng)
- `edit-video-by-style/scripts/export-final.py` (tăng nhạc trong cửa sổ `intro`)

## Luật: khung ba đoạn cho mọi video (David xác nhận hai lần 30/11/2026)

Mọi video theo khung ba đoạn:

1. **Mở đầu đại diện:** khoảnh khắc đắt giá và ấn tượng nhất của chính video, cùng tông với cả video (video vui thì mở đầu vui hơn, video sâu lắng thì mở đầu sâu lắng hơn), lời nguyên văn, chiếu trước rồi vẫn giữ ở đúng chỗ trong video.
   - **Mở đầu đại diện luôn là một ý trọn**, nguyên văn, có cả vế bối cảnh và vế kết luận; không cắt đôi câu để vừa số giây (David xác nhận hai lần 01/12/2026).
   - Độ dài tham khảo: dưới 5 giây với video dưới 1 phút; tối đa khoảng 15 giây với video 1–3 phút; tối đa khoảng 30 giây với video trên 3 phút. Ý trọn dài hơn mức tham khảo thì chọn ý trọn khác ngắn hơn.
   - Câu then chốt vốn nằm ở đầu video gốc thì dùng làm mở đầu đại diện luôn, không lặp lại ngay sau intro.
   - Chọn khoảnh khắc theo bốn câu: câu nói hay hình nào đại diện nhất cho lời hứa của tiêu đề và thumbnail; cùng tông cả video chưa; trọn câu chưa (không cắt giữa câu); người xem chưa xem phần còn lại vẫn hiểu không.
   - Năm giây đầu khớp tiêu đề và thumbnail (hình mẫu Aprilynne Alter, `../../layout-design/reference-sources/aprilynne-alter-youtube-lessons-2026-11-30.md` mục 7).
   - Mở đầu đại diện là **đoạn chiếu lặp**, không phải đoạn cắt: video dài vẫn giữ trọn, không bỏ câu nào.
2. **Intro riêng của video, 3–6 giây:** ba đến năm cảnh đẹp nhất của chính video, nhạc và nhịp theo tông, chữ trên intro chỉ có **TRAINER DAVID CƯỜNG**, không thêm câu nào khác (David xác nhận hai lần 01/12/2026).
   - Cảnh intro là cảnh câm (cột `mute` trong danh sách đoạn), mỗi cảnh khoảng một đến một rưỡi giây, khác nhau thật sự (khác nơi, người, hành động).
   - Chữ: cảnh tự vẽ `IntroTitle` (`custom/intro-title.jsx`). Chữ trên intro chỉ có TRAINER • DAVID CƯỜNG trên một dòng, cao khoảng 5,5 % chiều cao khung; vị trí không cố định: mẫu tự đọc vị trí mặt và đặt chữ vào vùng trống lớn nhất quanh mặt (trên, dưới, trái hoặc phải), không bao giờ che mặt; hiệu ứng nằm ở nhịp cắt cảnh: cảnh đổi bằng cắt thẳng đúng phách nhạc, hai dải đen điện ảnh trượt vào, chữ nằm trên thẻ tên nền đặc bo tròn mở rộng từ giữa, chữ trượt lên trong khe, vạch cam vẽ từ giữa ra; không chớp sáng, không vệt sáng, không mờ nhoè, theo bộ luật chuyển động trong `asset-library/motion.js` (David duyệt kế hoạch và xác nhận ngày 06/12/2026, thay cách chớp sáng và vệt sáng xác nhận ngày 01/12/2026). Thuộc tính: `title` mặc định "TRAINER", `big` mặc định "DAVID CƯỜNG", `cuts` là các giây đổi cảnh tính từ đầu intro; không ghi câu then chốt hay chữ nào khác vào intro (câu then chốt nằm ở đoạn mở đầu đại diện và phụ đề).
   - Nhạc: ghi `intro: {start, end}` (giây bắt đầu, giây kết thúc của intro trong video đã ghép) vào `projects.js`; lệnh xuất tăng nhạc lên khoảng 10 dB trong cửa sổ này, ngoài cửa sổ nhạc trở về mức dưới giọng.
   - Tên TRAINER DAVID CƯỜNG chỉ dùng trong intro; dấu góc và các nơi khác giữ như cũ.
3. **Nội dung chính.**

- **Clip ngắn dưới 1 phút** (highlight, video dọc ngắn) chỉ có mở đầu đại diện, không có intro.
- **Intro thương hiệu chung DAVID CƯỜNG 10–13 giây không còn chèn vào video** (`../../edit-video-by-style/references/brand-intro.md`).

## Cách dựng

- **Video có hình quay** (nói trước camera, vlog, sự kiện): xếp danh sách đoạn `.tsv` cho `create-video.sh` theo thứ tự: các dòng mở đầu đại diện (giữ tiếng) → ba đến năm dòng intro có cột `mute` → các dòng nội dung chính. Ví dụ:
  ```text
  source.mp4	90	97.5
  source.mp4	45	46.2	mute
  source.mp4	12	13.3	mute
  source.mp4	60	61.4	mute
  source.mp4	0	93
  ```
  Rồi đặt cảnh `IntroTitle` trong `scenes.js` phủ đúng cửa sổ intro và ghi `intro: {start, end}` trong `projects.js`.
- **Video dài trên 3 phút và podcast:** mở đầu đại diện là một ý trọn, tối đa khoảng 30 giây, làm sau khi render bằng `teaser.py` (câu then chốt nguyên văn, trọn câu); intro riêng đặt ngay sau teaser theo cùng cách.
- **Vlog:** đoạn ghép mở vlog (multi-segment-video 2d) chính là intro riêng; câu then chốt giữ tiếng đứng trước làm mở đầu đại diện.
- **Highlight:** thẻ câu then chốt gọn, trọn ý, đúng lời 0–2,5 giây trên khoảnh khắc mở đầu (`cut-highlights` luật 7), không intro.
- Thẻ chữ mở đầu được phép đè lên người trong 0–2,5 giây (khối 05 vẫn chuyển sang toàn màn hình nếu thẻ che mặt hoặc thân trên). `hook` hai dòng ở khung ngang đang bị cắt mất dòng hai: khung ngang dùng `IntroTitle`.
