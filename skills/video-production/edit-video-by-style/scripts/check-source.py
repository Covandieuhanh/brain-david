#!/usr/bin/env python3
"""KIỂM NGUỒN (phiếu việc quy trình dựng video tự quay (mã B6) bước "create-project"): check-source.py <dự án>
Đọc chiều hiển thị thật của video gốc (kể cả xoay trong ma trận hiển thị) rồi đối chiếu với thông số dự án (projects.js) và
bản đã chuẩn hoá (media/source-video.mp4 nếu đã có). Ví dụ phải đạt: MOV lưu 1920×1080 kèm xoay −90° thì dự án là dọc 1080×1920.
Mã thoát 1 khi lệch chiều, thiếu tiếng, không giải mã được khung đầu. Ghi checks/source-media.json (số đo).
"""
import glob, json, os, re, subprocess, sys

project_dir = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 else sys.exit('cách dùng: check-source.py <dự án>')
ENV = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}


def probe(path):
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path],
                       capture_output=True, text=True, env=ENV)
    if result.returncode:
        sys.exit(f'⛔ ffprobe không đọc được {path}: {result.stderr.strip()[:200]}')
    return json.loads(result.stdout)


def display_info(probe_data):
    video_stream = next((stream for stream in probe_data['streams'] if stream.get('codec_type') == 'video'), None) or sys.exit('⛔ không có luồng hình')
    width, height, rotation = int(video_stream['width']), int(video_stream['height']), 0
    for side_data in video_stream.get('side_data_list', []) or []:
        if 'rotation' in side_data:
            rotation = int(float(side_data['rotation']))
    rotation = int(video_stream.get('tags', {}).get('rotate', rotation) or rotation)
    if abs(rotation) % 180 == 90:
        width, height = height, width
    has_audio = any(stream.get('codec_type') == 'audio' for stream in probe_data['streams'])
    return width, height, rotation, has_audio, float(probe_data['format'].get('duration', 0))


errors, measurements = [], {}
candidates = sorted(glob.glob(os.path.join(project_dir, 'media/source-video-raw.*')) + glob.glob(os.path.join(project_dir, 'media/source-video.*')))
original_path = next((path for path in candidates if 'source-video-raw.' in path), None) or next((path for path in candidates if not path.endswith('.mp4')), None) \
    or next(iter(candidates), None)
if not original_path:
    sys.exit('⛔ không thấy media/source-video-raw.* hay source-video.* (chạy create-project.sh)')
width, height, rotation, has_audio, duration = display_info(probe(original_path))
measurements['source'] = {'file': os.path.basename(original_path), 'display_size': [width, height], 'rotation': rotation, 'has_audio': has_audio, 'seconds': round(duration, 2)}
if not has_audio:
    errors.append('video gốc không có tiếng')
result = subprocess.run(['ffmpeg', '-v', 'error', '-i', original_path, '-frames:v', '1', '-f', 'null', '-'], capture_output=True, text=True, env=ENV)
if result.returncode:
    errors.append('không giải mã được khung đầu: ' + result.stderr.strip()[:160])

projects_path = os.path.join(project_dir, 'motion/src/projects.js')
if os.path.exists(projects_path):
    projects_text = open(projects_path, encoding='utf-8').read()
    match = re.search(r'width:\s*(\d+),\s*height:\s*(\d+)', projects_text)
    if match:
        project_width, project_height = int(match.group(1)), int(match.group(2))
        measurements['project_size'] = [project_width, project_height]
        has_reframe = 'layout' in projects_text or os.path.exists(os.path.join(project_dir, 'checks/reframe/plan.json'))
        if (project_width > project_height) != (width > height) and not has_reframe:
            errors.append(f'projects.js {project_width}×{project_height} khác chiều hiển thị của nguồn {width}×{height} (xoay {rotation}°) mà không có kế hoạch đổi khung')
normalized_path = os.path.join(project_dir, 'media/source-video.mp4')
if os.path.exists(normalized_path) and normalized_path != original_path:
    normalized_width, normalized_height, normalized_rotation, _, _ = display_info(probe(normalized_path))
    measurements['normalized'] = [normalized_width, normalized_height, normalized_rotation]
    if (normalized_width > normalized_height) != (width > height) and not os.path.exists(os.path.join(project_dir, 'checks/reframe/plan.json')):
        errors.append(f'bản chuẩn hoá {normalized_width}×{normalized_height} khác chiều nguồn {width}×{height}')
    if normalized_rotation:
        errors.append(f'bản chuẩn hoá vẫn còn cờ xoay {normalized_rotation}° (phải xoay hẳn vào điểm ảnh một lần)')

os.makedirs(os.path.join(project_dir, 'checks'), exist_ok=True)
json.dump({**measurements, 'errors': errors}, open(os.path.join(project_dir, 'checks/source-media.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"nguồn {measurements['source']['file']}: hiển thị {width}×{height}, xoay {rotation}°, {duration:.1f} s, tiếng {'có' if has_audio else 'không'}")
if errors:
    print('⛔ ' + '\n⛔ '.join(errors)); sys.exit(1)
print('✓ nguồn đạt')
