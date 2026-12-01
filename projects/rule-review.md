---
description: "Rà soát luật bộ skill video (08/11), bước 1 của chuẩn hoá skill: luật trùng lặp, mâu thuẫn, cần gộp."
---

# Rà soát luật — bước 1 của chuẩn hoá skill

Ngày 08/11/2026. Phạm vi: 5 skill video, `requirements-gathering`, khối dùng chung (`shared-rules`, `guidelines`, `identity`, khối, hồ sơ) và `david.md`, `AGENTS.md`, bộ nhớ.
Cách đọc: mỗi dòng có **đề xuất**. David trả lời "đồng ý hết" hoặc sửa theo số (ví dụ: "N4 chọn khác: …"). Chưa có file nào bị sửa; việc sửa được làm ở bước 2–3.
Nguyên tắc khi có mâu thuẫn: lời David mới nhất thắng (theo ngày chốt).

## David đã duyệt (08/11/2026)
- **Luật xử lý mâu thuẫn:** chỗ nào mâu thuẫn nhau thì lấy bên có ngày gần hiện tại nhất. Lý do: trước đây các skill không liên kết với nhau, nên sửa phần nào thì chỉ phần đó được cập nhật.
- **N4:** chữ trên video chỉ lấy những gì David nói chính xác trong video, không sáng tạo thêm. Chữ "Gỡ" chỉ được đưa lên video khi David nói câu đó.
- **N15:** lịch phát hành chỉ được ghi khi David đưa cho đúng video đó.
- **C6:** tên trang Facebook, TikTok để sau; giữ nguyên trong `channel.json`.
- **Đối chiếu sản phẩm mới nhất** (`~/Movies/episode-wealthy-life`, render 08/11 13:40): bản dài không có thẻ tiêu đề; màn chốt nguyên văn ("Bạn cứ chia sẻ với mình nhá"); bố cục `bocuc` / `nhan` / `the` (không có 2 trạng thái); nhạc theo tuyến (`tam_su`). Clip highlight: tiêu đề nguyên văn ("Tại sao anh vẫn còn đi làm" có trong lời), câu kêu gọi nguyên văn, phụ đề `SHORT`, nhạc trong kho `soi` / `lang`, thẻ cuối không có nút phát. Nếu **sản phẩm khớp mọi đề xuất bên dưới** thì mọi dòng N, T, C được coi như đã duyệt theo đề xuất.

## A. Mâu thuẫn nhau (cần David chốt)

