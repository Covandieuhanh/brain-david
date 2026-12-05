#!/usr/bin/env python3
"""Kiểm lớp hiệu ứng có che mặt người nào không (luật "không che mặt", viewer-needs.md mục 0).

  python3 -I check-face-coverage.py <dự án 2-full-version> capture    → in danh sách <id>@<giây> (đầu · giữa · cuối mỗi cảnh) để chạy
                                                               `node preview-stills.mjs $(…)` trong motion/
  python3 -I check-face-coverage.py <dự án 2-full-version> check [ngưỡng 0.12]
        → đọc ảnh chụp checks/motion/<id>@<giây>.png (PNG trong suốt) và mặt dò được ở checks/faces/faces.json
          (2 khung mỗi giây, face-position.sh), đo phần ĐẦU bị lớp hiệu ứng đè: vùng đầu = khung mặt nới 25% hai bên và kéo lên
          thêm 60% chiều cao mặt (tóc, trán); đếm tỉ lệ điểm ảnh có lớp phủ đặc (alpha trên 50%), không lấy trung bình độ trong
          (lỗi bản Ngày 1 kênh 4 phút, 04/12/2026: tấm chữ đè tóc và trán mà công cụ cũ đo trung bình trên khung mặt nên vẫn báo đạt).
          Cảnh phủ kín khung (người đã được đưa vào ô, màn chương, toàn màn hình) thì bỏ qua: mặt nằm trong ô video của chính cảnh đó.
          In mặt bị phủ quá ngưỡng; mã thoát 1 nếu có.
Chỉ đọc tệp, không sửa cảnh. Sửa bằng cách đổi phía (`anchor`), vùng `o`, hoặc kiểu khác đặt được ở chỗ trống.
"""
import json, os, re, subprocess, sys

def read_scenes(project_dir):
    source_text = open(os.path.join(project_dir, 'motion/src/scenes.js'), encoding='utf-8').read()
    match = re.search(r'export const SCENES = (\[.*?\n\]);', source_text, flags=re.S)
    try:
        return json.loads(match.group(1))
    except ValueError:
        result = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + match.group(1) + '))'], capture_output=True, text=True)
        return json.loads(result.stdout)

def mean_channel(png_path, x, y, width, height, channel):
    """Giá trị trung bình 0–1 của một kênh (alpha) trong vùng điểm ảnh."""
    video_filter = f"crop={max(2, width)}:{max(2, height)}:{x}:{y},{channel},scale=1:1:flags=area,format=gray"
    result = subprocess.run(['ffmpeg', '-v', 'error', '-i', png_path, '-vf', video_filter, '-f', 'rawvideo', '-'], capture_output=True)
    return result.stdout[0] / 255 if result.stdout else 0.0

def image_size(png_path):
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', png_path], capture_output=True, text=True)
    width, height = result.stdout.strip().split(',')[:2]
    return int(width), int(height)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    project_dir, mode = os.path.expanduser(sys.argv[1]), sys.argv[2]
    scenes = read_scenes(project_dir)
    if mode == 'capture':
        stamps = []
        for scene in scenes:
            if scene['type'] in ('callToAction',):
                continue
            start, end = scene['start'], scene['end']
            stamps += [f"{scene['id']}@{time_value:.2f}" for time_value in (start + min(0.8, (end - start) * 0.15), (start + end) / 2, end - min(0.6, (end - start) * 0.1))]
        print(' '.join(stamps))
        return
    threshold = float(sys.argv[3]) if len(sys.argv) > 3 else 0.03
    faces_by_frame = json.load(open(os.path.join(project_dir, 'checks/faces/faces.json')))
    stills_dir = os.path.join(project_dir, 'checks/motion')
    error_count = 0
    # Khung xuất pillar (gốc dọc → xuất ngang): video dọc nằm ở cột giữa cao bằng khung, nên toạ độ mặt (0–1 theo khung dọc)
    # phải đặt vào cột giữa; cảnh phủ kín cột giữa (người đã vào ô của cảnh) thì bỏ qua như cảnh phủ kín khung.
    output_path, projects_path = os.path.join(project_dir, 'motion/src/output.js'), os.path.join(project_dir, 'motion/src/projects.js')
    pillar = os.path.exists(output_path) and re.search(r"layout:\s*'pillar'", open(output_path, encoding='utf-8').read()) is not None
    column_side = 'center'
    if pillar:
        side_match = re.search(r"column:\s*'(left|right)'", open(output_path, encoding='utf-8').read())
        column_side = side_match[1] if side_match else 'center'
        projects_text = open(projects_path, encoding='utf-8').read()
        source_width = float(re.search(r'\bwidth:\s*(\d+)', projects_text)[1]); source_height = float(re.search(r'\bheight:\s*(\d+)', projects_text)[1])
    for file_name in sorted(os.listdir(stills_dir), key=lambda name: (name.split('@')[0], float(name.split('@')[1][:-4]) if '@' in name else 0)):
        if '@' not in file_name or not file_name.endswith('.png'):
            continue
        scene_id, time_value = file_name[:-4].split('@')
        time_value = float(time_value)
        png_path = os.path.join(stills_dir, file_name)
        image_width, image_height = image_size(png_path)
        column_x, column_y, column_width, column_height = 0, 0, image_width, image_height
        if pillar:
            # cột giữa trong khung bo góc, cách mép trên dưới một lề (cùng COLUMN_MARGIN trong layout.js)
            column_y = round(image_height * 0.03); column_height = image_height - 2 * column_y
            column_width = round(column_height * source_width / source_height); padding = round(image_width * 0.05)   # vị trí cột theo khoá column (cùng columnX trong layout.js)
            column_x = padding if column_side == 'left' else image_width - padding - column_width if column_side == 'right' else (image_width - column_width) // 2
        if mean_channel(png_path, column_x, column_y, column_width, column_height, 'alphaextract') > 0.9:
            continue   # phủ kín khung (hoặc kín cột giữa khi pillar): người đã nằm trong ô video của cảnh
        i = min(len(faces_by_frame) - 1, max(0, round(time_value * 2)))
        frame_faces = faces_by_frame[i] or []
        largest_width = max([face['width'] for face in frame_faces] or [0])
        for face in frame_faces:
            if face['width'] < largest_width * 0.35:
                continue   # mặt rất nhỏ so với người chính: người trong ảnh treo tường hoặc ở rất xa (bản Ngày 1: ảnh gia đình trên tường)
            x, y, width, height = face['x'], face['y'], face['width'], face['height']
            x0, y0 = max(0, x - width * 0.25), max(0, y - height * 0.6)
            x1, y1 = min(1, x + width * 1.25), min(1, y + height * 1.05)
            coverage = mean_channel(png_path, column_x + int(x0 * column_width), column_y + int(y0 * column_height), int((x1 - x0) * column_width), int((y1 - y0) * column_height), "alphaextract,lut=y='if(gt(val,128),255,0)'")
            if coverage > threshold:
                error_count += 1
                print(f'!  {scene_id:22} @{time_value:7.2f}  đầu người ({x + width / 2:.2f}, {y + height / 2:.2f}) bị đè {coverage * 100:.0f}%')
    print(f'Đầu người bị đè quá {threshold * 100:.0f}%: {error_count}')
    sys.exit(1 if error_count else 0)

if __name__ == '__main__':
    main()
