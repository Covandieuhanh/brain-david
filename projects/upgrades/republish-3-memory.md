---
description: "Tái bản 3 (14/11), phiên con bộ memory-note: bảng từng ghi nhớ (nội dung, bản luật được trỏ tới, trùng lặp, còn đúng hay không), việc đã dọn, vấn đề chéo bộ, câu hỏi cho David."
---

# Tái bản 3 — bộ memory-note

Phiên điều phối: [republish-3.md](republish-3.md). Đợt trước: [restructure-2-memory.md](restructure-2-memory.md).
Phạm vi: `knowledge-base/memory/` (ghi nhớ = sổ quyết định: ngày + lời David + lý do; luật hiện hành nằm ở bản luật mà mỗi ghi nhớ trỏ tới).

**Trước:** 48 ghi nhớ đang dùng + 6 trong `archive/`. **Sau:** 47 đang dùng + 7 trong `archive/`.
Kiểm 14/11: `MEMORY.md` 47 dòng = 47 file; mọi `name:` = tên file; mọi ghi nhớ có dòng "Nhà của luật" hoặc là ghi nhớ việc / tham chiếu;
công cụ kiểm tra liên kết: link gãy 0, file mồ côi 0.

## Bảng ghi nhớ

Cột "Bản luật": **có** = trỏ đúng và luật có ở đó · **thêm** = trước đây không trỏ, nay đã thêm dòng "Nhà của luật" · **sửa** = trỏ sai, đã sửa ·
**—** = ghi nhớ việc / tham chiếu, không chứa luật.

