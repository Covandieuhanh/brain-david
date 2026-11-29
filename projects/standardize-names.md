---
description: "Bản đồ chuẩn hoá toàn bộ tên (14/11, đã xong): đổi tên cũ thành tên mới theo thuật ngữ kinh doanh tiếng Anh dịch sang tiếng Việt."
---

# Bản đồ chuẩn hoá tên (David duyệt 14/11/2026, đã đổi xong)

**Luật mới (David, 14/11/2026):** mọi tên file, thư mục, skill, ghi nhớ đi từ **thuật ngữ kinh doanh tiếng Anh chuẩn** thì dịch đúng nghĩa
sang **tiếng Việt không dấu**, chữ thường, gạch nối. Mỗi thuật ngữ có một bản dịch, tra ở bảng thuật ngữ (mục 1). Luật này thay luật đặt tên 07/11.

Đọc bảng: **Tên cũ → Thuật ngữ tiếng Anh → Tên mới**. Dòng có ❓ là chỗ Claude chưa chắc chắn, David sửa trực tiếp vào cột tên mới.

## 1. Bảng thuật ngữ gốc (bản hiện hành: `knowledge-base/glossary.md`)

| Tiếng Anh | Tiếng Việt | Tên dùng |
|---|---|---|
| Knowledge Base | Cơ sở tri thức | `knowledge-base` |
| Memory | Bộ nhớ | `memory` |
| Projects | Dự án | `projects` |
| Research | Nghiên cứu | `research` |
| References | Tài liệu tham khảo | `references` |
| Archive | Lưu trữ | `archive` |
| Automation | Tự động hoá | `automation` |
| Skills | Kỹ năng | `skills` |
| Modules | Mô-đun | `modules` |
| Status Report | Báo cáo trạng thái | `status-report` |
| Content Inventory | Danh mục nội dung | `content-catalog` |
| Content Plan | Kế hoạch nội dung | `content-plan` |
| Sales Funnel | Phễu bán hàng | `sales-funnel` |
| Idea Backlog | Danh sách ý tưởng chờ | `idea-list` |
| Personal Profile | Hồ sơ cá nhân | `personal-profile` |
| Business Model | Mô hình kinh doanh | `business-model` |
| Brand Identity | Nhận diện thương hiệu | `brand-identity` |
| Brand Voice | Giọng thương hiệu | `brand-voice` |
| Brand Profile | Hồ sơ thương hiệu | `brand-profiles` |
| Working Norms | Chuẩn mực làm việc | `working-standards` |
| Rules / Policy | Quy tắc | `rules` |
| Principles | Nguyên tắc | `guidelines` |
| Overview | Tổng quan | `overview` |
| Common Pitfalls | Lỗi thường gặp | `common-errors` |
| Changelog | Nhật ký thay đổi | `changelog` |
| Handoff | Bàn giao | `handover` |
| Video Production | Sản xuất video | `video-production` |
| Multi-channel Distribution | Phân phối đa kênh | `multichannel-distribution` |
| Highlight | Đoạn nổi bật | `highlights` |
| Reference Video Analysis | Phân tích video mẫu | `analyze-reference-video` |
| Productization | Sản phẩm hoá | `productize` |
| Requirements Elicitation | Thu thập yêu cầu | `requirements-gathering` |
| Refactoring | Tái cấu trúc | `restructure` |
| Continuous Learning | Học liên tục | `continuous-learning` |
| Message Digest | Tổng hợp tin nhắn | `message-digest` |
| Data Collection | Thu thập dữ liệu | `data-collection` |
| Data Repository | Kho dữ liệu | `data-store` |
| Notebook (bot) | Sổ tay | `notebook-bot` |
| Task List | Danh sách việc | `task-list` |
| Journal | Nhật ký | `work-log` |
| Raw Footage | Tư liệu gốc | `source-footage` |
| Final Deliverables | Thành phẩm | `deliverables` |
| Episode | Tập | `tap` |
| Standard Samples | Mẫu chuẩn | `standard-samples` |
| Asset Library | Thư viện tài nguyên | `asset-library` |
| Layout Design | Thiết kế bố cục | `layout-design` |
| Training Package | Gói đào tạo | `goi-dao-tao` |
| Lesson | Bài học | `lesson` |
| Template Kit | Bộ biểu mẫu | `form-set` |

