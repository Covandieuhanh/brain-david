---
description: "Khối 03 phụ đề: video dài hộp đầy câu, video dọc cụm 5–8 chữ cỡ 58."
---

# Khối 03-captions: Phụ đề: dài = hộp tối đầy câu; ngắn = cụm 5–8 chữ cỡ bằng chữ thẻ, màu theo nghĩa; mỗi lúc một chỗ chữ

**Dùng trong:** cả 4
**Đầu vào:** checks/source/word-timestamps.srt + transcript.srt
**Đầu ra:** motion/src/captions.js (mọi loại video, khuôn dựng duy nhất)
**Tham số hồ sơ:** chung: captions.*
**Sửa khối này thì chạy lại:** 17 (render lại lớp captions)

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/captions.py`
- `edit-video-by-style/assets/remotion-template/src/caption-styles.js (một nguồn)`
- `edit-video-by-style/assets/remotion-template/src/components/captions.jsx`

## Cách làm

**Phụ đề đầy đủ** — luôn có: toàn bộ lời nói, đúng từng chữ, chạy suốt video. Kiểu phụ đề theo loại video: `shared-rules.md` mục 3.
```bash
python3 -I $SKILL/scripts/captions.py "$P"          # checks/source/word-timestamps.srt + transcript.srt → motion/src/captions.js (nháp)
``` Đọc lại TỪNG dòng trong `captions.js`, sửa thủ công:
- **Chính tả** lỗi Whisper (tên riêng, từ nghe nhầm như "tư giãn" thành "thư giãn"; từ địa phương của David như "lôm côm" thì Whisper thường nghe thành "lung cốm"). Giữ nguyên lời: không rút gọn, không diễn đạt lại, giữ cả "thì", "là", "cái".
- **Câu bị mất / câu bịa đặt**: script bỏ câu kiểu "Hãy subscribe cho kênh…"; nếu chỗ đó người nói có nói thật (ví dụ: "Xin chào" cuối video) thì đối chiếu `checks/cleanup/transcript.srt` (lần chạy khác) và `loudness.txt` rồi thêm thủ công.
- **Khớp tiếng, không chỉ đúng chữ** (phụ đề đúng chữ vẫn có thể lệch hàng chục giây ở chỗ lời người kia chen vào không có phụ đề, và chỉ lộ ra sau render): trước render đầy đủ chạy `python3 -I $SKILL/scripts/check-caption-sync.py <video> <captions.json> [--from --to] [--fix <ra.json>]` (≈ 45 s mỗi phút video, chạy nền).
  Lệch > 3 s = P0, sửa bằng `--fix` (chỉ thay dòng lệch lớn); lệch 1,5–3 s dồn một chỗ thì nghe lại. Cắt bản theo hướng / clip từ phụ đề bản dài: chép lời lại chính đoạn ghép (không nhạc) rồi canh mốc theo đó.
- **Chỗ ngắt dòng**: không tách đôi từ ghép ("chia | sẻ", "giải | trình"); ngắt trước từ nối (thì, là, nhưng, mà…).
Lớp motion graphic có chữ đang hiện thì phụ đề ẩn đúng khoảng đó (captions.jsx `HELD_SCENES`). Highlight: phụ đề chia dòng bằng quy hoạch động — ngắt ở hết câu / dấu phẩy / trước từ nối, không ngắt sau "rất, của, là, những…".
Phụ đề nằm trong dải 140 px ở **đáy vùng an toàn**; cảnh toàn màn hình chừa trống dải này (vị trí lớp phủ: khối 05). Render tự động (`captions` xuất ra `captions.mov`, đè trên cùng ở bản cuối).

## Từ cụm màu nhấn đến chuyển động (quy trình dựng video tự quay, mã B6)

**Chọn cụm nhấn là bước bắt buộc** (David duyệt 30/11/2026, sau video IMG_3544 không có điểm nhấn nào theo lời): sau khi sửa chính tả phụ đề, người dựng đọc lại cả lời và chọn cụm then chốt mà người xem cần chú ý (con số, so sánh, kết quả, tên giải pháp, câu chốt ý), khoảng 2 đến 4 cụm mỗi phút lời, ghi nguyên văn vào `highlights` của dòng phụ đề. Công cụ kiểm cảnh (`review-scenes.mjs`) chặn video người nói có ít hơn khoảng 2 cụm nhấn mỗi phút.

Các cụm tô màu nhấn trong `highlights` là điểm nội dung cần nhấn bằng hình. Chọn cụm đáng nhớ, rồi dùng mốc lời của từng lần xuất hiện để chọn hiệu ứng hoặc chuyển động giúp người xem nhận ra ý. Ghi cụm nguyên văn trong `props.captionFocus` của cảnh, ví dụ `captionFocus: ['giải quyết nỗi đau']`. Một cảnh có thể dẫn mắt qua nhiều cụm liên quan nếu các nhịp vào bám đúng từng mốc lời. So tác dụng ở mỗi mốc khi phát MP4 cuối theo khối dựng và kiểm tra (khối 17).

Giữ một điểm đọc. Nếu chuyển động đã mang cụm chữ lên hình, phụ đề nhường theo quy tắc chung. Với chuyển động bằng hình không có chữ, giữ phụ đề tô màu nhấn để hình và lời bổ sung nhau. Chọn kiểu theo ý, hình nguồn và mẫu đã đo.

## Bảng tự sửa chữ (David tự sửa chữ, không tốn lượt Claude)
Áp dụng dự án có `motion/src/scenes.js` (làm video, podcast, clip podcast dọc). Dự án ghép cũ (`cut-list.js`, khuôn đã lưu trữ) chưa có: sửa qua Claude.
```bash
node $SKILL/scripts/on-screen-text.mjs export "$P"          # → $P/on-screen-text.txt: chữ từng cảnh, ý đang bàn, phụ đề
# David mở file, sửa phần sau dấu | rồi lưu
node $SKILL/scripts/on-screen-text.mjs apply "$P"           # ghi vào scenes.js / captions.js, tự soát cảnh, báo cảnh cần render
node $SKILL/scripts/on-screen-text.mjs apply "$P" --render  # render đúng các cảnh chờ + xuất lại final-video.mp4
```
- Bản sao lưu nằm ở `checks/before-text-fix/`. Chữ đổi ở cả bảng lẫn kịch bản, dòng bị xoá / để trống, hoặc không xác định chắc chỗ sửa thì script **không ghi gì**, liệt kê để hỏi.
- Claude sửa kịch bản sau khi xuất bảng thì xuất lại bảng. Phụ đề vẫn giữ đúng lời đã nói (luật "không bịa").
- Claude không tự chạy `--render` khi David chưa yêu cầu. Chỉ đổi chữ, không đổi mốc: chữ dài hơn nhiều thì chụp thử cảnh đó.
- Đồng bộ `highlights` (từ tô màu của phụ đề) không tự đổi: sửa đúng từ đang tô thì nhờ Claude.
