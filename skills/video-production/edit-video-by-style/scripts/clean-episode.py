#!/usr/bin/env python3
"""Dọn file tạm của một tập sau khi David chốt bản cuối (chốt là dọn luôn, không hỏi lại), rồi đưa tập lên Drive bằng save-to-drive.sh.

  python3 -I clean-episode.py --delete <dự án> [...]    David chốt bản cuối → Claude chạy thẳng, KHÔNG gửi danh sách hỏi duyệt
  python3 -I clean-episode.py <dự án> [...]          chỉ LIỆT KÊ (xem trước khi cần), không thay đổi gì
  <dự án> = thư mục tập ~/Movies/videos/<mã video gốc>/<ngày>-<tên> hoặc ~/Movies/videos/vlog/<tên> (vlog ghép: bản cuối nằm ngay ở gốc thư mục).

VIỆC ĐANG DỞ → tự bỏ qua, báo ⏸ để Claude hỏi David riêng phần đó (chỉ lúc này mới hỏi):
  · có tiến trình (render, node, ffmpeg…) đang chạy trong dự án — thường là phiên khác đang làm;
  · có file kịch bản (cut-list.js, scenes.js, captions.js, projects.js, plan.json, cut-points.json) sửa SAU final-video.mp4 (chưa render lại = đang làm lại);
  · chưa có final-video.mp4.

Giữ:  ready-to-post/ · final-video*.mp4 ở gốc mỗi dự án (2-full-version/, clip-X/; trừ bản không teaser) · mọi thứ trong publishing/ · mọi file chữ
      (kịch bản, phụ đề, kế hoạch cắt, bài đăng, số liệu, scenes.js…).
Bỏ:   node_modules, .remotion, .cache → xoá hẳn (cài lại được).
      Mọi file hình / tiếng / video còn lại (media, motion/public, source-media.mp4, src/, cat/, checks/, bản cũ…)
      → xoá hẳn (file tạm, dựng lại được từ gốc + kịch bản).
Video gốc nằm ở <mã video gốc>/source/ ngoài thư mục tập: công cụ này không can thiệp vào.
Xong mà không có phần ⏸ → chạy nền: zsh save-to-drive.sh <dự án> (lên Drive videos/<mã video gốc>/, kiểm khớp, xoá trên Mac).
"""
import os, shutil, subprocess, sys, time

MEDIA_EXTENSIONS = {'.mp4', '.mov', '.m4a', '.wav', '.aac', '.mp3', '.mkv', '.webm', '.mxf', '.png', '.jpg', '.jpeg', '.webp',
         '.gif', '.heic', '.tif', '.tiff', '.psd', '.ttf', '.otf', '.woff', '.woff2', '.pack'}
REMOVE_ENTIRELY = {'node_modules', '.remotion', '.cache'}
MOVIES = os.path.realpath(os.path.expanduser('~/Movies'))
VIDEOS = os.path.realpath(os.environ.get('VIDEOS_ROOT') or os.path.join(MOVIES, 'videos'))   # gom theo video gốc (storage-location.sh)
VLOG_DIR = os.path.join(VIDEOS, 'vlog')
SCRIPT_FILES = {'cut-list.js', 'scenes.js', 'captions.js', 'projects.js', 'plan.json', 'cut-points.json'}   # sửa sau bản cuối mà chưa render = đang làm lại
VLOG_ROOTS = set()   # gốc các dự án vlog ghép (bản cuối nằm ngay ở gốc)


def human_size(byte_count):
    for unit in ('B', 'KB', 'MB', 'GB'):
        if byte_count < 1024: return f'{byte_count:.0f} {unit}' if unit in ('B', 'KB') else f'{byte_count:.1f} {unit}'
        byte_count /= 1024
    return f'{byte_count:.1f} TB'


def disk_usage(path):
    total = 0
    for root, directories, files in os.walk(path):
        for file_name in files:
            try: total += os.lstat(os.path.join(root, file_name)).st_size
            except OSError: pass
    return total


def is_project(directory):  # thư mục dự án cần có bản cuối
    base_name = os.path.basename(directory)
    return directory in VLOG_ROOTS or base_name == '2-full-version' or (base_name.startswith('clip-') and os.path.basename(os.path.dirname(directory)) == '3-highlights')


IN_PROGRESS = {}   # dự án đang dở → lý do


def running_processes(episode_dir):
    output = subprocess.run(['pgrep', '-fl', episode_dir], capture_output=True, text=True).stdout.strip()
    return [line for line in output.splitlines() if 'clean-episode.py' not in line]