## 2. Thư mục gốc của bộ não

| Cũ | Tiếng Anh | Mới |
|---|---|---|
| `knowledge-base/` | Knowledge Base | `knowledge-base/` |
| `knowledge-base/memory/` | Memory | `knowledge-base/memory/` |
| `projects/` | Projects | `projects/` |
| `research/` | Research | giữ |
| `references/` | References | `references/` |
| `archive/` | Archive | giữ |
| `scripts/` | Automation | `automation/` |
| `skills/` | Skills | `skills/` |
| `archive/interface-mods/` (mod đã gỡ 13/11) | Archive | chuyển vào `archive/archive/interface-mods/` |
| `hermes/` | (tên sản phẩm) | giữ |
| `status-report.md` | Status Report | `status-report.md` |

## 3. Kỹ năng (skill): đổi cả lệnh gọi `/tên`

| Cũ | Tiếng Anh | Mới |
|---|---|---|
| `video-production` (bộ) | Video Production | `video-production` |
| `edit-video-by-style` | Style-based Video Editing | `edit-video-by-style` |
| `edit-podcast` | Podcast Editing | `edit-podcast` |
| `cut-highlights` | Highlight Clipping | `cut-highlights` |
| `multichannel-distribution` | Multi-channel Distribution | `multichannel-distribution` |
| `analyze-reference-video` | Reference Video Analysis | `analyze-reference-video` |
| `productize` | Productization Pipeline | `productize` |
| `requirements-gathering` | Requirements Elicitation | `requirements-gathering` |
| `restructure` | Refactoring | `restructure` |
| `continuous-learning` | Continuous Learning | `continuous-learning` |
| `message-digest` | Message Digest | giữ |
| `working-standards.md` | Working Norms | `working-standards.md` |

Trong `video-production/`: `modules/` → `modules/` · `brand-profiles/` → `brand-profiles/` · `asset-library/` → `asset-library/` ·
`layout-design/` → `layout-design/` (`reference-sources/` → `reference-sources/`) · `standard-samples/` giữ · `overview.md` → `overview.md` ·
`shared-rules.md` → `shared-rules.md` · `brand-identity.md` → `brand-identity.md` · `david-brand-voice.md` → `david-brand-voice.md` ·
`common-errors.md` → `common-errors.md` · `changelog.md` → `changelog.md` · `handover.md` → `handover.md`.

Mô-đun dựng video (giữ số thứ tự):

| Cũ | Tiếng Anh | Mới |
|---|---|---|
| 00-content-screening | Content Screening | 00-content-screening |
| 01-phien-am | Transcription | 01-phien-am |
| 02-cleanup | Cleanup | giữ |
| 03-captions | Subtitles | giữ |
| 04-framing | Framing | giữ |
| 05-avoid-covering-subject | Subject Avoidance | 05-avoid-covering-subject |
| 06-opening | Intro | 06-opening |
| 07-illustration-scenes | B-roll | giữ |
| 08-ending | Outro | 08-ending |
| 09-audio | Audio | giữ |
| 10-brand-identity | Branding | 10-brand-identity |
| 11-montage | Montage | 11-montage |
| 12-podcast-stage | Podcast Stage | giữ |
| 13-select-highlights | Highlight Selection | 13-select-highlights |
| 14-thumbnail | Thumbnail | 14-thumbnail |
| 15-publishing | Publishing | 15-publishing |
| 16-metrics-analysis | Analytics | 16-metrics-analysis |
| 17-quality-control | Quality Control | 17-quality-control |
| 19-posting | Posting | giữ |
| 20-inbox-and-metrics | Analytics Inbox | giữ |

