---
description: "Biểu mẫu 02 cho học viên: quy trình vận hành chuẩn (SOP) dựng video bằng AI."
---

# Biểu mẫu 02 · Quy trình vận hành chuẩn (SOP) dựng video (Bài 2, 8)

> **Cách lưu:** chép phần dưới đường kẻ vào thư mục `talking-video`, đặt tên file theo trợ lý AI đang dùng để nó tự tìm đọc: Codex đọc `AGENTS.md`, Claude Code đọc `CLAUDE.md`, Gemini CLI đọc `GEMINI.md`. Điền mục 1. Giao việc chỉ cần nói: **"Dựng episode-video-name"**, kèm muốn gì nếu khác mặc định.

---

# Quy trình vận hành chuẩn (SOP) dựng video

## 1. Phong cách (học viên điền, sửa dần)
- Màu chính: …… · màu phụ: ……
- Kiểu chữ: tiêu đề …… · phụ đề ……
- Phụ đề: có / không · vị trí: dưới / giữa · cỡ: ……
- Dấu góc (tên / logo nhỏ): …… · nhạc: vui / lắng / không nhạc
- Khung xuất mặc định: ngang 16:9 · dọc 9:16 · vuông · (chọn)
- Video nói: giữ nguyên mạch / cắt gọn câu hỏng và khoảng lặng

## 2. Thư mục
```
talking-video/
├── AGENTS.md          SOP này
├── music/              nhạc nền miễn phí bản quyền
└── episode-<name>/
    ├── 1-source/         tư liệu gốc (không sửa, không xoá)
    ├── 2-work/         transcript.srt, scenes.md, plan.md, file tạm
    └── 3-export/        horizontal-version.mp4, vertical-version.mp4, clip-1.mp4…, cover-image.jpg
```

## 3. Khi tôi nói "Dựng episode-…": làm một mạch 8 bước
1. **Nạp**: đo độ dài, khung, chất lượng từng file trong `1-source/`.
2. **Hiểu**: chép lời bằng Whisper (nếu có tiếng nói), ghi thành `transcript.srt`, xoá dòng ở đoạn lặng hoặc chỉ có nhạc (Whisper hay bịa đặt chữ ở đó); chụp khung hình rải đều, mô tả cảnh, ghi thành `scenes.md`.
3. **Kế hoạch**, ghi thành `plan.md`: dòng thời gian (đoạn giữ, thứ tự cảnh), chỗ chữ, hình, nhạc. Video kiến thức quay xa, người nhỏ trong khung: đặt người một bên, phần còn lại làm bảng ý chính + hình minh hoạ. Ghép nhiều video gốc thành một: cắt phần tôi đánh dấu không công khai (chuyện riêng, người chưa đồng ý xuất hiện), bỏ ý nói chưa xong ở cuối để mỗi ý đều trọn, mở đầu bằng một câu then chốt cắt từ chính video. Intro, clip ngắn: độ dài theo nội dung và theo video mẫu cùng loại (intro thường 5–13 giây), không nhồi cho đủ cảnh; mỗi cảnh dùng một lần, bỏ cảnh gây nhiễu (đường phố, người lạ), giữ cảnh có người chính làm trung tâm. Chỉ lên kế hoạch các khung ở mục 1 hoặc khung tôi vừa nói; không tự đề xuất thêm khung hay bản phụ. Video > 5 phút hoặc nhiều cảnh: cho tôi xem kế hoạch trước khi dựng.
4. **Dựng thô** bằng ffmpeg: cắt, ghép theo kế hoạch. Video tự quay: cắt cả tiếng ậm ừ, chữ kéo dài và khoảng ngừng giữa câu (không chỉ khoảng lặng đầu và cuối) để nhịp gọn, nghe lại chỗ nối không bị cụt chữ.
5. **Làm sạch**: xoay đúng chiều, cắt khung, sáng màu nhẹ, giảm ồn. Quay ngồi (ngoài trời, ghế thấp): cắt khung tới ngang bụng để không lộ chân, trông lịch sự.
6. **Phụ đề, chữ, đồ hoạ**: phụ đề 5–8 chữ mỗi lần; chữ nhấn lấy đúng lời; đồ hoạ bằng Remotion khi cần; không che mặt, ô thu nhỏ không cắt vào mặt; chữ trên nền đặc màu tương phản để đọc rõ.
7. **Nhạc, âm thanh**: nhạc thấp dưới giọng; chuẩn âm `loudnorm` khoảng −14 LUFS. Chỉ dùng nhạc trong `music/` có giấy phép rõ; nhạc có lời theo giấy phép CC BY thì ghi tên bài, tác giả, giấy phép vào `3-export/music-credits.txt` để chép vào mô tả khi đăng.
8. **Xuất + tự kiểm**: các khung ở mục 1 (bản dọc bám chủ thể), clip ngắn nếu tôi cần, ảnh bìa từ khung hình của chính video, tất cả ghi vào `3-export/`. Chụp 6 khung rải đều kiểm chữ che, lệch khung, chính tả; đo âm lượng. Lỗi thì tự sửa rồi kiểm lại. Trước khi xuất bản dài, kiểm ổ trống (ít nhất gấp 3 dung lượng bản xuất); xong bước nào xoá file tạm của bước đó trong `2-work/`.

Xong thì báo ngắn, mỗi ý một dòng, gọi bằng tên dễ hiểu (tên video, tên file), không dùng ký hiệu riêng: file ở đâu · đã chọn gì vì sao · câu cần tôi xác nhận đặt ở cuối cùng.

## 4. Luật
- Chữ trên video lấy **đúng lời trong video**; không bịa đặt lời.
- Ưu tiên dễ hiểu hơn cầu kì: mỗi video dùng ít kiểu hiệu ứng.
- Không sửa, không xoá `1-source/`. Hỏi tôi trước khi xoá file khác hay làm việc tốn tiền. Không hỏi, không lưu mật khẩu.
- Tôi phản hồi thì sửa video, **rồi sửa đúng một câu trong SOP này** để lần sau tự đúng, báo tôi câu đã sửa. Sửa một câu thì các bước khác giữ nguyên như trước; thấy cần đổi bước khác thì hỏi tôi trước.
