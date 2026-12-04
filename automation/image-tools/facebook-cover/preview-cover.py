#!/usr/bin/env python3
"""Mô phỏng ảnh bìa Facebook trên máy tính và điện thoại: python3 preview-cover.py <thư mục có cover-1640x624.png>
Trang cá nhân Facebook chỉ có hai kiểu hiển thị (David 05/12/2026, kèm ảnh chụp cả hai):
- Máy tính: hiện gần trọn khung, ảnh đại diện nằm dưới ảnh bìa, không đè lên; chỉ chủ trang thấy nút "Chỉnh sửa ảnh bìa" ở góc phải dưới (khoảng x 1283–1584, y 519–580).
- Điện thoại: ảnh đại diện đè một lần ở giữa ảnh bìa. Số đo từ ảnh chụp iPhone ngày 05/12/2026, sau khi tải ảnh lên (khung 1640x624):
- Điện thoại chỉ thấy cột x 351–1288; phía dưới y 565 bị thẻ trắng của trang cá nhân che.
- Phía trên y 235 bị thanh trạng thái, nút quay lại, nút sửa, tìm, thêm che; giữa có bong bóng "Bạn đang nghĩ gì?" (x 632–1007, y 246–350).
- Ảnh đại diện là hình tròn ở giữa, tâm khoảng (820, 500), bán kính khoảng 214.
- Nên chữ điện thoại thấy chỉ được nằm ở hai vùng sạch hai bên ảnh đại diện: x 370–1270, y 240–550, ngoài vòng ảnh đại diện và bong bóng (nới 12 điểm ảnh).
- Hai dải ngoài cùng (x dưới 351, x trên 1288) chỉ máy tính thấy: chữ ở đó phải nằm trong x 30–335 hoặc 1305–1610, y 30–594,
  và không nằm dưới nút "Chỉnh sửa ảnh bìa" của máy tính.
Công cụ in kết quả kiểm, rồi xuất preview-desktop.png (ô trắng là nút chỉnh sửa ảnh bìa) và preview-mobile.png (vùng xám là chỗ bị ảnh đại diện, nút và thẻ trắng che).
Cần thư viện Pillow."""
import sys
from PIL import Image, ImageDraw

project_folder = sys.argv[1]
cover = Image.open(project_folder + '/cover-1640x624.png').convert('RGB')
pixels = cover.load()

MOBILE_LEFT, MOBILE_RIGHT, MOBILE_BOTTOM = 351, 1288, 565      # cột điện thoại thấy và mép thẻ trắng
MOBILE_TOP_BLOCKED = 235                                          # phía trên bị thanh trạng thái và các nút che
MOBILE_AVATAR_CENTER, MOBILE_AVATAR_RADIUS = (820, 500), 214
MOBILE_BUBBLE = (632, 246, 1007, 350)                             # bong bóng "Bạn đang nghĩ gì?"
MOBILE_SAFE = (370, 240, 1270, 550)                               # trái, trên, phải, dưới của chữ điện thoại thấy
DESKTOP_EDIT_BUTTON = (1283, 519, 1584, 580)                     # nút "Chỉnh sửa ảnh bìa" chủ trang thấy trên máy tính
DESKTOP_ONLY_LEFT, DESKTOP_ONLY_RIGHT, DESKTOP_ONLY_TOP, DESKTOP_ONLY_BOTTOM = (30, 335), (1305, 1610), 30, 594
MARGIN = 12

# Đo trên bản chỉ có chữ (text-only-1640x624.png do render-cover.sh xuất): điểm ảnh khác màu nền khung là chữ hoặc nét trang trí.
try:
    text_pixels = Image.open(project_folder + '/text-only-1640x624.png').convert('RGB').load()
    frame_color = text_pixels[2, 2]
    is_text = lambda x, y: sum(abs(a - b) for a, b in zip(text_pixels[x, y], frame_color)) > 60
except FileNotFoundError:
    is_text = lambda x, y: pixels[x, y][0] > 200 and pixels[x, y][1] > 190 and pixels[x, y][2] > 180