| Ghi nhớ | Nội dung chính | Bản luật | Trùng với | Còn đúng | Đã làm |
|---|---|---|---|---|---|
| rule-installed-tools-into-skills | Công cụ David cài (pyannote) là để nâng cấp skill → đề xuất tích hợp, giữ cách cũ làm dự phòng (07/11) | có: standards mục 3 | — | đúng | `name:` theo tên file |
| rule-david-md-fixed-facts-only | david.md chỉ ghi điều cố định; ý tưởng → idea-list (12/11) | thiếu câu riêng (gần nhất: link-conventions "Ghi chú kiến thức") | — | đúng | thêm dòng nguồn gần nhất; Chéo bộ 1 |
| rule-four-part-plan-approval | Mọi việc trình 4 phần, duyệt rồi làm trọn; việc tự chạy hiển thị thành phiên (14/11) | có: standards mục 2 | liên quan tới goi-y, self-improve, telegram (mỗi ghi nhớ đã có đoạn 14/11 trỏ về đây) | đúng, mới nhất | giữ |
| rule-shared-trainer-package | Gói hướng 3 chỉ dạy một kỹ năng duy nhất, mọi AI, thiết bị của học viên (13/11) | thêm: productize/SKILL | — | đúng | thêm dòng nguồn |
| rule-suggestions-for-david-to-choose | Tài nguyên vào → kết quả ra, không hỏi giữa chừng, báo cáo "chọn X vì Y" (11/11) | có: standards mục 2 + requirements-gathering | four-part-approval (khác quyết định: 11/11 áp dụng trong lúc làm, 14/11 áp dụng trước khi làm) | đúng phần "sau khi duyệt"; phần "không hỏi trước" đã bị quyết định 14/11 thay thế, file đã ghi | sửa description cho khớp 14/11 |
| rule-learning-is-additive | Học mẫu chỉ bổ sung, giữ các chặn cũ; khung mới chụp đủ lớp; điểm vào là analyze-reference-video (08/11) | có: layout-design/README mục 4 | aesthetics (10/11 nới lỏng, đã ghi) | đúng | giữ |
| rule-results-over-speed | Kết quả quan trọng hơn tốc độ; bước cần render thì chờ (05/11) | thêm: standards mục 0 điểm 1 | — | đúng | thêm dòng nguồn |
| rule-do-not-run-davids-tasks | Không tự Chạy tiếp/Duyệt/Làm lại việc của David; việc thử đặt tên `thu-…` (08/11) | có: standards mục 3 | — | đúng | giữ |
| rule-skills-self-improve | Sáu luật 12/11: tự học theo số liệu, lời mới nhất được áp dụng, GitHub 100% | có: AGENTS sáu luật + continuous-learning | four-part-approval (14/11 bỏ "chỉ hỏi khi đụng David", đã ghi) | đúng trừ phần đã ghi là bị thay thế | `name:` theo tên file; sửa description (bỏ "chỉ hỏi khi đụng David") |
| quy-tac-mod-tu-chay | Không dùng mod giao diện, chỉ giữ Telegram (13/11, thay thế 11/11) | thêm: install-brain.sh + standards | — | đúng (tên file ngược với nội dung: Hỏi David 1) | thêm dòng nguồn |
| rule-davids-content | Nội dung thuộc về David, skill đảm nhận phần hình; người xem là trung tâm (05/11, gộp 10/11) | thêm: shared-rules mục 0, 1 | — | đúng | thêm dòng nguồn |
| rule-telegram-autorun-sessions | Phiên Telegram tự chạy, chỉ hỏi khi đăng bài/tốn tiền/push ghi đè; Remote Control, hỏi trước khi đóng phiên (12/11, 14/11) | có: approval-gate.py + standards mục 5 | four-part-approval (đã ghi) | đúng | giữ |
| rule-edit-in-place-republish | Sửa trực tiếp câu luật; tái bản toàn bộ trong một đợt (10/11) | có: standards mục 4 + restructure | — | đúng | giữ |
| rule-test-with-short-segment | Thử skill bằng phân đoạn ngắn trọn một ý (09/11) | có: shared-rules mục 8 | — | đúng | giữ |
| rule-ask-yourself-when-unclear | 6 tín hiệu để tự dừng lại hỏi (05/11) | có: requirements-gathering "Sáu tín hiệu" | — | đúng | giữ |
| knowledge-base-github-source-of-truth | GitHub là bản gốc, push ngay, đồng bộ 2 chiều, repo + "cập nhật não" (07/11) | thêm: AGENTS luật 6 + setup-guide | — | đúng | thêm dòng nguồn |
| knowledge-base-profile-and-filter | Đường dẫn hồ sơ, bộ lọc khối 00, channel.json, sổ danh mục, đăng mạng xã hội | — (tham chiếu) | — | đúng | đường dẫn bộ lọc `~/.claude/skills/…` → `skills/…` |
| knowledge-base-knowledge-links | Bộ não là mạng lưới file liên kết với nhau, không dùng Obsidian (14/11) | có: link-conventions | — | đúng | giữ |
| knowledge-base-naming-convention | Tên đặt từ thuật ngữ kinh doanh tiếng Anh, dịch đúng nghĩa, không ngoại lệ (14/11) | thêm: AGENTS + glossary | — | đúng | thêm dòng nguồn |
| device-folder-layout | Bố cục thư mục Mac chính (11/11) | — (tham chiếu thiết bị) | device-don-documents (cùng chủ đề) | sai đường dẫn: `David.Claude`, `in-progress/drive-storage.md`, `_so-danh-muc`, `1-nghe-trainer`, tiền tố `may-`, `mac-backup/Documents` | `name:` theo tên file; viết lại đường dẫn theo tên 14/11; **nhận phần gộp** sổ dọn 07/11 |
| device-documents-cleanup-2026-11-07 | Dọn ~/Documents 07/11, bỏ App notion | — | device-folder-layout | cũ (David.Claude đã đổi tên, mk.csv đã xoá 11/11); quyết định "App notion bỏ" vẫn còn hiệu lực | **gộp** vào device-folder-layout, file chuyển sang `archive/` |
| device-van-phong-shop | Văn Phòng Shop là mẫu cho công ty, tách khỏi bộ não (14/11) | — (việc) | — | đúng | giữ |
| video-vietnam-images | Nhiều ảnh thật, chỉ dùng ảnh Việt Nam (13/11) | có: shared-rules mục 4 | — | đúng | giữ |
| video-standard-version-2026-11-06 | 5 video chuẩn, samples.json 5 mẫu (06/11) | — (việc) | doc-khuon (cùng 3 clip mẫu, khác ý) | sai đường dẫn `projects/publishing-old/` (đã bỏ khỏi repo 07/11) | sửa đường dẫn → Drive / drive-storage |
| video-self-balancing-layout | Bỏ số cố định; tránh mọi người, bám theo người nói; khung gốc layout-design (07/11, 08/11) | có: layout-design | aesthetics (đã ghi) | đúng | giữ |
| video-app-kit | Bỏ app dựng video, dựng trong phiên (10/11) | có: shared-rules mục 8 | — | đúng | `name:` theo tên file |
| video-only-own-footage | Hình bìa chỉ lấy từ chính video đó (05/11) | sửa: "shared-rules 7" không có luật này → khối 14 | — | đúng | sửa đường trỏ |
| video-verbatim-text | Chữ trên video là nguyên văn, không dùng tiêu đề tự rút (07/11) | có: shared-rules mục 1 + AGENTS luật 3 | — | đúng | giữ |
| video-emphasis-label-text | Chữ nhấn kiểu nhãn dán, không chạm vào mặt (13/11) | có: shared-identity mục 2 | — | đúng | giữ |
| video-transfer-via-drive | Drive chỉ lưu việc của David; Mac chỉ lưu việc đang làm (08/11, 11/11) | thêm: standards mục 4 "Giữ Mac nhẹ" + drive-storage | device-layout (chuyện xoá Codex, hai bên trỏ tới nhau) | đúng | thêm dòng nguồn |
| video-short-clip-standalone | Clip ngắn đứng độc lập, bốn câu (06/11, 07/11) | có: cut-highlights/SKILL | — | đúng | giữ |
| video-long-no-cut | Video dài không cắt (05/11) | có: shared-rules mục 2 + khối 00 | — | đúng | giữ |
| video-storytelling-graphics | Motion graphics kể chuyện, vẽ tiếp; AI sáng tạo trong khung (07/11, 09/11) | có: standards đầu file + khối 07 | — | đúng | `name:` theo tên file |
| video-vertical-main-text-sample | Mẫu podcast dọc chữ chính, 3 clip mẫu (06/11, sửa 10/11) | có: cut-highlights "Kịch bản highlight podcast (7B)" | shared-identity (dọc ngắn, trỏ tới nhau) | đúng | giữ |
| video-clarity-over-fancy | Dễ hiểu quan trọng hơn cầu kì; bỏ chữ phía sau người (10/11) | có: shared-rules mục 0 | — | đúng | giữ |
| video-no-hyperframes | Giữ Remotion, không cài HyperFrames (06/11) | thêm: layout-design/README mục 4 điểm 10 | — | đúng | thêm dòng nguồn |
| video-no-technical-labels | Không dùng nhãn ×1,6 / slow-mo | sửa: trỏ SKILL.md (không có) → shared-rules mục 4 | — | đúng | sửa đường trỏ |
| video-khong-tu-xuat | 13/11: có góp ý thì render lại toàn bộ, bỏ cổng 1, 2 (thay thế 05/11) | có: shared-rules mục 8 + multichannel-distribution | goi-y (khác: 11/11 áp dụng chung, 13/11 riêng cho video) | đúng (tên file ngược với nội dung: Hỏi David 1) | `name:` theo tên file |
| video-skill-architecture | Kiến trúc bộ skill video: hồ sơ, 20 khối, mẫu chuẩn (04/11) | thêm: overview.md | — | đúng | `name:` theo tên file; đường dẫn `skills/…`; thêm dòng nguồn |
| video-redo-old-videos | Làm lại video kênh cũ (08/11) | thêm: khối 02 "Làm lại video cũ" | — | đúng | thêm dòng nguồn |
| video-music-by-track | Tự chọn nhạc theo tuyến; khoảng 23 dB, −14 LUFS (05–08/11) | có: khối 09 + shared.json | — | đúng | giữ |
| video-shared-identity | Một bộ nhận diện; video dọc ngắn bỏ thanh thời gian + thẻ cuối (08/11, 10/11) | có: shared-identity.md + shared-rules mục 5 | doc-khuon (trỏ tới nhau) | đúng | giữ |
| video-captions-one-text-spot | Phụ đề dọc 5–8 chữ; mỗi lúc chỉ một vị trí có chữ (08/11) | có: shared-rules mục 3 | — | đúng | giữ |
| video-podcast-cover-no-face | Bìa podcast không có khuôn mặt (06/11) | có: khối 14 | — | đúng | giữ |
| video-podcast-visual-coverage-30 | Podcast phủ hình khoảng 30% (06/11, 11/11) | thêm: edit-podcast/SKILL | — | đúng | thêm dòng nguồn |
| video-aesthetics-keep-identity-only | Thẩm mỹ chỉ giữ chữ ký nhận diện (10/11) | có: shared-identity mục 0 | — | đúng | giữ |
| video-folders-by-episode | ~/Movies sắp xếp theo tập (07/11) | có: storage-location.sh | — | đúng | `name:` theo tên file; đường dẫn `skills/…` |
| video-self-select-by-content | Tự chẩn đoán rồi chọn trong kho (11/11) | có: layout-design/selection-guide.md | — | đúng | giữ |
| archive/knowledge-base-brain-repository | (gộp 08/11 vào github-ban-goc) | — | — | lịch sử | giữ |
| archive/video-loudness-standard | (gộp 10/11 vào music-by-track) | — | — | lịch sử | giữ |
| archive/video-vertical-short-no-bar | (gộp 10/11 vào shared-identity) | — | — | lịch sử | giữ |
| archive/video-always-motion-graphics | (gộp 10/11 vào do-hoa-ke-chuyen) | — | — | lịch sử | giữ |
| archive/video-viewer-centered | (gộp 10/11 vào noi-dung-cua-david) | — | — | lịch sử | giữ |
| archive/video-edit-by-style-process | (cũ) | — | — | lịch sử | giữ |
| archive/device-documents-cleanup-2026-11-07 | (gộp 14/11 vào device-folder-layout) | — | — | lịch sử | mới chuyển, có ghi chú đầu file |