| # | Vấn đề | Bên này | Bên kia (mới hơn) | Đề xuất |
|---|---|---|---|---|
| N1 | Hỏi hay chạy một mạch | `edit-video-by-style` dòng 16, `edit-podcast` dòng 184, ghi nhớ `video-quy-trinh-style-edit`: "chạy một mạch, không dừng hỏi" | `rule-suggestions-for-david-to-choose` (liệt kê điểm cần chọn, chờ David chọn), `video-podcast-visual-coverage-30` (chụp thử, David chốt rồi mới render) | Một luật ở file thói quen chung: **hỏi một lần ở đầu, gộp mọi điểm cần chọn** (chữ bìa, câu chốt, cảnh…), sau đó chạy một mạch. Ngoại lệ được tự chọn: cắt highlight, làm lại video cũ. Bỏ câu "không dừng hỏi" ở 2 skill |
| N2 | Thẻ tiêu đề mở đầu video thường | `shared-rules` mục 2 "Nhịp", `guidelines` 1, khối mở đầu (khối 06), tiêu chí đạt của `edit-video-by-style`, luật 8 "thẻ tít 0–2 s", podcast "mở 0–3 s = thẻ tên tập", mô tả skill "mở đầu 3 giây có tiêu đề" | `shared-rules` mục 1 "Nội dung" và `video-verbatim-text` (07/11): không có thẻ tiêu đề mặc định; `edit-video-by-style` luật bốn bước làm việc: "tạm bỏ" | **Không có thẻ tiêu đề mặc định**, chỉ làm khi David yêu cầu, dùng chữ nguyên văn. Sửa mọi chỗ còn lại |
| N3 | Thẻ tiêu đề highlight: tiêu đề kiểu báo hay nguyên văn | `cut-highlights` luật video đúng nguyên văn lời David, thân luật 7, 7A, 7B, tiêu chí; `shared-rules` 1(b); ghi nhớ `luat-goi-y` (tự chọn tiêu đề) | Đầu luật 7 và `shared-rules` 1 (07/11): chữ trên video là nguyên văn, tiêu đề = cụm then chốt nhất của clip | **Tiêu đề = cụm nguyên văn then chốt nhất**, Claude tự chọn. "Viết như tít báo" chỉ còn áp dụng cho tiêu đề bài đăng |
| N4 | Câu màn chốt | `shared-rules` 1(a) và mục 6, podcast dòng 205, ghi nhớ `video-quy-trinh`: Claude tự viết; podcast và khối kết (khối 08): màn chốt ghi "Vấn đề / Kết quả", "gỡ" | `shared-rules` 1, `edit-video-by-style` luật không tự động vào mạng xã hội và quyền riêng tư, `video-verbatim-text`: nguyên văn câu David nói ở cuối; "Vấn đề / Kết quả" chỉ ở bài đăng | **Màn chốt = nguyên văn lời David.** "Vấn đề / Kết quả" chỉ ở bài đăng, bình luận ghim. Lời mời "gỡ": chỉ đưa lên video khi David nói trong video, nếu không thì để ở bài đăng (**David xác nhận**) |
| N5 | Cỡ phụ đề video ngắn | Ghi nhớ `video-viewer-centered`, `video-quy-trinh`: 1–3 chữ to; `cat-highlight` 7B: "nhịp 1–3 chữ" | `video-captions-one-text-spot` (08/11): cụm 5–8 chữ, cỡ 58 | Theo luật 08/11, sửa các chỗ cũ |
| N6 | Con số cố định về nhịp, mật độ, độ dài cảnh | `edit-video-by-style` luật ngôn ngữ chuẩn, 3, 4 (khoảng 1 hiệu ứng/15–20 s, chữ to tối đa 3–4 lần, khoảng 8–10 điểm nhấn/4 phút, cảnh 2–5 s, 3–5 s); `shared-rules` 2 (5–8 s, 15–20 s); `guidelines` 7 (1–3 s); `cat-highlight` 7A (1/5–8 s); podcast (60–120 s, 40–60 s); ghi nhớ `video-quy-trinh` (thẻ 4–8 s, mặt khoảng 60%, toàn màn hình tối đa 4 s) | `video-self-balancing-layout` (07/11): bỏ hết số cố định về bố cục | **Bỏ số về nhịp, mật độ, độ dài cảnh.** Giữ số kỹ thuật: vùng an toàn, âm lượng, cỡ chữ podcast David đã chốt ("đừng phóng to lại") |
| N7 | Nhạc | `shared-rules` 5, khối âm thanh (khối 09) dòng 16, `cat-highlight` luật 9, ghi nhớ `video-quy-trinh`: chỉ 4 bài cố định, không đề xuất thêm | `video-music-by-track`: chọn theo 5 tuyến, tuyến kiến thức chờ tải bài; khối âm thanh (khối 09) dòng 30 | **Một kho nhạc của kênh chia theo tuyến**; chỉ dùng bài trong kho, thiếu thì báo David |
| N8 | Mức nhạc | Ghi nhớ `video-music-by-track`: "nhẹ 1 xíu, tắt hẳn cũng được" | `video-loudness-standard` (06/11): thấp hơn giọng khoảng 23 dB | Theo mức 23 dB; sửa câu cũ trong ghi nhớ nhạc |
| N9 | Nguyên tắc định hướng khi học kênh lớn | `shared-rules` 0, `guidelines`, ghi nhớ `video-viewer-centered`: "sao chép luôn chuẩn kênh lớn, trái gu riêng thì theo kênh lớn" | `rule-davids-content`, `video-self-balancing-layout`, `rule-learning-is-additive`: chỉ học cách trình bày, giữ thẩm mỹ, chỉ bổ sung | Viết lại: **người xem là trung tâm; học kênh lớn ở nhịp và cách trình bày; không sao chép thẩm mỹ; chỉ thêm, không thay phần David đã chốt** |
| N10 | Mặt trên thumbnail | `guidelines` 5 "thumbnail = mặt có cảm xúc"; `brand-identity.md` và ghi nhớ `video-quy-trinh`: podcast hỏi "ảnh người nói" | `video-podcast-cover-no-face` (06/11) | Khuôn mặt chỉ dùng cho video quay hình; podcast theo công thức ảnh bìa không có mặt; bỏ câu hỏi về ảnh người nói |
| N11 | Cắt khoảng lặng ở video > 3 phút | Ghi nhớ `video-quy-trinh` (TH-1): "video > 3 phút cắt lặng ít nhất 1,2 s" | `video-long-no-cut` (05/11) | Bỏ TH-1 |
| N12 | Số clip highlight | `MEMORY.md` và ghi nhớ `video-quy-trinh`: 3–5 clip | `video-short-clip-standalone`, `cat-highlight` luật bốn bước làm việc (07/11): theo số ý đạt 4 câu | Theo luật 07/11, sửa chỗ cũ |
| N13 | Lời kêu gọi ở highlight | `cat-highlight` luật không tự động vào mạng xã hội và quyền riêng tư: bắt buộc, không có thì dừng và báo David | Bốn câu chọn ý (07/11): "không bắt buộc câu giao việc"; mẫu podcast dọc bỏ luật không tự động vào mạng xã hội và quyền riêng tư | Lời kêu gọi **chỉ dùng khi có trong lời nói**; không có thì không dừng, clip vẫn phải đạt `mang_ve` |
| N14 | Thẻ cuối highlight | `cat-highlight` 7B: "nút phát + tên tập"; `shared-rules` 1(c) và tiêu chí: "XEM BẢN ĐẦY ĐỦ" | Luật 11 và `video-shared-identity` (08/11): không có nút phát, "Bản đầy đủ trên kênh …" | Thống nhất một câu chữ: "Bản đầy đủ trên kênh <tên kênh>", không có nút phát |
| N15 | Lịch phát hành trên video | `shared-rules` 1(c): lịch phát hành David đưa được ghi trên thẻ cuối | Podcast (05/11): không ghi thông tin phát hành nào lên video | Chỉ ghi khi David đưa cho đúng video đó (**David xác nhận** hay bỏ hẳn) |

