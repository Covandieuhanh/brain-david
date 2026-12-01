---
description: "Tổng quan bộ skill dựng video của David: 3 skill, mẫu dựng, nhạc, hiệu ứng tiếng, script."
---

# Bộ skill dựng video của David

Thư mục này chứa **toàn bộ bộ skill dựng video**: 3 skill, mẫu dựng, nhạc nền, hiệu ứng tiếng, script. Muốn sao lưu hoặc chép sang thiết bị khác thì chỉ cần chép cả thư mục `video-production/`. Lệnh trong skill luôn dùng đường dẫn tính từ repo; lối tắt của từng AI (`~/.claude/skills/<tên>` cho Claude, `~/.agents/skills/<tên>` cho Codex) chỉ để AI đó tự nhận skill, tạo bằng `automation/install-brain.sh` (Codex: `--codex`).

| Skill | Dùng khi | Kết quả |
|---|---|---|
| `edit-video-by-style/` — **1 video** | Gửi 1 video nói trước camera, nói "làm video này" | Giữ nguyên hình, phủ hiệu ứng và phụ đề |
| `edit-video-by-style/` — **ghép nhiều video** | Gửi từ 2 clip trở lên, nói "ghép thành 1 video" | Tự sắp mạch, trích dẫn clip minh hoạ; tự kiểm kế hoạch rồi render |
| `edit-podcast/` — **podcast** | Gửi file tiếng/video và nói "podcast" | Toàn bộ khung là đồ hoạ chuyển động, thanh thời gian |
| `cut-highlights/` — **cắt highlight** | Gửi 1 video dài (YouTube, podcast đã dựng, hoặc thư mục dự án của nó), nói "cắt highlight" hoặc `/cut-highlights` | Các clip tự chọn ý, **cùng khung video gốc**, mỗi clip một ý trọn, **cùng loại với video gốc**; thẻ tiêu đề gọn, trọn ý, đúng lời, phụ đề cụm 5–8 chữ, cắt cứng; kèm lịch đăng, mô tả và bình luận ghim |
| `analyze-reference-video/` — **học mẫu** | Gửi video mẫu, nói "học cái này" | Phiếu học để duyệt, rồi thêm vào kho trình bày |
| `multichannel-distribution/` — **trọn gói** | Gửi tài nguyên mới (thường không kèm yêu cầu) | Lọc → dựng → gói đăng (David tự đăng) → số liệu |

Mọi kết quả của cùng một video gốc nằm chung `~/Movies/videos/<mã video gốc>/` (xem `edit-video-by-style/scripts/storage-location.sh`; Drive cùng đường dẫn): gốc ở `source/`, mỗi lần dựng là một tập `<ngày>-<tên>/`, bản cuối để đăng ở `<tập>/ready-to-post/`, bản dài ở `2-full-version/final-video.mp4`, highlight: chọn câu ở `3-highlights/`, bản cuối mỗi clip ở `3-highlights/clip-A/`, `clip-B/`…; vlog ở `~/Movies/videos/vlog/<tên>/`. Bản dài và highlight của cùng tập phải dùng **cùng một `<tên>`**. Tiêu đề và thumbnail ở `publishing/` của dự án. David muốn thêm gì thì nói kèm: "xuất ngang/dọc", "không dùng ảnh", "thêm ảnh", "giữ ngập ngừng". Bộ skill không làm bản cho CapCut/DaVinci. David chốt bản cuối thì Claude giao, dọn và lưu Drive theo `shared-rules.md` mục 8 (dòng cuối).

## Kiến trúc — sửa đúng một chỗ, không viết lại khung

**Một quy trình, một khuôn dựng:** Mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất có đủ kho hiệu ứng. Mọi loại video do bộ não dựng chỉ khác nhau ở tham số: khung dọc hay ngang, thời lượng dài hay ngắn, số đoạn ghép nhiều hay ít, và nguồn có hình người nói hay chỉ có tiếng. Hiệu ứng mới học được nối vào khuôn duy nhất đó, nên mọi loại video dùng được ngay. Luật nằm ở `shared-rules.md` mục 8.

