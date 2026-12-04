#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Facebook trên máy tính và điện thoại: python3 preview-cover.py <thư mục có cover-1640x624.png>
Công cụ in mép trái và mép phải của chữ (mép trái không dưới 280, mép phải không quá 1360 vì điện thoại cắt hai bên khung 1640),
rồi xuất preview-desktop.png và preview-mobile.png, trong đó vòng tròn xám là chỗ ảnh đại diện đè lên ảnh bìa.
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-1640x624.png').convert('RGB')
pixels = cover.load()

# Đo trên bản chỉ có chữ (text-only-1640x624.png do render-cover.sh xuất): điểm ảnh khác màu nền khung là chữ hoặc nét trang trí,
# nên đo đúng cả chữ sáng trên nền tối lẫn chữ tối trên nền sáng. Thiếu bản đó thì đo chữ sáng màu kem trên ảnh hoàn chỉnh như cũ.
text_left_edge, text_right_edge = 1640, 0
try:
    text_pixels = Image.open(project_folder + '/text-only-1640x624.png').convert('RGB').load()
    frame_color = text_pixels[2, 2]
    is_text = lambda x, y: sum(abs(a - b) for a, b in zip(text_pixels[x, y], frame_color)) > 60
except FileNotFoundError:
    is_text = lambda x, y: pixels[x, y][0] > 200 and pixels[x, y][1] > 190 and pixels[x, y][2] > 180
for x in range(200, 1640):
    for y in range(20, 604):
        if is_text(x, y):
            text_left_edge, text_right_edge = min(text_left_edge, x), max(text_right_edge, x)
print('Mép trái của chữ:', text_left_edge, '(đạt khi không dưới 280) · Mép phải của chữ:', text_right_edge, '(đạt khi không quá 1360)')

# Máy tính: ảnh đại diện đè khoảng x 60–420, từ y 450.
desktop = cover.copy()
ImageDraw.Draw(desktop).ellipse((60, 450, 420, 810), fill=(70, 70, 70), outline=(240, 240, 240), width=8)
desktop.save(project_folder + '/preview-desktop.png')

# Điện thoại: chỉ thấy khoảng x 265–1375; ảnh đại diện lớn đè khoảng x 280–800, từ y 390.
mobile = cover.crop((265, 0, 1375, 624))
ImageDraw.Draw(mobile).ellipse((280 - 265, 390, 800 - 265, 910), fill=(70, 70, 70), outline=(240, 240, 240), width=8)
mobile = mobile.resize((780, int(624 * 780 / 1110)))
mobile.save(project_folder + '/preview-mobile.png')
