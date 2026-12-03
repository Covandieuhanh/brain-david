#!/usr/bin/env python3
"""Dựng ba hướng ảnh đại diện Facebook 1080x1080 từ ảnh thật của David.
Cách dùng: python3 render-avatar.py <thư mục dự án>
Hướng A: nền than tối có quầng sáng đồng hồng sau đầu, khớp ảnh bìa.
Hướng B: nền sáng màu ngà ấm, mặt cười nổi rõ trên giao diện sáng của Facebook.
Hướng C: ảnh gốc thật, chỉ cắt vuông quanh mặt và làm mờ nhẹ phông nền.
Mỗi hướng xuất thêm bản xem thử hình tròn cỡ nhỏ để kiểm còn nhận ra mặt không."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

project = sys.argv[1]
size = 1080

def radial_background(inner, outer, center, radius):
    background = Image.new('RGB', (size, size), outer)
    glow = Image.new('L', (size, size), 0)
    ImageDraw.Draw(glow).ellipse((center[0]-radius, center[1]-radius, center[0]+radius, center[1]+radius), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(radius * 0.45))
    background.paste(Image.new('RGB', (size, size), inner), (0, 0), glow)
    return background

cutout = Image.open(project + '/sources/portrait-original-cutout.png').convert('RGBA')
# Ảnh tách nền bằng automation/image-tools/remove-background.swift từ ảnh gốc (giữ đủ hai tai).
# Xoá phần vai người đứng cạnh ở góc dưới phải ảnh gốc.
alpha = cutout.getchannel('A')
ImageDraw.Draw(alpha).polygon([(850, 690), (1092, 690), (1092, 1092), (820, 1092)], fill=0)
# Làm mềm mép tách nền để bớt viền cứng.
alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
cutout.putalpha(alpha)
# Cắt vuông quanh mặt rồi phóng lên khung 1080; mặt nằm phần trên giữa khung.
person = cutout.crop((180, 70, 920, 810)).resize((size, size), Image.LANCZOS)
offset = (0, 0)

def compose(background, name, warm_shadow):
    canvas = background.copy()
    shadow = Image.new('RGBA', person.size, warm_shadow)
    shadow.putalpha(person.getchannel('A').filter(ImageFilter.GaussianBlur(28)).point(lambda value: int(value * 0.35)))
    canvas.paste(shadow, (offset[0] + 10, offset[1] + 18), shadow)
    canvas.paste(person, offset, person)
    canvas.save(f'{project}/avatar/{name}.png')
    return canvas

avatar_a = compose(radial_background((126, 66, 44), (20, 19, 19), (size // 2 + 40, 420), 430), 'avatar-a-dark-copper', (0, 0, 0, 255))
avatar_b = compose(radial_background((250, 244, 234), (226, 212, 192), (size // 2, 380), 520), 'avatar-b-light-ivory', (90, 60, 40, 255))

# Hướng C: ảnh gốc thật, cắt vuông quanh mặt (tránh con trỏ chuột ở x khoảng 270 của ảnh gốc).
original = Image.open(project + '/sources/portrait-original.png').convert('RGB')
# Xoá con trỏ chuột dính trong ảnh gốc (khoảng x 265–300, y 540–590) bằng màu tường ngay cạnh.
wall = original.crop((215, 535, 255, 595)).resize((45, 60))
original.paste(wall, (262, 535))
crop = original.crop((160, 90, 850, 780)).resize((size, size), Image.LANCZOS)
crop = ImageEnhance.Contrast(ImageEnhance.Color(crop).enhance(1.05)).enhance(1.04)
crop.save(f'{project}/avatar/avatar-c-original-photo.png')

# Bản xem thử: ba ảnh trong hình tròn ở cỡ 320 và cỡ 72 (cỡ bình luận).
sheet = Image.new('RGB', (3 * 360, 470), (240, 242, 245))
for index, name in enumerate(['avatar-a-dark-copper', 'avatar-b-light-ivory', 'avatar-c-original-photo']):
    image = Image.open(f'{project}/avatar/{name}.png')
    for diameter, top in ((320, 20), (72, 370)):
        small = image.resize((diameter, diameter), Image.LANCZOS)
        mask = Image.new('L', (diameter, diameter), 0); ImageDraw.Draw(mask).ellipse((0, 0, diameter, diameter), fill=255)
        sheet.paste(small, (index * 360 + 20 + (320 - diameter) // 2, top), mask)
sheet.save(f'{project}/avatar/preview-circles.png')
print('Đã xuất ba ảnh đại diện và bản xem thử hình tròn')