## B. Trùng lặp (một luật nằm ở nhiều chỗ): giữ một nguồn duy nhất, chỗ khác chỉ có một dòng trỏ về

| # | Luật | Đang nằm ở | Nguồn duy nhất đề xuất |
|---|---|---|---|
| T1 | Hỏi trước khi làm | `~/.claude/CLAUDE.md`, `david.md` 3.1, `AGENTS.md` luật bốn bước làm việc, `requirements-gathering`, ghi nhớ `rule-ask-yourself-when-unclear` và `rule-suggestions-for-david-to-choose`, `shared-rules` 8, `multichannel-distribution` | `requirements-gathering` (cách hỏi) và file thói quen chung (khi nào hỏi) |
| T2 | Push lên GitHub / đồng bộ | `david.md` 3.8, `AGENTS.md` (2 chỗ), ghi nhớ `knowledge-base-github-source-of-truth` và `co-so-tri-thuc-repo-david-claude`, `analyze-reference-video` | Ghi nhớ `knowledge-base-github-source-of-truth` (gộp `co-so-tri-thuc-repo-david-claude` vào) và file thói quen chung (cuối việc) |
| T3 | Luật kênh (lịch, 4·4·2, "Vấn đề / Kết quả", "gỡ") | `david.md` mục 5, `brand-profiles/channel.json`, ghi nhớ `knowledge-base-profile-and-filter` | `channel.json`; `david.md` giữ định hướng, bỏ chi tiết lặp |
| T4 | Video dài không cắt | `shared-rules` 2, ghi nhớ, podcast, `edit-video-by-style` luật xác nhận hai lần trước khi đổi quy trình và bước 3, `multichannel-distribution` | `shared-rules` 2 |
| T5 | Chữ nguyên văn | `shared-rules` 1, ghi nhớ `video-verbatim-text`, `cat-highlight` 3/7, `edit-video-by-style` 4 | `shared-rules` 1 |
| T6 | Chỉ dùng hình của chính video | `shared-rules` 7, ghi nhớ, `multichannel-distribution`, khối thumbnail (khối 14) | `shared-rules` 7 |
| T7 | Không ghi chú kỹ thuật | `shared-rules` 4, `edit-video-by-style` (Đầu vào), ghi nhớ | `shared-rules` 4 |
| T8 | Học là bổ sung | Ghi nhớ `rule-learning-is-additive`, `rule-davids-content` và `video-self-balancing-layout`, `analyze-reference-video`, `layout-design/README`, `shared-rules` 4 | `layout-design/README`; ghi nhớ chỉ giữ một |
| T9 | Không tự render lại | Ghi nhớ `video-khong-tu-render`, `multichannel-distribution`, `rule-learning-is-additive` | File thói quen chung |
| T10 | Chạy nền, báo cáo, chụp thử trước khi render | `shared-rules` 8, podcast, `cat-highlight`, từng khối | File thói quen chung (cách làm) và khối 17 (chi tiết) |
| T11 | "Đọc shared-rules trước" | Mỗi skill nhắc 2–4 lần (Đọc trước · Luật · Tài liệu kèm) | Một khối "Đọc trước" duy nhất ở đầu mỗi skill — **tiết kiệm token** |
| T12 | Ghi nhớ `video-quy-trinh-style-edit` | 30 dòng nhật ký 01–04/11, gần hết đã được đưa vào `shared-rules` / changelog, nhiều dòng đã bị thay (N1, N4, N5, N6, N7, N10, N11, N12) | **Chuyển vào `archive/`**, phần còn đúng đã có nguồn duy nhất ở `shared-rules` |

