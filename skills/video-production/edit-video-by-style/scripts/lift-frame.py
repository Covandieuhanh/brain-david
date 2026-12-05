#!/usr/bin/env python3
"""NÂNG KHUNG (người dùng chốt): nhân vật hoặc vật chính nằm thấp (nửa dưới khung dọc) thì đẩy hình lên để người nằm trong vùng an toàn,
không bị phụ đề hay thanh nút của nền tảng che. Đáy hở được lấp bằng chính hình đó làm mờ.

  lift-frame.py <dự án ghép>            → motion/src/layer-lift.js  {mã đoạn: {y, scale}} + checks/faces/lift.md   (chế độ ghép; show.jsx tự đọc)
  lift-frame.py <dự án một video> apply → nung vào media/source-video.mp4 (giữ bản trước là source-video-before-lift.mp4)
                                     + checks/faces/lift.md; chạy sau bước 3a và 3b, TRƯỚC bước 3c và face-position.sh
  lift-frame.py <dự án một video>       → chỉ in kế hoạch (không nung)

Luật tính (khung 1080×1920): tâm mặt nên ở khoảng 800 px, cằm không xuống quá 1240 (trên dải phụ đề 1280), đỉnh đầu không lên quá 230.
  y = max(tâm − 800, cằm − 1240), làm tròn 10 px, dưới 80 px thì bỏ; tối đa 400 px (cần hơn thì ghi chú để xem bằng mắt; không
  phóng, vì phóng với gốc ở mép trên đẩy mặt xuống). Chủ thể là mặt đủ lớn: mặt trên màn hình điện thoại và người hậu cảnh không tính.
  Một video: kế hoạch theo CẢNH (điểm nối bản sạch và chỗ đổi cảnh), không theo cửa sổ cố định → checks/faces/framing-plan.json;
  ghi đè đoạn demo hoặc khoá mức 0 ở checks/faces/framing-override.json; apply làm đúng kế hoạch, ghi ảnh soát framing-check.jpg.
  Không thấy mặt (đoạn quay đồ vật, màn hình) thì không tự nâng; chế độ ghép đặt tay `lift: {y: 200}` trong cut-list.js.

Lược đồ framing-plan.json:
  {"source": tên tệp, "fingerprint": vân tay nội dung, "duration": giây, "change_rule": "…",
   "segments": [{"start", "end", "lift", "subject", "sample_count", "reason"}]}
Lược đồ framing-override.json: [{"start": 9.6, "end": 27.5, "lift": 0, "subject": "screen", "reason": "demo điện thoại"}]
"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _shared import h264_encoder_arguments   # bộ mã hoá theo máy (Mac, NVIDIA hoặc CPU)

PROJECT_DIR = Path(sys.argv[1]).expanduser() if __name__ == '__main__' and len(sys.argv) > 1 else Path('.')
MODE = sys.argv[2] if len(sys.argv) > 2 else 'plan'
WIDTH, HEIGHT = 1080, 1920
TARGET_CENTER, CHIN_MAX, TOP_MIN, MAX_LIFT = 800, 1240, 230, 400
SKILL_DIR = Path(__file__).resolve().parent.parent
DETECT_FACES_SCRIPT = SKILL_DIR / 'scripts/detect-faces.sh'   # Vision trên Mac, YuNet và MediaPipe ở máy khác (cùng định dạng)
ENVIRONMENT = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}
FRAMING_PLAN = PROJECT_DIR / 'checks/faces/framing-plan.json'
FRAMING_OVERRIDE = PROJECT_DIR / 'checks/faces/framing-override.json'


def content_fingerprint(path):
    """Vân tay nội dung (cỡ tệp, 8 MB đầu và 8 MB cuối): đổi bản cắt hay nguồn là đổi vân tay, không dựa vào giờ sửa tệp."""
    import hashlib
    size = path.stat().st_size
    digest = hashlib.sha256(str(size).encode())
    with open(path, 'rb') as handle:
        digest.update(handle.read(8 << 20)); handle.seek(max(0, size - (8 << 20))); digest.update(handle.read())
    return digest.hexdigest()[:20]


def detect(video, output_path):
    """Dò mặt 2 khung mỗi giây → output_path (danh sách theo khung, mỗi khung một danh sách {x, y, width, height} chuẩn hoá, gốc trên trái).
    Chỉ dùng lại kết quả cũ khi vân tay video khớp (tệp .fingerprint cạnh output_path)."""
    fingerprint, fingerprint_file = content_fingerprint(video), output_path.with_suffix('.fingerprint')
    if output_path.exists() and fingerprint_file.exists() and fingerprint_file.read_text().strip() == fingerprint:
        return json.loads(output_path.read_text())
    frame_dir = output_path.with_suffix('')
    subprocess.run(['rm', '-rf', str(frame_dir)], check=True); frame_dir.mkdir(parents=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video), '-vf', 'fps=2,scale=360:-2', '-q:v', '5',
                    str(frame_dir / 'f_%05d.jpg')], check=True, env=ENVIRONMENT)
    subprocess.run(['zsh', str(DETECT_FACES_SCRIPT), str(frame_dir), str(output_path)], check=True, env=ENVIRONMENT)
    subprocess.run(['rm', '-rf', str(frame_dir)], check=True)
    frames = json.loads(output_path.read_text())
    # Bộ dò lỗi môi trường (Vision trong môi trường giới hạn trả rỗng mọi khung) khác với cảnh thật không có mặt:
    # thử trên ảnh mẫu có mặt rõ của bộ não; ảnh mẫu cũng rỗng thì báo lỗi môi trường, không coi là "không có mặt".
    if frames and not any(frames) and not detector_sees_sample_face():
        sys.exit('⛔ bộ dò mặt trả rỗng cả với ảnh mẫu có mặt rõ: lỗi môi trường (quyền, Vision, mô hình), không phải cảnh không có mặt. '
                 'Sửa môi trường (check-environment.sh) rồi chạy lại; không tự đặt mức nâng 0.')
    fingerprint_file.write_text(fingerprint)
    return frames


def detector_sees_sample_face():
    """Bộ dò có chạy thật không: thử trên ảnh mẫu có mặt rõ (assets/test-samples/clear-face.jpg, hoặc biến môi trường CLEAR_FACE_SAMPLE).
    Không có ảnh mẫu thì chỉ cho qua khi đã có framing-override.json (đã xem hình, xác nhận cả video không có mặt)."""
    sample = Path(os.environ.get('CLEAR_FACE_SAMPLE', SKILL_DIR / 'assets/test-samples/clear-face.jpg'))
    if not sample.exists():
        return FRAMING_OVERRIDE.exists()
    import tempfile
    with tempfile.TemporaryDirectory() as temporary_dir:
        subprocess.run(['cp', str(sample), f'{temporary_dir}/f_00001.jpg'], check=True)
        subprocess.run(['zsh', str(DETECT_FACES_SCRIPT), temporary_dir, f'{temporary_dir}/result.json'],
                       check=False, env=ENVIRONMENT, capture_output=True)
        try:
            return any(json.loads(open(f'{temporary_dir}/result.json').read()))
        except Exception:
            return False


def percentile(values, quantile):
    values = sorted(values)
    return values[min(len(values) - 1, int(quantile * len(values)))]


MIN_SUBJECT_FACE_WIDTH = 0.12   # bề rộng mặt tối thiểu (tỉ lệ khung) để là chủ thể: mặt trên màn hình điện thoại và người hậu cảnh nhỏ hơn nên bị bỏ


def lift_needed(frames):
    """frames: danh sách khung (mỗi khung một danh sách mặt). Trả (y, scale, ghi chú, chủ thể) hoặc None khi không đủ mặt chủ thể.
    Chủ thể: mặt đủ lớn (MIN_SUBJECT_FACE_WIDTH). Hai mặt lớn cùng lúc ở ít nhất 40% khung thì giữ cả hai trong khung (không nhảy theo mặt lớn nhất).
    Chỉ hỗ trợ DỊCH LÊN (scale luôn 1): phóng với gốc ở mép trên đẩy mặt xuống thấp hơn, ngược mục đích, nên đã bỏ nhánh phóng."""
    large_faces = [[face for face in faces if face['width'] >= MIN_SUBJECT_FACE_WIDTH] for faces in frames]
    frames_with_face = [faces for faces in large_faces if faces]
    if len(frames_with_face) < max(2, 0.25 * len(frames)):
        return None
    two_people = sum(len(faces) >= 2 for faces in frames_with_face) >= 0.4 * len(frames_with_face)
    if two_people:
        lowest = [max(faces, key=lambda face: face['y'] + face['height']) for faces in frames_with_face]   # mặt thấp nhất quyết định cằm
        highest = [min(faces, key=lambda face: face['y']) for faces in frames_with_face]               # mặt cao nhất quyết định đỉnh đầu
    else:
        lowest = highest = [max(faces, key=lambda face: face['width'] * face['height']) for faces in frames_with_face]
    center_y = percentile([(face['y'] + face['height'] / 2) * HEIGHT for face in lowest], .7)
    chin = percentile([(face['y'] + 1.06 * face['height']) * HEIGHT for face in lowest], .9)
    top = percentile([(face['y'] - 0.4 * face['height']) * HEIGHT for face in highest], .1)
    required = max(center_y - TARGET_CENTER, chin - CHIN_MAX, 0)
    lift = min(required, max(0, top - TOP_MIN), MAX_LIFT)
    lift = int(round(lift / 10) * 10)
    if lift < 80:
        lift = 0
    note = f'tâm mặt {center_y:.0f} · cằm {chin:.0f} · đỉnh đầu {top:.0f} · {len(frames_with_face)}/{len(frames)} mẫu có mặt'
    if required > MAX_LIFT:
        note += f' · cần {required:.0f} px, giới hạn {MAX_LIFT}: xem bằng mắt'
    return lift, 1.0, note, 'two-people' if two_people else 'speakers'


def montage():
    cut_list = PROJECT_DIR / 'motion/src/cut-list.js'
    node_code = f"import('file://{cut_list}').then(m => console.log(JSON.stringify(m.SEGS)))"
    segments = json.loads(subprocess.run(['node', '--input-type=module', '-e', node_code], capture_output=True, text=True,
                                         check=True, env=ENVIRONMENT).stdout)
    output, rows = {}, []
    for segment in segments:
        reason = None
        if 'cite' in segment:
            reason = 'trích dẫn (khung bo góc, không nâng)'
        elif segment.get('fit'):
            reason = 'nền mờ sẵn'
        elif segment.get('grade') == 'title':
            reason = 'nền tiêu đề'
        elif segment.get('lift'):
            reason = f"đặt tay y {segment['lift'].get('y', 0)} · phóng {segment['lift'].get('scale', 1)}"
        if reason:
            rows.append((segment['id'], '—', reason)); continue
        clip = PROJECT_DIR / f"motion/public/video-segments/{segment['clip']}.mp4"
        frames = detect(clip, PROJECT_DIR / f"checks/faces/{segment['clip']}.json")
        start = segment['from']
        end = start + (0 if segment.get('freeze') else segment['duration'] * segment['rate'])
        window = [frames[i] for i in range(len(frames)) if start - 0.25 <= i / 2 <= end + 0.25] or frames[int(start * 2):int(start * 2) + 1]
        result = lift_needed(window)
        if not result:
            rows.append((segment['id'], '0', 'không thấy mặt → nâng tay nếu vật chính nằm thấp')); continue
        lift, scale, note, _subject = result
        if lift or scale > 1:
            output[segment['id']] = {'y': lift, **({'scale': scale} if scale > 1 else {})}
        rows.append((segment['id'], f'{lift}' + (f' · ×{scale}' if scale > 1 else ''), note))
    (PROJECT_DIR / 'motion/src/layer-lift.js').write_text(
        '// Nâng khung từng đoạn {mã đoạn: {y: số điểm ảnh đẩy lên, scale: mức phóng}}, tự sinh bởi scripts/lift-frame.py; đặt tay: `lift` trong cut-list.js\n'
        f'export default {json.dumps(output, ensure_ascii=False)};\n')
    report(rows)


def scene_cut_points(video, duration):
    """Điểm đổi cảnh: điểm nối của bản sạch (segments.json) và chỗ máy lia hoặc đổi cảnh (ffmpeg scene lớn hơn 0,3)."""
    cuts = set()
    try:
        for item in json.loads((PROJECT_DIR / 'checks/cleanup/segments.json').read_text())[1:]:
            cuts.add(round(float(item['clean_start']), 2))
    except Exception:
        pass
    result = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', str(video), '-vf', "scale=180:-2,select='gt(scene,0.3)',showinfo",
                             '-an', '-f', 'null', '-'], capture_output=True, text=True, env=ENVIRONMENT)
    for seconds in re.findall(r'pts_time:([\d.]+)', result.stderr):
        cuts.add(round(float(seconds), 2))
    points, previous = [], 0.0
    for seconds in sorted(cuts):
        if 1.0 <= seconds - previous and seconds < duration - 1.0:   # bỏ điểm sát nhau (dưới 1 s): coi là một lần chuyển
            points.append(seconds); previous = seconds
    return points


def build_framing_plan(base, duration):
    """Kế hoạch khung theo cảnh: mỗi đoạn giữa hai điểm đổi cảnh có một mức nâng, chủ thể, số mẫu và lý do.
    Ghi đè tay ở checks/faces/framing-override.json (lược đồ ở đầu tệp)."""
    frames = detect(base, PROJECT_DIR / 'checks/faces/lift-faces.json')
    overrides = json.loads(FRAMING_OVERRIDE.read_text(encoding='utf-8')) if FRAMING_OVERRIDE.exists() else []
    # mốc của ghi đè cũng là điểm đổi cảnh: máy lia chậm sang màn hình demo không tạo điểm cắt cảnh nên bộ dò bỏ sót
    override_points = {round(float(item[key]), 2) for item in overrides for key in ('start', 'end') if 0.5 < float(item[key]) < duration - 0.5}
    points = sorted({0.0, round(duration, 2)} | set(scene_cut_points(base, duration)) | override_points)
    points = [point_seconds for i, point_seconds in enumerate(points) if i == 0 or point_seconds - points[i - 1] >= 0.3 or point_seconds in override_points]
    segments = []
    for start, end in zip(points, points[1:]):
        window = frames[int(start * 2):max(int(start * 2) + 1, int(end * 2))]
        result = lift_needed(window)
        segment = {'start': round(start, 2), 'end': round(end, 2), 'sample_count': len(window)}
        if result:
            segment.update(lift=result[0], subject=result[3], reason=result[2])
        else:
            segment.update(lift=0, subject='unclear', reason=f'không đủ mặt chủ thể ({len(window)} mẫu): giữ khung; xem ảnh soát, cần thì ghi đè')
        for item in overrides:   # ghi đè có chủ đích (đoạn demo, khoá mức 0, mức tay) thắng số đo
            if item['start'] < end - 0.05 and item['end'] > start + 0.05:
                segment.update(lift=int(item['lift']), subject=item.get('subject', segment['subject']), reason='ghi đè: ' + item.get('reason', ''))
        segments.append(segment)
    for previous, current in zip(segments, segments[1:]):   # lệch không quá 30 px với đoạn trước (cùng chủ thể, không ghi đè): giữ mức cũ, đỡ nhảy khung
        if current['subject'] == previous['subject'] and abs(current['lift'] - previous['lift']) <= 30 and not current['reason'].startswith('ghi đè'):
            current['lift'] = previous['lift']
    merged = []
    for segment in segments:   # gộp đoạn liền nhau cùng mức và cùng chủ thể
        if merged and merged[-1]['lift'] == segment['lift'] and merged[-1]['subject'] == segment['subject']:
            merged[-1]['end'] = segment['end']; merged[-1]['sample_count'] += segment['sample_count']
        else:
            merged.append(segment)
    return {'source': base.name, 'fingerprint': content_fingerprint(base), 'duration': round(duration, 2), 'segments': merged,
            'change_rule': 'đổi mức ngay tại điểm đổi cảnh (điểm cắt che chỗ đổi), không trượt qua giữa cảnh'}


def single():
    video = PROJECT_DIR / 'media/source-video.mp4'
    before_lift = PROJECT_DIR / 'media/source-video-before-lift.mp4'
    base = before_lift if before_lift.exists() else video   # chạy lại thì tính từ bản chưa nâng
    FRAMING_PLAN.parent.mkdir(parents=True, exist_ok=True)
    width, height = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                             '-of', 'csv=p=0', str(base)], capture_output=True, text=True, env=ENVIRONMENT).stdout.strip().split(',')[:2])
    duration = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(base)],
                                    capture_output=True, text=True, env=ENVIRONMENT).stdout.strip())
    if (width, height) != (WIDTH, HEIGHT):   # khung khác dọc 1080×1920: không nâng, vẫn ghi quyết định để bước sau có bằng chứng
        plan = {'source': base.name, 'fingerprint': content_fingerprint(base), 'duration': round(duration, 2),
                'segments': [{'start': 0, 'end': round(duration, 2), 'lift': 0, 'subject': 'different-frame', 'sample_count': 0,
                              'reason': f'chỉ nâng khung dọc {WIDTH}×{HEIGHT}; video {width}×{height} giữ khung'}]}
        FRAMING_PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding='utf-8')
        report([(f"{segment['start']:.1f}–{segment['end']:.1f}s", '0', segment['reason']) for segment in plan['segments']]); return
    plan = json.loads(FRAMING_PLAN.read_text(encoding='utf-8')) if FRAMING_PLAN.exists() else None
    if MODE == 'plan' or not plan or plan.get('fingerprint') != content_fingerprint(base) or \
            FRAMING_OVERRIDE.exists() and FRAMING_OVERRIDE.stat().st_mtime > FRAMING_PLAN.stat().st_mtime:
        plan = build_framing_plan(base, duration)
        FRAMING_PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding='utf-8')
    report([(f"{segment['start']:.1f}–{segment['end']:.1f}s", str(segment['lift']), f"{segment['subject']} · {segment['reason']}") for segment in plan['segments']])
    if MODE != 'apply':
        print(f'kế hoạch: {FRAMING_PLAN} (sửa bằng framing-override.json rồi chạy lại; apply làm đúng kế hoạch này)'); return
    # apply: thực thi ĐÚNG kế hoạch đã ghi, đổi mức ngay tại điểm đổi cảnh
    expression, previous = '0', 0
    for segment in plan['segments']:
        if segment['lift'] != previous:
            expression += f"+({segment['lift'] - previous})*gte(t,{segment['start']:.3f})"
            previous = segment['lift']
    if not before_lift.exists():
        video.rename(before_lift)
    if all(segment['lift'] == 0 for segment in plan['segments']):
        subprocess.run(['cp', str(before_lift), str(video)], check=True)
        print('không cần nâng: giữ khung (quyết định ghi trong kế hoạch)')
    else:
        temporary_video = video.with_suffix('.temporary.mp4')
        filter_graph = (f"[0:v]split[background_source][lifted_source];[background_source]scale={WIDTH}:{HEIGHT},boxblur=30:2,eq=brightness=-0.08[background];"
                        f"[background][lifted_source]overlay=x=0:y='-({expression})':eval=frame,format=yuv420p[v]")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(before_lift), '-filter_complex', filter_graph, '-map', '[v]', '-map', '0:a?',
                        *h264_encoder_arguments('20M'), '-c:a', 'copy', '-movflags', '+faststart', str(temporary_video)], check=True, env=ENVIRONMENT)
        temporary_video.replace(video)
        print('đã nung →', video)
    # ảnh soát khung: đầu, giữa, cuối mỗi đoạn và hai bên điểm đổi mức, lấy từ bản đã nâng
    check_points = sorted({round(x, 2) for segment in plan['segments']
                           for x in (segment['start'] + 0.2, (segment['start'] + segment['end']) / 2, max(segment['start'], segment['end'] - 0.2))})
    result = subprocess.run(['zsh', str(SKILL_DIR / 'scripts/check-frames.sh'), str(PROJECT_DIR), str(video), *map(str, check_points[:48])],
                            capture_output=True, text=True, env=ENVIRONMENT)
    if result.returncode == 0:
        (PROJECT_DIR / 'checks/contact-sheet.jpg').replace(PROJECT_DIR / 'checks/faces/framing-check.jpg')
        print('ảnh soát khung:', PROJECT_DIR / 'checks/faces/framing-check.jpg')
    else:
        sys.exit('⛔ không tạo được ảnh soát khung: ' + (result.stderr or result.stdout)[:200])


def report(rows):
    markdown_path = PROJECT_DIR / 'checks/faces/lift.md'
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.write_text('# Nâng khung\n\n| Đoạn / mốc | Nâng (px) | Chủ thể · lý do · số đo |\n|---|---|---|\n'
                             + ''.join(f'| {segment_label} | {lift_value} | {detail} |\n' for segment_label, lift_value, detail in rows))
    print(markdown_path.read_text())


def horizontal_output():
    """Bản xuất là khung ngang (output.js layout 'pillar'): video dọc nằm trong cột bo góc, không có phụ đề hay thanh nút của nền tảng che,
    nên không nâng khung; nâng sẽ lộ dải đáy làm mờ trong cột (lỗi bản đồ giá bất động sản 05/12/2026)."""
    output_file = PROJECT_DIR / 'motion/src/output.js'
    if not output_file.exists():
        return False
    code = re.sub(r'//[^\n]*', '', output_file.read_text(encoding='utf-8'))   # bỏ dòng chú thích: chú thích mẫu có chữ layout: 'pillar'
    return re.search(r"layout\s*:\s*['\"]pillar['\"]", code) is not None


if __name__ == '__main__':
    if horizontal_output():
        print('Bản xuất là khung ngang: không nâng khung (video dọc nằm trọn trong cột, không có thanh nút của nền tảng che).')
        sys.exit(0)
    (montage if (PROJECT_DIR / 'motion/src/cut-list.js').exists() else single)()