def scan(episode_dir):
    skipped, remove_entirely, temporary_files = [], [], []
    # dự án chưa có bản cuối → bỏ qua cả thư mục (3-highlights: một clip thiếu thì giữ nguồn chung)
    for root, directories, files in os.walk(episode_dir):
        directories[:] = [directory for directory in directories if directory not in REMOVE_ENTIRELY]
        if is_project(root) and 'final-video.mp4' not in files:
            skipped.append(root)
    # việc đang dở: tiến trình đang chạy trong dự án, hoặc file chữ sửa sau bản cuối (bỏ qua publishing/, metrics: sửa sau là bình thường)
    for root, directories, files in os.walk(episode_dir):
        directories[:] = [directory for directory in directories if directory not in REMOVE_ENTIRELY]
        if is_project(root) and 'final-video.mp4' in files and root not in skipped:
            final_time = os.path.getmtime(os.path.join(root, 'final-video.mp4'))
            newer = []
            for inner_root, inner_directories, inner_files in os.walk(root):
                inner_directories[:] = [directory for directory in inner_directories if directory not in REMOVE_ENTIRELY and directory != 'publishing']
                newer += [os.path.join(inner_root, file_name) for file_name in inner_files if file_name in SCRIPT_FILES and os.path.getmtime(os.path.join(inner_root, file_name)) > final_time + 120]
            if newer:
                skipped.append(root); IN_PROGRESS[root] = f'{len(newer)} file sửa sau bản cuối, ví dụ {os.path.relpath(newer[0], root)}'
    highlights_dir = os.path.join(episode_dir, '3-highlights')
    if os.path.isdir(highlights_dir):
        clips = [directory for directory in os.listdir(highlights_dir) if directory.startswith('clip-')]
        if not clips or any(os.path.join(highlights_dir, clip) in skipped for clip in clips):
            skipped = [base_name for base_name in skipped if not base_name.startswith(highlights_dir + os.sep)] + [highlights_dir]
    is_skipped = lambda path: any(path == base_name or path.startswith(base_name + os.sep) for base_name in skipped)
    for root, directories, files in os.walk(episode_dir):
        if is_skipped(root):
            directories[:] = []; continue
        for directory in list(directories):
            if directory in REMOVE_ENTIRELY:
                remove_entirely.append(os.path.join(root, directory)); directories.remove(directory)
        if root == os.path.join(episode_dir, 'ready-to-post') or root.startswith(os.path.join(episode_dir, 'ready-to-post') + os.sep):
            directories[:] = []; continue   # bản cuối để đăng: giữ nguyên
        if 'publishing' in os.path.relpath(root, episode_dir).split(os.sep):
            continue
        for file_name in files:
            path = os.path.join(root, file_name)
            if is_project(root) and file_name.startswith('final-video') and file_name.endswith('.mp4') and 'without-teaser' not in file_name:   # ví dụ complete-video-phone.mp4
                continue
            if os.path.splitext(file_name)[1].lower() in MEDIA_EXTENSIONS or file_name.endswith('_tmp'):
                temporary_files.append(path)
    return skipped, remove_entirely, temporary_files


def main():
    arguments = sys.argv[1:]
    really_delete = '--delete' in arguments
    episodes = [os.path.realpath(os.path.expanduser(argument)) for argument in arguments if argument != '--delete']
    if not episodes: sys.exit(__doc__)
    grand_total = 0
    for episode_dir in episodes:
        episode_name = os.path.basename(episode_dir)
        is_vlog = os.path.dirname(episode_dir) == VLOG_DIR
        is_episode = os.path.dirname(os.path.dirname(episode_dir)) == VIDEOS and not is_vlog and episode_name != 'source'
        if not (is_episode or is_vlog) or not os.path.isdir(episode_dir):
            print(f'✗ {episode_dir}: chỉ dọn ~/Movies/videos/<mã video gốc>/<ngày>-<tên> hoặc ~/Movies/videos/vlog/<tên> — bỏ qua'); continue
        if is_vlog: VLOG_ROOTS.add(episode_dir)
        running = running_processes(episode_dir)
        if running:
            print(f'\n== {episode_name}: ⏸ BỎ QUA CẢ DỰ ÁN — có tiến trình đang chạy (phiên khác đang làm?) → hỏi David\n   ' + '\n   '.join(running[:3])); continue
        skipped, remove_entirely, temporary_files = scan(episode_dir)
        removed_size = sum(disk_usage(path) for path in remove_entirely)
        temporary_size = sum(os.lstat(path).st_size for path in temporary_files)
        # file liên kết cứng với nơi khác (ví dụ 1-source) không giải phóng chỗ
        freed_size = sum(os.lstat(path).st_size for path in temporary_files if os.lstat(path).st_nlink == 1)
        grand_total += removed_size + freed_size
        print(f'\n== {episode_name}: {human_size(disk_usage(episode_dir))} → giải phóng ~{human_size(removed_size + freed_size)}')
        for base_name in skipped:
            print(f'   ⏸ bỏ qua {os.path.relpath(base_name, episode_dir) if base_name != episode_dir else "cả dự án"}/ ({IN_PROGRESS.get(base_name, "chưa có final-video.mp4")}) → hỏi David')
        if remove_entirely:
            print(f'   xoá hẳn  {human_size(removed_size):>9}  node_modules / .remotion / .cache ({len(remove_entirely)} thư mục)')
        groups = {}
        for path in temporary_files:
            group_key = os.path.relpath(os.path.dirname(path), episode_dir).split(os.sep)
            group_key = os.sep.join(group_key[:3])
            group = groups.setdefault(group_key, [0, 0]); group[0] += 1; group[1] += os.lstat(path).st_size
        for group_key, (count, size) in sorted(groups.items(), key=lambda item: -item[1][1]):
            print(f'   xoá tạm  {human_size(size):>9}  {group_key}/ ({count} file)')
        if really_delete:
            for path in remove_entirely: shutil.rmtree(path, ignore_errors=True)
            for path in temporary_files:
                try: os.remove(path)
                except OSError: pass
            for root, directories, files in os.walk(episode_dir, topdown=False):   # bỏ thư mục rỗng
                if root != episode_dir and not os.listdir(root):
                    try: os.rmdir(root)
                    except OSError: pass
            if remove_entirely or temporary_files: print('   ✓ đã dọn file tạm')
            if not skipped: print(f'   → tiếp: zsh {os.path.dirname(os.path.abspath(__file__))}/save-to-drive.sh "{episode_dir}"   (chạy nền)')
    print(f'\nTổng giải phóng ~{human_size(grand_total)}' + ('' if really_delete else ' (CHƯA làm gì — chỉ liệt kê)')
          )


main()