Bốn ghi nhớ cùng liên quan tới chủ đề "khi nào hỏi / duyệt" (goi-y 11/11, self-improve 12/11, telegram 12/11, four-part-approval 14/11) **không gộp**: mỗi ghi nhớ ghi một
quyết định khác nhau, ba ghi nhớ cũ đã có đoạn 14/11 trỏ về four-part-approval. Không ghi nhớ nào bị bỏ quyết định mà không có quyết định mới hơn thay thế.

## Chéo bộ

1. **nao** — `rule-david-md-fixed-facts-only`: câu "david.md chỉ ghi điều cố định đã chốt; ý tưởng, góp ý đang cân nhắc ghi
   `projects/idea-list.md`, chỉ đưa vào david.md khi David chốt" chưa có trong bản luật (link-conventions chỉ có "ý tưởng chưa chốt
   ở idea-list"). Đề xuất nguồn duy nhất: `skills/working-standards.md` mục 4 (Cuối việc, vị trí ghi góp ý).
2. **điều phối** — ghi nhớ trỏ tới bản luật theo **số mục** (shared-rules mục 0–5, 8; standards mục 0, 2–5; layout-design/README mục 4
   điểm 10; shared-identity mục 0, 2). Đã khớp với bản trên đĩa lúc 14/11 (sau lần sửa của phiên video). Phiên nào đổi số mục khi viết lại thì
   phải kiểm lại: `grep -n "mục [0-9]" knowledge-base/memory/*.md`.
