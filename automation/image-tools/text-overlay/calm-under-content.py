#!/usr/bin/env python3
"""Làm dịu ảnh nền ngay dưới vùng nội dung, để hoạ tiết trang trí không chồng lên chữ (chuẩn thiết kế ảnh, luật nền dịu dưới nội dung).

Lời David (04/12/2026): "các chữ với các hoạ tiết đang chồng lên nhau ... có trang trí thì cũng không được phép gây rối cho các nội dung".

Cách làm:
1. Đọc text-only.png (lớp chữ dựng trên nền phẳng, do render-overlay.sh xuất) để biết chỗ nào có nội dung.
2. Nới vùng nội dung ra một khoảng đệm, làm mềm mép, thành mặt nạ.
3. Trong mặt nạ, ảnh nền gốc được thay dần bằng bản nền dịu: làm mờ mạnh rồi pha với màu nền phẳng,
   nên vân đá, cánh hoa, lá vàng nằm dưới chữ chỉ còn là bóng nhạt; ngoài mặt nạ hoạ tiết giữ nguyên.

Cách dùng: python3 calm-under-content.py <thư mục dự án> <ảnh nền gốc> [khoảng đệm] [độ dịu]
  Thư mục dự án cần text-only.png. Kết quả ghi đè background.png của thư mục (đúng cỡ khổ xuất gấp đôi), kèm calm-mask.png để soát.
  Khoảng đệm tính bằng điểm ảnh trên khung 1600 (mặc định 22); độ dịu từ 0 tới 1 (mặc định 0.9).
"""
import sys
import pathlib
from PIL import Image, ImageChops, ImageFilter

folder = pathlib.Path(sys.argv[1])
source = pathlib.Path(sys.argv[2])
padding = int(sys.argv[3]) if len(sys.argv) > 3 else 22
strength = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9

text_only = Image.open(folder / "text-only.png").convert("RGB")
width, height = text_only.size
flat_color = text_only.getpixel((2, 2))
# Điểm ảnh khác màu nền phẳng là nội dung (chữ, khung, logo, mã QR, ảnh khách mời).
difference = ImageChops.difference(text_only, Image.new("RGB", text_only.size, flat_color)).convert("L")
content = difference.point(lambda value: 255 if value > 18 else 0)
# Nới vùng nội dung bằng bộ lọc lớn nhất nhiều lượt (mỗi lượt cửa sổ 9 điểm ảnh nới thêm 4), rồi làm mềm mép.
for _ in range(max(1, padding // 4)):
    content = content.filter(ImageFilter.MaxFilter(9))
mask_small = content.filter(ImageFilter.GaussianBlur(padding * 0.8)).point(lambda value: int(min(255, value * 1.6) * strength))

output_size = (width * 2, height * 2)
background = Image.open(source).convert("RGB").resize(output_size, Image.LANCZOS)
background = background.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
# Bản nền dịu: mờ mạnh để mất vân và nét hoa, pha với màu nền trung bình của chính ảnh để giữ tông.
average = background.resize((1, 1), Image.LANCZOS).getpixel((0, 0))
softened = background.filter(ImageFilter.GaussianBlur(40))
calm = Image.blend(softened, Image.new("RGB", output_size, average), 0.55)
mask = mask_small.resize(output_size, Image.LANCZOS)
Image.composite(calm, background, mask).save(folder / "background.png")
mask.save(folder / "calm-mask.png")
print("Đã làm dịu nền dưới nội dung:", folder / "background.png")
