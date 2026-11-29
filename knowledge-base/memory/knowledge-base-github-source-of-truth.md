---
name: knowledge-base-github-source-of-truth
description: "GitHub brain-david là bản gốc của bộ não — có gì mới cho skill hoặc bộ não thì ĐẨY NGAY (bắt buộc); chỉ giữ mẫu, biểu mẫu, luật, hồ sơ; sản phẩm ở lại máy hoặc tài khoản làm ra nó"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a3db5b56-cfbd-4990-a23d-3d0562a49e99
  modified: 2026-11-07T15:40:01.698Z
---

David chốt 07/11/2026: GitHub là bộ não để dùng với bất kỳ tài khoản Claude hay AI nào, làm ra cùng một chuẩn.

**Luật bắt buộc (07/11/2026, tối):** có gì mới cho skill hoặc bộ não (luật, quyết định, ghi nhớ, hồ sơ, việc làm chưa xong, mẫu, biểu mẫu, script) thì AI đẩy lên GitHub ngay khi xong thay đổi đó (`bash automation/sync.sh --push`), không chờ David nói "cập nhật não". **Đồng bộ 2 chiều (07/11/2026):** trên Mac chính, `~/.claude/david.md`, `CLAUDE.md`, các skill, thư mục bộ nhớ và `~/Movies/_content-catalog/content-catalog.md` là lối tắt trỏ vào repo, nên máy và repo là một bản. Hook trong `~/.claude/settings.json` (do `install-brain.sh` cài): `SessionStart` kéo từ GitHub về (`sync.sh --pull`), `SessionEnd` đẩy lên. Mac và GitHub phải luôn giống nhau. Repo phải xếp gọn, phần nào ra phần đó, tìm thủ công được ngay.

**Bộ não là đủ mọi dữ liệu dùng chung** (David nói rõ 07/11/2026, tối): ai, máy nào, tài khoản Claude hay AI viết mã nào dùng bộ não cũng phải có đủ dữ liệu. Gồm: hồ sơ, luật, bộ nhớ, skill, **tài liệu tham khảo** (`references/`, ví dụ hồ sơ CCL làm hình mẫu chuẩn), nghiên cứu, việc đang làm chưa xong (status-report, sổ danh mục, kho 100 video, rà soát), và **mẫu, biểu mẫu** (đặt trong skill, ví dụ `skills/video-production/standard-samples/`, `skills/video-production/modules/19-posting/posting-plan-template.md`). Chỉ **sản phẩm** làm ra từ bộ não (dự án video, bài viết, bài đăng, kịch bản từng dự án) mới ở lại máy và tài khoản làm ra nó; cộng thêm dữ liệu khách và giấy tờ cá nhân (`~/Documents/2-personal/`). Lịch sử git cũ giữ nguyên.

**Why:** máy nào gắn với thư mục của máy đó; GitHub là nơi duy nhất mọi tài khoản cùng đọc, nên bộ não phải luôn mới nhất ở đó.
**How to apply:** sửa skill hoặc bộ não xong là chạy đồng bộ với --push trong cùng lượt. Muốn đưa gì lên repo thì hỏi "đây là dữ liệu dùng chung hay sản phẩm?"; dùng chung thì đưa lên. Sản phẩm để ở `~/Movies` và Drive; trong status-report chỉ ghi đường dẫn trên máy. Sửa hồ sơ ở đâu cũng được: `~/.claude/david.md` và `knowledge-base/david.md` là cùng một file. Liên quan [[knowledge-base-naming-convention]].

**Repo và lệnh (gộp từ ghi nhớ `co-so-tri-thuc-repo-david-claude`, 08/11/2026):** https://github.com/Covandieuhanh/brain-david (**công khai**: David chốt 20/11/2026 "cứ để công khai đi vì cũng không có mật khẩu hay token nào trên đó"; AI quét lại cả lịch sử git không thấy bí mật), bản trên máy `~/Documents/brain-david`, lập 05/11/2026. David nói **"cập nhật não"** thì AI sửa `status-report.md` nếu trạng thái đổi, rồi chạy `bash automation/sync.sh --push` (quét bí mật, commit, kéo về rồi đẩy lên). Hồ sơ thấu hiểu `knowledge-base/personal-profile.md` là bản đã bỏ số nợ và khoản chi; bản có số chỉ ở Drive `claude-backup-2026-11-07/`. Đổi tài khoản Claude: `setup-guide.md` mục 1. **Không đưa lên:** lịch sử chat thô, cookie, `.claude.json`, `~/Documents/mk.csv`, video.

Nguồn của luật: `AGENTS.md` luật một GitHub công khai giữ toàn bộ bộ não và `setup-guide.md`. Ghi nhớ này giữ ngày, lời David, lý do.

**Một repo (David 29/11/2026: "gộp hết mọi thứ vào link github công khai brain-david … mọi nơi dùng chung 1 github thôi"):** toàn bộ bộ não, kể cả phần chỉ chạy trên Mac chính (bot, lịch, trang xem kết quả; `automation/mac-only-list.txt`), nằm trong repo công khai brain-david. Repo riêng tư bo-nao-david-mac (tách ngày 20/11) đã gộp lại ở commit a1937ba, nội dung 71 tệp giống hệt. Liên quan [[knowledge-base-multiple-devices]].

Gốc: khối 1 (Bóc tách) của root-thinking.md — bộ não chỉ có một bản gốc trên GitHub, mỗi thứ nằm đúng một chỗ, nên máy nào, tài khoản nào đọc cũng ra cùng một chuẩn.