3. **nao** — `status-report.md` dòng app dựng video nhắc tới `video-bo-app` nên đã sửa thành `video-app-kit` (chỉ sửa đường trỏ).
   `projects/rule-review.md` (biên bản cũ) còn `video-khong-tu-render`, `video-kien-truc-skill`: giữ nguyên như tái bản 2.
4. **nao / điều phối** — `.gitignore`: thêm dòng `knowledge-base/memory/archive/device-*` để ghi nhớ `device-` khi chuyển sang lưu trữ vẫn
   không bị đưa lên GitHub. Các trang `maps/` chép mô tả ghi nhớ: đã chuyển dòng `device-don-documents` sang mục Lưu trữ của
   `maps/brain-and-automation.md`; mô tả của `rule-skills-self-improve`, `rule-suggestions-for-david-to-choose`, `device-folder-layout`
   đã đổi nên chữ ở bản đồ hơi lệch (link không gãy) — phiên phụ trách bản đồ chép lại nếu muốn.
5. **video** — giữa chừng công cụ kiểm tra báo 2 file mồ côi là file mới của phiên video (`changelog.md` của multichannel-distribution,
   analyze-reference-video); lần kiểm cuối 14/11 đã về 0.

## Hỏi David

1. **Đổi tên 2 ghi nhớ có tên ngược với nội dung:** `quy-tac-mod-tu-chay` (nội dung: không dùng mod giao diện) và `video-khong-tu-xuat`
   (nội dung: có góp ý thì render lại toàn bộ). **Đề xuất:** đổi thành `rule-no-interface-mods` và `video-feedback-rerender`,
   phiên điều phối thực hiện khi mọi phiên con đã xong (để không xung đột với file của bộ khác đang được viết lại), sửa mọi đường trỏ cùng lúc.
