---
description: "Hồ sơ tham số chung cả 4 loại video: khoá, ý nghĩa, nguồn."
---

# Hồ sơ chung (cả 4 loại)

| Khoá | Ý nghĩa | Nguồn |
|---|---|---|
| `two_states` | **false** = bố cục tự cân theo `layout-design/` (không chế độ 2 trạng thái) | David |
| `captions.*` | video ngắn (tối đa `short_max_seconds`): cụm tối đa `short_max_words` chữ (đẹp nhất 5–8), cỡ `short_font_size` = 58 bằng chữ thẻ, tối đa `short_max_characters` ký tự (2 dòng) | David |
| `illustration_scene.*` | nhịp hiện / ẩn (thẩm mỹ): giữ ít nhất `hold_after_seconds` (mặc định 1,5 giây: nói xong, chữ và hình ở lại thêm 1–2 giây nếu không đè lên nội dung khác hoặc cảnh kế tiếp) sau khi phần tử cuối hiện xong (+`hold_per_word_seconds`/chữ vượt 3) — thư viện `hold-scene.js`. Không trần độ dài cảnh, không giới hạn số chữ nhãn | Mayer (thừa chữ), Pháp Hoà; Kurzgesagt, Vox, phụ đề Netflix |
| `music.*` | bảng tuyến nội dung → bài (bắt buộc `project.route`), mức cân từng bài `music.level`, chuẩn âm lượng chung (nhạc khoảng 23 dB dưới giọng, cả bài −14 LUFS — khối 09) | David; Hieu Nguyen, Have A Sip, 3 clip "Đi trainer" |
| `youtube.*` | video > 180 s đăng YouTube: màn kết 20 s; > 600 s: teaser 15–25 s | 11/30 video dài Việt có màn kết |
| `thumbnail.*` | dòng chính tối đa 5 chữ, tối đa 2 tầng chữ; chữ được viết lại nhưng chỉ nói điều có trong video | khuôn A, B, C, D1, D2 ở tiêu chuẩn đóng gói `../modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa", đoạn "Khuôn ảnh"; kiến thức Aprilynne Alter |

Các khoá giới hạn tối đa bắt buộc về bố cục (`full_screen_max_seconds`, `mat_hien_min`, `mat_do_canh_s`) không dùng: code thiếu khoá thì không chặn.
