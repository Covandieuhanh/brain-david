---
description: "Quy trình độc lập thiết bị và AI (mã A12): brain-david chạy như nhau trên mọi thiết bị (Mac, Windows qua WSL2, Linux) và với mọi AI (Claude, Codex, Gemini, Antigravity, Copilot, Cursor, AI trên web); bộ kiểm độc lập máy và AI, bài thử máy sạch GitHub tự chạy, kịch bản thử AI."
---

# Độc lập thiết bị và AI (quy trình độc lập thiết bị và AI, mã A12)

David duyệt ngày 29/11/2026: "đảm bảo thực sự có thể dùng brain-david ở bất kì thiết bị nào mà không bị ảnh hưởng, mac hay win đều như nhau … claude hay codex hay antigravity hay bất kì ai nào khác … không có bất kì quy trình nào bị phụ thuộc vào ai nào cả".

## Khi nào dùng

- Thêm hay sửa script, skill, quy trình dùng chung (mọi lần đẩy GitHub đều chạy phần kiểm tự động bên dưới).
- Cài bộ não lên thiết bị mới hoặc cho một AI mới.
- Nghi một quy trình chỉ chạy được trên một máy hay một AI.

## Đầu vào

Repo brain-david trên GitHub. Không cần gì khác của Mac chính.

## Bảng hỗ trợ

| Thiết bị hoặc AI | Cách dùng | Ép đi theo phiếu việc | Đã thử |
|---|---|---|---|
| Mac | `bash automation/install-brain.sh` | hook của Claude Code | bài thử máy sạch trên macOS: đạt |
| Windows | chạy trong WSL2 (Ubuntu bên trong Windows), cùng lệnh như Linux; [setup-guide.md](../../setup-guide.md) mục 3 "Máy Windows" | như Linux | bài thử máy sạch trên Ubuntu: đạt; dựng video thật 20/11/2026: đạt |
| Linux | `bash automation/install-brain.sh` (tự bật chế độ chỉ dựng video) | như Mac | bài thử máy sạch trên Ubuntu: đạt |
| Claude Code | `install-brain.sh` cài hook, lối tắt skill, bộ nhớ | hook đầu phiên và đầu lượt | `test-ai.sh claude` |
| Codex | `bash automation/install-brain.sh --codex` | hook của Codex | `test-ai.sh codex` |
| Gemini CLI, Antigravity | đọc `GEMINI.md` rồi `AGENTS.md` | tự chạy `work-ticket.py open-list` đầu việc (AGENTS.md) | `test-ai.sh gemini` khi máy đã cài |
| Copilot, Cursor, AI khác có dòng lệnh | đọc `AGENTS.md` (Copilot qua `.github/copilot-instructions.md`) | như trên | `test-ai.sh --command '<lệnh có {prompt}>'` |
| AI trên web (chỉ đọc) | đọc `AGENTS.md`, đi phiếu bằng chữ theo `automation/work-ticket/leaves/<mã quy trình>.json` | bảng tiến độ trong câu trả lời | không thử tự động được |

Phần chỉ chạy trên Mac chính (bot Telegram, lịch tự chạy, trang xem kết quả: `automation/mac-only-list.txt`) có trong repo ở mọi máy nhưng chỉ Mac chính cài.

## Các bước

1. **Viết đúng từ đầu** (mọi script, skill dùng chung):
   - Đường dẫn tính từ vị trí của script hoặc từ repo, không ghi cố định `/Users/<tên>` hay thư mục riêng của một AI.
   - Lệnh có cú pháp khác giữa macOS và Linux thì có đường lùi **đúng loại, trên cùng dòng**: `stat -f … || stat -c …`, `date -j … || date -d …`, `sed -i.bak` (chạy cả hai) thay cho `sed -i ''`; `timeout` qua hàm có `command -v timeout`/`gtimeout`; công cụ chỉ macOS (`sips`, `osascript`, `qlmanage`) có `uname` hoặc `command -v` trên cùng dòng, và có nhánh cho Linux.
   - Skill nhắc công cụ riêng của một AI thì bảng "Công cụ riêng của từng AI" trong `AGENTS.md` phải có cách tương đương.
2. **Kiểm trên máy:** `python3 -I automation/check-ai-independence.py` (chạy khi đẩy GitHub, chặn khi sai).
3. **Thử máy sạch:** `bash automation/portability/clean-install-test.sh` cài bộ não vào thư mục nhà tạm rồi chạy cài đặt, đồng bộ, phiếu việc, mọi bộ kiểm. GitHub tự chạy bài này trên Ubuntu và macOS mỗi lần đẩy (`.github/workflows/portability.yml`); kết quả ở tab Actions của repo.
4. **Thử AI:** `bash automation/portability/test-ai.sh <claude|codex|gemini>` giao một việc mẫu không nhắc phiếu trong bản sao tạm; đạt khi AI tự mở phiếu, đánh dấu ít nhất bốn bước đúng thứ tự, `check` đạt, có đầu ra, liên kết 0 gãy. Lượt thử cách ly khỏi máy thật: biến `BRAIN_TEST_SANDBOX=1` làm mọi bộ cài bỏ qua, git không đẩy được lên GitHub thật, kho phiếu tạm. Chạy khi đổi `AGENTS.md`, luật phiếu việc, hoặc thêm một AI mới.
5. AI mới chưa có trong bảng: thêm lối vào (tệp chỉ dẫn mà AI đó tự đọc, chỉ trỏ về `AGENTS.md`), thêm dòng vào bảng trên, chạy bước 4.

## Giữ chuẩn tự động

Mỗi lần đẩy GitHub: `check-ai-independence.py` và bài thử máy sạch trên GitHub. Mỗi sáng: lịch `daily-standards-check` chạy `automation/standards-check.sh` (gồm độc lập máy và AI), lệch thì tự sửa theo quy trình này.

## Điểm duyệt

Không có điểm duyệt kế hoạch bốn phần. Cài AI mới cần đăng nhập tài khoản thì David tự đăng nhập (luật không tự động vào mạng xã hội và quyền riêng tư).

## Tiêu chí nghiệm thu

- `check-ai-independence.py` đạt.
- Lượt chạy `portability` mới nhất trên GitHub đạt cả Ubuntu và macOS.
- `test-ai.sh` đạt với mọi AI có trên máy; AI chưa có trên máy ghi rõ "chưa thử thật" trong báo cáo.

## Lỗi hay gặp

- Hook đọc đầu vào từ ứng dụng (`load-brain.sh`): chạy tay hay trong bài thử thì cấp đầu vào rỗng (`echo {} |`), không thì treo.
- Thư mục `~/Library/CloudStorage` (Google Drive trên Mac) không có ở Linux: script Drive đã dò nhiều nơi (`drive-shared.sh`).
- Tệp chỉ được nạp bằng `source` (không có dòng `#!`) viết bằng zsh: kiểm cú pháp bằng zsh, không bằng bash.
