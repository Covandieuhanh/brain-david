#!/usr/bin/env python3
"""DỰNG ẢNH BÀI HAI KHUNG "Vấn đề / Có công nghệ": build-two-panel-post.py <thư mục bài>
Thư mục bài cần background.png (ChatGPT vẽ hai khung tranh nét, không chữ) và card.json có khoá "two_panel":
  title (chữ tiêu đề, phần nhấn màu cam đặt trong [ngoặc vuông]), problem (khung trên "Vấn đề"), solution (khung dưới "Có công nghệ") (dùng "|" để ngắt dòng),
  lesson_accent, lesson_rest; tuỳ chọn title_size (mặc định 48, tự thu nhỏ khi tiêu đề chạm viền khung tranh trên), top_label [trái, trên], bottom_label [trái, trên] tính bằng điểm ảnh khổ 1080x1350.
Lệnh điền khuôn two-panel-template.html thành overlay.html trong thư mục bài, xuất ảnh bằng text-overlay/render-overlay.sh,
rồi chép bản 1080x1350 thành image.png (tệp công cụ đăng trang Facebook dùng)."""
import html, json, re, shutil, subprocess, sys
from pathlib import Path

if len(sys.argv) != 2: sys.exit(__doc__)
post = Path(sys.argv[1]).expanduser().resolve()
here = Path(__file__).resolve().parent
card = json.loads((post / 'card.json').read_text(encoding='utf-8'))
panel = card.get('two_panel') or sys.exit('card.json thiếu khoá "two_panel".')
if not (post / 'background.png').exists(): sys.exit('Thiếu background.png (ảnh nền hai khung do ChatGPT vẽ).')

def lines(text):
    return '<br>'.join(html.escape(part.strip()) for part in text.split('|'))

def paper_color(image_path):
    # Lấy màu giấy ở góc trên bên trái của ảnh nền để dải giấy và nền nhãn trùng màu với nền ChatGPT vẽ.
    try:
        from PIL import Image
    except ImportError:
        return '#f2eee6'
    corner = Image.open(image_path).convert('RGB').crop((0, 0, 40, 40)).resize((1, 1), Image.BOX).getpixel((0, 0))
    return '#%02x%02x%02x' % corner

def panel_top(image_path):
    # Tìm hàng điểm ảnh đầu tiên của viền khung tranh trên (hàng có gần nửa bề ngang là nét đậm), tính theo toạ độ khổ 1080x1350.
    from PIL import Image
    image = Image.open(image_path).convert('L')
    width, height = image.size
    scale = max(984 / width, 1230 / height)
    image = image.resize((round(width * scale), round(height * scale)))
    left, top = (image.size[0] - 984) // 2, (image.size[1] - 1230) // 2
    pixels = image.crop((left, top, left + 984, top + 1230)).load()
    for row in range(40, 600):
        if sum(1 for column in range(0, 984, 2) if pixels[column, row] < 110) > 492 * 0.45:
            return row
    return 600

def title_ink_bottom(image_path, paper, limit):
    # Hàng thấp nhất có chữ tiêu đề trong text-only.png (chỉ xét phía trên nhãn khung trên).
    from PIL import Image
    pixels = Image.open(image_path).convert('RGB').load()
    paper_rgb = tuple(int(paper[index:index + 2], 16) for index in (1, 3, 5))
    bottom = 0
    for row in range(0, limit):
        if any(sum(abs(a - b) for a, b in zip(pixels[column, row], paper_rgb)) > 90 for column in range(60, 1020, 3)):
            bottom = row
    return bottom

title = re.sub(r'\[(.+?)\]', r'<span class="accent">\1</span>', html.escape(panel['title']))
top_left, top_top = panel.get('top_label', [88, 206])
bottom_left, bottom_top = panel.get('bottom_label', [88, 716])
title_size = int(panel.get('title_size', 48))
frame_top = panel_top(post / 'background.png')
paper = paper_color(post / 'background.png')
while True:
    values = {
        'PAPER': paper, 'TITLE': title, 'TITLE_SIZE': str(title_size),
        'PROBLEM': lines(panel['problem']), 'SOLUTION': lines(panel['solution']),
        'LESSON_ACCENT': html.escape(panel['lesson_accent']), 'LESSON_REST': html.escape(panel['lesson_rest']),
        'TOP_LEFT': str(top_left), 'TOP_TOP': str(top_top), 'BOTTOM_LEFT': str(bottom_left), 'BOTTOM_TOP': str(bottom_top),
    }
    page = (here / 'two-panel-template.html').read_text(encoding='utf-8')
    for key, value in values.items():
        page = page.replace('{{' + key + '}}', value)
    (post / 'overlay.html').write_text(page, encoding='utf-8')
    # Tên, chức danh, màu, phông lấy từ tệp giá trị nhận diện chung (skills/brand-guide/README.md).
    subprocess.run([sys.executable, str(here.parent / 'fill-brand-tokens.py'), str(post / 'overlay.html')], check=True)
    subprocess.run(['bash', str(here.parent / 'text-overlay' / 'render-overlay.sh'), str(post), '1080', '1350'], check=True)
    # Tiêu đề phải cách viền khung tranh trên ít nhất 10 điểm ảnh; chạm thì thu nhỏ chữ rồi dựng lại.
    ink_bottom = title_ink_bottom(post / 'text-only.png', paper, min(top_top, frame_top + 40))
    if ink_bottom <= frame_top - 10 or title_size <= 36:
        break
    title_size -= 2
if ink_bottom > frame_top - 10:
    sys.exit(f'Tiêu đề vẫn chạm khung tranh (chữ tới hàng {ink_bottom}, khung bắt đầu hàng {frame_top}): rút ngắn tiêu đề.')
shutil.copyfile(post / 'overlay-1080x1350.png', post / 'image.png')
print(f'Đã dựng: {post / "image.png"} (cỡ tiêu đề {title_size}, chữ tới hàng {ink_bottom}, khung từ hàng {frame_top}; soát thêm {post / "text-only.png"} ở cỡ thật)')
