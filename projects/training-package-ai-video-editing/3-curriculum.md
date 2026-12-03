---
description: "Gói 1 dựng video bằng AI, phần 3 giáo trình 8 bài: mục tiêu, nội dung, thực hành, bài tập, tiêu chí nghiệm thu."
---

# 3. Giáo trình: 8 bài dựng video bằng AI trên máy tính

Mỗi bài: **Mục tiêu · Nội dung · Thực hành · Bài tập · Tiêu chí nghiệm thu**. Học viên làm trên tư liệu thật của mình. Biểu mẫu dùng trong bài: [form-set/](form-set/README.md).

Liên kết slide thuộc tài khoản Claude cũ (13/11/2026). Bản xem trên máy, đủ ảnh và ghi chú trainer: `~/Documents/1-career/training-package-ai-video-editing/slide-preview/` (mở `lesson-1.html` … `lesson-8.html`). Bản PowerPoint đủ bộ ở `~/Documents/1-career/training-package-ai-video-editing/slide-pptx/`: bài 0 tổng quan gói (quy trình, lộ trình, phiếu) · bài 1–8 · bộ biểu mẫu · ghi chú trainer (docx). Cách xuất và luật để mở được trên Mac: `slide/export-pptx/README.md`. Đổi tài khoản thì trainer dựng lại slide từ mã trong `slide/` và ảnh trong thư mục bản xem.

