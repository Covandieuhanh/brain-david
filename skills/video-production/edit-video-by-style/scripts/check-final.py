#!/usr/bin/env python3
"""SOÁT BẢN CUỐI TRÊN CHÍNH FILE MP4 (khối 17, quy trình phiếu việc (mã A10)): check-final.py <dự án> [--stamp-only]
Kiểm trên file sẽ giao, không trên lớp trung gian:
  1. Dấu xuất chính thức (checks/export-stamp.json do export-final.py ghi) khớp vân tay file → file do lệnh xuất của repo
     làm ra và không bị sửa sau đó. Mọi cảnh trong scenes.js đều có trong dấu xuất (cảnh đã chọn mà không render thì chặn).
  2. Giải mã trọn file không lỗi · đúng khung, fps, thời lượng (lệch tối đa 0,5 s so với nền + đoạn nguồn ảnh) · có tiếng.
  3. Âm lượng đo trên file AAC sau mã hoá: lệch chuẩn hồ sơ chung tối đa sai số, đỉnh thật không vượt chuẩn.
  4. Bảng ảnh lấy từ file cuối ở các mốc dễ lỗi: đầu, cuối, quanh điểm cắt (segments.json), quanh điểm đổi mức khung
     (checks/faces/framing-plan.json), đầu · giữa · cuối mỗi cảnh, màn chốt → checks/final/contact-sheet.jpg để xem bằng mắt.
Ghi checks/final/final.json (số đo + vân tay file). Mã thoát 1 khi có mục chưa đạt.
--stamp-only: chỉ kiểm mục 1 (dùng ở bước render của phiếu việc).
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
project_dir = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 else sys.exit('cách dùng: check-final.py <dự án> [--stamp-only]')
STAMP_ONLY = '--stamp-only' in sys.argv
ENV = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}
final_path = os.path.join(project_dir, 'final-video.mp4')
# Khoá con final_loudness_LUFS, tolerance_LU, true_peak_dB chưa có trong bảng lược đồ nên giữ theo tệp brand-profiles/shared.json
MUSIC_PROFILE = json.load(open(os.path.join(HERE, '../../brand-profiles/shared.json'), encoding='utf-8'))['music']
errors, measurements = [], {}


def file_sha256(file_path):
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as file:
        for block in iter(lambda: file.read(1 << 20), b''):
            hasher.update(block)
    return hasher.hexdigest()


def load_scenes():
    """Mốc cảnh từ scenes.js (qua node, giống công cụ render). Lỗi đọc thì trả rỗng và báo."""
    if not os.path.exists(os.path.join(project_dir, 'motion/src/projects.js')):
        return []   # dự án ghép cũ (cut-list.js, khuôn đã lưu trữ): export-show.mjs của dự án đã soát trước khi render
    try:
        from _shared import load
        return load(project_dir)['scenes']
    except Exception as error:
        errors.append(f'không đọc được scenes.js: {error}')
        return []


if not os.path.exists(final_path):
    sys.exit('⛔ chưa có final-video.mp4 (xuất bằng export-final.py)')
stamp_path = os.path.join(project_dir, 'checks/export-stamp.json')
if not os.path.exists(stamp_path):
    sys.exit('⛔ thiếu dấu xuất chính thức checks/export-stamp.json: bản cuối phải xuất bằng export-final.py của repo, '
             'không dùng script tự viết thay thế')
stamp = json.load(open(stamp_path, encoding='utf-8'))
final_sha256 = file_sha256(final_path)
measurements['sha256'] = final_sha256
if stamp.get('sha256') != final_sha256:
    errors.append('final-video.mp4 đã đổi sau lần xuất chính thức (vân tay lệch dấu xuất): xuất lại bằng export-final.py')
scenes = load_scenes()
missing_scenes = [scene['id'] for scene in scenes if scene['id'] not in set(stamp.get('scenes', []))]
if missing_scenes:
    errors.append('cảnh trong scenes.js chưa có trong bản xuất: ' + ', '.join(missing_scenes[:8]))
if STAMP_ONLY:
    print('\n'.join('⛔ ' + error for error in errors) if errors else '✓ dấu xuất chính thức khớp file cuối')
    sys.exit(1 if errors else 0)

# 2. giải mã, khung, fps, thời lượng, tiếng
decode_check = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', final_path, '-f', 'null', '-'], capture_output=True, text=True, env=ENV)
if decode_check.returncode or decode_check.stderr.strip():
    errors.append('giải mã có lỗi: ' + decode_check.stderr.strip()[:200])
probe = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', final_path],
                                  capture_output=True, text=True, env=ENV).stdout)
video_stream = next(stream for stream in probe['streams'] if stream['codec_type'] == 'video')
audio_stream = next((stream for stream in probe['streams'] if stream['codec_type'] == 'audio'), None)
duration = float(probe['format']['duration'])
measurements.update(width=video_stream['width'], height=video_stream['height'], fps=video_stream['r_frame_rate'],
                    seconds=round(duration, 2), has_audio=bool(audio_stream))
if (video_stream['width'], video_stream['height']) != (stamp.get('width'), stamp.get('height')):
    errors.append(f"khung {video_stream['width']}×{video_stream['height']} khác khung xuất {stamp.get('width')}×{stamp.get('height')}")
fraction = lambda value: (lambda numerator, denominator=1: float(numerator) / float(denominator))(*str(value).split('/'))
if stamp.get('skip_scene_review'):
    errors.append('bản xuất chạy với SKIP_SCENE_REVIEW (bỏ qua soát cảnh): xuất lại khi soát cảnh đạt')
if stamp.get('fps') and abs(fraction(video_stream['r_frame_rate']) - fraction(stamp['fps'])) > 0.01:
    errors.append(f"fps {video_stream['r_frame_rate']} khác dự án {stamp['fps']}")
if any(side_data.get('rotation') for side_data in video_stream.get('side_data_list', []) or []):
    errors.append('bản cuối còn cờ xoay: nền tảng có thể hiện sai chiều')
if stamp.get('base_seconds') and duration < stamp['base_seconds'] - 0.5:
    errors.append(f"bản cuối {duration:.2f} s ngắn hơn nền {stamp['base_seconds']:.2f} s: mất đoạn (mở đầu, cuối) khi ghép")
if stamp.get('exported_seconds') and abs(duration - stamp['exported_seconds']) > 0.1:
    errors.append(f"thời lượng {duration:.2f} s khác lúc xuất {stamp['exported_seconds']:.2f} s")
if not audio_stream:
    errors.append('không có tiếng')

# 3. âm lượng trên file sau mã hoá
if audio_stream:
    loudness_log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final_path, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                                  capture_output=True, text=True, env=ENV).stderr
    integrated_loudness = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', loudness_log)[-1])
    peak_values = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', loudness_log)
    true_peak = -120.0 if not peak_values or peak_values[-1] == '-inf' else float(peak_values[-1])
    measurements.update(lufs=integrated_loudness, true_peak_dbtp=true_peak)
    if abs(integrated_loudness - MUSIC_PROFILE['final_loudness_LUFS']) > MUSIC_PROFILE['tolerance_LU']:
        errors.append(f"âm lượng {integrated_loudness:.1f} LUFS, chuẩn {MUSIC_PROFILE['final_loudness_LUFS']} ± {MUSIC_PROFILE['tolerance_LU']}")
    if true_peak > MUSIC_PROFILE['true_peak_dB']:
        errors.append(f"đỉnh thật {true_peak:.1f} dBTP vượt chuẩn {MUSIC_PROFILE['true_peak_dB']}")

# 4. bảng ảnh mốc dễ lỗi
check_times = {0.3, max(0.0, duration - 0.5)}
try:
    cleanup_segments = json.load(open(os.path.join(project_dir, 'checks/cleanup/segments.json'), encoding='utf-8'))
    for segment in cleanup_segments[1:]:   # mỗi đoạn sau đoạn đầu bắt đầu ở một điểm nối của bản sạch
        joint_time = float(segment['clean_start'])
        check_times.update({max(0, joint_time - 0.2), joint_time + 0.2})
except Exception:
    pass
try:
    framing_plan = json.load(open(os.path.join(project_dir, 'checks/faces/framing-plan.json'), encoding='utf-8'))
    for segment in framing_plan.get('segments', []):
        check_times.update({segment['start'] + 0.1, segment['start'] + 0.6})
except Exception:
    pass
for scene in scenes:
    scene_start, scene_end = float(scene.get('start', 0)), float(scene.get('end', scene.get('start', 0)))
    check_times.update({scene_start + 0.15, (scene_start + scene_end) / 2, max(scene_start, scene_end - 0.15)})
check_times = sorted(round(check_time, 2) for check_time in check_times if 0 <= check_time < duration)
if len(check_times) > 64:   # giữ tối đa 64 mốc: ưu tiên rải đều
    check_times = [check_times[int(i * len(check_times) / 64)] for i in range(64)]
os.makedirs(os.path.join(project_dir, 'checks/final'), exist_ok=True)
frames_result = subprocess.run(['zsh', os.path.join(HERE, 'check-frames.sh'), project_dir, final_path, *map(str, check_times)],
                               capture_output=True, text=True, env=ENV)
if frames_result.returncode == 0 and os.path.exists(os.path.join(project_dir, 'checks/contact-sheet.jpg')):
    os.replace(os.path.join(project_dir, 'checks/contact-sheet.jpg'), os.path.join(project_dir, 'checks/final/contact-sheet.jpg'))
    measurements['contact_sheet'] = 'checks/final/contact-sheet.jpg'
else:
    errors.append('không tạo được bảng ảnh soát: ' + (frames_result.stderr or frames_result.stdout).strip()[:160])
measurements['check_times'] = check_times
measurements['errors'] = errors
json.dump(measurements, open(os.path.join(project_dir, 'checks/final/final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"bản cuối {measurements.get('width')}×{measurements.get('height')} · {measurements.get('seconds')} s · {measurements.get('lufs', '–')} LUFS"
      f" · đỉnh {measurements.get('true_peak_dbtp', '–')} dBTP · {len(check_times)} mốc soát → checks/final/contact-sheet.jpg")
if errors:
    print('⛔ ' + '\n⛔ '.join(errors)); sys.exit(1)
print('✓ bản cuối đạt phần đo được. Còn phần mắt xem: mở bảng ảnh, xem từng mốc (mặt, chữ, vùng an toàn, chỗ nối).')
