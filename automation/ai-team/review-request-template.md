---
description: "Mẫu yêu cầu soát chỉ đọc giao cho Codex (quy trình đội AI, mã A14): mục tiêu, phạm vi được đọc, tiêu chí đạt, đầu ra có tệp:dòng và tình huống lỗi."
---

# Yêu cầu soát chỉ đọc cho Codex (mẫu)

Chép mẫu này vào thư mục kết quả của việc, điền phần trong ngoặc nhọn, rồi chạy `bash automation/ai-team/codex-review.sh <thư mục> <tệp yêu cầu>`.

---

Bạn là người soát độc lập. Chỉ đọc, không sửa tệp nào.

**Mục tiêu:** {một câu: cần biết điều gì về thay đổi này}

**Phạm vi được đọc:** {danh sách tệp hoặc lệnh git diff cần xem}. Không đọc tệp khoá, mật khẩu, token.

**Tiêu chí đạt:** {điều thay đổi phải làm được, ví dụ: chạy đúng trên macOS và Linux, mã thoát đúng như chú thích}

**Đầu ra (bằng tiếng Việt, ngắn):**
1. Kết luận một dòng: đạt / chưa đạt.
2. Tối đa 8 phát hiện, xếp nặng nhất trước. Mỗi phát hiện: `tệp:dòng` · lỗi gì · tình huống cụ thể làm lỗi xảy ra · cách sửa một câu.
3. Không nêu góp ý về văn phong hay sở thích. Không chắc thì ghi "chưa chắc" kèm lý do.
