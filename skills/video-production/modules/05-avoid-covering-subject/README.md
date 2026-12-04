---
description: "Khối 05 tránh che chủ thể: lớp phủ không chạm mặt người nói, giữ trong vùng an toàn."
---

# Khối 05-avoid-covering-subject: Tránh che người: lớp phủ không chạm mặt + đầu + vai + ngực; không có chỗ thì đặt vào khoảng trống thật bằng cảnh tự vẽ, không che người

**Dùng trong:** làm video, ghép vlog, highlight người nói
**Đầu vào:** checks/faces/*.json + scenes.js / cut-list.js
**Đầu ra:** position.js (1 video) · protection.js (ghép) + checks/faces/{placement,guard}.md
**Tham số hồ sơ:** chung: `two_states` (false nghĩa là bố cục tự cân). Không có mức trần số giây, không có tỷ lệ mặt bắt buộc
**Sửa khối này thì chạy lại:** 17 (render lại các cảnh đã đổi vị trí)

**File thật (mã nguồn, một bản duy nhất):**
- `edit-video-by-style/scripts/face-position.sh`
- `edit-video-by-style/scripts/face-position.py`
- `edit-video-by-style/scripts/protect-overlay.py`
- `edit-video-by-style/assets/remotion-template/src/layout.js (Place)`

## Luật

- Kiểm vùng từng mặt đi qua và đường chuyển động của lớp phủ, kể cả lúc vào và ra. Xem dải khung sát điểm chuyển từ chính MP4 cuối. Khi không có khoảng trống ổn định, tách chữ khỏi ô hình hoặc giữ hình gốc và phụ đề. Khi thu khung giữ toàn cảnh, giữ hình sắc nét và chỉ hiện thẻ sau khi hình đã nhường chỗ.
- Lớp phủ (loại không toàn màn hình) **không chạm mặt + đầu + vai + ngực** của người nói; chỉ chạm tay, bụng hoặc nền thì được.
- **Máy chặn, không chỉ nhắc:** thành phần nào có vị trí mặc định cứng phải tự đọc `faces.js` và né vùng đầu (mặt kéo lên 60% chiều cao mặt cho tóc, trán), như `stitch-line.jsx`; bước chụp thử của phiếu việc chạy `check-face-coverage.py` trên đầu, giữa, cuối mỗi cảnh, đầu người bị đè quá 3% thì không qua bước (lỗi tập Ngày 1 kênh 4 phút, 04/12/2026: `references/common-errors.md`).
- Không có vị trí hay cỡ nào tránh được thì **không chuyển sang toàn màn hình, không làm mờ người**: người dựng xem ảnh chụp ở đầu, giữa và cuối cảnh, tìm khoảng trống thật (trần nhà, cửa kính, tường, khoảng trên đầu) rồi viết cảnh tự vẽ `drawing` có vị trí `o` (mẫu:
  `stitch-line.jsx` trong `assets/remotion-template/src/custom/`); rút gọn chữ cho vừa chỗ. Chỉ dùng toàn màn hình khi đoạn đó không có người trên hình (`noPerson: true`).
  **Lưu ý mã nguồn hiện tại (24/11/2026):** `face-position.py` (1 video) và `protect-overlay.py` (ghép) vẫn TỰ chuyển lớp phủ che mặt sang toàn màn hình theo quyết định cũ ngày 04/11; mã nguồn chưa đổi, chờ David quyết định trên Mac chính. Trong lúc chờ, người dựng đọc `placement.md` / `guard.md`, lớp nào báo "→ toàn màn hình" thì người dựng đặt lại vào khoảng trống thật như trên rồi chạy lại, không để công cụ tự chuyển. Các khối mở đầu (khối 06), khối cảnh minh hoạ (khối 07) và bảng khối nhắc "tự chuyển toàn màn hình" là đang mô tả mã nguồn này.
- Khung có nhiều người: không dùng `person-box` / `circle-box` (hai kiểu này chỉ giữ người đang nói); `side-card` hết chỗ sẽ tự thu vào ô nên phải chụp thử.
- Công cụ phát hiện khuôn mặt có thể bỏ sót người cúi đầu hoặc quay nghiêng: luôn kiểm ảnh chụp thử xem lớp phủ có đè lên ai không; bỏ sót thì thêm hộp của người đó vào `faces.js`.
- Lớp phủ (thẻ, chữ to, tên) tự **thu nhỏ còn 78 %** để thấy hình nhiều hơn; vị trí mặc định ngay trên dải phụ đề, mặt nằm thấp thì dời lên đỉnh vùng an toàn hoặc khoảng trống khác. Component vẫn được thiết kế trên dải gốc; `Place` đảm nhận vị trí.
- Tít ghim (highlight) che đầu người nói thì tự ẩn.
- Giữ lớp phủ cho một cảnh: `place: {full: false}` (1 video) · `keep: true` (OVERLAYS, ghép).
- Lệnh: với 1 video chạy `zsh edit-video-by-style/scripts/face-position.sh "$P"` sau mỗi lần sửa scenes.js; với ghép chạy `python3 -I edit-video-by-style/scripts/lift-frame.py "$P"` rồi `python3 -I edit-video-by-style/scripts/protect-overlay.py "$P"` sau mỗi lần sửa cut-list.js. Đọc bảng `checks/faces/placement.md` / `guard.md`.
- Bố cục do khối cảnh minh hoạ (khối 07) chọn; khối này đảm nhận thẻ tiêu đề mở đầu (highlight) và các lớp được chỉ định thủ công bằng `place`.
- Cảnh `emphasis` và `layout` không đi qua face-position.py: `emphasis-position.py` (được gọi trong face-position.sh) ghi **mọi người** trong khung + **người đang nói** vào `motion/src/faces.js`; `src/library/person-space.js` tìm khoảng trống quanh mọi người, emphasis.jsx / layout.jsx đặt đồ hoạ sát người đang nói, co cỡ theo chỗ trống, không đè lên ai. Khung dọc hẹp thì đặt dưới cằm; khung ngang không đặt dưới cằm.

## Làm mờ vùng riêng tư trên màn hình được quay
Video quay màn hình máy tính hay điện thoại: trước khi dựng, mở vài khung **cỡ lớn** và tìm thứ người ngoài không được đọc: đường link thư mục
Drive hay link chia sẻ riêng, danh sách tên phiên làm việc, tên người, số điện thoại, mật khẩu, token. Có thì làm mờ **đúng vùng đó** (giữ nguyên lời nói và phần còn lại của màn hình) bằng `edit-video-by-style/scripts/blur-private-areas.py` (bám màn hình quay cầm tay, cách khai báo ở đầu script), chạy trên `media/source-video.mp4` sau bước làm sạch. Kiểm bằng ảnh rải mỗi giây và phóng to chỗ máy lia.
Báo cáo và gói đăng ghi rõ đã làm mờ gì, còn gì vẫn đọc được.
