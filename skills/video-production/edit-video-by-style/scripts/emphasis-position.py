#!/usr/bin/env python3
"""VỊ TRÍ NGƯỜI cho mọi cảnh 'emphasis' và 'layout' (David chốt 2026-11-07, nâng 08/11: nhiều người + ai đang nói): emphasis-position.py <dự án>
Đọc checks/faces/faces.json (face-position.sh: mọi mặt, 2 khung/giây, có độ mở miệng m) + scenes.js
→ motion/src/faces.js, mỗi cảnh:
   cx, cy, w, h, l, r  = mặt NGƯỜI ĐANG NÓI (hoặc người props.anchor) — export-final.py phóng dồn vào người này
   people: [{cx, cy, w, h, l, r, t, b, speaking, estimated?}]  = MỌI người trong khung, trái → phải
          (estimated = máy không thấy rõ mặt trong cảnh, ví dụ quay nghiêng → lấy chỗ ngồi quen của người đó; người vẫn ở đó, hình vẫn phải tránh)
   region: {l, r, t, b}  = vùng chứa mọi mặt (cx, cy = tâm; w, h = cỡ; l, r, t, b = mép trái, phải, trên, dưới — khoá ngắn giữ theo phía JavaScript, person-space.js)
   noFace: true = cảnh không thấy mặt · frame: true = "người" là khung chủ thể (frames.js)
Số người = số mặt hay gặp trong một khung (ít nhất 30% khung); gom chỗ ngồi bằng k-means theo bề ngang (máy quay đứng yên).
Có từ 2 người: tự chạy pyannote (edit-podcast/scripts/split-speaker-turns-pyannote.py, môi trường ảo ~/.venvs/pyannote) → checks/speakers.json, rồi
ghép giọng với người: trong mỗi lượt nói, người có miệng cử động nhiều nhất (so với mức thường của chính người đó) được phiếu.
Thiếu pyannote → người nói = mặt lớn nhất (như cũ). Cảnh không thấy mặt → giữa khung hơi cao.
Hình đồ hoạ đọc tệp này qua src/library/person-space.js — không đè, không làm mờ bất kỳ ai; không con số vị trí cố định."""
import json, os, re, subprocess, sys, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load

project_dir = os.path.expanduser(sys.argv[1])
faces_path = f'{project_dir}/checks/faces/faces.json'
face_frames = json.load(open(faces_path)) if os.path.exists(faces_path) else []   # khoá mặt x, y, w, h, m, u do face-recognition.swift quy định
STEP = 0.5
median = lambda values: sorted(values)[len(values) // 2] if values else None   # video không lời: không có lượt nói nào
percentile = lambda values, quantile: sorted(values)[min(len(values) - 1, int(len(values) * quantile))]
face_center_x = lambda face: face['x'] + face['width'] / 2
MIN_FACE_WIDTH = 0.03


def cluster_centers(positions, count):
    """K-means một chiều theo bề ngang: trả về tâm của từng cụm."""
    centers = [positions[int((i + 0.5) * len(positions) / count)] for i in range(count)] if positions else []
    for _ in range(20):
        groups = [[] for _ in centers]
        for position in positions: groups[min(range(count), key=lambda i: abs(position - centers[i]))].append(position)
        centers = [median(group) if group else centers[i] for i, group in enumerate(groups)]
    return centers


# 1. Số người = số mặt hay gặp nhất trong một khung (có ở ít nhất 30% khung); gom vị trí ngang bằng k-means một chiều
face_counts = [sum(1 for face in frame if face['width'] > MIN_FACE_WIDTH) for frame in face_frames]
person_count = max([count for count in range(1, 6) if sum(1 for frame_count in face_counts if frame_count >= count) >= 0.3 * len(face_frames)] or [1])
all_positions = sorted(face_center_x(face) for frame in face_frames for face in frame if face['width'] > MIN_FACE_WIDTH)
centers = cluster_centers(all_positions, person_count)
person_of = lambda face: min(range(len(centers)), key=lambda i: abs(face_center_x(face) - centers[i])) if centers else 0


def face_box(faces):
    return {'centerX': round(median([face_center_x(face) for face in faces]), 4), 'centerY': round(median([face['y'] + face['height'] / 2 for face in faces]), 4),
            'width': round(median([face['width'] for face in faces]), 4), 'height': round(median([face['height'] for face in faces]), 4),
            'left': round(percentile([face['x'] for face in faces], 0.1), 4), 'right': round(percentile([face['x'] + face['width'] for face in faces], 0.9), 4),
            'top': round(percentile([face['y'] for face in faces], 0.1), 4), 'bottom': round(percentile([face['y'] + face['height'] for face in faces], 0.9), 4)}


faces_by_person = {}
for frame in face_frames:
    for face in frame:
        if face['width'] > MIN_FACE_WIDTH: faces_by_person.setdefault(person_of(face), []).append(face)
GLOBAL_BOXES = {person: face_box(faces) for person, faces in faces_by_person.items()}

# 2. Giọng → người (pyannote + cử động miệng)
speaker_to_person = {}
speakers_path = f'{project_dir}/checks/speakers.json'
video_path = f'{project_dir}/media/source-video.mp4'
DIARIZATION_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../edit-podcast/scripts/split-speaker-turns-pyannote.py')
PYANNOTE_PYTHON = os.path.expanduser('~/.venvs/pyannote/bin/python')
if len(centers) > 1 and os.path.exists(video_path) and os.path.exists(PYANNOTE_PYTHON) and (not os.path.exists(speakers_path) or os.path.getmtime(video_path) > os.path.getmtime(speakers_path)):
    audio_path = f'{project_dir}/checks/speech-16k.wav'
    try:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video_path, '-ac', '1', '-ar', '16000', audio_path], check=True,
                       env=dict(os.environ, PATH='/opt/homebrew/bin:' + os.environ.get('PATH', '')))
        subprocess.run([PYANNOTE_PYTHON, DIARIZATION_SCRIPT, audio_path, speakers_path, str(len(centers))], check=True)
    except Exception as error:
        print('⚠ pyannote lỗi — người nói = mặt lớn nhất:', error)
    finally:
        if os.path.exists(audio_path): os.remove(audio_path)
