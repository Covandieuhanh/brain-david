#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Facebook trên máy tính và điện thoại: python3 preview-cover.py <thư mục có cover-1640x624.png>
Vùng hiển thị đo từ ảnh chụp màn hình ứng dụng Facebook trên iPhone ngày 04/12/2026 (khung 1640x624):
- Điện thoại chỉ thấy khoảng x 351–1288 và y 0–564 (phía dưới bị thẻ trắng của trang cá nhân che); ảnh đại diện là hình tròn ở giữa, tâm khoảng (820, 500), bán kính khoảng 214.
- Máy tính: ảnh đại diện đè góc trái dưới, khoảng x 60–420 từ y 450.
Công cụ kiểm chữ nằm trong x 370–1270 và y không quá 550, không nằm trong hai vùng ảnh đại diện (vòng tròn điện thoại được nới thêm 12 điểm ảnh),
rồi xuất preview-desktop.png và preview-mobile.png, trong đó vòng tròn xám là chỗ ảnh đại diện đè lên ảnh bìa.
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-1640x624.png').convert('RGB')
pixels = cover.load()

MOBILE_VISIBLE = (351, 0, 1288, 564)          # vùng điện thoại thấy được: trái, trên, phải, dưới
MOBILE_AVATAR_CENTER, MOBILE_AVATAR_RADIUS = (820, 500), 214
DESKTOP_AVATAR = (60, 450, 420, 810)           # hình tròn ảnh đại diện trên máy tính
SAFE_LEFT, SAFE_RIGHT, SAFE_BOTTOM = 370, 1270, 550
AVATAR_MARGIN = 12

# Đo trên bản chỉ có chữ (text-only-1640x624.png do render-cover.sh xuất): điểm ảnh khác màu nền khung là chữ hoặc nét trang trí,
# nên đo đúng cả chữ sáng trên nền tối lẫn chữ tối trên nền sáng. Thiếu bản đó thì đo chữ sáng màu kem trên ảnh hoàn chỉnh.
try:
    text_pixels = Image.open(project_folder + '/text-only-1640x624.png').convert('RGB').load()
    frame_color = text_pixels[2, 2]
    is_text = lambda x, y: sum(abs(a - b) for a, b in zip(text_pixels[x, y], frame_color)) > 60
except FileNotFoundError:
    is_text = lambda x, y: pixels[x, y][0] > 200 and pixels[x, y][1] > 190 and pixels[x, y][2] > 180

text_points = [(x, y) for x in range(0, 1640, 2) for y in range(0, 624, 2) if is_text(x, y)]
left_edge = min(x for x, _ in text_points)
right_edge = max(x for x, _ in text_points)
bottom_edge = max(y for _, y in text_points)
print('Mép trái của chữ:', left_edge, f'(đạt khi không dưới {SAFE_LEFT}) · Mép phải của chữ:', right_edge,
      f'(đạt khi không quá {SAFE_RIGHT}) · Mép dưới của chữ:', bottom_edge, f'(đạt khi không quá {SAFE_BOTTOM})')

def inside_ellipse(x, y, left, top, right, bottom):
    center_x, center_y, radius_x, radius_y = (left + right) / 2, (top + bottom) / 2, (right - left) / 2, (bottom - top) / 2
    return ((x - center_x) / radius_x) ** 2 + ((y - center_y) / radius_y) ** 2 <= 1
center_x, center_y = MOBILE_AVATAR_CENTER
mobile_covered = sum(1 for x, y in text_points
                     if (x - center_x) ** 2 + (y - center_y) ** 2 <= (MOBILE_AVATAR_RADIUS + AVATAR_MARGIN) ** 2)
desktop_covered = sum(1 for x, y in text_points if inside_ellipse(x, y, *DESKTOP_AVATAR))
print('Chữ trong vùng ảnh đại diện: điện thoại', mobile_covered, '· máy tính', desktop_covered, 'điểm (đạt khi cả hai bằng 0)')
passed = (left_edge >= SAFE_LEFT and right_edge <= SAFE_RIGHT and bottom_edge <= SAFE_BOTTOM
          and mobile_covered == 0 and desktop_covered == 0)
print('Kết luận:', 'đạt' if passed else 'chưa đạt')

desktop = cover.copy()
ImageDraw.Draw(desktop).ellipse(DESKTOP_AVATAR, fill=(70, 70, 70), outline=(240, 240, 240), width=8)
desktop.save(project_folder + '/preview-desktop.png')

left, top, right, bottom = MOBILE_VISIBLE
mobile = cover.crop((left, top, right, 624))
drawing = ImageDraw.Draw(mobile)
drawing.rectangle((0, bottom - top, right - left, 624), fill=(255, 255, 255))
drawing.ellipse((center_x - left - MOBILE_AVATAR_RADIUS, center_y - top - MOBILE_AVATAR_RADIUS,
                 center_x - left + MOBILE_AVATAR_RADIUS, center_y - top + MOBILE_AVATAR_RADIUS),
                fill=(70, 70, 70), outline=(255, 255, 255), width=10)
mobile = mobile.resize((390, int(624 * 390 / (right - left))))
mobile.save(project_folder + '/preview-mobile.png')
sys.exit(0 if passed else 1)
