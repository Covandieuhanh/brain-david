#!/usr/bin/env python3
"""DỰNG ẢNH BÀI HAI KHUNG "Chủ spa nghĩ / Thực tế": build-two-panel-post.py <thư mục bài>
Thư mục bài cần background.png (ChatGPT vẽ hai khung tranh nét, không chữ) và card.json có khoá "two_panel":
  title (chữ tiêu đề, phần nhấn màu đồng đặt trong [ngoặc vuông]), expectation, reality (dùng "|" để ngắt dòng),
  lesson_accent, lesson_rest; tuỳ chọn expectation_heading (nhãn khung trên, mặc định "Chủ spa nghĩ"; ngành khác ghi "Chủ quán nghĩ"...), title_size (mặc định 88), top_label [trái, trên], bottom_label [trái, trên] tính bằng điểm ảnh khổ 1080x1350.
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

title = re.sub(r'\[(.+?)\]', r'<span class="accent">\1</span>', html.escape(panel['title']))
top_left, top_top = panel.get('top_label', [88, 206])
bottom_left, bottom_top = panel.get('bottom_label', [88, 716])
values = {
    'EXPECTATION_HEADING': html.escape(panel.get('expectation_heading', 'Chủ spa nghĩ')),
    'PAPER': paper_color(post / 'background.png'), 'TITLE': title, 'TITLE_SIZE': str(panel.get('title_size', 88)),
    'EXPECTATION': lines(panel['expectation']), 'REALITY': lines(panel['reality']),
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
shutil.copyfile(post / 'overlay-1080x1350.png', post / 'image.png')
print(f'Đã dựng: {post / "image.png"} (soát thêm {post / "text-only.png"} ở cỡ thật)')