## 4. Tài liệu chính

| Cũ | Tiếng Anh | Mới |
|---|---|---|
| `knowledge-base/personal-profile.md` | Personal Profile | `knowledge-base/personal-profile.md` |
| `knowledge-base/global-instructions.md` | Global Instructions | `knowledge-base/global-instructions.md` |
| `projects/technology-package-sales-funnel.md` | Sales Funnel | `projects/technology-package-sales-funnel.md` |
| `projects/content-plan-100-videos.md` | Content Plan | `projects/content-plan-100-videos.md` |
| `projects/content-catalog.md` | Content Inventory | `projects/content-catalog.md` |
| `projects/idea-list.md` | Idea Backlog | `projects/idea-list.md` |
| `projects/productize.md` | Productization Plan | `projects/productize.md` |
| `projects/training-package-ai-video-editing/` | Training Package | `projects/training-package-ai-video-editing/` (`slide/lesson-1` → `slide/lesson-1`) |
| `projects/training-package-channel-content/` | Training Package | `projects/training-package-channel-content/` |
| `projects/republish-*.md`, `ra-soat-*.md`, `standardize-skills.md` | Refactoring / Audit | `projects/restructure-*.md`, `review-*.md`, `standardize-skills.md` |
| `references/ccl/ccl-profile-vietnamese.*` | Reference | `references/ccl/ccl-profile-vietnamese.*` (giữ tên file) |

Các file `learn-from-*.md`, `research/*` giữ tên (đã đúng nghĩa "học từ…", "nghiên cứu…"), chỉ đổi vị trí lưu.

## 5. Ghi nhớ (47 file)

Đổi tiền tố theo nhóm: `luat-` → `rules-` · `nao-` → `knowledge-base-` · `video-` giữ · `may-` → `device-`. Phần sau tiền tố
giữ nguyên ý, chỉ sửa từ nào lệch thuật ngữ (ví dụ `knowledge-base-github-source-of-truth` → `knowledge-base-github-source-of-truth`). Đồng thời sửa mọi `[[liên kết]]` và `MEMORY.md`.

## 6. Trên máy Mac và Drive

| Cũ | Tiếng Anh | Mới |
|---|---|---|
| `~/Documents/1-career/` | Career | `~/Documents/1-career/` (file bên trong: đổi về không dấu, đúng thuật ngữ) |
| `~/Documents/2-personal/notebook-bot/` | Notebook | `~/Documents/2-personal/notebook-bot/` (`task-list.md` → `task-list.md`, `data-store/` → `data-store/`, `messages/` giữ) |
| `~/Movies/_content-catalog/` | Content Inventory | `~/Movies/_content-catalog/` |
| `~/Movies/episode-*` | Episode | giữ `episode-`; trong tập: `2-full-version` → `2-full-version`, `3-highlights` → `3-highlights` |
| Drive `source-footage` / `deliverables` | Raw Footage / Final Deliverables | `source-footage` / `deliverables` |
| Bot Telegram "Sổ nhớ" | Notebook | tên hiển thị giữ nguyên, thư mục đổi thành `notebook-bot` ❓ (nếu đổi cả tên bot thì David tự đổi ở BotFather) |

## 7. Đợt 2 (14/11, David: "không có bất kì ngoại lệ nào")

Đã đổi thêm: 142 file mã nguồn (kể cả trong các dự án video ở `~/Movies`), 2 skill ngoài (`browser-control`, `scroll-page-design`),
file viết hoa (`status-report.md`, `setup-guide.md`, `overview.md`, `david.md`), thư mục tiếng Anh (`components`, `fonts`, `remotion-template`…),
17 tên giấy tờ cá nhân, tên file sổ tay (`contacts`, `assigned-tasks`, `main-session-rules`, `bot-rules`), thư mục Drive về chữ thường,
thư mục bộ não và repo GitHub thành `brain-david`. Chỉ giữ nguyên tên bắt buộc của công cụ: xem bảng cuối `knowledge-base/glossary.md`.

