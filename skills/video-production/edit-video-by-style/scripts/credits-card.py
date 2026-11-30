# Ghi nguồn ảnh (bắt buộc với ảnh CC BY / BY-SA), chỉ ảnh thực sự dùng trong scenes.js: credits-card.py <dự án> [--card]
#   mặc định: <dự án>/image-credits.txt để dán vào MÔ TẢ bài đăng — video KHÔNG có màn hình nguồn ảnh ở cuối (người dùng chốt)
#   --card:   thêm màn hình 5 s media/image-credits.png ở cuối video (chỉ khi người dùng yêu cầu; cần Pillow → không -I)
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, safe_zone, system_font_path

project_dir = os.path.expanduser(sys.argv[1])
data = load(project_dir); width, height = data["output_frame"]["width"], data["output_frame"]["height"]   # khung xuất
used = set(re.findall(r'"photo":\s*"([^"]+)\.jpg"', json.dumps(data["scenes"])))
rows = [line.split("\t", 1)[1] for line in open(os.path.join(project_dir, "images/credits.tsv")).read().splitlines()
        if line.strip() and line.split("\t")[0] in used]
card_path = os.path.join(project_dir, "media/image-credits.png")
text_path = os.path.join(project_dir, "image-credits.txt")
for path in (card_path, text_path):
    if os.path.exists(path): os.remove(path)
if not rows:
    print("Không dùng ảnh nào → không cần ghi nguồn"); sys.exit()
open(text_path, "w", encoding="utf-8").write("Nguồn ảnh minh hoạ:\n" + "\n".join("- " + row for row in rows) + "\n")
if "--card" not in sys.argv:
    print(text_path, len(rows), "ảnh (dán vào mô tả bài đăng)"); sys.exit()
from PIL import Image, ImageDraw, ImageFont
zone = safe_zone(width, height)
title_font = ImageFont.truetype(system_font_path(), round(width * 0.05))
font_size = round(width * 0.023)
image = Image.new("RGB", (width, height), (13, 13, 16))
draw = ImageDraw.Draw(image)

def site(url):
    return "Wikimedia Commons" if "wikimedia" in url else "StockSnap" if "stocksnap" in url else \
        "rawpixel" if "rawpixel" in url else re.sub(r"https?://(www\.)?([^/]+).*", r"\2", url)

def wrap_lines(font):
    wrapped = []
    for row in rows:
        title, author, license_name, url = [part.strip() for part in row.split(" — ")]
        title = re.sub(r"\.(jpe?g|png|webp)$", "", title.strip('"').replace("File:", ""), flags=re.I)
        if len(title) > 42: title = title[:40].rstrip() + "…"
        words, current, block = f"{title} — {author} — {license_name} ({site(url)})".split(), "", []
        for word in words:
            candidate = (current + " " + word).strip()
            if draw.textlength(candidate, font=font) <= zone["right"] - zone["left"]: current = candidate
            else: block.append(current); current = word
        block.append(current); wrapped.append(block)
    return wrapped

while True:   # thu nhỏ chữ tới khi vừa vùng an toàn
    font = ImageFont.truetype(system_font_path(unicode=True), font_size)
    blocks = wrap_lines(font)
    needed_height = sum(len(block) for block in blocks) * font_size * 1.32 + len(blocks) * font_size * 0.55
    if zone["top"] + title_font.size * 2 + needed_height < zone["bottom"] - font_size * 2 or font_size <= 14: break
    font_size -= 1
draw.text((zone["left"], zone["top"] + title_font.size // 2 + 10), "Nguồn ảnh minh hoạ", font=title_font, fill="white", anchor="lm")
y = zone["top"] + title_font.size * 2
for block in blocks:
    for line in block:
        draw.text((zone["left"], y), line, font=font, fill=(225, 225, 225)); y += round(font_size * 1.32)
    y += round(font_size * 0.55)
draw.text((zone["left"], zone["bottom"] - font_size), "Ảnh có giấy phép Creative Commons / phạm vi công cộng", font=font, fill=(150, 150, 150), anchor="lm")
image.save(card_path); print(card_path, len(rows), "ảnh, cỡ chữ", font_size)
