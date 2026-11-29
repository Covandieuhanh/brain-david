---
description: "Tái bản 3 toàn bộ bộ não (mở 14/11): file theo dõi chung của phiên điều phối — công cụ đo lúc mở, file từng phiên con, chéo bộ, hỏi David, kiểm chung."
---

# Tái bản 3 — toàn bộ bộ não (mở 14/11/2026)

David duyệt 4 phần 14/11: 4 phiên con chạy song song · `knowledge-base/david.md` giữ nguyên, chỉ ghi chỗ lệch · việc thật là đoạn ngắn `thu-tai-ban-3`. Mốc trước: `tai-ban-3-truoc`. Skill: [restructure](../../skills/restructure/SKILL.md). Đợt 2 ([restructure-2.md](restructure-2.md)) hoàn thành nội dung ngày 10/11 nhưng chưa gắn tag: ghi bổ sung vào lịch sử khi đóng đợt 3.

Luật bổ sung cho đợt này: mọi file viết lại giữ khối `description:` và link ([link-conventions.md](../../knowledge-base/link-conventions.md)); phiên con không commit, không chạy `sync.sh`.

## File của từng phiên con
- [republish-3-video.md](republish-3-video.md)
- [republish-3-questions.md](republish-3-questions.md)
- [republish-3-brain.md](republish-3-brain.md)
- [republish-3-memory.md](republish-3-memory.md)

## Công cụ đo lúc mở
```

## Bộ video — 50 file bản luật · mốc tái bản gần nhất: tai-ban-video-1
  dau_ngay 11/30 · ghi_de 0/15 · trung 2/8 · sua 7/40 · dong 3450/4000
  File chồng nhiều nhất:
   - skills/video-production/modules/04-framing/README.md: 2 dấu ngày · 0 câu ghi đè · 85 dòng
   - skills/video-production/shared-rules.md: 2 dấu ngày · 0 câu ghi đè · 123 dòng
   - skills/video-production/layout-design/selection-guide.md: 2 dấu ngày · 0 câu ghi đè · 97 dòng
   - skills/video-production/cut-highlights/SKILL.md: 1 dấu ngày · 0 câu ghi đè · 206 dòng
   - skills/video-production/edit-video-by-style/references/common-errors.md: 1 dấu ngày · 0 câu ghi đè · 243 dòng
   - skills/video-production/modules/07-illustration-scenes/README.md: 1 dấu ngày · 0 câu ghi đè · 181 dòng
  Câu trùng ở nhiều file (2): (3 câu đầu, --details để xem hết)
   - "tự chọn cách trình bày: trước kịch bản cảnh, chẩn đoán + chọn theo ../thiet ke bo cuc/tu c…" ở skills/video-production/cut-highlights/SKILL.md, skills/video-production/edit-podcast/SKILL.md
   - "lớp thông tin, kiểu cảnh theo dạng câu nói; ghi "đã chọn x vì y" vào kế hoạch cảnh.…" ở skills/video-production/cut-highlights/SKILL.md, skills/video-production/edit-podcast/SKILL.md
  ⇒ bộ video dưới ngưỡng.

## Bộ hoi — 1 file bản luật · mốc tái bản gần nhất: chưa có
  dau_ngay 0/8 · ghi_de 0/4 · trung 0/3 · sua 4/15 · dong 88/300
  File chồng nhiều nhất:
  ⇒ bộ hoi dưới ngưỡng.

## Bộ nao — 5 file bản luật · mốc tái bản gần nhất: chưa có
  dau_ngay 5/15 · ghi_de 2/6 · trung 0/4 · sua 30/25 · dong 242/600
  File chồng nhiều nhất:
   - AGENTS.md: 0 dấu ngày · 1 câu ghi đè · 65 dòng
   - knowledge-base/global-instructions.md: 0 dấu ngày · 1 câu ghi đè · 8 dòng
   - knowledge-base/david.md: 3 dấu ngày · 0 câu ghi đè · 51 dòng
   - skills/working-standards.md: 2 dấu ngày · 0 câu ghi đè · 114 dòng
  ⇒ bộ nao vượt ngưỡng: sua 30 > 25

⇒ NÊN TÁI BẢN TOÀN BỘ (skill restructure): vượt ngưỡng ở nao (sua 30 > 25)
```

## Chéo bộ (phiên điều phối gom và chốt nguồn)
- Giao cho phiên não: luật "nội dung là của David, không khuôn lời" đã mất nguồn nên chuyển về `working-standards.md` mục 0; đổi "chờ ok" thành "duyệt"; luật `rule-david-md-fixed-facts-only` chuyển về standards mục 4; AGENTS luật 2 và global-instructions rút gọn còn câu tóm tắt và trỏ về standards mục 2.
- Giao cho phiên ghi nhớ: viết lại phần thân các ghi nhớ còn chồng lớp (`rule-suggestions-for-david-to-choose`, `rule-telegram-autorun-sessions`, `rule-skills-self-improve`, `video-khong-tu-xuat`, `video-podcast-visual-coverage-30`, `video-self-balancing-layout`, `video-skill-architecture`), thêm `.gitignore` cho `archive/device-*`, chép lại mô tả ở `maps/`.
- Giữ nguyên: `automation/notebook-bot/README.md` còn dấu ngày (nằm ngoài ba bộ, không đo); `projects/rule-review.md` là biên bản cũ.
- Các ghi nhớ trỏ về bản luật theo số mục: kiểm tra lại bằng `grep -n "mục [0-9]" knowledge-base/memory/*.md` sau khi các phiên hoàn thành.


