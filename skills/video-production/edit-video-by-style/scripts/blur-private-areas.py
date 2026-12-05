#!/usr/bin/env python3
"""Làm mờ vùng riêng tư trên màn hình máy tính hoặc điện thoại trong video quay CẦM TAY (khối tránh che người, mục làm mờ).

Bám mặt phẳng màn hình bằng đặc trưng SIFT và phép biến đổi phối cảnh (homography) từ vài khung mẫu, nên vùng mờ đi theo
màn hình khi máy rung, phóng gần, ra xa. Chỉ làm mờ đúng vùng khai báo; tiếng giữ nguyên.

Cách dùng (Python của ~/.cache/edit-video-by-style/face-venv, có OpenCV):
  python -I blur-private-areas.py <video vào> <video ra> <regions.json>
regions.json:
  {"range": [12.5, 56.5],                       # chỉ xử lý trong khoảng giây này của video vào
   "samples": [{"time": 17.2, "regions": [{"name": "list", "points": [[165,640],[525,640],[535,1079],[110,1079]]}]}, …]}
  time = giây của khung mẫu (trong video vào); points = 4 góc (điểm ảnh) của vùng cần che trên khung mẫu đó.
  Cùng "name" ở nhiều khung mẫu là cùng một vùng: mỗi khung hình lấy khung mẫu khớp tốt nhất. Màn hình cuộn thì thêm khung mẫu mới.
  "track" (tuỳ chọn, trong từng khung mẫu): danh sách đa giác 4 góc chỉ chỗ giao diện ĐỨNG YÊN trên màn hình (thanh trình duyệt,
  thanh bên, nút cố định). Khi nội dung màn hình di chuyển (kéo bản đồ, cuộn trang) thì phải khai báo: lệnh chỉ lấy đặc trưng trong
  các đa giác này, nên bám theo khung màn hình chứ không bám theo nội dung đang trôi.
Ghi thêm <video ra>.log.json (mỗi khung bám được vùng nào). Làm xong PHẢI xem ảnh rải mỗi giây và phóng to chỗ khó.
"""
import json, subprocess, sys
import cv2, numpy as np

input_video, output_video, config = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8'))
WIDTH, HEIGHT, FRAME_RATE = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
    'stream=width,height,r_frame_rate', '-of', 'csv=p=0', input_video], text=True).split()[0].split(',')[:3]
WIDTH, HEIGHT = int(WIDTH), int(HEIGHT)
frames_per_second = int(FRAME_RATE.split('/')[0]) / int(FRAME_RATE.split('/')[1])

def frame_at(time):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(time), '-i', input_video, '-frames:v', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(HEIGHT, WIDTH, 3)

sift = cv2.SIFT_create(6000)
def features(image):
    gray = cv2.resize(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), (WIDTH // 2, HEIGHT // 2))
    keypoints, descriptors = sift.detectAndCompute(gray, None)
    return (np.float32([keypoint.pt for keypoint in keypoints]) * 2 if keypoints else np.zeros((0, 2), np.float32)), descriptors

def tracked_features(sample):
    points, descriptors = features(frame_at(sample['time']))
    if not sample.get('track') or descriptors is None: return points, descriptors
    polygons = [np.float32(polygon).reshape(-1, 1, 2) for polygon in sample['track']]
    keep = np.array([any(cv2.pointPolygonTest(polygon, (float(x), float(y)), False) >= 0 for polygon in polygons) for x, y in points], bool)
    return points[keep], (descriptors[keep] if keep.any() else None)

SAMPLES = [(tracked_features(sample), sample['regions']) for sample in config['samples']]
REGION_NAMES = {region['name'] for sample in config['samples'] for region in sample['regions']}
matcher = cv2.BFMatcher()
def homography(source, target):
    (source_points, source_descriptors), (target_points, target_descriptors) = source, target
    if source_descriptors is None or target_descriptors is None or len(target_descriptors) < 8: return None, 0
    good = [pair[0] for pair in matcher.knnMatch(source_descriptors, target_descriptors, k=2)
            if len(pair) == 2 and pair[0].distance < 0.75 * pair[1].distance]
    if len(good) < 12: return None, 0
    matrix, mask = cv2.findHomography(np.float32([source_points[match.queryIdx] for match in good]),
                                      np.float32([target_points[match.trainIdx] for match in good]), cv2.RANSAC, 4)
    return matrix, (0 if matrix is None else int(mask.sum()))

range_start, range_end = config['range']
reader = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', input_video, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
writer = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{WIDTH}x{HEIGHT}', '-r', FRAME_RATE,
    '-i', '-', '-i', input_video, '-map', '0:v', '-map', '1:a?', '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
    '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
    '-color_trc', 'bt709', '-c:a', 'copy', output_video], stdin=subprocess.PIPE)
