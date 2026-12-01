---
description: "Khối 01 chép lời bằng Whisper và hiểu video."
---

# Khối 01-transcription: Chép lời (Whisper) và hiểu video

**Dùng trong:** cả 4
**Đầu vào:** file video/tiếng
**Đầu ra:** checks/source/{transcript.srt, word-timestamps.srt, frame-sheet.jpg, khung-XX.jpg}
**Tham số hồ sơ:** —
**Sửa khối này thì chạy lại:** 02 (làm sạch đổi mốc thì chép lại trên bản sạch), 03, 13

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/check-environment.sh`
- `edit-video-by-style/scripts/analyze-video.sh`
- `edit-podcast/scripts/transcribe.sh`

## Cách làm

### Kiểm tra môi trường

```bash
zsh $SKILL/scripts/check-environment.sh
```
Thiếu gì thì xử lý theo lệnh script in ra. Homebrew cần mật khẩu máy tính thì Claude đưa lệnh cho người dùng tự chạy (không bao giờ tự nhập mật khẩu dù được cho). Mô hình Whisper 1,5 GB: Claude hỏi trước khi tải lần đầu.

### Hiểu video (bản sạch, đã đổi khung nếu có)
```bash
zsh $SKILL/scripts/analyze-video.sh "$P/media/source-video.mp4" "$P/checks/source"
``` Đọc `transcript.srt` (Whisper hay nghe nhầm tên riêng, thuật ngữ — tự sửa khi dùng làm chữ trên màn hình). Whisper bịa đặt câu ở đoạn không lời thì bỏ (shared-rules mục 1 "Nội dung").
**Nơi ồn (quán cà phê, ngoài trời), chép lại một đoạn để kiểm**: chép theo phân đoạn tối đa 20 s, `-mc 0` (không ngữ cảnh), **bản gốc trước, không lọc**; gặp câu ảo giác "Hãy subscribe cho kênh…" mới thử bản lọc dải tiếng (lọc trước làm ảo giác nhiều hơn). Bản dài chép một lượt có thể lặp một câu hàng chục lần ("Mình nó bị vướng quá nhiều" × 40) thì không dùng làm mốc. Mốc từng từ (`-ml 1`) lệch 0,5–2 s:
dùng để tìm câu, không dùng làm điểm cắt (khối 02 `break-points.py`) hay mốc phụ đề (khối 03 `check-caption-sync.py`).
**Tên riêng / thuật ngữ người nói giới thiệu hay "bật mí" là nội dung chính thì PHẢI hiện đúng tên đó** đúng lúc nói;
không chắc chính tả thì dùng cách Whisper nghe được (khớp mọi lần xuất hiện) và nêu trong báo cáo để người dùng sửa — không đổi thành cụm chung chung hay câu tự nghĩ ra ("Haruku" thành "ĐI BỘ MỖI NGÀY" thì minh hoạ sai ý).
Xem `frame-sheet.jpg` và vài `khung-XX.jpg` để biết:
mặt người nói nằm ở đâu, khoảng trống nào còn dùng được, nền sáng hay tối (ảnh hưởng độ dễ đọc của chữ).
Vị trí lớp phủ không cố định: khối tránh che người (khối 05) tự đặt từng cảnh tránh mặt (`face-position.sh`), không cần chỉnh `SAFE.overlayTop`.

