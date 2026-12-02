#!/usr/bin/env python3
"""Kiểm ảnh bìa của gói phát hành (khối thumbnail của bộ dựng video, modules/14-thumbnail).

Video xuất dọc phải có ít nhất hai ảnh bìa dọc 1080×1920 khác nhau (publishing/cover-vertical-1.jpg, cover-vertical-2.jpg)
kèm bản thu nhỏ @160, vì Facebook Reels, TikTok và Shorts hiện ảnh bìa khung dọc.
Video xuất ngang thì không bắt buộc ở đây: thumbnail ngang chỉ làm khi đăng YouTube, Claude tự quyết theo channel.json.
Thư mục highlight (không có final-video.mp4 nhưng có các thư mục clip-*) thì bộ kiểm xét từng clip.
Cách dùng: python3 -I check-cover-image.py <thư mục dự án hoặc thư mục highlight>
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

COVER_NAME = re.compile(r'^cover-vertical-(\d+)\.jpg$')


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
    if height <= width:
        print(f'{project.name}: video xuất ngang, ảnh bìa dọc không bắt buộc; thumbnail ngang làm theo khối thumbnail của bộ dựng video.')
        return []
    errors = []
    covers = sorted(path for path in (project / 'publishing').glob('cover-vertical-*.jpg') if COVER_NAME.match(path.name))
    fingerprints = {}
    for cover in covers:
        cover_size = image_size(cover)
        if cover_size != (1080, 1920):
            errors.append(f'{project.name}/{cover.name} phải là ảnh 1080×1920, đang là {"×".join(map(str, cover_size)) if cover_size else "tệp không đọc được"}.')
            continue
        small = cover.with_name(cover.stem + '@160.jpg')
        if image_size(small) is None:
            errors.append(f'{project.name}: thiếu hoặc hỏng bản thu nhỏ {small.name} để kiểm trên điện thoại.')
        digest = hashlib.sha256(cover.read_bytes()).hexdigest()
        if digest in fingerprints:
            errors.append(f'{project.name}: {cover.name} trùng hệt {fingerprints[digest]}; mỗi ảnh bìa phải là một ý tưởng khác.')
        fingerprints.setdefault(digest, cover.name)
    if len(fingerprints) < 2:
        errors.append(f'{project.name}: video dọc cần ít nhất hai ảnh bìa dọc khác nhau ở publishing/cover-vertical-N.jpg, mới có {len(fingerprints)} ảnh hợp lệ.')
    if not errors:
        print(f'{project.name}: đạt, {len(fingerprints)} ảnh bìa dọc 1080×1920 kèm bản thu nhỏ.')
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
