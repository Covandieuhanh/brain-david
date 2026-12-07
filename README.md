# brain-david — bộ não dùng chung của David Trần

> **ĐÃ LƯU TRỮ (07/12/2026).** David Cường đã chuyển hẳn sang bộ não mới. Bộ não này không chạy, không ghi thêm, không xoá.  Bộ não mới: https://github.com/Covandieuhanh/davidcuong (thư mục `~/Documents/davidcuong`).

Một repo công khai duy nhất giữ toàn bộ bộ não: luật, hồ sơ, skill, script, mẫu, và cả bot Telegram, lịch tự chạy của Mac chính ([bản đồ Mac chính](maps/main-mac.md)). Bất kỳ AI nào, tài khoản nào đọc xong cũng nhận đúng vai trò, đúng cách làm việc với David và biết việc đang làm chưa xong.

**GitHub là bản gốc của bộ não.** Có gì mới cho skill hoặc bộ não thì AI đẩy lên GitHub ngay. Bộ não có đủ mọi dữ liệu dùng chung: hồ sơ, luật, bộ nhớ, skill, mẫu, biểu mẫu, tài liệu tham khảo, việc làm chưa xong. Chỉ **sản phẩm** (video, bài viết, bài đăng… làm ra từ bộ não) ở lại máy và tài khoản đã làm ra nó.

**AI đọc [AGENTS.md](AGENTS.md) trước.** Cài đặt trên máy mới: xem [setup-guide.md](setup-guide.md).

## Câu mở đầu dán cho AI mới

> Đọc trọn file AGENTS.md trong repo Covandieuhanh/brain-david rồi đọc tiếp theo đúng thứ tự trong đó. Sau khi đọc, tóm tắt tôi là ai, bạn sẽ làm việc với tôi thế nào và việc đang dở là gì. Khi tôi giao việc cần đầu ra, đi theo phiếu việc (mục "Bắt buộc với mọi AI" trong AGENTS.md) từng bước theo thứ tự; không chạy được lệnh thì ghi bảng tiến độ từng bước của quy trình trong câu trả lời và nói rõ bước nào không làm được. Kiểm tra khả năng thực thi theo hướng dẫn cài đặt trước khi bắt đầu.

## Muốn tìm… thì mở…

| Muốn tìm | Mở |
|---|---|
| David là ai, định hướng nghề, lằn ranh | [knowledge-base/david.md](knowledge-base/david.md) |
| Tính cách, điểm mạnh, động cơ | [knowledge-base/personal-profile.md](knowledge-base/personal-profile.md) |
| Luật chung cho mọi phiên Claude | [knowledge-base/global-instructions.md](knowledge-base/global-instructions.md) |
| Tác tử dùng chung (mô hình nhỏ để đọc, tìm, tóm tắt) | [agents/](agents/) |
| Tên chuẩn của file, thư mục | [knowledge-base/glossary.md](knowledge-base/glossary.md) |
| Các quyết định, bài học đã chốt | [knowledge-base/memory/MEMORY.md](knowledge-base/memory/MEMORY.md) (chia nhóm: luật, bộ não, video) |
| Việc nào đang làm chưa xong, câu hỏi còn mở | [status-report.md](status-report.md) |
| Trạng thái từng video, tài nguyên | [projects/content-catalog.md](projects/content-catalog.md) |
| Hỏi trước khi làm | [skills/requirements-gathering/SKILL.md](skills/requirements-gathering/SKILL.md) |
| Toàn bộ hệ thống dựng video | [skills/video-production/overview.md](skills/video-production/overview.md), [shared-rules.md](skills/video-production/shared-rules.md) |
| Sàng lọc nội dung có đáng làm không | [skills/video-production/modules/00-content-screening/](skills/video-production/modules/00-content-screening/) |
| Giọng văn David | [skills/video-production/brand-profiles/david-brand-voice.md](skills/video-production/brand-profiles/david-brand-voice.md) |
| Thông số từng loại video (hồ sơ tham số) | [skills/video-production/brand-profiles/](skills/video-production/brand-profiles/) |
| Video mẫu chuẩn đã chốt | [skills/video-production/standard-samples/](skills/video-production/standard-samples/) |
| Biểu mẫu kế hoạch đăng bài | [skills/video-production/modules/19-posting/](skills/video-production/modules/19-posting/) |
| Biểu mẫu ghi số liệu sau khi đăng | [skills/video-production/modules/16-metrics-analysis/metrics-form.md](skills/video-production/modules/16-metrics-analysis/metrics-form.md) |
| Hồ sơ CCL, hình mẫu chuẩn (kèm bảng thuật ngữ Anh – Việt) | [references/ccl/ccl-profile-vietnamese.md](references/ccl/ccl-profile-vietnamese.md) |
| Nghiên cứu kênh, video mẫu | [research/](research/) |
| Cài đặt máy mới, đổi tài khoản | [setup-guide.md](setup-guide.md) |

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `AGENTS.md` | Điểm vào cho mọi AI |
| `CLAUDE.md` | Điểm vào cho Claude Code khi mở repo này |
| `status-report.md` | Đang làm gì, việc tiếp theo |
| `knowledge-base/` | Hồ sơ David, luật toàn cục, bộ nhớ (`memory/`) |
| `skills/` | Toàn bộ skill: dựng video, phân phối đa kênh, hỏi chuyên gia, trình duyệt; mẫu và biểu mẫu nằm trong skill |
| `projects/` | Việc đang làm chưa xong: sổ danh mục, kho 100 video, rà soát video cũ |
| `references/` | Tài liệu gốc làm hình mẫu chuẩn lâu dài (hồ sơ CCL) |
| `research/` | Nguyên liệu đã tra cứu, có ngày ở tên file |
| `scripts/` | Cài đặt vào máy, đồng bộ 2 chiều, hook, quét bí mật |

## Đồng bộ

Trên Mac đã chạy `automation/install-brain.sh`, các file bộ não trong `~/.claude` là lối tắt trỏ vào repo này, nên máy và repo là một bản. Hook tự kéo về ở đầu phiên và đẩy lên ở cuối phiên. Đồng bộ thủ công (nói với Claude Code **"cập nhật não"**, hoặc tự chạy lệnh):

```bash
bash automation/sync.sh
```
