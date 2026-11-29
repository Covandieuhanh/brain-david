---
name: video-skill-architecture
description: "Kiến trúc bộ skill video (hồ sơ tham số, 20 khối, thư viện hình, mẫu chuẩn; mỗi thay đổi chỉ sửa đúng một chỗ) và bộ 5 video chuẩn 06/11 (04/11, 06/11; gộp 15/11)"
metadata:
  type: project
---

Bộ skill video (`skills/video-production`, lối tắt `~/.claude/skills/video-production`) được tái cấu trúc ngày 2026-11-04 theo ý David: "tách nhỏ để sau này cải tiến chỉ sửa một phần, không viết lại khung".
Kiến trúc có 5 lớp: `guidelines.md` (7 điểm chung của 80 video) · `brand-identity.md` (chọn loại) · `brand-profiles/<loai>.json+.md` (tham số sao chép từ hình mẫu; script đọc qua `skills/video-production/modules/brand_profile.py`, khung dựng đọc `motion/src/profile.json`) · `modules/00…20` (README gồm luật, đầu vào và đầu ra, phụ thuộc) · `asset-library/` (một bộ thành phần hình; mẫu dựng nối bằng lối tắt `src/library`, dự án chép bản thật bằng `cp -RL`). 4 skill là các công thức mỏng. Công cụ kiểm tra: `skills/video-production/standard-samples/check-sample.py` (5 mẫu ở `samples.json`, so với chuẩn bằng SSIM; xem mục gộp bên dưới).

Lịch sử thay đổi giá trị hồ sơ tham số (ngày, giá trị cũ thành giá trị mới, lý do) được ghi ở `skills/video-production/brand-profiles/changelog.md`, không ghi trong file hồ sơ.

**Why:** David sửa skill rất nhiều lần, mỗi lần phải cập nhật lại toàn bộ; David vẫn đang tìm phong cách nên thay đổi là bình thường.
**How to apply:** khi đổi con số, Claude sửa `profile`; khi đổi cách làm, Claude sửa đúng một khối hoặc `asset-library`; sau mỗi lần sửa, Claude chạy `check-sample.py`; Claude không ghi cố định tham số vào mã nguồn hoặc SKILL. Bố cục tự cân bằng, không còn luật 2 trạng thái ([[video-self-balancing-layout]], 07/11). Thói quen chung của mọi skill: `skills/working-standards.md`. Liên quan [[rule-davids-content]].

Nguồn của luật: `skills/video-production/overview.md`. Ghi nhớ này lưu ngày, lời David và lý do.

## Gộp từ `video-skill-architecture` (15/11/2026, vòng tự học hằng tuần: giảm số ghi nhớ xuống 40)

David chốt 06/11/2026: bộ bản chuẩn gồm đúng 5 video, được dựng bằng skill sau khi thêm luật chuyển động. Video ngắn và video dài sau này được làm theo các bản này.

- 3 clip: `videos/dji-16-0511/2026-11-05-becoming-a-trainer/3-highlights/clip-A|B|C`, kế hoạch nằm ở `videos/dji-16-0511/2026-11-05-becoming-a-trainer/3-highlights`.
- Video dài "Đi trainer cho người làm trainer": `videos/dji-16-0511/2026-11-05-becoming-a-trainer/2-full-version`.
- Video dài "Mục tiêu và sứ mệnh": `videos/dji-11-0511/2026-11-05-goals-and-mission/2-full-version`.

Các dự án cũ (vlog, highlight Haruku, podcast năng lực, Miếu Bà Cam, VF3...) đã được chuyển vào Thùng rác cùng ngày; bản hoàn thành của Miếu Bà Cam và VF3 vẫn còn ở Drive `deliverables/vlog/`; nội dung bài đăng cũ đã bị bỏ khỏi repo ngày 07/11/2026 (repo chỉ lưu bộ não), bản sao nằm ở Drive `mac-backup/` (tra cứu [drive-storage.md](../../projects/drive-storage.md)).

**Why:** David muốn máy chỉ lưu bản mới nhất. Trước khi dọn dẹp, máy chỉ còn dưới 5 GB dung lượng trống.

**How to apply:** Bộ mẫu `skills/video-production/standard-samples/samples.json` hiện chỉ có 5 video này, nên không còn kiểm tra tự động cho loại video có người nói và loại ghép vlog. Khi có video mới thuộc các loại đó được duyệt, Claude thêm lại vào bộ mẫu. Liên quan [[video-vertical-main-text-sample]], [[video-long-no-cut]].

Gốc: khối 1 (Bóc tách) của root-thinking.md — tách bộ skill thành các khối nhỏ không trùng nên mỗi lần cải tiến chỉ sửa đúng một chỗ, không viết lại khung.