center_x, center_y = MOBILE_AVATAR_CENTER
problems = {'ngoài vùng sạch điện thoại': 0, 'trong ảnh đại diện điện thoại': 0, 'dưới bong bóng': 0,
            'ngoài dải chỉ máy tính thấy': 0, 'dưới nút chỉnh sửa ảnh bìa trên máy tính': 0}
mobile_points = desktop_only_points = 0
for x in range(0, 1640, 2):
    for y in range(0, 624, 2):
        if not is_text(x, y):
            continue
        button_left, button_top, button_right, button_bottom = DESKTOP_EDIT_BUTTON
        if button_left - MARGIN <= x <= button_right + MARGIN and button_top - MARGIN <= y <= button_bottom + MARGIN:
            problems['dưới nút chỉnh sửa ảnh bìa trên máy tính'] += 1
        if MOBILE_LEFT <= x <= MOBILE_RIGHT:
            mobile_points += 1
            left, top, right, bottom = MOBILE_SAFE
            if not (left <= x <= right and top <= y <= bottom):
                problems['ngoài vùng sạch điện thoại'] += 1
            if (x - center_x) ** 2 + (y - center_y) ** 2 <= (MOBILE_AVATAR_RADIUS + MARGIN) ** 2:
                problems['trong ảnh đại diện điện thoại'] += 1
            bubble_left, bubble_top, bubble_right, bubble_bottom = MOBILE_BUBBLE
            if bubble_left - MARGIN <= x <= bubble_right + MARGIN and bubble_top - MARGIN <= y <= bubble_bottom + MARGIN:
                problems['dưới bong bóng'] += 1
        else:
            desktop_only_points += 1
            in_strip = DESKTOP_ONLY_LEFT[0] <= x <= DESKTOP_ONLY_LEFT[1] or DESKTOP_ONLY_RIGHT[0] <= x <= DESKTOP_ONLY_RIGHT[1]
            if not (in_strip and DESKTOP_ONLY_TOP <= y <= DESKTOP_ONLY_BOTTOM):
                problems['ngoài dải chỉ máy tính thấy'] += 1
print('Điểm chữ điện thoại thấy:', mobile_points, '· điểm chữ chỉ máy tính thấy:', desktop_only_points)
for name, count in problems.items():
    print(f'Chữ {name}: {count} điểm (đạt khi bằng 0)')
passed = mobile_points > 0 and all(count == 0 for count in problems.values())
print('Kết luận:', 'đạt' if passed else 'chưa đạt')

desktop = cover.copy()
ImageDraw.Draw(desktop).rounded_rectangle(DESKTOP_EDIT_BUTTON, radius=10, fill=(255, 255, 255))
desktop.save(project_folder + '/preview-desktop.png')

mobile = cover.crop((MOBILE_LEFT, 0, MOBILE_RIGHT, 624))
overlay = Image.new('RGBA', mobile.size, (0, 0, 0, 0))
drawing = ImageDraw.Draw(overlay)
drawing.rectangle((0, 0, mobile.width, MOBILE_TOP_BLOCKED), fill=(120, 120, 120, 150))
bubble_left, bubble_top, bubble_right, bubble_bottom = MOBILE_BUBBLE
drawing.rounded_rectangle((bubble_left - MOBILE_LEFT, bubble_top, bubble_right - MOBILE_LEFT, bubble_bottom), radius=50, fill=(255, 255, 255, 255))
drawing.rectangle((0, MOBILE_BOTTOM, mobile.width, 624), fill=(255, 255, 255, 255))
drawing.ellipse((center_x - MOBILE_LEFT - MOBILE_AVATAR_RADIUS, center_y - MOBILE_AVATAR_RADIUS,
                 center_x - MOBILE_LEFT + MOBILE_AVATAR_RADIUS, center_y + MOBILE_AVATAR_RADIUS),
                fill=(70, 70, 70, 255), outline=(255, 255, 255, 255), width=10)
mobile = Image.alpha_composite(mobile.convert('RGBA'), overlay).convert('RGB')
mobile = mobile.resize((390, int(624 * 390 / (MOBILE_RIGHT - MOBILE_LEFT))))
mobile.save(project_folder + '/preview-mobile.png')
sys.exit(0 if passed else 1)