## Hỏi David (gom một lần)
David trả lời 14/11, chọn cả 4 đề xuất:
1. Ken Burns: luật không zoom chỉ áp dụng cho hình quay; ảnh minh hoạ và chuyển động trong đồ hoạ vẫn được trôi chậm; phiên video viết rõ điều này.
2. `david.md` mục 3.1: giữ một câu đủ ý, bỏ dấu ngày "(14/11/2026)"; phiên điều phối đã sửa.
3. Đổi tên `quy-tac-mod-tu-chay` thành `rule-no-interface-mods`, `video-khong-tu-xuat` thành `video-feedback-rerender`; phiên điều phối làm việc này sau khi phiên ghi nhớ hoàn thành.
4. Skill cũ `ask-experts` (đồng bộ từ claude.ai): David tự tắt trên claude.ai.
Các câu nhỏ không cần hỏi (theo đề xuất của phiên con): giữ ghi nhớ `video-standard-version-2026-11-06`, `video-redo-old-videos` tới khi có bộ mẫu mới; dòng "Sáu luật nền" ở david.md giữ nguyên.


## Kiểm chung
- [x] Đủ luật: 4 bảng (video 78 · hỏi 24 · não 35 · ghi nhớ 48), mọi dòng "sống" có nguồn duy nhất; luật "nội dung là của David" đã có lại nguồn duy nhất (standards mục 0)
- [x] Công cụ đo: video 0·0·0, hỏi 0·0·0, não ghi đè 0 · trùng 0 · 2 dấu ngày là ngày dữ kiện trong david.md; "sua 31" về 0 khi gắn tag `republish-3`
- [x] Mẫu chuẩn (15/11): 5 mẫu podcast chạy được. 3 clip dọc giữ nguyên (SSIM 0,976 / 0,980 / 0,976). 2 bản podcast ngang thay đổi hình (`podcast-long-trainer` 0,873, `podcast-long-goals` 0,876) vì áp dụng đúng luật "mỗi lúc một chỗ chữ" (08/11, có sau `standard.jpg` 06/11): phụ đề nhường chỗ khi cảnh / chữ chính hiện, các lúc khác nằm sát đáy. Các lớp khác giữ như cũ. David duyệt chốt (15/11): hai bản ngang đã trở thành `standard.jpg` mới.
  Cách dựng lại dự án mẫu (máy Mac không lưu giữ): sao chép `motion/` từ Drive `mac-backup/video/<tap>/{2-long-version,3-highlight/clip-X}` về `~/Movies/<tap>/{2-full-version,3-highlights/clip-X}/motion` (bỏ `thumb`), đổi tên file `captions→captions, scenes→canh, project→projects, placement→position, speakers→speakers, envelope→audio-envelope, highlight→highlights, output→output`, sửa `from './project.js'` trong `scenes.js`, tạo `media/` rỗng, chạy `npm install` theo `package.json` của `remotion-template` rồi liên kết `node_modules`. Chạy xong thì xoá.
- [x] Việc thật `thu-tai-ban-3`: clip dọc 46 s (`~/Movies/episode-thu-tai-ban-3/3-highlights/clip-A/final-video.mp4`, −13,8 LUFS). David chấm (15/11): "Đạt, đóng mốc"

## Đóng mốc (15/11/2026)
- Đã gắn tag `republish-3`, ghi dòng đợt 3 (kèm ghi bổ sung đợt 2) trong `skills/restructure/history.md`; ngưỡng `rule-sets.json` giữ nguyên (sau khi gắn tag, mọi bộ đều dưới ngưỡng).
- [x] Công cụ kiểm tra liên kết 0 / 0

## Lỗi phát hiện khi chạy việc thật (phát sinh từ đợt chuẩn hoá tên 14/11, không do tái bản)
- `cut-highlights.py`, `highlight-cut-list.py` gọi `import pauses` nhưng file đã đổi tên thành `silences.py` (tên có gạch nối thì không import được); lỗi đã sửa bằng cách nạp theo đường dẫn.
- `create-highlights.sh` lấy `media/source-video.mp4` của dự án gốc; với bản dài kiểu "khung chủ thể", file này đã có khung bo góc trên nền tối nên khi cắt dọc bị lệch mặt. Việc thật dùng `source-video-raw.MP4` (hình quay gốc) và âm thanh đã cân. Lỗi nay đã sửa (15/11): nếu có `source-video-raw.*` cùng độ dài thì hình lấy từ bản thô, âm thanh lấy từ bản đã cân; nếu lệch quá 0,5 s (bản dài đã làm sạch / cắt, ví dụ `episode-partnership-call`) thì công cụ báo và dùng `source-video.mp4` như cũ.
- `check-sample.py` dòng 43: bỏ `makedirs`, chỉ giữ lối tắt `media`; lỗi đã sửa (15/11).