## 8. Đợt 3 (14/11): bên trong dự án video

Đổi cấu trúc và tên file do script tạo trong dự án (`check` → `checks`, `motion` → `motion`, `davinci/media` → `media`,
`video-final.mp4` → `final-video.mp4`, `transcript.srt` → `transcript.srt`…) trong mọi script, mẫu và 4 dự án cũ. Dựng thử trọn một video
(tạo dự án → làm sạch → chép lời → phụ đề → chẩn đoán → chụp thử → render → ghép bản cuối → ảnh bìa → dọn tập) cùng khởi tạo đoạn nổi bật và podcast:
phát hiện và sửa 4 lỗi tên ghép (`drive_$t.swift`, `-of transcript`, `{ref,check,images}`, id `phu_de`). Công cụ đo chồng chéo: chưa cần tái bản.

## 9. Cách đổi (sau khi David duyệt)
1. Gắn mốc GitHub `truoc-chuan-hoa-ten`.
2. Tạm dừng bot và lịch chạy; kiểm tra để chắc không có render hay việc Telegram nào đang chạy.
3. Đổi tên theo bảng; sửa mọi chỗ trỏ tới tên cũ (file, script, hook, launchd, lối tắt `~/.claude`, lịch chạy của ứng dụng, ghi nhớ).
4. Kiểm tra: quét để chắc không còn tên cũ, chạy thử từng script, xác nhận bot nhận tin và skill hiện đúng tên mới.
5. Viết lại luật đặt tên (`AGENTS.md`, ghi nhớ đặt tên) và push lên GitHub.

## Đợt 2 (25/11/2026): bỏ từ khẩu ngữ trong tên, bỏ bản sao tên tiếng Việt

| Tên cũ | Thuật ngữ tiếng Anh | Tên mới |
|---|---|---|
| `assets/khuon-remotion`, `khuon-dung-ghep`, `khuon-intro`, `khuon-anh-thu-nho` | Template | `assets/remotion-template`, `montage-template`, `intro-template`, `thumbnail-template` |
| `scroll-page-design/template/`, `references/template.html` | Template | `scroll-page-design/samples/`, `references/samples.html` |
| `form-set/01-khuon-file-goc.md`, `03-khuon-bai-kiem.md` | Template | `01-source-file-template.md`, `03-quiz-template.md` |
| `memory/video-doc-khuon-chu-chinh.md` | Template | `video-vertical-main-text-sample.md` |
| `memory/video-bo-cuc-tu-can.md` | Self-balancing layout | `video-self-balancing-layout.md` |
| `automation/may-khac/`, `kiem-may.sh` | Other devices, Device check | `automation/other-devices/`, `check-device.sh` |
| `automation/gac-goc.py` | Root quality gate | `root-control-gate.py` |
| `scripts/chep-theo-khuc.py` | Segment transcription | `transcribe-by-chunks.py` |
| `layout-design/giai-mau.md` | Worked examples | `solved-cases.md` |
| `layout-design/self-select.md` | Decision guide | `selection-guide.md` |
| `layout-design/what-viewers-need.md` | Viewer needs | `viewer-needs.md` |
| `scripts/loi-ao.py` | Hallucination errors | `hallucinated-transcript.py` |
| `projects/mau-cho-hoc.md` | Learning queue | `learning-queue.md` |
| `scripts/layer-lift.py` | Raise frame | `lift-frame.py` |
| `introduction.md`, `guide-for-ai.md`, `chi-dan-claude.md`, `memory/contents.md` | bản sao của README, AGENTS, CLAUDE, MEMORY | bỏ |

Giữ nguyên: tên skill (lệnh gọi), tên script được lịch chạy trên Mac gọi tới (`sync.sh`, `record-signals.py`…), tên mô-đun mã nguồn được import.
