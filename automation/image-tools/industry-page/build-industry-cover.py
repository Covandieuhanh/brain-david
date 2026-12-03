#!/usr/bin/env python3
"""DỰNG ẢNH BÌA TRANG THEO NGÀNH: build-industry-cover.py <thư mục dự án có background.png> <mã ngành> [tên ngắn trên tiêu đề]
Mã ngành là khoá trong industry_pages.industries của skills/brand-guide/brand-tokens.json (business-management, spa-health, coffee-shop, real-estate).
Tên ngắn mặc định là nhãn ngành; đặt tên ngắn khi nhãn dài quá ba dòng tiêu đề (ví dụ "spa" cho ngành "Spa và sức khoẻ").
Lệnh điền khuôn industry-cover-template.html, rồi xuất ảnh 1640x624 và 3280x1248 bằng facebook-cover/render-cover.sh (lệnh đó điền tiếp giá trị nhận diện),
và mô phỏng trên máy tính, điện thoại bằng facebook-cover/preview-cover.py."""
import html, json, subprocess, sys
from pathlib import Path

if len(sys.argv) not in (3, 4): sys.exit(__doc__)
project = Path(sys.argv[1]).expanduser().resolve()
here = Path(__file__).resolve().parent
tokens = json.loads((here.parents[2] / 'skills' / 'brand-guide' / 'brand-tokens.json').read_text(encoding='utf-8'))
industries = tokens['industry_pages']['industries']
industry = industries.get(sys.argv[2]) or sys.exit(f'Mã ngành "{sys.argv[2]}" chưa có; các mã đang có: {", ".join(industries)}')
if not (project / 'background.png').exists(): sys.exit('Thiếu background.png (ảnh nền cảnh của ngành do ChatGPT vẽ).')
short = sys.argv[3] if len(sys.argv) == 4 else industry['label']
page = (here / 'industry-cover-template.html').read_text(encoding='utf-8')
for key, value in {'INDUSTRY_LABEL': html.escape(industry['label']), 'INDUSTRY_SHORT': html.escape(short),
                   'INDUSTRY_TAG_COLOR': industry['tag_color']}.items():
    page = page.replace('{{' + key + '}}', value)
filled = project / 'template.html'
filled.write_text(page, encoding='utf-8')
cover_tools = here.parent / 'facebook-cover'
subprocess.run(['bash', str(cover_tools / 'render-cover.sh'), str(project), str(filled)], check=True)
subprocess.run([sys.executable, str(cover_tools / 'preview-cover.py'), str(project)], check=True)
