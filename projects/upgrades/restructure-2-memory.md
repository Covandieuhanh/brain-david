---
description: "Tái bản 2 (10/11), phần dọn ghi nhớ memory: gộp, bỏ, chuyển vào lưu trữ."
---

# Tái bản 2 — dọn ghi nhớ `knowledge-base/memory/` (10/11/2026)

File này ghi phiên con "ghi nhớ" của đợt tái bản 2. Phiên này chỉ sửa `knowledge-base/memory/`. Ghi nhớ là sổ: phiên giữ ngày và lời David; bỏ câu đã hết hiệu lực
khỏi phần "làm thế nào", chuyển lịch sử ngắn vào **Why**. Khi gộp ghi nhớ, bản cũ được chuyển vào `archive/` (không xoá).

**Trước:** 41 ghi nhớ đang dùng (cộng 2 trong `archive/`). **Sau:** 37 đang dùng (cộng 6 trong `archive/`). Kiểm tra: mọi dòng `MEMORY.md` trỏ tới file có thật, mọi file đều có dòng, ghi nhớ đang dùng không còn `[[…]]` trỏ vào ghi nhớ đã gộp.

## Bảng ghi nhớ

| Tên | Nội dung chính | Trạng thái |
|---|---|---|
| quy-tac-cong-cu-cai-dua-vao-skill | Công cụ David cài (pyannote…) là để cải tiến skill, nên tích hợp và giữ cách cũ để dự phòng | giữ (xem Chéo bộ 1) |
| rule-suggestions-for-david-to-choose | Claude gợi ý, David chọn; "làm đi" không chốt lựa chọn; ngoại lệ: highlight, làm lại video cũ | giữ |
| rule-learning-is-additive | Học mẫu chỉ bổ sung, giữ chặn cũ; khung mới chụp đủ lớp; điểm vào là `analyze-reference-video` | giữ |
| rule-results-over-speed | Kết quả quan trọng hơn tốc độ; bước cần render thì chờ; muốn rút ngắn thì trao đổi | giữ |
| rule-do-not-run-davids-tasks | Không tự Chạy tiếp/Duyệt/Làm lại việc David tạo; việc thử đặt tên `thu-…` | giữ (xem Chéo bộ 2) |
| rule-davids-content | Nội dung là của David, skill phụ trách hình; học kênh lớn ở nhịp và cách trình bày | sửa: nhận phần gộp từ video-viewer-centered |
| rule-edit-in-place-republish | Sửa trực tiếp câu luật; tái bản toàn bộ trong một đợt khi công cụ đo cảnh báo | giữ |
| rule-test-with-short-segment | Thử skill video bằng một đoạn trọn một ý | giữ (xem Chéo bộ 3) |
| rule-ask-yourself-when-unclear | 6 tín hiệu để tự dừng lại hỏi | giữ |
| knowledge-base-naming-convention | Tên tiếng Việt không dấu, chữ thường, gạch nối | giữ |
| knowledge-base-github-source-of-truth | GitHub là bản gốc; đồng bộ 2 chiều; repo, lệnh "cập nhật não" | giữ |
| knowledge-base-profile-and-filter | Đường dẫn hồ sơ, bộ lọc, channel.json, sổ danh mục, đăng mạng xã hội | giữ |
| device-folder-layout | Bố cục thư mục Mac chính | giữ nguyên (may-) |
| device-documents-cleanup-2026-11-07 | Dọn Documents 07/11 | giữ nguyên (may-) |
| video-standard-version-2026-11-06 | 5 video chuẩn, samples.json 5 mẫu | giữ |
| video-bo-app | Bỏ app dựng video 10/11; dựng trong phiên | giữ (xem Chéo bộ 4) |
| video-self-balancing-layout | Bỏ số cố định; tránh mọi người, bám người nói; khung gốc `layout-design/` | sửa: điểm 1 (chỉ học trình bày, không chép màu/font) đã lỗi thời từ 10/11 → viết lại theo luật hiện hành, lịch sử chuyển vào Why; link chuẩn âm → nhạc |
| video-only-own-footage | Hình bìa chỉ lấy từ chính video đó | giữ |
| video-verbatim-text | Chữ trên video là nguyên văn; không tít tự rút, không số chạy | sửa liên kết (luon-co → motion-ke-chuyen) |
| video-loudness-standard | Nhạc khoảng 23 dB dưới giọng, −14 LUFS | gộp vào video-music-by-track |
| video-transfer-via-drive | Drive covandieuhanh, source-footage / deliverables theo tập | sửa: dòng "Liên quan:" trống → thêm liên kết |
| video-short-clip-standalone | Clip ngắn đứng độc lập, bốn câu | giữ |
| video-long-no-cut | Video dài không cắt | giữ |
| video-vertical-main-text-sample | Mẫu podcast dọc: chữ chính thay phụ đề, 3 clip Đi trainer là mẫu | sửa: bỏ "màn hình cuối 3 giây" khỏi phần hiện hành (đã bỏ 10/11), giữ lịch sử ngắn; link → shared-identity |
| video-vertical-short-no-bar | Video dọc ngắn không thanh thời gian, không thẻ cuối | gộp vào video-shared-identity |
| video-clarity-over-fancy | Hiểu hơn cầu kì; bỏ chữ sau người / bóng người | giữ |
| video-no-hyperframes | Giữ Remotion, không cài HyperFrames | giữ (bản luật `layout-design/README.md` trỏ tên này) |
| video-no-technical-labels | Không đặt nhãn ×1,6 / slow-mo trên video | giữ |
| video-khong-tu-render | Có góp ý thì sửa skill, không tự render | giữ |
| video-kien-truc-skill | Kiến trúc bộ skill video | sửa: 20 khối (00–17, 19, 20), `check-sample.py` 5 mẫu; link viewer → luat-noi-dung |
| video-redo-old-videos | Làm lại video kênh cũ: bỏ lời chào, tít cũ, chữ in | giữ |
| video-luon-co-motion-graphics | Mọi video có điểm nhấn, nhiều loại | gộp vào video-motion-ke-chuyen |
| video-motion-ke-chuyen | Motion kể chuyện, vẽ tiếp; mọi bước AI sáng tạo trong khung | sửa: nhận phần gộp; "chỉ giữ nền, màu chủ đạo, biểu tượng" → chữ ký nhận diện (theo 10/11) |
| video-movies-xep-theo-tap | ~/Movies xếp theo tập | giữ |
| video-viewer-centered | Người xem là trung tâm; học kênh lớn ở nhịp và cách trình bày | gộp vào rule-davids-content |
| video-music-by-track | Claude tự chọn nhạc theo tuyến; cân mức âm lượng từng bài | sửa: nhận phần gộp chuẩn âm lượng |
| video-shared-identity | Một bộ nhận diện cho mọi loại video | sửa: nhận phần gộp dọc ngắn không thanh |
| video-captions-one-text-spot | Phụ đề dọc 5–8 chữ; mỗi lúc chỉ một chỗ chữ | giữ |
| video-podcast-cover-no-face | Bìa podcast không mặt, công thức bìa | giữ |
| video-podcast-visual-coverage-30 | Podcast phủ hình khoảng 30% | sửa liên kết (chuan-am-luong → music-by-track) |
| video-aesthetics-keep-identity-only | Thẩm mỹ chỉ giữ chữ ký nhận diện | sửa liên kết (viewer → luat-noi-dung) |
| archive/co-so-tri-thuc-repo-david-claude | (đã gộp 08/11) | giữ trong archive |
| archive/video-quy-trinh-style-edit | (cũ) | giữ trong archive |

