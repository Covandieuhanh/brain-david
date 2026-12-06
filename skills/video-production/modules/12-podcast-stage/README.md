---
description: "Khối 12 sân khấu podcast: tên tập, ý đang bàn, sóng âm theo người nói."
---

# Khối 12-podcast-stage: Sân khấu podcast: tên tập, ý đang bàn (TOPICS + PHẦN n), sóng âm theo người nói, nền lắng

**Dùng trong:** podcast, highlight từ podcast
**Đầu vào:** audio.wav, captions.js
**Đầu ra:** speakers.js, audio-envelope.js, STAGE/TOPICS trong scenes.js → background.mp4
**Tham số hồ sơ:** podcast: *
**Sửa khối này thì chạy lại:** 17 (render lại nen → podcast-background.py → export-final.py)

**File thật (code, một bản duy nhất):**
- `edit-podcast/scripts/{split-speaker-turns.py,split-speaker-turns-pyannote.py (pyannote),audio-envelope.py,podcast-background.py,stills-podcast.sh}`
- `edit-video-by-style/assets/remotion-template/src/components/stage.jsx`
- `edit-podcast/references/podcast-design.md`

## Cách làm

### Tách lượt người nói
```bash
PY=$(zsh $SKILL/scripts/install-python.sh)                     # lần đầu cài numpy vào venv dùng chung
$PY $SKILL/scripts/split-speaker-turns.py "$P"                      # pyannote tự đếm người (ghi số nếu biết chắc) → motion/src/speakers.js + checks/speakers.md
$PY $SKILL/scripts/audio-envelope.py "$P"                      # sóng âm → motion/src/audio-envelope.js
```
Claude đọc `checks/speakers.md`: đoạn `?` hoặc đoạn mà lời nói không khớp với người nói (câu hỏi ↔ câu trả lời) thì sửa `speaker` trong `speakers.js`.
Ranh giới đổi người nói đã được dời vào khoảng lặng thật. Sóng âm đổi màu theo người đang nói (cam = người 0, xanh = người 1).
Tên người nói: chỉ ghi khi có trong lời nói ("mình là…", "chào anh X") hoặc do David cung cấp — **không tự đặt nhãn**; không có tên thì `STAGE.speakers = []` (không hiện tên, chỉ hiện màu sóng âm) và Claude hỏi tên trong báo cáo.

### Kịch bản: sân khấu + cảnh
Claude viết trong `motion/src/scenes.js` theo `references/podcast-design.md`:
- `STAGE` là `{show, title, speakers: [{name, role}]}` — `show`: tên chương trình do David cung cấp (không có thì để trống, không hiện);
  `title`: ý chính của tập, trích từ lời nói; `speakers`: chỉ tên thật (mục trên), theo thứ tự người 0, 1 trong `speakers.js`.
- `TOPICS` là ý đang bàn ở giữa sân khấu, **phủ kín cả tập** (đổi thưa, mỗi 40–90 s theo ý lớn, mốc là lúc bắt đầu ý), 2 dòng (`'DÒNG 1\nDÒNG 2'`), tối đa 5 từ/dòng, trích từ lời nói. Tự ẩn khi có thẻ/chữ lớn.
- **Màn hành động + màn chốt:** câu người nói nêu việc người nghe làm được thì dùng `action` (khung dọc) hoặc `card` có icon (khung ngang — `action` chỉ có bản dọc); cảnh cuối luôn là `{id: 'closing', type: 'callToAction', start: <thời lượng − 4>, end: <thời lượng>, props: {text, kind}}` (ô câu chốt giữa sân khấu; `text` là nguyên văn câu David nói cuối tập — khối 08).
- `SCENES`: không có `hook` mở đầu (khối 06); cảnh theo lời nói, một màn một ý, một hình; hình phủ theo nội dung, tổng thời lượng phủ hình là kết quả để đo, không phải chỉ tiêu (`edit-podcast` luật riêng). Thẻ/chữ lớn tự đặt ở vùng giữa sân khấu (`PODCAST_FRAME.ov` trong podcast-frame.js).
- Cảnh toàn màn hình phải kết thúc nội dung phía trên dải phụ đề + thanh thời gian (dọc y < 1240, ngang y < 900 — `PODCAST_FRAME.contentBottom`).
Claude ghi `$P/scene-plan.md` (bảng cảnh + TOPICS).

