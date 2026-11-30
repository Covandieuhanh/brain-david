# Người giả + ảnh mẫu cho capture-sample-images.sh (không dùng mặt thật).
import sys
from PIL import Image, ImageDraw
def draw_person_frame(width, height, center_x, output_path):
    image = Image.new('RGB', (width, height)); draw = ImageDraw.Draw(image)
    for y in range(height):
        progress = y / height; draw.line([(0, y), (width, y)], fill=(int(70 + 40 * progress), int(78 + 30 * progress), int(92 + 20 * progress)))
    draw.rectangle([0, int(height * 0.72), width, height], fill=(96, 74, 58))       # bàn
    short_side = min(width, height)
    head_x, head_y, radius = int(width * center_x), int(height * 0.36), int(short_side * 0.11)
    draw.ellipse([head_x - int(radius * 2.1), head_y + int(radius * 1.0), head_x + int(radius * 2.1), head_y + int(radius * 5.2)], fill=(214, 168, 92))   # vai, áo
    draw.ellipse([head_x - radius, head_y - int(radius * 1.2), head_x + radius, head_y + int(radius * 1.2)], fill=(236, 200, 170))                        # mặt
    draw.pieslice([head_x - int(radius * 1.05), head_y - int(radius * 1.35), head_x + int(radius * 1.05), head_y + int(radius * 0.6)], 180, 360, fill=(40, 34, 30))   # tóc
    image.save(output_path, quality=92)
output_dir = sys.argv[1]
draw_person_frame(1080, 1920, 0.5, output_dir + '/person-vertical.jpg'); draw_person_frame(1920, 1080, 0.66, output_dir + '/person-horizontal.jpg')
for index, (background_color, shape_color) in enumerate([((42, 111, 151), (255, 183, 3)), ((33, 158, 188), (2, 48, 71))]):
    image = Image.new('RGB', (1280, 960), background_color); draw = ImageDraw.Draw(image)
    draw.rounded_rectangle([160, 160, 1120, 800], 60, fill=shape_color); draw.ellipse([480, 300, 800, 620], fill=background_color)
    image.save(f'{output_dir}/image{index + 1}.jpg', quality=90)
