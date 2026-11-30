#!/usr/bin/env python3
"""Chặn hiệu ứng ngoài kho đã duyệt và giao diện ngoài bộ nhận diện chung.

  python3 -I check-effects-have-models.py <scenes.js>

Luật (asset-library/shared-identity.md mục 0): mọi hiệu ứng dùng chung một bộ nhận diện (asset-library/design-tokens.js);
học từ hình mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp. Công cụ này KHÔNG so thẩm mỹ với hình mẫu gốc, chỉ chặn:
  - hiệu ứng tự chế, không có hình mẫu (danh sách ở layout-design/archived-effects.json);
  - props.theme không thuộc bộ nhận diện chung (channel, sang-huynh-light, sang-huynh-card);
  - cảnh chỉ hợp khung ngang (horizontal_only) dùng trong video dọc (đọc width, height ở projects.js cạnh scenes.js).
Mã thoát 1 nếu có lỗi. Sửa: chọn hiệu ứng trong kho hợp nội dung, không có thì để người và phụ đề.
"""
import json, os, re, subprocess, sys

VIDEO_PRODUCTION_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # skills/video-production
ARCHIVED_EFFECTS = json.load(open(os.path.join(VIDEO_PRODUCTION_DIR, 'layout-design', 'archived-effects.json'), encoding='utf-8'))


def read_scenes(path):
    source_text = open(path, encoding='utf-8').read()
    array_text = re.search(r'export const SCENES = (\[.*?\n\]);', source_text, flags=re.S).group(1)
    try:
        return json.loads(array_text)
    except ValueError:
        result = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + array_text + '))'], capture_output=True, text=True)
        return json.loads(result.stdout)


def is_vertical_frame(path):
    projects_path = os.path.join(os.path.dirname(os.path.abspath(path)), 'projects.js')
    if not os.path.exists(projects_path):
        return False
    source_text = open(projects_path, encoding='utf-8').read()
    width_match, height_match = re.search(r'width:\s*(\d+)', source_text), re.search(r'height:\s*(\d+)', source_text)
    return bool(width_match and height_match and int(height_match.group(1)) > int(width_match.group(1)))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    errors = []
    allowed_themes = set(ARCHIVED_EFFECTS.get('allowed_themes', []))
    is_vertical = is_vertical_frame(sys.argv[1])
    horizontal_only = ARCHIVED_EFFECTS.get('horizontal_only', {})
    for scene in read_scenes(sys.argv[1]):
        scene_type, props = scene['type'], scene.get('props', {})
        if scene_type in ARCHIVED_EFFECTS['scene_types']:
            errors.append(f"{scene['id']}: loại '{scene_type}' tự chế, không có mẫu")
        elif scene_type == 'drawing' and props.get('drawing') in ARCHIVED_EFFECTS['drawings']:
            errors.append(f"{scene['id']}: cảnh tự vẽ '{props['drawing']}' không có mẫu, mã đã xoá")
        elif scene_type == 'drawing' and props.get('drawing') == 'StitchLine' and not (props.get('nameTag') or props.get('quote')):
            errors.append(f"{scene['id']}: StitchLine chỉ còn thẻ tên và câu đắt; kiểu này tự chế, mã đã xoá")
        if scene_type == 'drawing' and props.get('drawing') == 'StitchLine' and props.get('quote'):
            quote = props['quote'].get('text', '')
            if not quote.strip() or '\n' in quote or '\r' in quote:
                errors.append(f"{scene['id']}: câu đắt phải để theo nhịp chữ tự nhiên, không ép xuống dòng")
        if scene_type == 'layout' and isinstance(props.get('content'), dict) and props['content'].get('type') in ARCHIVED_EFFECTS['scene_types']:
            errors.append(f"{scene['id']}: nội dung lồng '{props['content']['type']}' tự chế, không có mẫu")
        if scene_type == 'layout' and props.get('variant') in ARCHIVED_EFFECTS.get('layout_variants', {}):
            errors.append(f"{scene['id']}: layout '{props['variant']}' lưu trữ ({ARCHIVED_EFFECTS['layout_variants'][props['variant']]})")
        if is_vertical and scene_type == 'drawing' and props.get('drawing') in horizontal_only:
            errors.append(f"{scene['id']}: cảnh '{props['drawing']}' chỉ dùng ở khung ngang ({horizontal_only[props['drawing']]})")
        if props.get('theme') and allowed_themes and props['theme'] not in allowed_themes:
            errors.append(f"{scene['id']}: theme '{props['theme']}' ngoài bộ nhận diện chung ({', '.join(sorted(allowed_themes))})")
    for error in errors:
        print('!  ' + error)
    print(f"Hiệu ứng ngoài kho hoặc ngoài bộ nhận diện: {len(errors)}")
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
