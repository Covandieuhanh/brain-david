---
description: "Hồ sơ tham số loại highlight: hình mẫu chính, nhịp cắt, thẻ."
---

# Hồ sơ: Highlight

**Hình mẫu chính:** clip Have A Sip (cắt qua lại khách–người dẫn 2–3 s, chip show + lịch, thẻ "nghe bản full") và Sao Việt 24H (khung 0
= ảnh bìa, phụ đề nhịp chữ, tư liệu); quốc tế DOAC / Jay Shetty (thẻ tiêu đề tiền cược). Báo cáo: `cut-highlights/references/learn-from-20-vietnamese-highlights.md`.

| Khoá | Ý nghĩa |
|---|---|
| `silence_cut.*` | lặng trong câu ít nhất `within_sentence_min_seconds` rút còn 2×`keep_seconds`; lùi/thêm `sentence_edge_seconds`; gộp câu liền tối đa `join_sentence_gap_seconds`; lặng chèn sau câu hỏi kêu gọi |
| `alternating_zoom` | đoạn xen kẽ phóng ở điểm cắt — **1.0 = tắt** (shared-rules mục 2 "Nhịp"); > 1 chỉ khi David yêu cầu |
| `pinned_title` | dải tiêu đề ghim suốt clip — **false** (thêm chữ thứ 3 trên người, dọc mỗi lúc ít thứ); bật từng clip `"pin": true` |
| `end_card_seconds` · `final_screen_seconds` · `channel_end_screen` | thẻ cuối dẫn về bản đầy đủ — chỉ dùng khi xuất dọc dài; video dọc ngắn không thẻ cuối |
| `main_speaker_music` | mức nhạc mẫu podcast đồ hoạ dọc (thấp hơn giọng khoảng 23 dB) |
| `reaction_seconds` | cảnh phản ứng người nghe |
