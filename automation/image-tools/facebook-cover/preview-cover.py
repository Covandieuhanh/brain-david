#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Facebook trên máy tính và điện thoại: python3 preview-cover.py <thư mục có cover-1640x624.png>
Công cụ in mép phải của chữ sáng (phải không quá 1360 vì điện thoại cắt hai bên khung 1640),
rồi xuất preview-desktop.png và preview-mobile.png, trong đó vòng tròn xám là chỗ ảnh đại diện đè lên ảnh bìa.
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-1640x624.png').convert('RGB')
pixels = cover.load()

# Tìm mép phải của chữ sáng màu kem trong vùng chữ bên phải.
text_right_edge = 0
for x in range(800, 1640):
    for y in range(100, 580):
        red, green, blue = pixels[x, y]
        if red > 200 and green > 190 and blue > 180:
            text_right_edge = max(text_right_edge, x)
print('Mép phải của chữ:', text_right_edge, '(đạt khi không quá 1360)')

# Máy tính: ảnh đại diện đè khoảng x 60–420, từ y 450.
desktop = cover.copy()
ImageDraw.Draw(desktop).ellipse((60, 450, 420, 810), fill=(70, 70, 70), outline=(240, 240, 240), width=8)
desktop.save(project_folder + '/preview-desktop.png')

# Điện thoại: chỉ thấy khoảng x 265–1375; ảnh đại diện lớn đè khoảng x 280–800, từ y 390.
mobile = cover.crop((265, 0, 1375, 624))
ImageDraw.Draw(mobile).ellipse((280 - 265, 390, 800 - 265, 910), fill=(70, 70, 70), outline=(240, 240, 240), width=8)
mobile = mobile.resize((780, int(624 * 780 / 1110)))
mobile.save(project_folder + '/preview-mobile.png')
