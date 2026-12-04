#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Zalo cá nhân: python3 preview-zalo-cover.py <thư mục có cover-640x700.png>
Công cụ đo trên text-only-640x700.png (render-cover.sh xuất), in khung bao của chữ (sáng hoặc tối) (đạt khi nằm trong dải an toàn giữa x 40–600, y 180–450),
rồi xuất preview-zalo-full.png (cả ảnh, có vạch dải an toàn) và preview-zalo-safe-band.png (chỉ dải giữa 640x340),
trong đó vòng tròn xám là chỗ ảnh đại diện Zalo đè lên giữa mép dưới.
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-640x700.png').convert('RGB')
# Đo trên bản chỉ có chữ do render-cover.sh xuất, để ánh sáng của ảnh nền không bị tính là chữ.
pixels = Image.open(project_folder + '/text-only-640x700.png').convert('RGB').load()

# Tìm khung bao của chữ: điểm ảnh khác màu nền khung (lấy ở góc trên trái) là chữ hoặc nét trang trí, đúng cả nền tối lẫn nền sáng.
frame_color = pixels[2, 2]
left_edge, right_edge, top_edge, bottom_edge = 640, 0, 700, 0
for x in range(640):
    for y in range(700):
        if sum(abs(a - b) for a, b in zip(pixels[x, y], frame_color)) > 60:
            left_edge, right_edge = min(left_edge, x), max(right_edge, x)
            top_edge, bottom_edge = min(top_edge, y), max(bottom_edge, y)
inside = left_edge >= 40 and right_edge <= 600 and top_edge >= 180 and bottom_edge <= 450
print('Khung chữ: x', left_edge, '–', right_edge, ', y', top_edge, '–', bottom_edge, '→', 'đạt' if inside else 'chưa đạt (cần nằm trong x 40–600, y 180–450)')

# Cả ảnh: vạch dải an toàn và ảnh đại diện giả định ở giữa mép dưới dải.
full = cover.copy()
drawing = ImageDraw.Draw(full)
drawing.rectangle((0, 180, 639, 520), outline=(231, 147, 119), width=2)
# Vạch giới hạn chữ ở y 450 (chữ phải dừng trên vạch này vì ảnh đại diện đè phía dưới).
for x in range(0, 640, 12): drawing.line((x, 450, x + 6, 450), fill=(231, 147, 119), width=2)
drawing.ellipse((250, 460, 390, 600), fill=(70, 70, 70), outline=(240, 240, 240), width=5)
full.save(project_folder + '/preview-zalo-full.png')

# Chỉ dải giữa, trường hợp Zalo chỉ hiện 640x340.
safe_band = cover.crop((0, 180, 640, 520))
ImageDraw.Draw(safe_band).ellipse((250, 280, 390, 420), fill=(70, 70, 70), outline=(240, 240, 240), width=5)
safe_band.save(project_folder + '/preview-zalo-safe-band.png')