if os.path.exists(speakers_path) and len(centers) > 1:
    turns = json.load(open(speakers_path))['turns']

    def mouth_activity(turn):
        mouth_ratios = {i: [] for i in range(len(centers))}
        for frame_index in range(int(turn['start'] / STEP), min(len(face_frames), int(turn['end'] / STEP) + 1)):
            for face in face_frames[frame_index]: mouth_ratios[person_of(face)].append(face['mouthOpening'] / max(face['height'], 1e-3))
        return {i: statistics.pstdev(values) for i, values in mouth_ratios.items() if len(values) > 2}

    turn_activities = [(turn, mouth_activity(turn)) for turn in turns]
    baseline = {i: (median([activity[i] for _, activity in turn_activities if i in activity]) or 1e-6) for i in range(len(centers))}
    votes = {}
    for turn, activity in turn_activities:
        if len(activity) < 2: continue
        winner = max(activity, key=lambda i: activity[i] / baseline[i])
        votes.setdefault(turn['speaker'], [0] * len(centers))[winner] += turn['end'] - turn['start']
    # mỗi giọng nhận người mà nó "nghiêng" về nhiều nhất so với các giọng khác
    for speaker_label, speaker_votes in votes.items():
        total = sum(speaker_votes) or 1
        speaker_to_person[speaker_label] = max(range(len(speaker_votes)), key=lambda i: speaker_votes[i] / total - sum(
            votes[other][i] / (sum(votes[other]) or 1) for other in votes if other != speaker_label) / max(1, len(votes) - 1))
    print('giọng → người:', speaker_to_person, '· tâm người:', [round(center, 2) for center in centers])

    def main_speaker(start, end):
        spoken_seconds = {}
        for turn in turns:
            overlap = min(end, turn['end']) - max(start, turn['start'])
            if overlap > 0:
                person = speaker_to_person.get(turn['speaker'], 0)
                spoken_seconds[person] = spoken_seconds.get(person, 0) + overlap
        return max(spoken_seconds, key=spoken_seconds.get) if spoken_seconds else None
else:
    main_speaker = lambda start, end: None

