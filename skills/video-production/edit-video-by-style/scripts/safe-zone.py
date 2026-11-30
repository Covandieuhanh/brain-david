# Ảnh khung an toàn (vùng đỏ = bị giao diện nền tảng che): safe-zone.py <dự án>
# Ra media/safe-area.png — dùng để kiểm tra khung hình (check-frames.sh, chụp thử).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, safe_zone, system_font_path
from PIL import Image, ImageDraw, ImageFont

project_dir = os.path.expanduser(sys.argv[1])
output = load(project_dir)["output_frame"]; width, height = output["width"], output["height"]
zone = safe_zone(width, height); left, right, top, bottom = zone["left"], zone["right"], zone["top"], zone["bottom"]
image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)
red = (255, 40, 40, 90)
draw.rectangle((0, 0, width - 1, top), fill=red); draw.rectangle((0, bottom, width - 1, height - 1), fill=red)
draw.rectangle((0, top, left, bottom), fill=(255, 40, 40, 40)); draw.rectangle((right, top, width - 1, bottom), fill=red)
for x in range(left, right, 30):
    for y in (top, bottom): draw.line((x, y, min(x + 15, right), y), fill=(255, 255, 255, 220), width=3)
for y in range(top, bottom, 30):
    for x in (left, right): draw.line((x, y, x, min(y + 15, bottom)), fill=(255, 255, 255, 220), width=3)
font = ImageFont.truetype(system_font_path(), round(width * 0.032))
draw.text((width // 2, (bottom + height) // 2), "Tiêu đề, mô tả, nút của nền tảng", font=font, fill=(255, 255, 255, 230), anchor="mm")
if height > width: draw.text(((right + width) // 2, height * 0.43), "Nút\nthích\nbình\nluận", font=font, fill=(255, 255, 255, 230), anchor="mm", align="center")
out = os.path.join(project_dir, "media/safe-area.png"); image.save(out); print(out)
