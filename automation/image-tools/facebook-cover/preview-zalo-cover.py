#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Zalo cá nhân: python3 preview-zalo-cover.py <thư mục có cover-640x700.png>
Vùng hiển thị đo từ ảnh chụp màn hình ứng dụng Zalo trên iPhone ngày 04/12/2026 (khung 640x700):
- Điện thoại hiện cả bề ngang, chỉ thấy dải giữa khoảng y 110–590 (tỉ lệ 4:3); phía trên y 170 có dòng chữ hướng dẫn khi đổi ảnh và các nút của trang.
- Ảnh đại diện là vòng tròn đè giữa mép dưới, tâm khoảng (320, 540), bán kính khoảng 116 (gồm viền trắng).
Công cụ đo trên text-only-640x700.png (render-cover.sh xuất): chữ phải nằm trong x 40–600, y 170–585 và không nằm trong vòng ảnh đại diện
(nới thêm 12 điểm ảnh), rồi xuất preview-zalo-full.png (cả ảnh, có vạch vùng điện thoại thấy) và preview-zalo-mobile.png (đúng phần
điện thoại thấy, thu về rộng 390 điểm ảnh, vòng tròn xám là ảnh đại diện).
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-640x700.png').convert('RGB')
pixels = Image.open(project_folder + '/text-only-640x700.png').convert('RGB').load()

MOBILE_VISIBLE_TOP, MOBILE_VISIBLE_BOTTOM = 110, 590
SAFE_LEFT, SAFE_RIGHT, SAFE_TOP, SAFE_BOTTOM = 40, 600, 170, 585
AVATAR_CENTER, AVATAR_RADIUS, AVATAR_MARGIN = (320, 540), 116, 12

# Điểm ảnh khác màu nền khung (lấy ở góc trên trái) là chữ hoặc nét trang trí, đúng cả nền tối lẫn nền sáng.
frame_color = pixels[2, 2]
text_points = [(x, y) for x in range(640) for y in range(700)
               if sum(abs(a - b) for a, b in zip(pixels[x, y], frame_color)) > 60]
left_edge = min(x for x, _ in text_points); right_edge = max(x for x, _ in text_points)
top_edge = min(y for _, y in text_points); bottom_edge = max(y for _, y in text_points)
center_x, center_y = AVATAR_CENTER
covered = sum(1 for x, y in text_points
              if (x - center_x) ** 2 + (y - center_y) ** 2 <= (AVATAR_RADIUS + AVATAR_MARGIN) ** 2)
print('Khung chữ: x', left_edge, '–', right_edge, ', y', top_edge, '–', bottom_edge,
      f'(đạt khi nằm trong x {SAFE_LEFT}–{SAFE_RIGHT}, y {SAFE_TOP}–{SAFE_BOTTOM})')
print('Chữ trong vòng ảnh đại diện:', covered, 'điểm (đạt khi bằng 0)')
passed = (left_edge >= SAFE_LEFT and right_edge <= SAFE_RIGHT and top_edge >= SAFE_TOP
          and bottom_edge <= SAFE_BOTTOM and covered == 0)
print('Kết luận:', 'đạt' if passed else 'chưa đạt')

avatar_box = (center_x - AVATAR_RADIUS, center_y - AVATAR_RADIUS, center_x + AVATAR_RADIUS, center_y + AVATAR_RADIUS)
full = cover.copy()
drawing = ImageDraw.Draw(full)
drawing.rectangle((0, MOBILE_VISIBLE_TOP, 639, MOBILE_VISIBLE_BOTTOM), outline=(231, 147, 119), width=2)
drawing.ellipse(avatar_box, fill=(70, 70, 70), outline=(240, 240, 240), width=6)
full.save(project_folder + '/preview-zalo-full.png')

mobile = cover.crop((0, MOBILE_VISIBLE_TOP, 640, MOBILE_VISIBLE_BOTTOM))
ImageDraw.Draw(mobile).ellipse((avatar_box[0], avatar_box[1] - MOBILE_VISIBLE_TOP, avatar_box[2], avatar_box[3] - MOBILE_VISIBLE_TOP),
                               fill=(70, 70, 70), outline=(255, 255, 255), width=6)
mobile.resize((390, int((MOBILE_VISIBLE_BOTTOM - MOBILE_VISIBLE_TOP) * 390 / 640))).save(project_folder + '/preview-zalo-mobile.png')
sys.exit(0 if passed else 1)