# 3. Từng cảnh
scenes = [scene for scene in load(project_dir)['scenes'] if scene.get('type') in ('emphasis', 'layout', 'drawing')]   # 'drawing' = cảnh tự vẽ (AI tự tránh người bằng lib/person-space.js)
result = {}
MAIN_KEYS = ('centerX', 'centerY', 'width', 'height', 'left', 'right')
for scene in scenes:
    scene_frames = [[face for face in face_frames[frame_index] if face['width'] > MIN_FACE_WIDTH]
                    for frame_index in range(int(scene['start'] / STEP), min(len(face_frames), int(scene['end'] / STEP) + 1))]
    scene_faces_by_person = {}
    for frame in scene_frames:
        for face in frame: scene_faces_by_person.setdefault(person_of(face), []).append(face)
    people = []
    for i in range(len(centers)):
        faces = scene_faces_by_person.get(i, [])
        if len(faces) >= 0.3 * len(scene_frames): people.append({'index': i, **face_box(faces)})
        elif i in GLOBAL_BOXES: people.append({'index': i, **GLOBAL_BOXES[i], 'estimated': True})   # máy không thấy rõ mặt (quay nghiêng) — người vẫn ngồi đó
    # Số người tính riêng cho cảnh (28/11/2026): video ghép nhiều nguồn có đoạn 2 người giữa phần lớn đoạn 1 người — đếm chung cả video
    # thì người thứ hai bị gộp mất và hiệu ứng đặt đè lên đầu họ. Cảnh có nhiều người hơn số đếm chung thì chia cụm lại trong cảnh.
    scene_person_count = max([count for count in range(1, 6) if sum(1 for frame in scene_frames if len(frame) >= count) >= 0.3 * max(1, len(scene_frames))] or [1])
    if scene_person_count > len(people):
        scene_centers = cluster_centers(sorted(face_center_x(face) for frame in scene_frames for face in frame), scene_person_count)
        groups = {}
        for frame in scene_frames:
            for face in frame: groups.setdefault(min(range(scene_person_count), key=lambda i: abs(face_center_x(face) - scene_centers[i])), []).append(face)
        people = [{'index': i, **face_box(faces), **({'estimated': True} if all(face.get('estimated') for face in faces) else {})}
                  for i, faces in sorted(groups.items(), key=lambda item: median([face_center_x(face) for face in item[1]]))]
    if not people:
        result[scene['id']] = {'centerX': 0.5, 'centerY': 0.42, 'width': 0.18, 'height': 0.3, 'noFace': True}; continue
    at = (scene.get('props') or {}).get('at')
    window_start, window_end = (at, min(scene['end'], at + 2.5)) if at is not None else (scene['start'], scene['end'])
    speaker_index = main_speaker(window_start, window_end)
    main = next((person for person in people if person['index'] == speaker_index), None) or max(people, key=lambda person: person['width'] * person['height'])
    follow_side = (scene.get('props') or {}).get('anchor')          # hình nói về một người cụ thể (ví dụ thẻ tên khách) → bám người đó
    if follow_side in ('left', 'right'): main = people[0] if follow_side == 'left' else people[-1]
    for person in people: person['speaking'] = person is main
    result[scene['id']] = {**{key: main[key] for key in MAIN_KEYS},
                           'people': [{key: value for key, value in person.items() if key != 'index'} for person in people],
                           'region': {'left': min(person['left'] for person in people), 'right': max(person['right'] for person in people),
                                    'top': min(person['top'] for person in people), 'bottom': max(person['bottom'] for person in people)}}
# KHUNG CHỦ THỂ (subject-frame.py, 11/11/2026): "người" = khung chủ thể trên hình xuất — Vision không dò được mặt trong màn hình
# điện thoại / laptop (11/11/2026 phải chỉnh tay faces.js); hình tránh đúng khung đó, bám phía còn lại.
frames_path = f'{project_dir}/motion/src/frames.js'
frame_match = re.search(r"export default (\{.*\});", open(frames_path, encoding="utf-8").read(), re.S) if os.path.exists(frames_path) else None
if frame_match:
    subject_frame = json.loads(frame_match.group(1))
    frame_box = {'centerX': subject_frame['x'] + subject_frame['width'] / 2, 'centerY': subject_frame['y'] + subject_frame['height'] / 2,
                 'width': subject_frame['width'], 'height': subject_frame['height'], 'left': subject_frame['x'], 'right': subject_frame['x'] + subject_frame['width'],
                 'top': subject_frame['y'], 'bottom': subject_frame['y'] + subject_frame['height']}
    result = {scene['id']: {**{key: frame_box[key] for key in MAIN_KEYS}, 'people': [{**frame_box, 'speaking': True, 'estimated': True}],
                            'region': {key: frame_box[key] for key in ('l', 'r', 't', 'b')}, 'frame': True} for scene in scenes}
open(f'{project_dir}/motion/src/faces.js', 'w').write(
    "// Mọi người trong từng cảnh + người đang nói — tự sinh bởi scripts/emphasis-position.py, toạ độ 0–1\n"
    "export default " + json.dumps(result, ensure_ascii=False, indent=1) + ";\n")
for scene_id, value in result.items():
    people = value.get('people', [])
    print(f"{scene_id}: {len(people)} người · nói: {'trái' if people and people[0].get('speaking') and len(people) > 1 else ('phải' if len(people) > 1 else '-')}")
