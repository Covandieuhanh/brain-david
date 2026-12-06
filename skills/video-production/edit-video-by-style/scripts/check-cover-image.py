#!/usr/bin/env python3
"""Kiểm ảnh bìa của gói phát hành (khối thumbnail của bộ dựng video, modules/14-thumbnail).

Luật thumbnail và ảnh bìa (shared-rules.md, David xác nhận hai lần ngày 03/12/2026):
- mọi video có ba ảnh bìa dọc 1080×1920 khác nhau (publishing/cover-vertical-1.jpg đến cover-vertical-3.jpg) kèm bản thu nhỏ @160,
  vì Facebook (cả video ngang lẫn dọc), Reels, TikTok và Shorts hiện ảnh bìa khung dọc;
- video xuất ngang có thêm ba thumbnail ngang 1280×720 khác nhau (publishing/thumbnail-1.jpg đến thumbnail-3.jpg) kèm bản thu nhỏ @160.
Ảnh ghép chữ bằng trang HTML (publishing/thumbnail-design/*/overlay.html) thì bộ kiểm chạy thêm công cụ kiểm giãn dòng tiếng Việt
(skills/interface-design/scripts/check-vietnamese-line-height.py): font chữ cao, hẹp như Barlow Condensed để giãn dòng dưới 1,4 thì dấu
của dòng dưới dính vào dấu của dòng trên (lỗi David chỉ ra ngày 06/12/2026 ở thumbnail Ngày 1 kênh 4 phút mỗi ngày).
Thư mục highlight (không có final-video.mp4 nhưng có các thư mục clip-*) thì bộ kiểm xét từng clip.
Cách dùng: python3 -I check-cover-image.py <thư mục dự án hoặc thư mục highlight>
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

REQUIRED_COUNT = 3
IMAGE_KINDS = {
    'vertical': ('cover-vertical', (1080, 1920), 'ảnh bìa dọc'),
    'horizontal': ('thumbnail', (1280, 720), 'thumbnail ngang'),
}


def image_size(path):
    """Trả (rộng, cao) của luồng hình đầu tiên; không đọc được thì trả None."""
    result = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                             '-of', 'json', str(path)], capture_output=True, text=True)
    if result.returncode != 0:
        return None
    try:
        streams = json.loads(result.stdout or '{}').get('streams') or []
    except json.JSONDecodeError:
        return None
    if not streams or not streams[0].get('width') or not streams[0].get('height'):
        return None
    return streams[0]['width'], streams[0]['height']


def check_project(project):
    """Trả danh sách lỗi của một dự án có final-video.mp4."""
    final_video = project / 'final-video.mp4'
    size = image_size(final_video)
    if size is None:
        return [f'Không đọc được kích thước của {final_video}, chưa kiểm được ảnh bìa.']
    width, height = size
    kinds = ['vertical'] if height > width else ['horizontal', 'vertical']
    errors = []
    for kind in kinds:
        errors += check_images(project, kind)
    errors += check_overlay_line_height(project)
    if not errors:
        print(f'{project.name}: đạt, ' + ' và '.join(f'{REQUIRED_COUNT} {IMAGE_KINDS[kind][2]}' for kind in kinds) + ' kèm bản thu nhỏ.')
    return errors


def check_overlay_line_height(project):
    """Chạy công cụ kiểm giãn dòng tiếng Việt trên mọi trang ghép chữ của ảnh bìa; trả danh sách lỗi."""
    overlays = sorted((project / 'publishing' / 'thumbnail-design').glob('*/overlay.html'))
    if not overlays:
        return []
    checker = pathlib.Path(__file__).resolve().parents[3] / 'interface-design' / 'scripts' / 'check-vietnamese-line-height.py'
    result = subprocess.run([sys.executable, '-I', str(checker), *map(str, overlays)], capture_output=True, text=True)
    if result.returncode == 0:
        return []
    lines = [line for line in result.stdout.splitlines() if line.startswith('VI PHẠM')]
    return [f'{project.name}: chữ trên ảnh bìa có giãn dòng quá sát, dấu tiếng Việt sẽ dính dòng: {line}' for line in lines] or [result.stdout.strip() or result.stderr.strip()]


def check_images(project, kind):
    """Kiểm một loại ảnh (dọc hoặc ngang): đủ ba ảnh đúng kích thước, khác nhau, có bản thu nhỏ."""
    prefix, required_size, label = IMAGE_KINDS[kind]
    name_pattern = re.compile(rf'^{re.escape(prefix)}-(\d+)\.jpg$')
    errors = []
    images = sorted(path for path in (project / 'publishing').glob(f'{prefix}-*.jpg') if name_pattern.match(path.name))
    fingerprints = {}
    for image in images:
        size = image_size(image)
        if size != required_size:
            errors.append(f'{project.name}/{image.name} phải là ảnh {"×".join(map(str, required_size))}, đang là {"×".join(map(str, size)) if size else "tệp không đọc được"}.')
            continue
        small = image.with_name(image.stem + '@160.jpg')
        if image_size(small) is None:
            errors.append(f'{project.name}: thiếu hoặc hỏng bản thu nhỏ {small.name} để kiểm trên điện thoại.')
        elif small.stat().st_mtime < image.stat().st_mtime:
            errors.append(f'{project.name}: bản thu nhỏ {small.name} cũ hơn {image.name}; làm ảnh mới thì phải xuất lại bản thu nhỏ.')
        digest = hashlib.sha256(image.read_bytes()).hexdigest()
        if digest in fingerprints:
            errors.append(f'{project.name}: {image.name} trùng hệt {fingerprints[digest]}; mỗi {label} phải là một ý tưởng khác.')
        fingerprints.setdefault(digest, image.name)
    if len(fingerprints) < REQUIRED_COUNT:
        errors.append(f'{project.name}: cần {REQUIRED_COUNT} {label} khác nhau ở publishing/{prefix}-N.jpg, mới có {len(fingerprints)} ảnh hợp lệ.')
    return errors


def main():
    if len(sys.argv) != 2:
        sys.exit('Cách dùng: check-cover-image.py <thư mục dự án hoặc thư mục highlight>')
    folder = pathlib.Path(sys.argv[1])
    if (folder / 'final-video.mp4').exists():
        projects = [folder]
    else:
        projects = sorted(path for path in folder.glob('clip-*') if (path / 'final-video.mp4').exists())
        if not projects:
            sys.exit(f'Chưa có bản cuối final-video.mp4 trong {folder} hay trong các thư mục clip-*, chưa kiểm được ảnh bìa.')
    errors = [error for project in projects for error in check_project(project)]
    if errors:
        sys.exit('\n'.join(errors))


if __name__ == '__main__':
    main()