```
video-production/
├── guidelines.md      7 điểm chung của 80 video thành công (hiếm đổi)
├── brand-identity.md       đầu vào → chọn loại video (1 chỗ duy nhất)
├── shared-rules.md      luật nền: kim chỉ nam, nội dung, nhịp, phụ đề, hình, lời kêu gọi, phát hành
├── brand-profiles/             HÌNH MẪU → THAM SỐ cho từng loại (.json đọc bằng máy + .md giải thích; sổ `changelog.md`)  ← đổi nhiều nhất
├── modules/              các khối 00–20: mỗi khối = README (luật, đầu vào/ra, sửa thì chạy lại gì) + code của nó
├── asset-library/     MỘT bộ thành phần hình cho cả 4 loại + bộ nhận diện chung (shared-identity.md)
├── layout-design/         khung gốc để học video mẫu + kho bố cục, âm thanh, nguồn học
├── standard-samples/         dự án mẫu + `check-sample.py` — chạy sau mỗi lần sửa để chắc không vỡ chỗ khác
├── edit-video-by-style/  công thức Làm video + Ghép vlog (references/multi-segment-video.md) — thứ tự khối + tiêu chí đạt
├── edit-podcast/  công thức Podcast
├── cut-highlights/ công thức Highlight
├── analyze-reference-video/     cửa vào học video mẫu
└── multichannel-distribution/      quy trình trọn gói từ tài nguyên tới đăng
```

| Việc muốn làm | Sửa ở đâu |
|---|---|
| Học thêm hình mẫu → đổi một con số / một lựa chọn | `brand-profiles/<loai>.json` (thêm 1 dòng sổ `brand-profiles/changelog.md`) |
| Đổi / thêm cách làm (kiểu phụ đề, kiểu cảnh minh hoạ, màn kết…) | đúng 1 khối (`modules/NN-…`) — phần hình nằm ở `asset-library/`, cả 4 loại tự dùng |
| Đổi luật dùng chung | `shared-rules.md` (một luật một nguồn duy nhất, sửa thẳng câu cũ) |
| Thêm loại video mới | 1 công thức (skill) và 1 hồ sơ, dùng lại khối có sẵn |
| Sau mọi lần sửa | `python3 -I standard-samples/check-sample.py` → ✓ giữ nguyên / ⚠ xem lại |

Luật áp dụng mọi video: **[`shared-rules.md`](shared-rules.md)**. Bộ nhận diện: [`asset-library/shared-identity.md`](asset-library/shared-identity.md).

## Bên trong mỗi skill

- `SKILL.md`: quy trình từng bước và luật riêng của skill.
- `references/changelog.md`: sổ quyết định của David theo ngày, kèm lý do (không đọc lúc làm việc).
- `references/common-errors.md`: các lỗi đã gặp và cách tránh.
- `references/scene-design.md`, `multi-segment-video.md`, `podcast-design.md`: các loại cảnh, cách ghép, cách thiết kế podcast.
- `references/learn-from-*`: báo cáo học hình mẫu (kho, không phải luật).
- Highlight: `cut-highlights/scripts/` (`create-highlights.sh`, `check-loudness.py`, `cut-highlights.py`, `apply-highlights.py`) — chọn, kiểm, cắt câu, ghi tông và nhạc; việc dựng đi qua khuôn dựng duy nhất (`create-video.sh`). `cut-highlights/assets/music/` — kho nhạc kênh (README trong đó).
- `scripts/`: công cụ (làm sạch, dò mặt, nâng khung, phụ đề, render, `thumbnail.sh`…).
- `assets/`: khuôn dựng duy nhất `remotion-template` (bản dài, clip nổi bật, vlog ghép, podcast), kèm tiếng "ting", "vút tua".

Công cụ phụ (mô hình Whisper, bộ dò mặt, môi trường Python) nằm ở `~/.cache/edit-video-by-style` và `~/whisper-models`; không được xoá.
