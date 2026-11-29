---
description: "Dự án liên kết tri thức (14/11): chuyển bộ não thành mạng lưới file liên kết với nhau để Claude tra cứu nhanh, tốn ít token; mục tiêu, thiết kế, việc đã làm, số đo trước / sau, việc còn lại."
---

# Liên kết tri thức: bộ nhớ có liên kết cho Claude

> Lập 14/11/2026 theo lời David: "tôi sẽ trao đổi rất nhiều và dần dần sẽ cần lưu trữ và truy xuất lượng lớn thông tin. Tôi chỉ làm việc trực tiếp với Claude." Ban đầu tên "kế hoạch Obsidian"; David chốt cùng ngày: "triển khai bộ quy tắc và liên kết file đi, vậy thì không cần obsidian nữa".
> Trạng thái: **đã triển khai 14/11/2026**. Luật đang áp dụng: [knowledge-base/link-conventions.md](../knowledge-base/link-conventions.md). Ghi chú kiến thức về lý do: [knowledge-links](../knowledge-base/knowledge/knowledge-links.md).

## 1. Mục tiêu

| # | Mục tiêu | Đo bằng | Kết quả 14/11 |
|---|---|---|---|
| 1 | Tra cứu nhanh, tốn ít token, ít bỏ sót | 10 câu hỏi thử (`automation/links/measure-retrieval.py`) | Đọc ít hơn **48%** byte (261 KB → 138 KB), trả lời đúng **9/10** so với 7/10 |
| 2 | Không có file rời rạc | Công cụ kiểm tra: file mồ côi, link gãy | 239 file · gãy 0 · mồ côi 0 · thiếu mô tả 0 (lúc đầu: 21 link gãy, 66 mồ côi, 147 thiếu mô tả) |
| 3 | Lưu cả phần Claude giải thích | Ghi chú `knowledge-base/knowledge/` | 3 ghi chú đầu tiên: Telegram bot, Mini App, liên kết tri thức |
| 4 | Dựng lại 100% từ GitHub | Liên kết nằm trong file, công cụ kiểm tra nằm trong repo | Đạt: không cần app nào |
| 5 | David không phải làm thêm việc gì | — | Đạt: không cần mở Obsidian |

## 2. Thiết kế

- **Vault = chính thư mục bộ não**, không di chuyển file. Không dùng app Obsidian (mở thư mục bằng Obsidian chỉ để xem thêm, không bắt buộc).
- **Bốn lớp**: mô tả đầu file (`description:`) · chỉ mục tự sinh [index-catalog.md](../knowledge-base/index-catalog.md) · bản đồ nội dung [maps/](../maps/README.md) (6 trang) · liên kết bằng link tương đối.
- **Công cụ kiểm tra** `automation/links/check-links.py`: phát hiện link gãy (chặn push lên GitHub), file mồ côi, file thiếu mô tả; sinh lại chỉ mục. Công cụ chạy trong `automation/sync.sh`.
- **File miễn mô tả** (danh sách ghi trong công cụ kiểm tra): file nạp mỗi phiên (AGENTS.md, CLAUDE.md, global-instructions.md), hồ sơ David (david.md, personal-profile.md, không sửa khi chưa hỏi), MEMORY.md, README.md (trang GitHub), bot-rules.md (được chép thành lời nhắc của bot).
- **Luồng cập nhật nội dung mới**: `skills/working-standards.md` mục 4 (file mới có mô tả + dòng bản đồ; kiến thức đáng lưu thì ghi vào `knowledge/`); AGENTS.md chỉ dẫn cách tra cứu (grep chỉ mục trước).

## 3. Việc đã làm (14/11)

- [x] Đo trước: 10 câu hỏi thử `automation/links/test-questions.json`
- [x] Thêm thuật ngữ mới vào `glossary.md` (Bản đồ nội dung `maps`, Chỉ mục `index-catalog`, Ghi chú kiến thức `knowledge`, Quy ước liên kết, Kiểm tra liên kết, Đo truy xuất, Câu hỏi thử; khoá `description`)
- [x] Luật `knowledge-base/link-conventions.md`
- [x] Công cụ kiểm tra + chỉ mục tự sinh, gắn vào `sync.sh`
- [x] Sửa 21 link `[[...]]` gãy trong ghi nhớ (tên cũ trước đợt chuẩn hoá tên 14/11)
- [x] Mô tả một câu cho 145 file
- [x] 6 trang bản đồ: gốc, hồ sơ và chiến lược, sản phẩm và đào tạo, sản xuất video, bộ não và tự động hoá, kiến thức
- [x] 3 ghi chú kiến thức đầu tiên
- [x] Luật cuối việc + AGENTS.md cách tra cứu + ghi nhớ `knowledge-base-knowledge-links`
- [x] Đo sau

## 4. Còn lại

- [x] Sổ tay riêng `~/Documents/2-personal/notebook-bot/` đã được liên kết (David: "nối sổ tay đi", 14/11): `maps.md` chứa mô tả từng sổ, `index-catalog.md` tự sinh, 21 file · gãy 0 · mồ côi 0; bot thêm dòng bản đồ khi tạo nhóm mới; không đưa lên GitHub.
- [ ] Câu 4 (luật bot Sổ nhớ) vẫn trả lời sai vì nhiều file cùng nói về bot: tiếp tục theo dõi, không chỉnh mô tả chỉ để "ăn" bài đo.
- [ ] Đo lại khi kho tăng thêm nhiều; khi đạt khoảng 1.000 ghi chú hoặc tỉ lệ đúng dưới 8/10 thì cân nhắc tìm kiếm theo nghĩa (script chỉ mục theo nghĩa chạy trực tiếp trên file).
