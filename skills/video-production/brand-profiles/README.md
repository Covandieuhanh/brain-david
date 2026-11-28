---
description: "Hồ sơ tham số video: những gì sao chép từ hình mẫu (lớp đổi nhiều), json chung và theo loại."
---

# Hồ sơ tham số — nơi chứa những gì SAO CHÉP TỪ HÌNH MẪU (lớp đổi nhiều nhất)

- `shared.json` — tham số cả 4 loại; `<loai>.json` ghi đè. Script đọc qua `modules/brand_profile.py`; khung dựng đọc `motion/src/profile.json`
  (chép lúc tạo dự án — dự án cũ giữ hồ sơ lúc tạo).
- Mỗi `<loai>.md`: hình mẫu chính của loại, ý nghĩa từng khoá. Lịch sử đổi giá trị (ngày · giá trị cũ và giá trị mới · hình mẫu / lý do)
  được ghi ở sổ [changelog.md](changelog.md), không đọc lúc làm việc.
- **Đổi một con số thì chỉ sửa ở đây** (thêm 1 dòng vào sổ). Không sửa code, không sửa skill.
- Hai hình mẫu mâu thuẫn nhau thì Claude theo "hình mẫu chính" ghi ở đầu file .md của loại đó.
