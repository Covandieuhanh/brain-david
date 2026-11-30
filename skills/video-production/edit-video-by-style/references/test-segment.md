---
description: "Quy trình dựng đoạn xem trước (mã B5): dựng một đoạn thử ngắn để David xem cách trình bày mới trước khi dựng cả video (không render lại cả video)."
---

# Đoạn thử trước khi dựng cả video (cây quy trình lá B5)

**Khi nào dùng:** David nói "render một đoạn ngắn cho tôi xem", "đừng render cả video vội"; hoặc khi vừa đổi luật thẩm mỹ, kiểu cảnh lớn mà
video dài (đủ dài để việc dựng cả bản tốn nhiều công sức, Claude tự cân nhắc) — Claude dựng đoạn thử trước, tự xem và soát, rồi dựng luôn cả video; chỉ dừng chờ khi David yêu cầu xem trước.

**Đầu vào:** dự án gốc đã làm sạch, đã có phụ đề được rà soát chữ (`media/source-video.mp4`, `motion/src/captions.js`).
Trong các lệnh dưới: `SKILL=<repo bộ não>/skills/video-production/edit-video-by-style` (giống nhau với mọi AI).

## Các bước
1. **Chọn đoạn ngắn trọn vẹn ý, thể hiện rõ thay đổi nhất** (không cố định số giây, thường 1–2 phút — `shared-rules.md` mục 8): đoạn có mật độ ý cao, có nhiều ý cần hình liền nhau (để thấy được nhiều cách trình bày và chuyển
   cảnh khác nhau). Mốc đầu / cuối trùng với đầu / cuối câu trong phụ đề.
2. **Cắt thành dự án thử:** lập kế hoạch tách một video, tên bắt đầu bằng `thu-`, chạy
   `python3 -I $SKILL/scripts/split-video.py ke-hoach-thu.json` (`references/split-by-direction.md` mục 3) — kết quả nằm ở `~/Movies/videos/<mã video gốc>/<ngày>-thu-<tên>/`.
3. **Dựng như video thật:** chẩn đoán, mở kho hình mẫu để chọn cách trình bày cho từng ý, ghi `Nguồn kho:` (`layout-design/selection-guide.md` bước 4d);
   mỗi cảnh ghi nguồn trong `scenes.js`; thay đổi hiệu ứng vào / ra giữa các cảnh.
4. **Rà soát:** `review-scenes.mjs` → `scene-check-images.sh` → xem lưới ảnh: không che ai, chữ đọc được; sửa rồi chụp lại.
5. **Render đoạn thử:** `render-layers.mjs` → `export-final.py` (không teaser); làm bản dung lượng nhỏ dưới 30 MB.
6. **Gửi David** bản dung lượng nhỏ + bảng ngắn "giây · cảnh · cách làm · học từ đâu · hiệu ứng vào", rồi dừng, chờ David duyệt hoặc góp ý.
   Khi có góp ý thì Claude sửa skill đúng chỗ và làm lại đoạn thử; khi được duyệt thì Claude mới dựng cả video với cách đã duyệt.

## Điểm duyệt
- Không có Đ1: Claude tự chọn đoạn thử thấy rõ thay đổi nhất, ghi đoạn nào và cách trình bày trong tin giao.
- **Dừng sau bước 6**, chờ David xem đoạn thử (David yêu cầu xem trước nên đây là chỗ dừng của lá); chưa duyệt thì không dựng cả video. Lời David nói rõ "làm luôn cả video" thì không dừng ở đây.

## Tiêu chí nghiệm thu
- David nhận đoạn thử (bản dung lượng nhỏ dưới 30 MB) kèm bảng cảnh, và đã nói duyệt hay sửa.
- Cả video chưa bị render lại khi David chưa duyệt đoạn thử.

## Kiểm gì
- Mỗi cảnh dùng một cách trình bày khác nhau lấy từ kho (trừ các ý giống nhau), có tên nguồn.
- Âm lượng đạt chuẩn khối 09 (−14 LUFS) như video thật.