`MEMORY.md`: viết lại thành mỗi dòng một ghi nhớ; sửa "21 khối" thành 20 khối.

## Chéo bộ

1. **nao** — `quy-tac-cong-cu-cai-dua-vao-skill`: luật "công cụ David đã cài mà skill chưa dùng thì đề xuất tích hợp, giữ cách cũ dự phòng" không có trong bản luật nào. Đề xuất nguồn: `skills/working-standards.md` mục 3.
2. **nao** — `rule-do-not-run-davids-tasks`: luật "không tự chạy/chạy tiếp/làm lại việc David tạo; việc thử của Claude đặt tên `thu-…`; trước khi tắt/chạy lại thứ dùng chung thì kiểm việc của David/phiên khác" không có trong bản luật (thoi-quen mục 4 chỉ có ⏸ khi dọn). Đề xuất nguồn: `working-standards.md` mục 3.
3. **video** — `rule-test-with-short-segment`: "thử skill video bằng một đoạn trọn một ý, thư mục `episode-thu-…`, xong dọn" không có trong bản luật (khối 17 chỉ có chụp thử). Đề xuất nguồn: `skills/video-production/shared-rules.md` (mục kiểm tra) hoặc khối 17.
4. **knowledge-base/video** — `video-bo-app`: "dựng video trực tiếp trong phiên Claude, không đề xuất dựng lại app/công cụ tự động trừ khi David yêu cầu" không có trong bản luật. Đề xuất nguồn: `skills/video-production/shared-rules.md` hoặc `overview.md`. Kèm theo: thư mục `skills/video-production/app/` vẫn còn trên máy (chỉ có `__pycache__`, không nằm trong git), nên phiên video hoặc phiên điều phối cần chuyển thư mục này vào Thùng rác.
5. **video** — `brand-profiles/shared.json` tuyến `kien_thuc` còn ghi "CHỜ David tải bài ambient/lo-fi" (ghi nhớ nhạc cũng ghi như vậy). Đây không phải luật mà là việc làm chưa xong, nên cần có một dòng trong `status-report.md` nếu chưa có.
6. **chung** — `projects/rule-review.md` còn nhắc tên ghi nhớ đã gộp (`video-loudness-standard`, `video-viewer-centered`). File đó là biên bản cũ, có thể để nguyên; nếu phiên điều phối muốn gọn thì thêm ghi chú "đã gộp ở tái bản 2".

Các ghi nhớ còn lại đều có luật tương ứng trong bản luật (đã rà soát: nguyên văn, phụ đề 5–8 chữ, mỗi lúc một chỗ chữ, 23 dB, tuyến nhạc, 30% podcast, bìa không mặt, chỉ hình của chính video, kênh cũ, không nhãn kỹ thuật, hiểu hơn cầu kì, vẽ tiếp, HyperFrames, không tự render, ngoại lệ tự chọn, không dấu). Sau khi sửa, không còn ghi nhớ nào mâu thuẫn với bản luật hiện hành.

## Hỏi David

1. **Ghi nhớ chỉ chứa đường dẫn máy** (`video-movies-xep-theo-tap`, `video-transfer-via-drive` phần đường dẫn): nội dung chỉ đúng với máy Mac chính nhưng tên không bắt đầu bằng `may-` nên vẫn được đưa lên GitHub. **Đề xuất:** giữ như cũ, vì Drive và cách xếp theo tập là quy ước dùng chung (skill `storage-location.sh`, `multichannel-distribution` đều dùng), không đổi tên.
2. **`video-standard-version-2026-11-06` và `video-redo-old-videos`** là ghi nhớ về việc đã xong (dạng project). **Đề xuất:** giữ, vì bộ mẫu chuẩn và luật "bỏ dấu vết kênh cũ" còn dùng cho video sau; chuyển vào `archive/` khi David có bộ mẫu mới.