## C. Cũ (lỗi thời, chỉ cần sửa chữ)

| # | Ở đâu | Cũ | Đề xuất |
|---|---|---|---|
| C1 | `requirements-gathering` dòng 8, 37 | "Khách của David = người thuê David làm nội dung"; "quyết định kinh doanh" | Khách = người lần đầu dẫn người và người xem video; bỏ "kinh doanh" |
| C2 | `overview.md`, ghi nhớ `video-kien-truc-skill` | "18 khối", "modules/01…18", "4 dự án mẫu", "4 skill", "2 trạng thái là mặc định" | 21 khối (00–20), 5 video chuẩn, bỏ "2 trạng thái" |
| C3 | `edit-video-by-style` bước 8, `multi-segment-video.md` dòng 11, `scene-design.md` dòng 13 ("MẶC ĐỊNH"), `modules/README` dòng 14, khối mở đầu (khối 06) dòng 17, `brand-profiles/highlights.md`, `asset-library/README`, chú thích trong `illustration.jsx` | Còn ghi "2 trạng thái" (mã nguồn đã tắt qua `hai_trang_thai: false`) | Sửa chữ thành "bố cục tự cân" |
| C4 | Ghi nhớ `video-ban-chuan`, `video-vertical-main-text-sample`, `video-podcast-visual-coverage-30` | Đường dẫn `~/Movies/podcast-hl-di-trainer-A|B|C`, `podcast-dji-20261105`, `podcast-muc-tieu-su-menh-v2` (không còn trên máy) | Đổi sang `~/Movies/episode-…` theo sổ chuyển file 07/11 |
| C5 | Ghi nhớ `video-quy-trinh-style-edit` | Trỏ tới `~/Movies/QUY-TRINH-DUNG-VIDEO.md` (không còn); gọi David là "người dùng / họ" | Xử lý cùng T12 |
| C6 | `brand-profiles/channel.json`, ghi nhớ `knowledge-base-profile-and-filter` | Trang "David Sức khoẻ", `@davidsuckhoe` (hướng sức khoẻ đã bỏ); ghi nhớ `video-redo-old-videos` ghi kênh "David Trần - Trainer định hướng" | **David xác nhận** tên và liên kết của trang, TikTok hiện tại |
| C7 | Ghi nhớ `knowledge-base-profile-and-filter` | "Hồ sơ gốc bản 05/11" | Bỏ ngày, chỉ trỏ tới `david.md` |
| C8 | `david.md` 3.1 | "Hỏi 3–5 câu, mỗi câu 2–3 gợi ý" (skill hiện tại: mỗi câu có một đề xuất để trả lời "đồng ý", việc lớn thì hỏi nhiều vòng) | `david.md` chỉ giữ một dòng trỏ tới `requirements-gathering` (gộp vào T1) |

## Ba câu chỉ David trả lời được
1. **N4** — lời mời "nhắn mình một chữ 'gỡ'": chỉ đưa lên màn chốt khi David nói trong video? Đề xuất: đúng vậy, nếu không thì để ở bài đăng.
2. **N15** — lịch phát hành trên thẻ cuối: giữ khi David đưa, hay bỏ hẳn khỏi video? Đề xuất: giữ khi David đưa cho đúng video đó.
3. **C6** — trang Facebook và TikTok hiện tại tên gì, liên kết là gì? Đề xuất: nếu chưa đổi thì giữ liên kết, ghi chú "tên trang cũ, chờ đổi".
