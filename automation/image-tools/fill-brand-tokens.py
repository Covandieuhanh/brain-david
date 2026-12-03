#!/usr/bin/env python3
"""ĐIỀN GIÁ TRỊ NHẬN DIỆN VÀO KHUÔN HTML: fill-brand-tokens.py <tệp html> [<tệp html> ...]
Thay mọi ô {{BRAND_...}} trong tệp bằng giá trị trong skills/brand-guide/brand-tokens.json (một nguồn duy nhất cho tên, chức danh, màu, phông).
Tên ô lấy theo đường dẫn khoá viết hoa, nối bằng gạch dưới: {{BRAND_NAME}}, {{BRAND_SIGNATURE}}, {{BRAND_TEAM_LINE}},
{{BRAND_COLORS_ACCENT}}, {{BRAND_COLORS_ACCENT_ON_DARK}}, {{BRAND_FONTS_GOOGLE_FONTS_LINK}}, {{BRAND_INDUSTRY_PAGES_ORGANIZER_LINE}}.
Giá trị chữ được thoát ký tự HTML. Còn ô {{BRAND_...}} không có giá trị thì lệnh báo lỗi để khuôn không lọt chữ giữ chỗ ra ảnh."""
import html, json, re, sys
from pathlib import Path

if len(sys.argv) < 2: sys.exit(__doc__)
tokens_file = Path(__file__).resolve().parents[2] / 'skills' / 'brand-guide' / 'brand-tokens.json'
tokens = json.loads(tokens_file.read_text(encoding='utf-8'))

def flatten(value, prefix='BRAND'):
    # Trải phẳng tệp giá trị thành bảng tên ô viết hoa và giá trị chữ; bỏ khoá chú thích "_" và danh sách.
    flat = {}
    for key, item in value.items():
        if key == '_': continue
        name = f"{prefix}_{key.upper().replace('-', '_')}"
        if isinstance(item, dict): flat.update(flatten(item, name))
        elif isinstance(item, (str, int, float)): flat[name] = str(item)
    return flat

values = flatten(tokens)
for path in sys.argv[1:]:
    page_file = Path(path)
    page = page_file.read_text(encoding='utf-8')
    def replace(match):
        name = match.group(1)
        if name not in values: sys.exit(f'{page_file}: ô {{{{{name}}}}} không có trong {tokens_file}')
        return html.escape(values[name], quote=False) if not name.endswith('_LINK') else values[name]
    page = re.sub(r'\{\{(BRAND_[A-Z0-9_]+)\}\}', replace, page)
    page_file.write_text(page, encoding='utf-8')