frame_number, log, last_seen, uncovered = 0, [], {}, {name: [] for name in REGION_NAMES}
while True:
    buffer = reader.stdout.read(WIDTH * HEIGHT * 3)
    if len(buffer) < WIDTH * HEIGHT * 3: break
    frame = np.frombuffer(buffer, np.uint8).reshape(HEIGHT, WIDTH, 3).copy(); time = frame_number / frames_per_second
    if range_start <= time <= range_end:
        current = features(frame); best = {}
        for sample_features, regions in SAMPLES:
            matrix, inliers = homography(sample_features, current)
            if matrix is None or inliers < 15: continue
            for name in {region['name'] for region in regions}:
                polygons = [cv2.perspectiveTransform(np.float32(region['points']).reshape(-1, 1, 2), matrix).reshape(-1, 2)
                            for region in regions if region['name'] == name]
                valid = all(cv2.isContourConvex(polygon.astype(np.float32))
                            and 0 < cv2.contourArea(polygon.astype(np.float32)) < 0.9 * WIDTH * HEIGHT for polygon in polygons)
                if valid and inliers > best.get(name, (0, None))[0]: best[name] = (inliers, polygons)
        for name in REGION_NAMES:
            if name in best: last_seen[name] = (frame_number, best[name][1])
        for name in REGION_NAMES:   # ghi lại khoảng KHÔNG che được của từng vùng
            if name not in last_seen or frame_number - last_seen[name][0] > 20:
                if uncovered[name] and time - uncovered[name][-1][1] < 0.1: uncovered[name][-1][1] = time
                else: uncovered[name].append([time, time])
        mask = np.zeros((HEIGHT, WIDTH), np.uint8)
        for seen_frame, polygons in last_seen.values():
            if frame_number - seen_frame <= 20:   # mất bám ngắn (máy lia nhanh) thì giữ vị trí cuối tối đa 20 khung
                for polygon in polygons: cv2.fillPoly(mask, [np.clip(polygon, -4000, 6000).astype(np.int32)], 255)
        if mask.any():
            mask = cv2.dilate(mask, np.ones((9, 9), np.uint8))
            blurred = cv2.GaussianBlur(cv2.resize(cv2.resize(frame, (WIDTH // 12, HEIGHT // 12), interpolation=cv2.INTER_AREA),
                                                  (WIDTH, HEIGHT)), (0, 0), 6)
            frame[mask > 0] = blurred[mask > 0]
        log.append((round(time, 2), {name: value[0] for name, value in best.items()}))
    writer.stdin.write(frame.tobytes()); frame_number += 1
writer.stdin.close()
if writer.wait() or reader.wait(): sys.exit('⛔ ffmpeg lỗi — không dùng video ra')
json.dump(log, open(output_video + '.log.json', 'w'))
print('khung', frame_number, '· trong khoảng', len(log), '· khung không bám được vùng nào:', sum(1 for _, matched in log if not matched))
for name, ranges in sorted(uncovered.items()):
    for start, end in ranges:
        print(f'⚠ vùng "{name}" KHÔNG được che {start:.2f}–{end:.2f} s → xem khung đoạn này (vùng có thể đã ra khỏi hình)')