| Bài | Tên | Buổi | Biểu mẫu | Slide |
|---|---|---|---|---|
| 1 | Cài máy và trợ lý AI | 1 | 01 | [mở](https://claude.ai/artifact/J3Ms717XmQaVLkct7ALy5S) |
| 2 | Giao việc dựng cho AI | 1 | 02, 03 | [mở](https://claude.ai/artifact/RSwNZtbg9GK5L7ggiE8xyT) |
| 3 | Nạp và hiểu tư liệu | 2 | 03 | [mở](https://claude.ai/artifact/R2jWhU5ZVEQ5BuBrajxUy6) |
| 4 | Dựng thô và làm sạch | 2 | 03 | [mở](https://claude.ai/artifact/CBS19PZsp15nk9kEUuQC5j) |
| 5 | Phụ đề và chữ | 3 | 03 | [mở](https://claude.ai/artifact/3JkFmyR2t9Nrxa5sLStxYp) |
| 6 | Đồ hoạ, hình minh hoạ, nhạc | 3 | 03 | [mở](https://claude.ai/artifact/3MAMPHC6g57VmXR96KjzHL) |
| 7 | Xuất nhiều khung, clip ngắn, ảnh bìa | 4 | 03 | [mở](https://claude.ai/artifact/E2RDkK8zJazG9c3ihTptY3) |
| 8 | Chạy một mạch và tự sửa SOP | 4 | 02, 04 | [mở](https://claude.ai/artifact/Luevn8uyBp7AgeoxbAg1yL) |

---

## Bài 1 · Cài máy và trợ lý AI
- **Mục tiêu:** máy học viên có đủ công cụ, AI chạy được lệnh.
- **Nội dung:** trợ lý AI chạy lệnh khác AI trò chuyện thế nào; vai trò ffmpeg, Whisper, Remotion; để AI tự cài và giải thích từng lệnh; an toàn: AI hỏi trước khi xoá, học viên không đưa mật khẩu.
- **Thực hành:** cài theo biểu mẫu 01, chạy kiểm tra.
- **Bài tập:** học viên tự mở lại AI, yêu cầu AI chép lời một file 10 giây.
- **Tiêu chí nghiệm thu:** ffmpeg, Whisper chạy được; AI chép lời được.

## Bài 2 · Giao việc dựng cho AI
- **Mục tiêu:** học viên biết giao việc cho AI để ra đúng ý.
- **Nội dung:** giao việc cho AI như giao cho một người trong đội: nói mục tiêu trước (video để làm gì, cho ai xem, xem xong họ làm gì), rồi kế hoạch và quy trình, công cụ chọn sau cùng; quy trình rõ thì AI mới làm đúng; thư mục làm việc và cách đặt tên tập; quy trình vận hành chuẩn (SOP, biểu mẫu 02): phong cách, luật, 8 bước; câu giao việc rõ: tư liệu gì · ra gì · khung nào · dài bao nhiêu; xem kết quả, phản hồi từng điểm.
- **Thực hành:** chép biểu mẫu 02 vào thư mục, điền phong cách, cho AI dựng video thử 30 giây từ bộ tư liệu thử.
- **Bài tập:** đổi một dòng phong cách (màu chữ, cỡ phụ đề), dựng lại, so sánh hai bản.
- **Tiêu chí nghiệm thu:** đổi SOP thì video đổi đúng.

## Bài 3 · Nạp và hiểu tư liệu
- **Mục tiêu:** AI "nghe" và "xem" được tư liệu trước khi cắt.
- **Nội dung:** đo độ dài, khung, chất lượng; chép lời có mốc thời gian, soát tên riêng; chụp khung hình rải đều để AI xem cảnh; nhiều clip thì xếp theo thời gian hay theo mạch.
- **Thực hành:** nạp tư liệu thật của học viên, AI ra lời chép + danh sách cảnh.
- **Bài tập:** một bộ tư liệu khác loại (vlog / quay màn hình).
- **Tiêu chí nghiệm thu:** có lời chép đúng + danh sách cảnh cho 2 bộ tư liệu.

## Bài 4 · Dựng thô và làm sạch
- **Mục tiêu:** từ tư liệu ra bản dựng thô xem liền mạch, hình tiếng sạch.
- **Nội dung:** kế hoạch sản xuất (dòng thời gian) và cách duyệt nhanh; cắt lặng, câu hỏng; ghép nhiều cảnh, chuyển cảnh đơn giản; xoay, cắt khung, sáng màu nhẹ; giảm ồn.
- **Thực hành:** AI viết kế hoạch, học viên duyệt, AI dựng thô.
- **Bài tập:** dựng thô video thứ hai.
- **Tiêu chí nghiệm thu:** 2 bản dựng thô học viên thấy xem liền mạch.

## Bài 5 · Phụ đề và chữ
- **Mục tiêu:** chữ đúng, đọc kịp, không che.
- **Nội dung:** phụ đề 5–8 chữ mỗi lần, vị trí an toàn từng khung; chữ nhấn lấy đúng lời; kiểu chữ, màu, viền dễ đọc; sửa chữ sai nhanh.
- **Thực hành:** thêm phụ đề + 3 chữ nhấn vào video 1.
- **Bài tập:** làm cho video 2, tự soát chính tả.
- **Tiêu chí nghiệm thu:** phụ đề đúng ít nhất 98% chữ, không che chủ thể.

## Bài 6 · Đồ hoạ, hình minh hoạ, nhạc
- **Mục tiêu:** video sinh động mà không rối.
- **Nội dung:** khi nào cần đồ hoạ; biểu tượng, ảnh có quyền dùng, khung trình bày bằng Remotion; mỗi video ít kiểu hiệu ứng; nhạc miễn phí bản quyền, thấp dưới giọng, chuẩn âm khoảng −14 LUFS.
- **Thực hành:** thêm 2–3 hình minh hoạ + nhạc cho video 1.
- **Bài tập:** làm cho video 2.
- **Tiêu chí nghiệm thu:** 1 video hoàn chỉnh học viên chấp nhận dùng.

## Bài 7 · Xuất nhiều khung, clip ngắn, ảnh bìa
- **Mục tiêu:** một lần dựng ra đủ file cho mọi nơi đăng.
- **Nội dung:** ngang 16:9, dọc 9:16 bám chủ thể, vuông; cắt clip ngắn mỗi clip một ý trọn; ảnh bìa từ khung hình của chính video; dung lượng, định dạng xuất; AI tự chụp khung kiểm lỗi.
- **Thực hành:** từ video 1 xuất bản ngang + dọc + 1 clip ngắn + ảnh bìa.
- **Bài tập:** làm cho video 2.
- **Tiêu chí nghiệm thu:** đủ bộ file đúng khung, không lỗi.

## Bài 8 · Chạy một mạch và tự sửa SOP
- **Mục tiêu:** học viên giao một câu, AI dựng trọn; hệ thống tốt lên sau mỗi video.
- **Nội dung:** một câu giao việc chạy đủ 8 bước; phản hồi thì AI sửa video + sửa đúng một câu trong SOP; dọn máy (giữ gốc + bản cuối).
- **Thực hành (nghiệm thu):** học viên tự dựng 1 video từ tư liệu mới, trainer chỉ xem.
- **Bài tập:** dựng video số 3, số 4.
- **Tiêu chí nghiệm thu:** 1 video tự dựng không cần trainer + **4 video đã dựng** thì xong gói.