2. **Ghi nhớ việc đã xong** `video-standard-version-2026-11-06`, `video-redo-old-videos` (tái bản 2 đã hỏi, chưa có trả lời). **Đề xuất:** giữ,
   vì bộ mẫu chuẩn và cách bỏ dấu vết kênh cũ vẫn còn dùng; chuyển sang `archive/` khi có bộ mẫu mới.

## Đã viết lại

- `name:` của 9 ghi nhớ được đổi theo tên file (tên cũ trước đợt chuẩn hoá 14/11: `-skill`, `-app`, `may-`, `motion-`, `-render`, `movies-`).
- Gộp `device-documents-cleanup-2026-11-07` vào `device-folder-layout`; bản cũ ở `memory/archive/`.
- Sửa đường trỏ: `video-ban-chuan` (publishing-old), `video-chi-hinh` (khối 14), `video-no-technical-labels` (shared-rules mục 4),
  đổi `~/.claude/skills/…` thành `skills/…` ở 3 ghi nhớ, sửa đường dẫn cũ trong `device-folder-layout`.
- Thêm dòng "Nhà của luật" ở 13 ghi nhớ còn thiếu.
- `MEMORY.md`: bỏ dòng của ghi nhớ đã gộp, viết lại dòng thư mục thiết bị; 47 dòng khớp với 47 file.

## Việc bổ sung của phiên điều phối (14/11) — viết lại phần thân ghi nhớ còn chồng nhiều lớp

Phần thân mỗi ghi nhớ nay là trạng thái hiện hành; ngày + lời David nguyên văn được chuyển xuống mục `## Sổ` cuối file (không bỏ lời nào).
- `rule-suggestions-for-david-to-choose`: phần thân = trình 4 phần ngắn gọn theo mặc định của skill + "chọn X vì Y", đã duyệt thì không hỏi giữa chừng; sổ 06/11 · 11/11 · 14/11.
- `rule-telegram-autorun-sessions`: hai đoạn bổ sung 14/11 (Remote Control + hỏi trước khi đóng phiên; 4 phần trước) được gộp vào phần thân; sổ 11/11 · 12/11 · 14/11 #14 · 14/11 #22.
- `rule-skills-self-improve`: phần thân = sáu luật hiện hành (sửa skill qua 4 phần); bản đầu 12/11 "chỉ hỏi khi đụng David" được chuyển vào sổ.
- `video-khong-tu-xuat`: phần thân = làm liên tục một lượt, có góp ý thì render lại toàn bộ; 05/11 và lời 13/11 được chuyển vào sổ.
- `video-podcast-visual-coverage-30`, `quy-tac-mod-tu-chay`, `video-captions-one-text-spot`, `knowledge-base-naming-convention`: câu "thay luật…" được chuyển vào sổ / Why.
- `video-self-balancing-layout`: viết lại thành 5 điểm hiện hành; điểm 4 "zoom… bám người nói" nghĩa là **khung cắt** bám theo người nói, không dùng hiệu ứng zoom (theo `shared-rules.md` mục 4); sổ 07/11 · 08/11 · 10/11 · 13/11.
- `rule-learning-is-additive` ("Từ 10/11"), `video-short-clip-standalone` ("Chốt thêm 07/11"), `video-aesthetics-keep-identity-only` ("Thay phần…"), `knowledge-base-profile-and-filter` ("Từ 13/11"): bỏ câu chuyển tiếp, giữ ngày trong ngoặc.
- `video-skill-architecture`, `rule-edit-in-place-republish`: thêm dòng trỏ tới sổ đổi giá trị hồ sơ `skills/video-production/brand-profiles/changelog.md`.
- Mô tả đã đổi của 6 ghi nhớ (`goi-y`, `phien-telegram`, `self-improve`, `khong-tu-xuat`, `bo-cuc-tu-can`, `device-folder-layout`) đã được chép lại vào `maps/brain-and-automation.md`, `maps/video-production.md`.
- `.gitignore` đã có `knowledge-base/memory/archive/device-*`. Chưa đổi tên 2 ghi nhớ (chờ David, Hỏi David 1).
